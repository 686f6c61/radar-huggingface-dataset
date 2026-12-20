# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3.5e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3.5e es una cuantizacion MLX de precision mixta (objetivo de 3 bits, etiqueta "oQ3.5e") del modelo denso de 30B de parametros Muse-Glimmer-1.5-30B de Meta, modificado con un adaptador rank-one para reducir rechazos ("abliterated"). La publica el usuario AbusedCookies en Hugging Face, orientada a inferencia en Apple Silicon mediante la libreria oMLX.

El modelo base es un transformer denso de 52 capas con un codificador de percepcion Glimmer 1.5 y plantilla de chat, con capacidad de entrada imagen-texto (pipeline `image-text-to-text`). Esta version concreta pesa 17,77 GB (16,55 GiB) y esta pensada para ejecutarse en equipos con memoria unificada amplia, como un Apple M5 Max de 128 GB, donde el autor verifico la carga.

Su relevancia es practica: permite ejecutar un modelo multimodal de 30B en hardware Apple con un peso reducido por cuantizacion, aunque el propio autor advierte que la edicion de rechazos puede aumentar errores confiados y respuestas inseguras, y que no se han publicado benchmarks de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion Glimmer 1.5 y plantilla de chat |
| Parametros totales | 30B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX de precision mixta, objetivo 3 bits (oQ3.5e); matrices individuales pueden usar formatos distintos; grupo por defecto de 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta) |
| Formato de pesos | safetensors (MLX), repo de 17,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un codificador de percepcion Glimmer 1.5 que habilita la entrada de imagenes junto a texto. Esta cuantizacion se construyo fusionando un adaptador rank-one revisado de Atomic Chat (fila residual 32) sobre el checkpoint BF16 de Meta a escala 1,1. Los factores post-normalizacion se aplicaron a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y al embedding de tokens; la torre de vision y la cabeza de lenguaje separada quedaron excluidas de la edicion. Los cambios se calcularon en FP32, se redondearon a BF16 y despues se aplico la cuantizacion mejorada de oMLX.

La calibracion oQe solicito 128 secuencias de 512 tokens con grupo de 64, usando un proxy de 4 bits de oMLX en la pasada de calibracion de Muse. La cuantizacion final leyo las matrices BF16 editadas; oMLX registro datos de importancia para 416 proyecciones y uso su redondeo por defecto en 1 sin estadisticas de entrada registradas. El paquete no incluye el drafter especulativo separado. No se dispone de datos de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Modos de razonamiento configurables por peticion: `low`, `medium`, `high` y `xhigh` (por defecto), mediante `reasoning_effort`.
- Modo de respuesta directa sin canal de razonamiento separado, activable con `direct_answer: true` o `enable_thinking: false` en las opciones de plantilla (solo en peticiones de chat sin herramientas).
- Soporte de tool calling y function calling con niveles de esfuerzo nativos.
- Capacidad de agente y razonamiento multi-paso (no verificada en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion.
- Etiquetas think nativas para el canal de razonamiento.

## Casos de uso

- Asistente multimodal local en Apple Silicon: el modelo procesa imagenes y texto en un unico pipeline, adecuado para describir capturas, extraer informacion de fotos o responder preguntas sobre imagenes en un portatil o estacion de trabajo con memoria unificada amplia.
- Atencion al cliente automatizada: con plantilla de chat y modos de esfuerzo ajustables, puede gestionar conversaciones multi-turno; el modo `low` reduce coste y latencia para consultas simples.
- Generacion de codigo asistida: el soporte de tool calling permite integrarlo en flujos de edicion de codigo con llamadas a herramientas, aunque el autor no ha verificado el uso de herramientas en esta cuantizacion.
- Agentes con aprobacion humana: el modelo puede encadenar pasos de razonamiento y llamadas a herramientas, pero el autor recomienda aprobacion humana antes de acciones consecuentes por el riesgo de errores confiados tras la edicion de rechazos.
- Analisis de documentos con imagenes: combinando entrada visual y contexto de chat, sirve para resumir o extraer datos de capturas y documentos escaneados en local sin enviar datos a la nube.
- Prototipado e investigacion de modelos "uncensored": util para estudiar el efecto de adaptadores de abliteracion en tasas de rechazo y calidad, siempre que se revise el contenido generado.
- Inferencia offline en dispositivos Apple: el formato MLX y el peso de 17,77 GB permiten ejecutar el modelo en local con oMLX sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta dos pruebas de humo en oMLX sobre Apple M5 Max de 128 GB: generacion voraz a esfuerzo bajo devolvio 391 para 17 × 23 y Madrid para la capital de Espana. Vision, uso de herramientas, contextos largos y tasas de rechazo no se evaluaron, y los numeros del autor original no son transferibles a esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada: 17,77 GB (16,55 GiB) solo de pesos; hay que anadir memoria para el runtime, la cache de contexto y las entradas de imagen.
- Hardware verificado: Apple M5 Max con 128 GB de memoria unificada.
- GPU dedicadas: no disponible; el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: no disponible para GPUs NVIDIA/AMD; en Apple Silicon requiere equipos con memoria unificada holgada.
- Despliegue: oMLX (libreria MLX); descarga con `hf download` y carga seleccionando el directorio padre en oMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3.5e | 30B (sin verificar) | No disponible | MLX safetensors, oQ3.5e | Apache 2.0 | Cuantizacion abliterated para Apple Silicon |
| Muse-Glimmer-1.5-30B (base de Meta) | 30B | No disponible | BF16 safetensors | Apache 2.0 | Modelo original sin edicion de rechazos |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Atomic Chat) | 30B | No disponible | GGUF | Apache 2.0 | Version GGUF de la misma edicion de rechazos |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ4e | 30B | No disponible | MLX safetensors, oQ4e | Apache 2.0 | Misma familia con mayor precision y tamano |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de rechazos puede reducir negativas pero tambien aumentar errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- La seccion 1.8 de la politica de uso de Meta prohibe la eliminacion intencionada de medidas de seguridad; revisar los terminos antes de usar o redistribuir.
- Los benchmarks del modelo original no son transferibles a esta cuantizacion.
- Vision, tool calling, contextos largos y tasas de rechazo no estan evaluados en este paquete.
- La cuantizacion de precision mixta a 3 bits puede degradar calidad frente a niveles superiores como oQ4e.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que el modelo deje de generar razonamiento.
- Requiere mantener juntos tokenizer, plantilla, configuracion, indice y todos los shards.
- No hay datos sobre sesgos, idiomas soportados ni longitud de contexto.
- Recomendacion del autor: revisar el contenido generado y exigir aprobacion humana antes de acciones consecuentes de un agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ3.5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos originales (revision 4bc2b4050e): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de Atomic Chat (GGUF): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX (revision ac72c2f80a): https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Plantilla original: templates/original.jinja (dentro del repositorio)
- Informe de calibracion: oq_imatrix_report.json (dentro del repositorio)
- Detalles de build: build.json (dentro del repositorio)
- Sumas de verificacion: SHA256SUMS (dentro del repositorio)
- Licencia Apache 2.0: LICENSE (dentro del repositorio)
- Politica de uso de Meta: USAGE_POLICY.md (dentro del repositorio)
