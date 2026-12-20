# AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e es una cuantizacion MLX de precision mixta del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario AbusedCookies. Se trata de un checkpoint de 33,44 GB de pesos (31,14 GiB) pensado para ejecutarse en Apple Silicon a traves de oMLX, con el objetivo de reducir el uso de memoria unificada manteniendo la mayor precision posible en las matrices mas sensibles.

El modelo base es un transformer denso de 52 capas con un codificador de percepcion Glimmer 1.5 y plantilla de chat propia, con capacidad image-text-to-text (entrada de imagen y texto, salida de texto). Sobre ese checkpoint BF16 se ha fusionado un adaptador rank-one de Atomic Chat con escala 1,1 y fila residual 32, aplicado a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y el embedding de tokens, excluyendo la torre de vision y la cabeza de lenguaje separada. El resultado es una variante "abliterated" que modifica el comportamiento de rechazo del modelo original.

La relevancia practica de esta ficha es doble: por un lado documenta un formato de despliegue concreto (MLX/oMLX en Apple Silicon) con requisitos de memoria medidos; por otro, advierte de que la modificacion de rechazo implica riesgos de contenido y de precision que el autor no ha evaluado con benchmarks. La licencia declarada es Apache 2.0, pero la politica de uso de Meta prohibe explicitamente la eliminacion intencionada de medidas de seguridad (seccion 1.8), lo que crea una tension legal relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas con codificador de percepcion Glimmer 1.5 y plantilla de chat; multimodal image-text-to-text |
| Parametros totales | 30B (segun el nombre del modelo y el checkpoint base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX de precision mixta, nivel objetivo oQ8e (8 bits); el cuantizador puede asignar formatos distintos por matriz; grupo por defecto de 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta adjunta) |
| Formato de pesos | safetensors en formato MLX (shards con tokenizer, template, config e index) |
| Tamano del repo | 33,5 GB (33,44 GB de pesos, 31,14 GiB) |
| Libreria | mlx |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (relacion: quantized) |
| Drafter especulativo | No incluido en el paquete |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un codificador de percepcion Glimmer 1.5 acoplado para tareas image-text-to-text. La plantilla de chat soporta niveles de esfuerzo de razonamiento (`low`, `medium`, `high`, `xhigh`, con `xhigh` por defecto) y una opcion `direct_answer` que fija esfuerzo bajo y prellena el inicio del canal de respuesta al usuario; tambien acepta `enable_thinking: false` para seleccionar ese modo si se omite `reasoning_effort`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

El proceso de construccion de esta variante parte del checkpoint BF16 de Meta en la revision `4bc2b4050e`. Se fusiono el adaptador rank-one revisado de Atomic Chat (revision `8ef2a4b676`) con escala 1,1 y fila residual 32, aplicando sus factores post-normalizacion a 52 matrices de salida de atencion, 52 proyecciones down del feed-forward y el embedding de tokens; la torre de vision y la cabeza de lenguaje separada quedaron excluidas. Los cambios se calcularon en FP32 y se redondearon de vuelta a BF16 antes de la cuantizacion. La cuantizacion oMLX (revision `ac72c2f80a`) uso 128 secuencias de calibracion de 512 tokens con grupo de 64, una pasada de calibracion con proxy de 4 bits y estadisticas de importancia registradas para 416 proyecciones (1 sin estadisticas de entrada). El autor publica el informe de calibracion, los detalles de build y los checksums SHA256.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia.
- Entrada multimodal image-text-to-text mediante el codificador de percepcion Glimmer 1.5.
- Razonamiento configurable por peticion con niveles `low`, `medium`, `high` y `xhigh`, ademas de un modo de respuesta directa sin canal de razonamiento separado.
- Soporte de tool calling y function calling segun la plantilla de chat (el autor recomienda usar un nivel de esfuerzo nativo para llamadas a herramientas).
- Capacidades de agentes y razonamiento multi-paso derivadas del modelo base (no verificadas en esta cuantizacion).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento con etiquetas think gestionado por la plantilla de chat.
- Comportamiento de rechazo modificado (variante "uncensored"): el autor indica que puede reducir rechazos, pero no garantiza cero rechazos.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el checkpoint esta disenado para cargarse en oMLX sobre un equipo con memoria unificada amplia (el autor lo verifico en un M5 Max con 128 GB), lo que permite ejecutar un modelo de 30B en local sin GPU dedicada.
- Analisis de imagenes con texto asociado: al ser un modelo image-text-to-text, puede recibir una imagen junto a una pregunta y generar una descripcion o respuesta textual; el autor advierte de que la torre de vision no se edito en la fusion del adaptador, pero tampoco se evaluo en esta cuantizacion.
- Generacion de codigo y asistencia tecnica en un entorno de desarrollo local: el soporte de tool calling y niveles de razonamiento permite integrarlo en flujos de edicion asistida, siempre que se use un nivel de esfuerzo nativo para las llamadas a herramientas.
- Flujos de agentes con aprobacion humana: el autor recomienda revision humana antes de acciones consecuentes, por lo que encaja en pipelines donde un agente propone acciones y un humano las valida.
- Experimentacion en investigacion sobre comportamiento de rechazo: la variante abliterated permite estudiar como cambia la tasa de rechazo y la precision al retirar medidas de seguridad, con la advertencia de que el autor no publico tasas de rechazo medidas.
- Evaluacion comparativa de cuantizaciones MLX: el paquete incluye informe de calibracion, build y checksums, lo que facilita reproducir la comparacion frente a otros niveles (por ejemplo oQ4e) en terminos de tamano y precision.
- Despliegue en portatiles Apple con memoria unificada de 64 GB o superior: 31,14 GiB de pesos mas cache de contexto e imagenes; el autor sugiere empezar con esfuerzo de razonamiento bajo y contexto corto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta dos pruebas de humo con generacion greedy y esfuerzo bajo: 391 para 17 × 23 y "Madrid" para la capital de Espana. Indica explicitamente que vision, uso de herramientas, contextos largos y tasas de rechazo no se han evaluado en esta cuantizacion, y que los numeros de evaluacion de los autores originales no son transferibles a este checkpoint.

## Requisitos de hardware

- VRAM/memoria unificada: 33,44 GB de pesos (31,14 GiB) mas memoria adicional para el runtime, la cache de contexto y las entradas de imagen. En Apple Silicon se comparte la memoria unificada entre CPU y GPU.
- Verificado por el autor: carga y generacion en oMLX sobre Apple M5 Max con 128 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y la libreria declarada es mlx; no hay informacion sobre conversion a otros runtimes.
- Cabe en GPU consumer: no hay datos para GPUs consumer x86; en Apple Silicon requiere equipos con memoria unificada alta (el autor no especifica minimo, pero 31,14 GiB de pesos exigen al menos 64 GB para dejar margen a cache y runtime).
- Opciones de despliegue: oMLX (ruta documentada, con `hf download AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e --local-dir ./models/...`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.
- Nota de manejo: mantener juntos tokenizer, template, configuracion, index y todos los shards; descargar la carpeta completa a un SSD local y seleccionar el directorio padre en oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e (este) | 30B (sin verificar) | No disponible | MLX safetensors, oQ8e | Apache 2.0 + politica de uso de Meta | Hugging Face, 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B | No disponible | BF16 | Apache 2.0 + politica de uso de Meta | Hugging Face (revision 4bc2b4050e) |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 30B | No disponible | GGUF | No disponible en la informacion | Hugging Face (revision 8ef2a4b676) |
| Nivel oQ4e de la misma familia | 30B | No disponible | MLX, 4 bits | Apache 2.0 | Mencionado por el autor como alternativa de equilibrio tamano/precision |

No se dispone de datos de rendimiento comparativo entre estas variantes; la unica diferencia documentada es el formato, el nivel de cuantizacion y la presencia o no del adaptador de modificacion de rechazo.

## Limitaciones y advertencias

- La modificacion "uncensored" puede reducir rechazos, pero tambien aumentar errores confiados y producir respuestas inseguras; no garantiza cero rechazos.
- El autor no ha medido tasas de rechazo, precision en vision, uso de herramientas ni contextos largos en esta cuantizacion.
- Los numeros de evaluacion del modelo original no son transferibles a este checkpoint cuantizado y editado.
- La seccion 1.8 de la politica de uso de Meta prohibe la eliminacion intencionada de medidas de seguridad; esta modificacion cambia especificamente el comportamiento de rechazo, por lo que debe revisarse antes de uso o redistribucion.
- La licencia Apache 2.0 convive con la politica de uso de Meta adjunta; la tension entre ambas es un caveat legal para uso comercial.
- El modo `direct_answer` puede reducir la precision en tareas complejas y no garantiza que el modelo deje de generar texto de razonamiento.
- Para llamadas a herramientas se recomienda usar un nivel de esfuerzo nativo en lugar del modo directo.
- El paquete no incluye el drafter especulativo separado, por lo que no se puede usar decodificacion especulativa con este checkpoint tal cual.
- La cuantizacion es de precision mixta: el nivel oQ8e es un objetivo del cuantizador y matrices individuales pueden usar formatos distintos, lo que complica estimar el comportamiento por capa.
- El recuento de parametros de 30B no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Requiere revision humana antes de que un agente ejecute acciones consecuentes.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Muse-Glimmer-1.5-30B-Uncensored-MLX-oQ8e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Adaptador de Atomic Chat: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/tree/8ef2a4b676103e8541a885c86f28203a9b0e49d4
- oMLX: https://github.com/jundot/omlx/tree/ac72c2f80a8d4d4888c8d7765382e117b39c8361
- Informe de calibracion: oq_imatrix_report.json (en el repositorio del modelo)
- Detalles de build: build.json (en el repositorio del modelo)
- Checksums: SHA256SUMS (en el repositorio del modelo)
- Plantilla original: templates/original.jinja (en el repositorio del modelo)
- Licencia: LICENSE (Apache 2.0, en el repositorio del modelo)
- Politica de uso de Meta: USAGE_POLICY.md (en el repositorio del modelo)
