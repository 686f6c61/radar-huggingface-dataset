# cowWhySo/Inkling-2-Mini-pi-oQ3e-mtp

## Resumen

Inkling-2-Mini-pi-oQ3e-mtp es un checkpoint derivado del modelo Inkling-2-Mini desarrollado originalmente por Thinking Machines. Se trata de una fusión estática: el adaptador LoRA denominado Pi (entrenado para el agente de programación Pi de Earendil Works) se ha integrado directamente en los pesos de atención cuantizados en 8 bits afín del checkpoint oQ3e-mtp de mlx-community. El resultado es un modelo autónomo para MLX/oMLX que no requiere cargar ningún adaptador en tiempo de ejecución.

El modelo conserva la arquitectura y el entrenamiento del Inkling-2-Mini original, incluyendo su cuantización experta, la torre de visión, los metadatos de bucle (loop) y el borrador DSpark de decodificación especulativa, que se preservan byte a byte fuera de las filas de atención adaptadas. Con aproximadamente 26.400 millones de parámetros y un repositorio de 13,7 GB, está pensado para ejecutarse en entornos Apple Silicon mediante la librería MLX y el servidor oMLX (versión 0.8.1 o superior).

Su relevancia es acotada: es un artefacto de integración para un caso de uso muy concreto (agente de código Pi sobre oMLX con razonamiento desactivado). El autor advierte explícitamente de que no se han ejecutado pruebas de generación, aceptación especulativa, tool-calling ni benchmarks de código sobre este checkpoint fusionado, por lo que su rendimiento real no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Inkling-2-Mini (con metadatos de bucle inkling2_loop y decodificación especulativa DSpark); fusión LoRA sobre atención cuantizada |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit (tag del repo) y pesos de atención en 8-bit afín; cuantización experta heredada del checkpoint base |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx / oMLX |
| Tamano del repositorio | 13,7 GB |
| Modelo base | mlx-community/Inkling-2-Mini-oQ3e-mtp y harness-hub/Inkling-2-Mini-pi-adapted-preview |

## Arquitectura y entrenamiento

El checkpoint parte de Inkling-2-Mini de Thinking Machines, un transformer del que no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Lo que sí se documenta es que el modelo original incorpora una torre de visión, metadatos de bucle (etiqueta inkling2_loop) y un borrador DSpark para decodificación especulativa, elementos que este checkpoint preserva sin modificar.

La operación realizada por el autor es una fusión directa del adaptador LoRA Pi en las filas de atención ya cuantizadas en 8 bits afín del checkpoint oQ3e-mtp. No hay reentrenamiento ni recalibración: la calibración de la cuantización original no se ha repetido, de modo que la fusión introduce un redondeo adicional en esas filas. El adaptador Pi se entrenó con esfuerzo de razonamiento `none` y la API OpenAI Chat Completions. El borrador DSpark no se ha reentrenado, por lo que su tasa de aceptación puede diferir de la del modelo base. El autor indica que la transferencia entre bases es falsa (cross-base transfer: False) y que los resultados de benchmarks del modelo original no son trasladables automáticamente a este checkpoint fusionado.

## Capacidades

- Generación de texto y razonamiento heredados de Inkling-2-Mini (no validados en este checkpoint).
- Capacidades de visión por la torre de visión preservada del modelo original.
- Soporte de tool calling y function calling a través de la API OpenAI Chat Completions, tal como se usó para entrenar el adaptador Pi.
- Uso como agente de programación con el agente Pi de Earendil Works.
- Decodificación especulativa mediante el borrador DSpark (no reentrenado).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: el adaptador se entrenó con esfuerzo de razonamiento `none`, por lo que se recomienda desactivar el razonamiento al usarlo.

## Casos de uso

- Agente de código local en Apple Silicon: desplegar el modelo con el servidor oMLX y configurar el agente Pi con `openai-completions` y razonamiento desactivado, aprovechando que el LoRA ya está fusionado y no requiere adaptador en tiempo de ejecución.
- Asistencia de programación en entornos sin GPU dedicada: al ejecutarse sobre MLX en hardware Apple, permite disponer de un modelo de ~26.400 millones de parámetros cuantizado en un equipo de sobremesa o portátil de gama alta.
- Automatización de tareas de edición de código en pipelines locales: el soporte de tool calling permite integrar el modelo en flujos que invocan herramientas de lectura y escritura de ficheros, aunque el autor no ha validado este comportamiento en el checkpoint fusionado.
- Prototipado de agentes multi-paso: los metadatos de bucle y la decodificación especulativa DSpark están pensados para razonamiento iterativo, si bien la aceptación especulativa no se ha medido aquí.
- Evaluación comparativa de técnicas de fusión LoRA: el repositorio incluye merge-report.json y SOURCE_README.md, útiles para estudiar el efecto del redondeo adicional al fusionar sobre pesos cuantizados.
- Experimentación con cuantización de 3 bits en MLX: sirve como referencia para medir el impacto de la cuantización agresiva en un modelo de este tamaño antes de comprometerlo a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han ejecutado pruebas de generación MLX, aceptación especulativa, tool-call ni benchmarks de código sobre este checkpoint, y que los resultados del modelo original no son trasladables automáticamente.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 13,7 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead de ejecución; en la práctica, se recomienda un mínimo de 16 GB y preferiblemente 24 GB o más.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (series M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). No está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de gama alta; no aplica a GPU discretas de consumo por la dependencia de MLX.
- Opciones de despliegue: servidor oMLX (versión 0.8.1 o superior, con soporte para Inkling 2); la librería MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han realizado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-oQ3e-mtp | 26.388.641.280 | no disponible | apache-2.0 | safetensors MLX | LoRA Pi fusionado, sin validación de generación |
| mlx-community/Inkling-2-Mini-oQ3e-mtp | no disponible | no disponible | no disponible | safetensors MLX | Checkpoint base sin adaptador |
| harness-hub/Inkling-2-Mini-pi-adapted-preview | no disponible | no disponible | no disponible | no disponible | Adaptador Pi original, requiere carga en tiempo de ejecución |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Modelo original de Thinking Machines |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se han ejecutado pruebas de generación, aceptación especulativa, tool-call ni benchmarks de código sobre este checkpoint; solo pasaron comprobaciones estructurales y numéricas en CPU.
- La fusión directa sobre pesos cuantizados introduce redondeo adicional y la calibración de la cuantización original no se ha repetido, lo que puede degradar la calidad respecto al modelo base.
- El borrador DSpark no se ha reentrenado; la tasa de aceptación de la decodificación especulativa puede diferir de la del modelo original.
- El adaptador se entrenó con esfuerzo de razonamiento `none`; usar el modelo con razonamiento activado puede producir comportamiento no previsto.
- Los resultados de benchmarks del modelo original no son trasladables a este checkpoint.
- La transferencia entre bases es falsa (cross-base transfer: False), según el autor.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al no haberse validado la generación, debe asumirse el riesgo habitual de un modelo de este tamaño sin evaluación.
- Idiomas soportados: no disponibles.
- Licencia apache-2.0 permite uso comercial, pero se mantiene la atribución upstream; conviene revisar las condiciones del modelo original de Thinking Machines.
- Se recomienda probar localmente antes de cualquier uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cowWhySo/Inkling-2-Mini-pi-oQ3e-mtp
- Checkpoint base (cuantización fuente): https://huggingface.co/mlx-community/Inkling-2-Mini-oQ3e-mtp/tree/5552e32ec7a50fa8e9b0bfe2002aab72f8b78975
- Adaptador Pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted-preview/tree/7788a5325f3223440e2812a02ecc7759f77f344a
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- oMLX: https://github.com/jundot/omlx
- Agente Pi: https://github.com/earendil-works/pi
