# amd/FoleyWorld-preview

## Resumen

FoleyWorld (preview) es un framework de generacion video-a-audio (V2A) causal desarrollado por AMD, orientado a la sintesis de audio foley en streaming. El modelo parte del V2A bidireccional HunyuanVideo-Foley XXL de Tencent y lo transforma mediante un esquema de entrenamiento causal en tres etapas, de modo que puede generar audio trozo a trozo mientras el video se reproduce, manteniendo una cache de tamano fijo en lugar de requerir el video completo por adelantado.

La relevancia de FoleyWorld reside en que aborda una limitacion estructural de los modelos V2A convencionales: la necesidad de disponer de toda la secuencia de video para generar el audio. Al hacer la generacion causal, el modelo habilita escenarios de streaming (retransmisiones en directo, edicion en tiempo real, agentes interactivos) donde el audio debe producirse con baja latencia y de forma continua.

Se distribuye bajo licencia Apache 2.0 con un repositorio de aproximadamente 10,3 GB. La model card no detalla el numero de parametros, la longitud de contexto ni los idiomas soportados; el modelo se centra en la modalidad audio y no en texto. El codigo de entrenamiento e inferencia se publica en un repositorio de GitHub de AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion causal video-a-audio (derivado de HunyuanVideo-Foley XXL, transformer de difusion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (cache de tamano fijo en streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoint `model.pt` segun el script de inferencia) |

## Arquitectura y entrenamiento

FoleyWorld se construye sobre HunyuanVideo-Foley XXL, un modelo de difusion bidireccional para generacion de audio condicionada por video. AMD lo convierte en un modelo causal mediante un entrenamiento en tres etapas: (1) entrenamiento de difusion autorregresivo, (2) destilacion de consistencia causal y (3) destilacion de matching de distribucion causal con cache KV. Este esquema permite que el modelo genere audio de forma incremental, manteniendo una cache de tamano fijo que se actualiza a medida que llegan nuevos fragmentos de video.

La innovacion principal es el paso de generacion bidireccional (que requiere el video completo) a generacion causal en streaming, reduciendo la dependencia del futuro de la secuencia. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de audio, estas tecnicas no son directamente aplicables. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de audio foley condicionada por video: sintetiza sonidos ambientales y de acciones a partir de la imagen.
- Generacion en streaming: produce audio trozo a trozo con una cache de tamano fijo mientras el video se reproduce.
- Condicionamiento por descripcion textual: el script de inferencia acepta una descripcion de los sonidos a generar.
- Integracion con encoder/decoder de HunyuanVideo-Foley para la representacion de audio.
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Edicion de video en tiempo real: el modelo puede generar la pista de foley a medida que el editor reproduce el clip, sin esperar a procesar el video completo, gracias a su generacion causal.
- Retransmisiones en directo: permite anadir efectos de sonido sincronizados con el video en emision, manteniendo una cache fija y baja latencia.
- Postproduccion automatizada: genera borradores de audio foley para secuencias largas de forma incremental, reduciendo el coste de procesar el video entero de una vez.
- Prototipado de videojuegos: sintetiza sonidos de acciones y ambiente a partir de capturas de gameplay en tiempo real.
- Accesibilidad audiovisual: produce descripciones sonoras de eventos visuales en streaming para contenido en directo.
- Investigacion en generacion audiovisual: sirve como base para estudiar modelos V2A causales y comparar con alternativas bidireccionales.
- Creacion de contenido para redes: genera efectos de sonido sincronizados para clips cortos de forma interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 10,3 GB, lo que da una orientacion del orden de magnitud, pero no se especifica el consumo real.
- GPU recomendadas: no disponible; al ser un modelo de AMD, es plausible el soporte en GPUs AMD (ROCm), pero no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: script de inferencia `infer_stream.sh` incluido en el repositorio de GitHub; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FoleyWorld (preview) | no disponible | no disponible (cache fija) | V2A causal / streaming | Apache 2.0 | Hugging Face + GitHub |
| HunyuanVideo-Foley XXL | no disponible | no disponible | V2A bidireccional | no disponible en la informacion | Hugging Face (tencent) |
| Alternativas V2A adicionales | no disponible | no disponible | V2A | no disponible | no disponible |

FoleyWorld se diferencia de HunyuanVideo-Foley XXL por su caracter causal y su capacidad de streaming; el resto de alternativas comparables no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview: se trata de una version preliminar, con posibles cambios en API, pesos y comportamiento.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos audiovisuales puede heredar sesgos de esos datasets.
- Alucinacion: como modelo generativo de audio, puede producir sonidos no presentes en el video o desincronizados.
- Limitaciones de contexto e idioma: la generacion causal con cache fija puede degradar la coherencia en secuencias muy largas; no se documentan idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base HunyuanVideo-Foley del que deriva.
- Dependencia de pesos externos: requiere los pesos de encoder/decoder de HunyuanVideo-Foley, lo que anade una dependencia adicional.
- Repositorio de codigo en GitHub de AMD: el enlace apunta a un repositorio interno (`AMD-BRAIN-Internal`), lo que puede limitar el acceso publico.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/amd/FoleyWorld-preview
- Codigo de entrenamiento e inferencia: https://github.com/AMD-BRAIN-Internal/FoleyWorld
- Modelo base HunyuanVideo-Foley: https://huggingface.co/tencent/HunyuanVideo-Foley
