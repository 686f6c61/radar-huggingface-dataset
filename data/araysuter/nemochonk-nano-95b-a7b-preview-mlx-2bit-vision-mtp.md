# araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP es una conversion experimental, realizada por el usuario araysuter, del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview) al formato MLX para Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con vision, cuantizado en precision mixta: los expertos enrutados de las 28 capas MoE principales se empaquetan en pesos afines de 2 bits (2,5 bits por peso enrutado incluyendo metadatos), mientras que las proyecciones de lenguaje y embeddings usan 8 bits y la torre de vision Pixtral conserva la precision original.

El modelo acepta texto e imagenes fijas y produce texto, con soporte de razonamiento configurable (low, high, max) y decodificacion especulativa mediante una cabeza MTP (multi-token prediction) de profundidad tres que conserva sus expertos en MXFP4 nativo. Su relevancia es acotada y experimental: requiere la implementacion mistral_large5 del PR 6567 de oMLX, no esta verificado con MLX-LM estandar y el propio autor advierte que los resultados de benchmark del modelo original no establecen la calidad de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con torre de vision Pixtral y cabeza MTP de profundidad 3 (implementacion mistral_large5) |
| Parametros totales | 95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en 2 bits afines MLX (grupos de 64 con escala y sesgo BF16, 2,5 bits/peso); proyecciones y embeddings en 8 bits afines (grupos de 64); torre de vision, patch merger y adaptador de imagen en precision original; cabeza MTP en MXFP4 nativo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (MLX), 9 shards, 1.737 tensores, 36,04 GiB de datos |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parametros totales y 7B activos con 512 expertos enrutados por capa en 28 capas MoE principales. La conversion a MLX descomprime los expertos MXFP4 originales y aplica cinco iteraciones alternando asignacion al nivel mas cercano y ajuste por minimos cuadrados; es una conversion lossy solo de pesos, sin conjunto de calibracion. Las normas y tensores de enrutamiento de mayor precision se preservan.

La torre de vision Pixtral, el patch merger y el adaptador de imagen mantienen la precision de origen. La cabeza MTP de profundidad tres permite decodificacion especulativa (profundidades 0 a 3), con una tasa de aceptacion de borradores del 67,8% reportada en una prueba del autor. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto con modo de razonamiento configurable (low, high, max), donde el presupuesto de tokens incluye los tokens de razonamiento.
- Comprension de imagenes fijas (image-text-to-text) mediante la torre de vision Pixtral.
- Decodificacion especulativa con cabeza MTP (profundidades 1 a 3) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en local en Apple Silicon: el modelo procesa imagenes fijas junto a texto (verificado en pruebas de humo con formas geometricas y lectura de texto sintetico), adecuado para entornos donde no se quiere enviar imagenes a la nube.
- Generacion de codigo asistida con razonamiento: en la prueba del autor genero codigo Python que parseaba correctamente con `--temperature 1 --depth 3 --effort low`, aunque la correccion funcional no se verifico.
- Prototipado de decodificacion especulativa: sirve para experimentar con la cabeza MTP y medir tasas de aceptacion de borradores en Apple Silicon (67,8% reportado en una prueba).
- Evaluacion de cuantizacion agresiva en MoE: util para investigar el impacto de pesos de 2 bits en expertos enrutados frente a precision mixta en proyecciones.
- Tareas de razonamiento aritmetico basico: verificado con una pregunta de multiplicacion en las pruebas de humo del autor.
- Investigacion sobre despliegue MLX en Apple Silicon: como referencia para integrar la implementacion mistral_large5 de oMLX en pipelines locales de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta observaciones de pruebas de humo: 88 frente a 75 tokens/s generados (depth 3 frente a depth 0) en un prompt de codigo y 87 frente a 75 en prosa, con presupuesto de 256 tokens; con `--temperature 1 --tokens 6144 --depth 3 --effort low`, 102,47 y 91,24 tokens/s respectivamente. El pico de memoria medido en MLX fue de aproximadamente 36,7 GiB en las pruebas cortas con imagen.

## Requisitos de hardware

- Memoria: el repo ocupa 38,8 GB y los tensores suman 36,04 GiB; el pico medido en MLX fue de unos 36,7 GiB, mas memoria adicional del sistema para carga, caches y otros programas (el swap aumento durante la carga en la maquina de prueba).
- GPU recomendadas: Apple Silicon con al menos 64 GB de memoria unificada (pruebas realizadas en M5 Max); no es compatible con GPU NVIDIA en este formato.
- GPU consumer: no cabe en GPUs consumer convencionales de 24 GB; en Apple Silicon requiere equipos de gama alta con memoria unificada amplia.
- Opciones de despliegue: oMLX (PR 6567, commit fijado 599c4da51cc966210a17cb14a7aead3eb98c96d9), Python 3.14, MLX-LM 0.32.3.dev0 con `SETUPTOOLS_SCM_PRETEND_VERSION_FOR_MLX_LM` y `MLX_ENABLE_TF32=0`. MLX-LM estandar y cargadores MLX genericos no estan verificados.
- Latencia y throughput: 88-102 tokens/s en decodificacion con MTP (depth 3) frente a 75 tokens/s sin MTP (depth 0), en una sola peticion y con un solo ensayo caliente; no incluye tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP (esta ficha) | 95B totales / 7B activos (sin verificar) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos originales MXFP4 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantizacion lossy solo de pesos, sin conjunto de calibracion: los resultados de benchmark del modelo original no establecen la calidad de esta conversion.
- La descarga total y la memoria real en ejecucion superan la estimacion uniforme de 2 bits.
- Contextos largos, imagenes grandes, peticiones concurrentes y uso en produccion no han sido cualificados.
- Requiere codigo experimental (oMLX PR 6567) con revision fijada; MLX-LM estandar y cargadores genericos no estan verificados.
- El presupuesto de tokens incluye razonamiento, que puede consumir miles de tokens; en pruebas con limite de 256 tokens ambas generaciones se cortaron durante el razonamiento y las respuestas largas truncadas difirieron entre ejecuciones.
- La licencia mistral-5-ecosystem-open-weight-license incluye condiciones sobre negocios de modelo como servicio y un umbral de ingresos (seccion 2) y excepciones (seccion 3); revisar antes de uso comercial.
- No hay datos sobre sesgos, riesgo de alucinacion ni idiomas soportados en la informacion proporcionada.
- La correccion funcional del codigo generado no fue verificada; solo se comprobo que el Python devuelto parseaba.

## Enlaces

- Hugging Face: https://huggingface.co/araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Revision fijada del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- PR de oMLX: https://github.com/jundot/omlx/pull/6567
- Codigo oMLX (tarball del commit fijado): https://codeload.github.com/onthehub97/omlx/tar.gz/599c4da51cc966210a17cb14a7aead3eb98c96d9
- Licencia: https://huggingface.co/araysuter/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit-Vision-MTP/blob/main/LICENSE.md
