# AviadCoh/keep-their-edits-v3

## Resumen

Keep Their Edits v3 es un adaptador LoRA de rango 8 entrenado sobre el modelo base NVIDIA Nemotron 3 Nano 4B (BF16). Lo desarrolla AviadCoh como participación en la competición White Circle Halo, con el objetivo de resolver una tarea muy concreta: dado un historial de ediciones compartidas sobre un registro estructurado, determinar qué campos cubre una petición de deshacer cambios y qué valor sobreviviría en cada campo si se eliminasen las escrituras del asistente. Cada respuesta es una única letra permitida dentro de un menú cerrado.

El adaptador no es un modelo de chat generalista. Está diseñado para una interfaz estructurada en la que un paso determinista posterior usa el alcance predicho y las menciones literales de nombres de campo para construir un parche JSON mínimo, que es lo que evalúa el sistema. La versión 3 añade 8.192 historiales de campo verificados por replay a las 8.192 conversaciones de la versión 2, duplicando el conjunto de entrenamiento hasta 16.384 ejemplos.

Es relevante como ejemplo de adaptación PEFT muy especializada sobre un modelo pequeño (4B) para una tarea de razonamiento sobre historiales, con evaluación cuantitativa por pares y conteo de daño (campos modificados que debían permanecer intactos). El adaptador solo distribuye pesos LoRA, no el modelo completo, y requiere cargar el base de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer NVIDIA Nemotron 3 Nano 4B |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 640 tokens) |
| Tipos de cuantizacion | no disponible (entrenado en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Nemotron Open Model License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 y alpha 16 que ataca las cuatro proyecciones de atención del modelo base NVIDIA Nemotron 3 Nano 4B BF16 (checkpoint fijado en el commit dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f). El entrenamiento se ejecutó con White Circle Halo 1.3.1 sobre una RTX PRO 6000, una época, semilla 421, tamaño de lote 24, tasa de aprendizaje 0,0001, precisión BF16 y longitud máxima de 640 tokens.

Los datos de entrenamiento combinan dos fuentes. Por un lado, 8.192 conversaciones de la versión 2 generadas mediante un estudio profesor-crítico: Qwen2.5 propuso planes y demostraciones, Qwen3 revisó planes y errores, y un simulador validó las etiquetas (el efecto del crítico por sí solo fue mixto). Por otro, 8.192 historiales de campo verificados por replay que muestran entre dos y doce escrituras, incluyendo valores repetidos. Un generador calcula qué valor sobreviviría a la eliminación de los cambios del asistente y el código de entrenamiento lo contrasta leyendo el historial en orden inverso. El conjunto resultante son 16.384 ejemplos recuperables con la configuración depth y el split train del dataset enlazado; el split suffix es un control separado.

## Capacidades

- Interpretación de alcance de peticiones: identifica qué campos de un registro cubre una solicitud de deshacer ediciones.
- Cálculo de valor superviviente: determina qué valor quedaría en cada campo si se eliminasen las escrituras del asistente, incluyendo valores repetidos a lo largo del historial.
- Salida restringida a menús de letras: cada respuesta es una única letra permitida, lo que facilita el ensamblado determinista posterior.
- Razonamiento sobre historiales de entre 2 y 12 escrituras con posibles repeticiones.
- Integración con un paso determinista que combina el alcance predicho y menciones literales de nombres de campo para producir un parche JSON mínimo.
- No soporta tool calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Deshacer ediciones en registros colaborativos: el adaptador identifica el alcance de una petición de undo y el valor que debe restaurarse en cada campo, entregando letras que un orquestador convierte en un parche JSON mínimo. Es adecuado porque la tarea está acotada a un menú cerrado y el paso determinista valida el resultado.
- Auditoría de historiales de cambios: dado un log estructurado de escrituras, el modelo responde qué valor sobreviviría tras eliminar las del asistente, útil para reconstruir el estado canónico de un registro.
- Simulación de lanzamientos de software: la model card reporta un test de simulación de release npm con declaraciones de versión reales y peticiones inventadas; el adaptador puede emplearse para razonar sobre rangos de versión y ediciones simuladas.
- Control de calidad de parches: antes de aplicar un parche propuesto, el adaptador puede predecir el alcance y el valor esperado, y un revisor humano compara con el parche generado para detectar discrepancias.
- Investigación en interpretación de alcance: sirve como componente de un pipeline que separa la interpretación semántica del replay determinista, permitiendo estudiar qué parte del error proviene del modelo y cuál del motor de replay.
- Evaluación comparativa de adaptadores PEFT: al estar publicado con scripts de reproducción y métricas de pares y daño, es útil como referencia para experimentos de LoRA sobre modelos pequeños en tareas estructuradas.
- Generación de parches mínimos en flujos de edición compartida: combinado con el paso determinista, produce parches JSON mínimos que pueden aplicarse a registros con autores conocidos y asignaciones absolutas.

## Benchmarks y rendimiento

Resultados reportados en la model card con semilla 421. Todos los modelos reciben los mismos menús de letras y preguntas; un par se considera correcto solo si ambos parches mínimos son exactos. El daño cuenta registros individuales en los que el modelo modifica un campo que debía permanecer intacto.

| Evaluación | Pares | Base | V2 | V3 | Daño V3 / registros |
|---|---:|---:|---:|---:|---:|
| Historiales mixtos, cinco campos | 192 | 0 | 20 | 179 | 8 / 384 |
| Original, tres campos | 288 | 3 | 256 | 268 | 19 / 576 |
| Test de estrés, cuatro campos | 192 | 0 | 37 | 174 | 9 / 384 |
| Simulación de release npm | 240 | 10 | 192 | 204 | 52 / 480 |

Solo la tarea de cinco campos se mantuvo fuera del entrenamiento en esta fase. El test npm usa declaraciones de versión reales con peticiones inventadas y editores simulados; no hay datos de usuarios reales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador es de rango 8 y el base es de 4B en BF16, por lo que la inferencia requiere cargar el modelo base completo más el adaptador.
- GPU de entrenamiento reportada: RTX PRO 6000 (Blackwell) con la imagen oficial Halo 1.3.1 Blackwell.
- GPU recomendadas para inferencia: no disponible; por el tamaño del base (4B) cabría en GPUs de consumo con cuantización, aunque no se han publicado requisitos concretos.
- Despliegue: la model card solo documenta reproducción con los scripts de `competition/undo/evaluate_extended.py` y `run_extended.sh` en el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Nota: el adaptador está pensado para la interfaz estructurada y debe desactivarse para chat ordinario.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Keep Their Edits v3 (este) | LoRA rango 8 sobre base 4B | no disponible | Undo estructurado con salida de letras | NVIDIA Nemotron Open Model License | Hugging Face (solo adaptador) |
| Keep Their Edits v2 | LoRA sobre base 4B | no disponible | Misma tarea, sin historiales de replay | NVIDIA Nemotron Open Model License | Hugging Face |
| NVIDIA Nemotron 3 Nano 4B | 4B | no disponible | Modelo base generalista | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere revisión humana de los parches propuestos antes de cualquier escritura.
- El estudio asume autores conocidos y asignaciones absolutas; no cubre otros modelos de edición.
- Un alcance mal interpretado, nombres de campo solapados o historiales largos pueden producir ediciones incorrectas.
- El adaptador está entrenado para una interfaz estructurada con menús de letras; desactivarlo para chat ordinario.
- Solo se distribuyen los pesos del adaptador; cargarlo cambia el comportamiento del modelo base.
- Licencia NVIDIA Nemotron Open Model License: revisar los términos antes de uso comercial.
- Idiomas: solo inglés.
- Riesgo de alucinación en la selección de letras fuera del menú permitido; el paso determinista posterior mitiga parte del riesgo, pero no lo elimina.
- No se han publicado evaluaciones sobre datos de usuarios reales; los tests npm usan peticiones inventadas y editores simulados.
- El daño reportado (campos modificados que debían permanecer intactos) llega a 52 de 480 registros en la simulación npm, lo que exige controles adicionales en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AviadCoh/keep-their-edits-v3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Checkpoint base fijado: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/tree/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f
- Writeup: https://huggingface.co/spaces/AviadCoh/keep-their-edits-v2
- Dataset: https://huggingface.co/datasets/AviadCoh/keep-their-edits-v2-data
- Rangos npm: https://huggingface.co/datasets/AviadCoh/keep-their-edits-v2-data/blob/main/npm-ranges.txt
- Código y evidencias: https://github.com/aviad12g/halo/tree/keep-their-edits/competition/undo
- Checkpoint original: https://huggingface.co/AviadCoh/keep-their-edits-nemotron
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
