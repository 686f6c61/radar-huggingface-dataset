# mlx-community/kev-9b-8bit

## Resumen

Kev-9b-8bit es la conversión al formato MLX de Kev-9B, un modelo de decisión (decision-model) construido por Jared Palmer sobre Qwen3.5-9B-Base. No es un modelo generativo de propósito general: es un clasificador binario o de decisión que combina un backbone transformer Qwen3.5 de 9B parámetros con un adaptador LoRA fusionado y una cabeza de puntero (pointer head) específica que produce probabilidades calibradas para cada registro de entrada. La arquitectura subyacente es, por tanto, un transformer denso de tipo qwen3_5 con una capa de clasificación añadida.

Este repositorio concreto lo publica mlx-community y su valor está en el empaquetado: toma el modelo público Kev-9B, fusiona el adaptador LoRA en el backbone, cuantiza los pesos a 8 bits con el cuantizador afín de mlx-lm (group size 64, ~8,5 bits por peso) y conserva la cabeza de puntero en fp32 con su temperatura ajustada. Según las mediciones del autor, la versión 8-bit mantiene una precisión de 0,891 frente a 0,893 en bf16 sobre 300 registros de desarrollo, con la mitad de memoria (9,9 GB frente a 17,5 GB) y la mitad de tiempo de carga.

Es relevante para quienes despliegan Kev-9B en hardware Apple Silicon: elimina la necesidad de cargar el adaptador LoRA por separado (la ruta nativa de MLX tarda 43,8 s y consume 30,1 GB), y ofrece una alternativa cuantizada con degradación mínima. El modelo está pensado para tareas de clasificación y decisión, no para generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso qwen3_5 (Qwen3.5-9B-Base) con adaptador LoRA fusionado y cabeza de puntero para decisión |
| Parametros totales | 8.953.801.728 (~8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit afín (group size 64, ~8,5 bits por peso); existe build bf16 y build 4-bit en el mismo espacio de nombres |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más `head.pt` en fp32 para la cabeza de puntero |
| Libreria | mlx-lm 0.31.3 |
| Tamano del repo | 9,5 GB |
| Pipeline | text-classification |
| Modelo base | jaredpalmer/kev-9b (revision db029f08), sobre Qwen3.5-9B-Base (revision 68c46c4b) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-9B-Base, un transformer denso de aproximadamente 9B parámetros. Sobre él, Kev-9B aplica un adaptador LoRA que se fusiona en los pesos del backbone durante la exportación a MLX: la fusión se realiza en fp32 sobre CPU, se redondea una vez a bf16 y después se cuantiza. La cabeza de decisión (`head.pt`) es un componente separado en fp32 que incluye una temperatura ajustada para calibrar las probabilidades de salida; no se cuantiza ni se modifica en este repositorio.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. Lo que sí documenta la model card es el proceso de empaquetado: conversión con `mlx_export` del repositorio de Kev, con dos añadidos al loader (`code/mlx_export.py` y `code/mlx_model.patch`) que permiten leer el tamaño oculto desde la capa de normalización final, de modo que una tabla de embeddings cuantizada sigue dimensionando correctamente la cabeza de puntero. El autor declara explícitamente que no se entrenó ni modificó nada: es el Kev-9B público reempaquetado.

## Capacidades

- Clasificación y decisión: el modelo produce probabilidades calibradas por registro mediante la cabeza de puntero; la interfaz de servicio es `model.probs(model.encode(tok, record))`.
- Tarea principal: text-classification con etiquetas de decisión (el autor menciona "decision-v7 development records").
- Backbone subyacente: al ser Qwen3.5-9B-Base, hereda las capacidades representacionales del modelo base, pero este repositorio expone la interfaz de decisión, no generación de texto libre.
- No se documenta soporte de tool calling ni function calling en este repositorio.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan modos especiales (thinking, visión, audio) en este repositorio.

## Casos de uso

- Enrutamiento y clasificación de decisiones en producción: dado un registro estructurado, el modelo devuelve una probabilidad calibrada que permite aplicar umbrales; la versión 8-bit conserva la calibración con una desviación máxima de 0,12 frente a bf16, aceptable para umbrales no críticos.
- Despliegue en Apple Silicon: con 9,9 GB de pico de memoria MLX y 0,38 s por registro en un M4 Max de 64 GB, encaja en portátiles y estaciones Mac para inferencia local sin GPU dedicada.
- Clasificación por lotes de registros en pipelines de datos: la velocidad es la misma en bf16, 8-bit y 4-bit porque el scoring es prefill con cómputo dominante, no lectura de pesos; el cuello de botella es el cómputo, no el ancho de banda de memoria.
- Evaluación y prototipado de modelos de decisión: al cargar en 1,9 s frente a 43,8 s de la ruta LoRA nativa, facilita iterar sobre umbrales y conjuntos de validación.
- Sustitución de la ruta de servicio LoRA de Kev: misma salida que bf16 (0 flips de argmax, 0,893 de precisión) con la mitad de memoria, útil cuando el presupuesto de RAM es limitado.
- Experimentación con cuantización: el repositorio incluye builds bf16 y 4-bit comparables, lo que permite medir el compromiso precisión/memoria (4-bit cambia ~1 respuesta de cada 27 y mueve probabilidades hasta 0,54).

## Benchmarks y rendimiento

Mediciones del autor sobre un M4 Max (64 GB) con 300 registros de desarrollo decision-v7:

| Build | max \|dp\| vs bf16 | argmax flips | accuracy | s / registro | carga | pico MLX |
|---|---|---|---|---|---|---|
| bf16 | 0 | 0 | 0,893 | 0,40 | 3,8 s | 17,5 GB |
| Ruta LoRA MLX de Kev | 0,0000 | 0 | 0,893 | 0,40 | 43,8 s | 30,1 GB |
| 8-bit (recomendado) | 0,12 | 1 | 0,891 | 0,38 | 1,9 s | 9,9 GB |
| 4-bit | 0,54 | 11 | 0,889 | 0,38 | 1,1 s | 5,9 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/pico de memoria estimado: 9,9 GB en MLX para la build 8-bit; 17,5 GB para bf16; 5,9 GB para 4-bit.
- Hardware medido: Apple M4 Max con 64 GB de memoria unificada.
- GPU recomendadas: no hay datos para GPU NVIDIA; el formato MLX está orientado a Apple Silicon. Para CUDA habría que recurrir a la build original de Kev-9B o a una conversión propia.
- Cabe en consumer hardware: sí, en equipos Apple Silicon con al menos ~10 GB de memoria unificada para la build 8-bit.
- Opciones de despliegue: `mlx-lm` (0.31.3) con el loader de Kev (`code/mlx_export.py` y `code/mlx_model.patch`); el backbone se lee con `mlx_lm.utils.load_model`, pero las decisiones requieren la cabeza de puntero que añade el loader.
- Latencia y throughput: 0,38 s por registro en 8-bit y 4-bit, 0,40 s en bf16; carga de 1,9 s en 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión (300 registros) | Memoria pico MLX | Licencia |
|---|---|---|---|---|---|
| kev-9b-8bit | ~8,95B | no disponible | 0,891 | 9,9 GB | Apache-2.0 |
| kev-9b-bf16 | ~8,95B | no disponible | 0,893 | 17,5 GB | Apache-2.0 |
| Kev-9B vía ruta LoRA MLX | ~8,95B | no disponible | 0,893 | 30,1 GB | Apache-2.0 |
| kev-9b 4-bit | ~8,95B | no disponible | 0,889 | 5,9 GB | Apache-2.0 |

No se dispone de información sobre modelos comparables de otras familias en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: la interfaz expone probabilidades de decisión, no texto libre; usarlo para generación requeriría el backbone Qwen3.5-9B-Base por separado.
- La cuantización 8-bit introduce una desviación máxima de probabilidad de 0,12 y 1 cambio de argmax en 300 registros; para umbrales muy ajustados conviene validar contra la build bf16.
- La build 4-bit no es adecuada para umbrales calibrados: cambia ~1 respuesta de cada 27 y desplaza probabilidades hasta 0,54.
- Requiere aplicar un parche al repositorio de Kev (`code/mlx_model.patch`) y copiar `code/mlx_export.py`; no funciona con un `mlx_lm` estándar sin esas piezas.
- Solo se ha medido en Apple Silicon (M4 Max); no hay datos de rendimiento en CUDA ni en otras GPU.
- No se dispone de información sobre sesgos, riesgo de alucinación ni cobertura idiomática en la documentación proporcionada.
- Licencia Apache-2.0, heredada de Kev-9B y Qwen3.5-9B-Base, permite uso comercial; conviene revisar igualmente las condiciones del modelo base Qwen3.5.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/kev-9b-8bit
- Modelo base: https://huggingface.co/jaredpalmer/kev-9b
- Build bf16: https://huggingface.co/mlx-community/kev-9b-bf16
- Repositorio de Kev: https://github.com/jaredpalmer/kev
- Qwen3.5-9B-Base (referenciado en la model card, revision 68c46c4b): no disponible como enlace directo en la información proporcionada
