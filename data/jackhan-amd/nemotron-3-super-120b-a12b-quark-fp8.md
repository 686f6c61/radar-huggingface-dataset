# jackhan-amd/Nemotron-3-Super-120B-A12B-Quark-FP8

## Resumen

Nemotron-3-Super-120B-A12B-Quark-FP8 es una cuantizacion en FP8 del modelo NVIDIA-Nemotron-3-Super-120B-A12B-BF16, publicada por el usuario jackhan-amd. El modelo base es un transformer de tipo híbrido (arquitectura nemotron_h) con 123.611.033.088 parámetros totales, del cual esta versión conserva la estructura pero reduce el peso de sus matrices de expertos enrutados mediante cuantizacion FP8 E4M3. Es relevante porque permite desplegar un modelo de gran tamano en infraestructura con aceleradores AMD ROCm, reduciendo el espacio de almacenamiento y el ancho de banda de memoria respecto a los pesos BF16 originales.

La cuantizacion se ha realizado con la herramienta Quark 0.13 y afecta exclusivamente a las 40.960 matrices de expertos enrutados del modelo, que pasan a W8A8 con pesos por canal de salida y activaciones dinamicas por token. El resto de tensores mantiene la precision del modelo fuente en BF16. El repositorio ocupa 134,8 GB y se distribuye en formato safetensors con codigo personalizado.

Esta ficha describe las caracteristicas tecnicas de la version cuantizada, pero conviene tener presente que el autor la publica explicitamente para evaluacion: el soporte de despliegue, el rendimiento y la precision dependen del runtime y del hardware utilizados. No se dispone de datos de benchmarks ni de idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (transformer hibrido, segun tag del Hub) |
| Parametros totales | 123.611.033.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 W8A8 (PTPC) en expertos enrutados; BF16 en el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (con codigo personalizado) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura nemotron_h, que el Hub clasifica como transformer hibrido. La version cuantizada mantiene la estructura del modelo original y sustituye unicamente los shards de pesos de las 40.960 matrices de expertos enrutados por versiones en FP8 E4M3. La cuantizacion es de tipo PTPC (probablemente por tensor y por canal) con pesos W8A8: pesos por canal de salida y activaciones dinamicas por token. El resto de tensores, incluidos los componentes no expertos, conserva la precision BF16 del checkpoint fuente.

La exportacion reemplaza los shards de pesos y su indice, y anade metadatos de cuantizacion Quark a la configuracion del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Tampoco se detallan innovaciones de decodificacion o atencion en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion: el pipeline declarado es text-generation con uso conversacional.
- Razonamiento y codigo: no se confirma explicitamente en la informacion disponible, aunque el modelo base esta orientado a tareas generales de lenguaje.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el Hub no lista idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Evaluacion de cuantizacion FP8 en hardware AMD: el checkpoint permite medir la perdida de precision y el rendimiento de la cuantizacion Quark sobre un modelo de 123.000 millones de parametros en GPUs ROCm, comparando contra el BF16 de referencia.
- Despliegue en infraestructura con memoria limitada: al reducir el peso de los expertos a 8 bits, el modelo ocupa menos espacio en disco y memoria que la version BF16, lo que facilita servirlo en nodos con VRAM ajustada.
- Servicio de generacion de texto conversacional: el pipeline text-generation y el uso conversacional declarado permiten integrarlo en APIs de chat, siempre que el runtime soporte la cuantizacion.
- Investigacion sobre tecnicas de cuantizacion: sirve como caso de estudio de cuantizacion selectiva, ya que solo los expertos enrutados se cuantizan y el resto permanece en BF16.
- Pruebas de compatibilidad de runtimes: util para validar si vLLM, TGI u otros motores con soporte ROCm cargan correctamente los metadatos Quark y el codigo personalizado del modelo.
- Benchmarking interno de throughput: al ser un modelo grande con expertos cuantizados, permite medir latencia y tokens por segundo en entornos ROCm frente a alternativas BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 134,8 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria sumando pesos y estados del runtime.
- GPU recomendadas: no disponibles en la informacion proporcionada; el tag rocm indica orientacion a aceleradores AMD.
- Cabe en GPU consumer: no disponible; por el tamano del modelo (mas de 120.000 millones de parametros), no es esperable que quepa en GPUs consumer de 24 GB.
- Opciones de despliegue: no se especifican runtimes compatibles; el modelo usa codigo personalizado y metadatos Quark, por lo que requiere un motor con soporte para ambos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Super-120B-A12B-Quark-FP8 | 123.611.033.088 | no disponible | FP8 E4M3 en expertos, BF16 en resto | nvidia-nemotron-open-model-license | Hugging Face (0 descargas) |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 123.611.033.088 (mismo modelo base) | no disponible | BF16 | nvidia-nemotron-open-model-license | Hugging Face |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el checkpoint BF16 del que deriva, que comparte arquitectura, parametros y licencia pero conserva todos los tensores en BF16 y ocupa mas espacio.

## Limitaciones y advertencias

- Checkpoint publicado para evaluacion: el autor advierte que el soporte de despliegue, el rendimiento y la precision dependen del runtime y del hardware.
- Perdida de precision potencial: la cuantizacion FP8 de los expertos puede degradar la calidad respecto al modelo BF16; no se han publicado metricas de accuracy.
- Requiere runtime con soporte Quark y codigo personalizado: no todos los motores de inferencia cargaran los metadatos de cuantizacion ni el codigo del modelo.
- Idiomas no declarados: se desconoce el soporte multilingue real.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero aplicable a cualquier modelo generativo de este tamano.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License puede imponer condiciones al uso comercial; es necesario revisar el PDF de licencia y el aviso NOTICE antes de desplegarlo en produccion.
- Madurez baja: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026, por lo que no hay evidencia comunitaria de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jackhan-amd/Nemotron-3-Super-120B-A12B-Quark-FP8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16/tree/2dc98e2afe4face0e4ce40972a915c45368bd34a
- Licencia: https://www.nvidia.com/content/dam/en-zz/Solutions/license-agreements/enterprise-software/NVIDIA-Nemotron-Open-Model-License-12-12-25.pdf
- Aviso NOTICE: incluido en el repositorio del modelo (LICENSE.pdf y NOTICE)
