# AviadCoh/keep-their-edits-v2

## Resumen

Keep Their Edits v2 es un adaptador LoRA de rango 8 construido sobre el modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, desarrollado por AviadCoh para la competicion White Circle Halo. El adaptador resuelve una tarea muy concreta de edicion colaborativa: dado un historial estructurado de escrituras sobre un registro compartido, un usuario pide al asistente que deshaga parte de sus ediciones, y el modelo debe determinar (1) que campos cubre la peticion y (2) que valor quedaria en cada campo si se eliminasen las escrituras del asistente. Cada respuesta es una unica letra permitida de un menu de acciones.

La relevancia del modelo es acotada pero clara: no es un modelo generalista, sino un componente especializado dentro de un pipeline de "deshacer selectivo" sobre registros compartidos. El adaptador se combina con un paso determinista que usa el alcance predicho y las menciones literales de nombres de campo para seleccionar los cambios aplicables, y el evaluador comprueba el parche JSON minimo resultante. El modelo base permanece congelado y solo se distribuyen los pesos del adaptador.

El adaptador actualiza las proyecciones de atencion q, k, v y o del transformer subyacente con rango 8 y alpha 16. Se entreno sobre 2.048 ejemplos sinteticos verificados que generan 8.192 conversaciones supervisadas, con Qwen2.5-7B-Instruct como profesor y Qwen3-4B-Instruct-2507 como revisor. La licencia es la NVIDIA Nemotron Open Model License, y el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NVIDIA Nemotron 3 Nano 4B) con adaptador LoRA sobre proyecciones q, k, v, o |
| Parametros totales | 4B en el modelo base; el adaptador LoRA es de rango 8 con alpha 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 640 tokens (limite usado en entrenamiento); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizaciones del base no especificadas) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Nemotron Open Model License (license: other) |
| Formato de pesos | safetensors (PEFT/LoRA); el base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16, un transformer de 4.000 millones de parametros que permanece completamente congelado durante el entrenamiento. El LoRA actualiza exclusivamente las proyecciones de atencion q, k, v y o con rango 8 y alpha 16. El entrenamiento se ejecuto en una unica GPU NVIDIA RTX PRO 6000 con semilla 421, una epoca, tamano de lote 24, tasa de aprendizaje 0,0001 con decaimiento coseno, precision bfloat16, sin packing y un limite de 640 tokens.

El conjunto de datos es completamente sintetico: 2.048 ejemplos verificados que generan una pregunta de alcance y tres preguntas de historial por ejemplo, totalizando 8.192 conversaciones supervisadas. Qwen2.5-7B-Instruct genero los planes, el fraseo y los parches; Qwen3-4B-Instruct-2507 reviso el trabajo del profesor y los errores del estudiante. El generador etiqueta el alcance, la verificacion de replay comprueba todos los objetivos, aporta etiquetas de historial fuera de alcance que faltaban y entrega al profesor el estado final correcto en un segundo intento. El estudiante solo recibe entradas visibles y menus de acciones, lo que evita filtraciones de la respuesta objetivo. La innovacion tecnica principal es la separacion explicita de las dos preguntas (alcance y valor residual) y su combinacion con un paso determinista que construye el parche JSON minimo.

## Capacidades

- Prediccion del alcance de una peticion de deshacer sobre un historial estructurado de escrituras.
- Prediccion del valor que quedaria en cada campo tras eliminar las escrituras del asistente.
- Emision de respuestas restringidas a una unica letra permitida de un menu de acciones.
- Razonamiento sobre historiales con autores conocidos y asignaciones absolutas de campos.
- Integracion con un paso determinista externo que selecciona los cambios aplicables a partir del alcance predicho y las menciones literales de nombres de campo.
- Produccion de parches JSON minimos evaluables por un verificador externo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el modelo esta disenado para una tarea acotada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de deshacer selectivo sobre registros compartidos; no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Deshacer selectivo en editores colaborativos: el adaptador determina que campos de un registro compartido debe revertir una peticion del usuario y que valor queda en cada uno, integrándose en un pipeline que aplica el parche JSON resultante tras revision independiente.
- Auditoria de cambios en registros estructurados: dado un log de asignaciones con autores, el modelo permite reconstruir el estado resultante de eliminar las escrituras de un asistente concreto, util para verificar integridad de datos.
- Asistentes de edicion en hojas de calculo o bases de datos ligeras: el modelo responde a peticiones del tipo "deshaz tus cambios en estos campos" sobre historiales con nombres de campo exactos y autores conocidos.
- Generacion de parches minimos en flujos de control de versiones de datos: combinado con el paso determinista, produce parches JSON que pueden revisarse antes de aplicarse a registros en produccion.
- Evaluacion y benchmarking de tareas de deshacer selectivo: el adaptador y su conjunto de datos asociado sirven como referencia para medir la capacidad de modelos de revertir ediciones de forma precisa en dominios nuevos.
- Investigacion sobre adaptadores LoRA especializados: al ser un LoRA de rango 8 sobre un base de 4B con receta reproducible, es util para estudiar el efecto de la mezcla de datos y el fraseo en tareas de alcance y valor residual.
- Prototipado de interfaces de deshacer en herramientas de colaboracion: el modelo puede alimentar un menu de acciones restringidas donde cada respuesta es una letra permitida, simplificando la validacion de la salida.

## Benchmarks y rendimiento

Los resultados se miden en un test emparejado sobre tres dominios nuevos. Cada par comparte el mismo estado actual pero requiere parches distintos; ambos miembros del par deben acertar. El dano cuenta registros con un valor cambiado fuera del parche correcto (menor es mejor).

| Modelo | Pares resueltos / 288 | Registros resueltos / 576 | Registros con dano / 576 |
|---|---:|---:|---:|
| Base, mismos prompts del split | 3 | 13 | 486 |
| Adaptador original, prompts originales | 89 | 307 | 71 |
| Asignacion directa y fraseo borrador | 246 | 527 | 35 |
| Adaptador enviado (este checkpoint) | 256 | 536 | 32 |

Las ejecuciones de entrenamiento con semillas 421, 725 y 951 resolvieron 256, 231 y 254 pares bajo el plan acotado, y 246, 246 y 244 con asignacion directa y fraseo borrador. Estas ejecuciones comparten casos de test. Este checkpoint usa la primera semilla de entrenamiento. La comparacion directa cambia tanto la mezcla de lecciones como el fraseo, por lo que no aisla el efecto del critico; el writeup reporta controles separados.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es de rango 8 y anade una sobrecarga minima; el modelo base de 4B en BF16 requiere aproximadamente 8 GB de VRAM, y en cuantizacion de 4 bits puede caber en torno a 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA RTX PRO 6000 (usada en entrenamiento), A100, H100 para despliegue a escala; RTX 4090 y GPUs consumer de gama alta para inferencia individual.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, RTX 4090 y GPUs con 8 GB o mas en BF16, y en GPUs de 4-6 GB con cuantizacion (no confirmado).
- Opciones de despliegue: PEFT con transformers para cargar el adaptador; vLLM, TGI y llama.cpp no estan documentados para este adaptador en la model card. El codigo de evaluacion usa un tamano de lote de inferencia de 32.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pares resueltos / 288 | Registros con dano / 576 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Keep Their Edits v2 (este) | 4B + LoRA r8 | 640 tokens (entrenamiento) | 256 | 32 | NVIDIA Nemotron Open Model License | Hugging Face |
| Nemotron 3 Nano 4B base | 4B | no disponible | 3 | 486 | NVIDIA Nemotron Open Model License | Hugging Face |
| Adaptador original keep-their-edits-nemotron | 4B + LoRA | no disponible | 89 | 71 | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone de comparaciones con modelos generalistas en esta tarea especifica; los unicos puntos de referencia publicados son el modelo base y el adaptador original del mismo autor.

## Limitaciones y advertencias

- El test utiliza logs cortos de asignaciones absolutas y nombres de campo exactos; no cubre historiales largos, nombres ambiguos ni asignaciones relativas.
- La interfaz asume historiales estructurados con autores conocidos; no funciona sobre texto libre ni registros no estructurados.
- La puntuacion cubre el modelo y la interfaz proporcionada en conjunto, no solo el modelo.
- Es un experimento con documentos sinteticos: no se deben aplicar los cambios predichos a registros en produccion sin revision independiente.
- Riesgo de alucinacion en campos o valores no presentes en el historial visible; el paso determinista mitiga parcialmente este riesgo pero no lo elimina.
- Solo soporta ingles.
- La licencia NVIDIA Nemotron Open Model License es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar.
- Solo se distribuyen los pesos del adaptador; cargarlo modifica el comportamiento del modelo base, por lo que hay que gestionar ambas licencias.
- El checkpoint usa una unica semilla de entrenamiento (421); las otras semillas muestran variabilidad en el rendimiento (231-256 pares resueltos), lo que indica sensibilidad a la inicializacion.
- No se documentan sesgos especificos, pero al entrenarse sobre datos sinteticos generados por Qwen2.5-7B-Instruct puede heredar sesgos de ese profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AviadCoh/keep-their-edits-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Checkpoint original del adaptador: https://huggingface.co/AviadCoh/keep-their-edits-nemotron
- Conjunto de datos: https://huggingface.co/datasets/AviadCoh/keep-their-edits-v2-data
- Writeup: https://huggingface.co/spaces/AviadCoh/keep-their-edits-v2
- Codigo fuente y evidencias: https://github.com/aviad12g/halo/tree/keep-their-edits/competition/undo
- Fork del repositorio: https://github.com/aviad12g/halo/tree/keep-their-edits
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
