# ekremcet/humanizer-tr

## Resumen

Humanizer TR es un modelo de generacion de texto especializado en la reescritura editorial de textos en turco para eliminar marcas de estilo tipicas de la IA (encabezados markdown, negritas, listas, guiones largos y cliches) y devolver un texto natural, conservando integramente hechos, cifras, fechas, nombres propios y negaciones. Lo desarrolla el autor independiente ekremcet y se construye sobre el modelo base Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros con capacidad de razonamiento desactivable.

Su rasgo diferencial es el formato de distribucion: se publica como un unico grafo ONNX cuantizado en 4 bits (block-32 simetrico, MatMulNBits) de 1,52 GB, con cache KV en FP16 y logits en FP32, pensado para inferencia 100% local en el navegador mediante Transformers.js v3 y WebGPU, ademas de ONNX Runtime en CPU/GPU. Esto permite integrar el modelo en aplicaciones web sin enviar el texto del usuario a ningun servidor.

Es relevante para equipos que necesitan un corrector de estilo o editor de textos en turco con privacidad estricta, baja latencia en cliente y un tamano manejable. El modelo esta orientado a una unica tarea (reescritura estilistica) y esta entrenado y evaluado exclusivamente en turco; no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), exportado a ONNX |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX 4 bits block-32 simetrico (MatMulNBits), cache KV FP16, logits FP32; artefacto q4f16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_q4f16.onnx`, 1,52 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atencion causal estandar y modo de razonamiento configurable (en este caso se usa con el modo de razonamiento desactivado mediante el parametro `enable_thinking=False` del chat template). La exportacion a ONNX emplea cuantizacion de 4 bits por bloques de 32 con esquema simetrico (MatMulNBits), cache KV en FP16 y calculo de logits en FP32, un compromiso orientado a ejecucion en WebGPU del navegador.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO; la model card solo describe el objetivo de la tarea (eliminar formato markdown, cliches y transiciones artificiales preservando el contenido factual) y los parametros de evaluacion usados (60 muestras por split, `max_new_tokens=1200`, `temperature=0.40`, evaluador Qwen3.5-35B-A3B). El detalle de los datos de ajuste y del procedimiento de entrenamiento no esta disponible.

## Capacidades

- Reescritura editorial de textos en turco: elimina encabezados markdown, negritas, listas con vinetas, guiones largos y cliches de IA.
- Preservacion de contenido factual: mantiene hechos, cifras, fechas, nombres propios y negaciones (retencion de numeros del 97,7-100% en los benchmarks publicados).
- Generacion de texto conversacional con plantilla de chat (roles system/user/assistant).
- Funcionamiento con el modo de razonamiento desactivado, lo que reduce la verbosidad de la salida.
- Inferencia 100% en cliente: WebGPU en navegador via Transformers.js v3 y ONNX Runtime en CPU/GPU.
- Soporte de streaming de tokens mediante `TextStreamer`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Edicion de textos en el navegador: una extension o web app que reescriba articulos y notas del usuario en local con WebGPU, sin que el contenido salga del dispositivo; el modelo de 1,52 GB en 4 bits encaja en este escenario por su tamano y su formato ONNX.
- Publicacion de contenido: normalizar borradores generados por IA antes de publicarlos en blogs o medios turcos, eliminando formato markdown residual y cliches sin alterar cifras ni citas.
- Herramientas de productividad para redaccion: boton de "humanizar" dentro de un editor de texto que reescriba parrafos seleccionados manteniendo fechas y datos, aprovechando la alta retencion de numeros medida.
- Correccion de estilo en documentacion tecnica: limpiar guiones largos, listas y encabezados de borradores asistidos por IA para adaptarlos a una guia de estilo editorial.
- Procesamiento por lotes en servidor: ejecutar el grafo ONNX con ONNX Runtime sobre lotes de textos para normalizar corpus turcos antes de su publicacion o analisis.
- Aplicaciones con requisitos de privacidad: entornos donde el texto no puede enviarse a APIs externas (sanidad, legal, sector publico) y se necesita una reescritura estilistica local.
- Filtro previo en pipelines de contenido: deteccion y eliminacion de marcas de generacion automatica en textos entrantes antes de revision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card (60 muestras por split, `max_new_tokens=1200`, `temperature=0.40`, juez Qwen3.5-35B-A3B):

| Split (n=60) | Fidelidad | Turco | Naturalidad | all >= 4 | Fuga markdown | Puntuacion defectuosa | Bucles | Similitud E5 | Retencion numeros |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Held-out AI Dev | 4,88 | 4,58 | 4,40 | 80,0% | 0,0% | 0,0% | 0,0% | 0,980 | 99,3% |
| Trendyol LLM (no visto) | 4,72 | 4,48 | 4,33 | 78,3% | 0,0% | 0,0% | 1,7% | 0,987 | 97,7% |
| Ensayos largos con markdown (no visto) | 4,20 | 3,78 | 3,55 | 41,7% | 1,7% | 0,0% | 0,0% | 0,973 | 85,0% |
| Turco humano (n=40, identidad) | no disponible | no disponible | no disponible | no disponible | 0,0% | 0,0% | no disponible | 0,998 | 100,0% |

No se han publicado comparaciones con otros modelos humanizadores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para el artefacto q4f16 (pesos de 1,52 GB mas cache KV en FP16 y activaciones).
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (integrada o dedicada) para el modo cliente; para servidor, GPU NVIDIA con ONNX Runtime (CUDA) o CPU con ONNX Runtime.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo reciente y en muchas integradas, gracias al formato de 4 bits.
- Opciones de despliegue: Transformers.js v3 con WebGPU, ONNX Runtime (CPU/CUDA), y cualquier runtime compatible con grafos ONNX.
- Latencia y throughput: no disponible; depende del dispositivo y del backend (WebGPU frente a CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| ekremcet/humanizer-tr | 1,7 B | no disponible | ONNX 4 bits (1,52 GB) | Apache 2.0 | Humanizacion de turco, en navegador |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible | safetensors | Apache 2.0 | Modelo base de proposito general |
| Trendyol LLM | no disponible | no disponible | no disponible | no disponible | Modelo turco citado como referencia de evaluacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo monoidioma: entrenado y evaluado solo en turco; su uso en otros idiomas no esta soportado ni evaluado.
- Tarea estrecha: esta disenado para reescritura estilistica; no es fiable como modelo de proposito general, generacion de codigo o razonamiento.
- Riesgo de alucinacion: aunque los benchmarks reportan alta fidelidad y retencion de numeros, la reescritura generativa puede introducir cambios sutiles de matiz o de cifras en textos largos; la fidelidad baja en ensayos largos con markdown (4,20 frente a 4,88).
- Rendimiento degradado en entradas largas con mucho markdown (41,7% de muestras con todas las notas >= 4 y 85,0% de retencion de numeros en ese split).
- Riesgo de bucles de generacion: 1,7% en el split Trendyol LLM; conviene fijar `repetition_penalty` y limites de tokens.
- Sesgos: no se documentan analisis de sesgo; al derivar de Qwen3-1.7B puede heredar sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-1.7B y de los datos de ajuste, no detallados.
- Requiere WebGPU para el mejor rendimiento en navegador; el fallback a CPU puede ser lento.
- La fecha de creacion del repositorio (2026-11-27) figura en los metadatos; verificar la vigencia del artefacto antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/humanizer-tr
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
