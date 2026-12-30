# inferencerlabs/Ling-3.3-flash-MLX-Q4i

## Resumen

Ling-3.3-flash-MLX-Q4i es una cuantizacion en formato MLX del modelo multimodal inclusionAI/Ling-3.3-flash, publicada por inferencerlabs el 30 de diciembre de 2026. El modelo original lo desarrolla inclusionAI y emplea la arquitectura bailing_moe_v3_vl, segun los metadatos del repositorio. El paquete ocupa 13,5 GB y esta pensado para la pipeline image-text-to-text, es decir, entrada conjunta de imagen y texto con generacion de texto.

La relevancia de esta version radica en el metodo de cuantizacion: un esquema dinamico que reduce el modelo a unos 4 bits de media, pero mantiene las capas sensibles en mayor precision para preservar el rendimiento en tareas de codigo. Es una cuantizacion orientada a Apple Silicon mediante MLX, lo que permite ejecutar un modelo MoE multimodal en hardware de escritorio con memoria unificada.

No se publican datos sobre el numero de parametros totales o activos, la longitud de contexto ni el proceso de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE multimodal, segun tags del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4i (media ~4 bits, capas sensibles en mayor precision) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, cuantizado) |

## Arquitectura y entrenamiento

Los metadatos identifican la arquitectura como bailing_moe_v3_vl, un modelo de mezcla de expertos con capacidad de vision integrada. El sufijo «vl» y la pipeline image-text-to-text confirman que acepta imagenes y texto como entrada. El modelo base es inclusionAI/Ling-3.3-flash y esta variante se ha generado con una version modificada de MLX, segun indica el autor de la cuantizacion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La model card no describe innovaciones de arquitectura del modelo original; solo detalla el proceso de cuantizacion y sus metricas.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo, segun la referencia del autor a un regimen «Coding» con el acelerador DSpark.
- Ejecucion acelerada en Apple Silicon mediante MLX.
- Decodificacion mejorada con DSpark (opcion de motor en Inferencer), reportada por el autor.
- Tool calling: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Analisis de capturas y documentos en local: el modelo puede recibir una imagen de pantalla o un escaneo junto a una pregunta de texto y devolver una descripcion o respuesta, gracias a su pipeline image-text-to-text.
- Asistente de codigo en Mac: la cuantizacion preserva mas precision en capas sensibles para mantener el rendimiento en codigo, por lo que es adecuada para autocompletado o explicacion de fragmentos en una estacion de trabajo Apple Silicon.
- Prototipado de asistentes conversacionales: el tag conversational y el formato MLX permiten integrarlo en aplicaciones de escritorio con MLX sin depender de un servicio en la nube.
- Investigacion en cuantizacion: sirve como referencia para comparar el impacto de Q4i frente a otras precisiones (Q4, Q5, Q6, Q8) en perplexity y precision de tokens.
- Procesamiento de imagenes en flujos de trabajo locales: extraccion de informacion de diagramas o figuras incorporadas en documentacion tecnica.
- Evaluacion de despliegue en memoria unificada: util para medir el equilibrio entre tamano (13,5 GB) y calidad en equipos con 32 GB o mas de RAM unificada.

## Benchmarks y rendimiento

La model card incluye una tabla de calidad de cuantizacion, pero el propio autor advierte que las cifras proceden de la conversion de otro modelo (GLM 5.1) por limitaciones de memoria y tiempo. Deben interpretarse solo como orientativas del esquema Q4i, no como resultados de Ling-3.3-flash.

| Precision | Perplexity | Precision de tokens | Missed Divergence |
|---|---|---|---|
| Q4 | 1,35937 | 89,75 % | 28,98 % |
| Q4i | 1,21093 | 97,70 % | 10,65 % |
| Q5 | 1,24218 | 94,60 % | 17,55 % |
| Q6 | 1,21875 | 96,85 % | 16,03 % |
| Q8 | 1,21875 | 97,65 % | 9,92 % |
| Base | 1,20312 | 100,0 % | 0,000 % |

Metricas de generacion reportadas por el autor en Inferencer v2.5.12 sobre M3 Ultra:

| Configuracion | Velocidad | Memoria |
|---|---|---|
| 500 tokens, sin DSpark | ~19,1 tokens/s | ~288 GiB |
| 500 tokens en codigo, con DSpark | ~24,9 tokens/s | ~295 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Repo de 13,5 GB: el almacenamiento y la RAM minima practica para cargar los pesos cuantizados rondan los 14-16 GB en memoria unificada.
- Las mediciones del autor se realizaron en un Mac con M3 Ultra y reportan ~288-295 GiB de memoria en uso, muy por encima del tamano del repo, lo que sugiere una sobrecarga importante del motor de inferencia o de las configuraciones probadas. No se dispone de desglose.
- No hay datos sobre si cabe en GPUs de consumo NVIDIA (RTX 4090, etc.); el formato MLX esta optimizado para Apple Silicon.
- Opciones de despliegue: MLX (libreria declarada) e Inferencer v2.5.12 (probado por el autor). vLLM, llama.cpp, Ollama y TGI no estan indicados.
- Throughput estimado: ~19,1 tokens/s en generacion general y ~24,9 tokens/s en codigo con DSpark, en M3 Ultra segun el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de la misma categoria (MoE multimodal cuantizado en MLX) en los datos proporcionados. Las otras variantes del mismo esquema de cuantizacion (Q4, Q5, Q6, Q8) se comparan en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial. Es imprescindible verificar la licencia del modelo base inclusionAI/Ling-3.3-flash antes de usar en produccion.
- Solo se declara soporte de ingles (en).
- La cuantizacion Q4i introduce perdida de calidad medible: en las cifras orientativas del autor, la precision de tokens cae al 97,70 % y la perplexity sube a 1,21093 frente a 1,20312 del modelo base.
- Las metricas de cuantizacion publicadas provienen de GLM 5.1, no de Ling-3.3-flash, por lo que no son directamente aplicables.
- El autor de la cuantizacion declara no ser creador ni propietario del modelo original y no asume responsabilidad por inexactitudes.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es inherente a los modelos generativos cuantizados a 4 bits.
- Requiere `custom_code` y confianza en codigo remoto al cargar pesos (flag habitual de modelos con implementacion propia).
- El repositorio no tiene descargas ni likes y se ha publicado el mismo dia de la consulta; no hay evidencia externa de calidad.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/inferencerlabs/Ling-3.3-flash-MLX-Q4i
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Videos de demostracion: https://youtube.com/xcreate
- Inferencer: https://inferencer.com
- MLX: https://github.com/ml-explore/mlx
