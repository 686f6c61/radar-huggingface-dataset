# espressocheese/flipper-one-assistant-inkling-2-mini-gguf

## Resumen

Delphyn Mini Antarctic es la variante del asistente Flipper One construida sobre thinkingmachines/Inkling-2-Mini, un modelo de aproximadamente 26.070 millones de parametros segun los pesos originales en safetensors. El autor, espressocheese, lo empaqueta en formato GGUF para ejecutarse en CPU con llama.cpp sobre el dispositivo Flipper One de 16 GB (Rockchip RK3576, Debian 13), donde actua como modelo de escalado: se carga cuando el modelo por defecto invoca la herramienta `escalate` y se descarga el modelo base para liberar memoria.

El modelo resuelve el problema de dotar a un dispositivo embebido de 16 GB de RAM de un asistente conversacional con soporte de tool calling y contexto largo (hasta 64K tokens) sin GPU dedicada. La version v0.1 es un fine-tune sobre datos de herramientas del proyecto Flipper One, publicado en estado muy temprano y sin evaluar todavia. El repositorio incluye ademas el archivo stock de Unsloth (UD-IQ3_XXS) y una cabeza draft DSpark para decodificacion especulativa.

La relevancia actual reside en su enfoque de cuantizacion guiada por matriz de importancia (imatrix) sobre conversaciones reales de herramientas, con mediciones de divergencia KL frente a Q8_K_XL, y en su integracion dentro de una familia de asistentes locales dimensionada por tramos de RAM. La licencia es mixta: Apache-2.0 para los archivos stock y CC BY-NC 4.0 para los pesos del fine-tune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; pesos stock en NVFP4 segun la model card) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens (configuracion medida en Flipper One) |
| Tipos de cuantizacion | GGUF IQ3_XXS (stock Unsloth UD-IQ3_XXS y fine-tune v0.1); draft head en Q8_0; KV cache q8_0/q4_0 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (archivos stock) y CC BY-NC 4.0 (pesos del fine-tune v0.1) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Inkling-2-Mini (no se especifica si es transformer denso, MoE o hibrido). La model card menciona que los pesos stock se distribuyen en formato NVFP4 y que Unsloth mantiene los expertos de down-projection en ese formato al cuantizar, lo que sugiere presencia de capas con expertos, aunque no se confirma la naturaleza MoE ni el numero de parametros activos.

El fine-tune v0.1 se entreno sobre los datos actuales de herramientas del proyecto Flipper One, sin evaluacion publicada. La cuantizacion se realizo con una matriz de importancia derivada de conversaciones de herramientas del dispositivo, manteniendo los pesos de expertos en NVFP4. Se compararon tres recetas propias frente al archivo de Unsloth midiendo divergencia KL respecto a Q8_K_XL sobre 20 secuencias de 2.048 tokens en dominio: el archivo de Unsloth resulto el mas pequeno y preciso (KLD medio 0,0362; percentil 99 de 0,477; 94,9% de mismo token top; perplejidad 2,287). El repositorio incluye una cabeza draft DSpark (0,50 GB, Q8_0) para decodificacion especulativa mediante `--spec-type draft-dspark`.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Tool calling / function calling, con soporte de plantillas Jinja (`--jinja`) en llama.cpp.
- Mecanismo de escalado: el modelo por defecto puede invocar `escalate` para ceder la respuesta a este modelo.
- Razonamiento multi-paso orientado a agentes, segun los tags del repositorio.
- Decodificacion especulativa mediante la cabeza draft DSpark incluida.
- Capacidades de codigo, ROS y FlipCTL anunciadas para la proxima version, no presentes en v0.1.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia conversacional en dispositivo embebido: el modelo gestiona dialogos multi-turno con hasta 64K tokens de contexto en el Flipper One de 16 GB, ejecutandose en CPU con llama.cpp y sin GPU.
- Escalado de consultas complejas: cuando el modelo por defecto (Delphyn Mini Pacific o Atlantic) invoca `escalate`, el runtime descarga ese modelo y carga este para responder consultas que requieren mayor capacidad.
- Automatizacion de tareas con herramientas: el soporte de tool calling y plantillas Jinja permite encadenar llamadas a funciones del sistema Debian del dispositivo.
- Agentes locales de proposito general: el contexto largo y el razonamiento multi-paso lo hacen adecuado para tareas que requieren mantener estado de conversacion extenso.
- Despliegue en hardware de recursos limitados: con 11,75 GB en IQ3_XXS y un pico medido de 13,22 GB con contexto de 64K, encaja en el presupuesto de 16 GB del dispositivo.
- Prototipado e investigacion de cuantizacion: el repositorio documenta recetas, matrices de importancia y metricas KLD, util para estudiar el impacto de la cuantizacion en modelos de ~26B.
- Inferencia en CPU con decodificacion especulativa: la cabeza DSpark permite acelerar la generacion en ausencia de GPU, aunque la velocidad final esta pendiente de medicion en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta metricas de calidad de cuantizacion:

| Candidato | Tamano | KLD medio | KLD p99 | Mismo token top | Perplejidad |
|---|---|---|---|---|---|
| Unsloth UD-IQ3_XXS (incluido) | 11,66 GB | 0,0362 | 0,477 | 94,9% | 2,287 |
| Receta D3 propia | 12,09 GB | 0,0415 | 0,551 | 94,7% | 2,306 |
| Receta D1b propia | 12,26 GB | 0,0407 | 0,528 | 94,6% | 2,315 |
| Receta D2 propia | 11,96 GB | 0,0420 | 0,548 | 94,5% | 2,312 |
| Asignacion automatica llama.cpp | 12,29 GB | 0,0471 | 0,616 | 94,2% | 2,333 |

Medicion de memoria: pico de 13,22 GB con `-c 65536 --cache-type-k q8_0 --cache-type-v q4_0 -fa on`.

## Requisitos de hardware

- VRAM/RAM estimada: ~12,5 GB a 4K de contexto y ~13,8 GB a 16K para el archivo v0.1 IQ3_XXS (estimacion con cache KV f16 y ~0,4 GB de overhead); pico medido de 13,22 GB con 64K y cache KV cuantizada.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU (llama.cpp). No se documentan requisitos de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Hardware objetivo: Flipper One de 16 GB (Rockchip RK3576, Debian 13).
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--jinja`, `-fa on` y decodificacion especulativa `--spec-type draft-dspark`.
- Latencia y throughput: no disponibles; la model card indica que las aceleraciones con la cabeza draft estan pendientes de medicion en el dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Delphyn Mini Antarctic (este) | 26.070 M | 64K | GGUF IQ3_XXS | Apache-2.0 / CC BY-NC 4.0 | Modelo de escalado para Flipper One 16 GB |
| Delphyn Mini Arctic | no disponible | no disponible | no disponible | no disponible | Alternativa de escalado para 16 GB (Gemma 4 26B A4B) |
| Delphyn Mini Pacific | no disponible | no disponible | no disponible | no disponible | Modelo por defecto para 16 GB (Gemma 4 E2B, NPU) |
| Delphyn Mini Atlantic | no disponible | no disponible | no disponible | no disponible | Modelo por defecto para 16 GB (Gemma 4 E4B, NPU) |

Los datos de parametros, contexto y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- v0.1 es una version muy temprana: entrenada sobre los datos actuales de herramientas pero sin evaluar; se esperan asperezas.
- Las capacidades de codigo, ROS y FlipCTL no estan incluidas y se anuncian para la proxima version.
- La cabeza draft DSpark se entreno para el modelo base, por lo que acepta menos tokens del fine-tune; las ganancias de velocidad no estan confirmadas.
- Licencia mixta: los pesos del fine-tune estan bajo CC BY-NC 4.0, lo que restringe el uso comercial; solo los archivos stock son Apache-2.0.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Solo se carga un modelo grande a la vez; el runtime debe descargar el modelo por defecto antes de cargar este, lo que implica latencia de intercambio.
- Las cifras de memoria son estimaciones salvo el pico medido de 13,22 GB; el margen frente a los 16 GB es limitado.
- El repositorio se actualiza con frecuencia y el contenido de archivos puede cambiar entre revisiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/espressocheese/flipper-one-assistant-inkling-2-mini-gguf
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Delphyn Mini Arctic: https://huggingface.co/espressocheese/delphyn-mini-arctic
- Delphyn Mini Pacific: https://huggingface.co/espressocheese/delphyn-mini-pacific
- Delphyn Mini Atlantic: https://huggingface.co/espressocheese/delphyn-mini-atlantic
- Delphyn Nano Pacific: https://huggingface.co/espressocheese/delphyn-nano-pacific
- Delphyn Nano Atlantic: https://huggingface.co/espressocheese/delphyn-nano-atlantic
- Delphyn Nano Arctic: https://huggingface.co/espressocheese/delphyn-nano-arctic
- Delphyn Nano Antarctic: https://huggingface.co/espressocheese/delphyn-nano-antarctic
- Delphyn Micro Pacific: https://huggingface.co/espressocheese/delphyn-micro-pacific
- Delphyn Micro Atlantic: https://huggingface.co/espressocheese/delphyn-micro-atlantic
- Delphyn Micro Arctic: https://huggingface.co/espressocheese/delphyn-micro-arctic
- Delphyn Micro Antarctic: https://huggingface.co/espressocheese/delphyn-micro-antarctic
- Flipper One: https://flipper.net/pages/flipper-one
