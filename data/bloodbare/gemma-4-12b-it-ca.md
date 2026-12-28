# bloodbare/gemma-4-12B-it-ca

## Resumen

`bloodbare/gemma-4-12B-it-ca` es un ajuste fino del modelo multimodal `google/gemma-4-12B-it` orientado a la comprension de voz y la transcripcion automatica del habla (ASR) en catalan. Lo publica el usuario `bloodbare` en Hugging Face bajo licencia Apache 2.0, con un total de 11.959.730.224 parametros y un repositorio de 47,9 GB. Su pipeline declarado es `any-to-any`, lo que indica que conserva la naturaleza multimodal del modelo base (texto, imagen y audio) mientras especializa la rama de audio para el catalan.

El ajuste se realiza con DoRA (`r=64`) sobre el tronco del modelo de lenguaje y con adaptacion completa de la proyeccion de audio `embed_audio`, que la model card describe como *encoder-free*. El entrenamiento utiliza Mozilla Common Voice en catalan y varios corpus del Projecte AINA (`LaFrescat`, `festcat_trimmed_denoised`, `openslr-slr69-ca-trimmed-denoised` y `parlament_parla_v3`), con audio de menos de 30 segundos, mono y a 16 kHz.

Su relevancia radica en que cubre un hueco poco poblado: ASR y comprension de audio en catalan sobre un modelo multimodal de 12B con licencia permisiva. Al derivar de Gemma 4, hereda las capacidades de razonamiento, generacion de texto y vision del modelo base, y anade una especializacion linguistica que los modelos multilingues genericos suelen tratar de forma marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma4_unified` (transformer multimodal del modelo base Gemma 4; proyeccion de audio *encoder-free*) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | catalan (`ca`) como idioma especializado; el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it`, un transformer multimodal de la familia Gemma 4 con arquitectura `gemma4_unified` y pipeline `any-to-any`. La adaptacion al catalan se lleva a cabo con DoRA con rango `r=64` aplicado al tronco del modelo de lenguaje, mas un reentrenamiento completo de la proyeccion de audio `embed_audio`, que la model card califica de *encoder-free*. Esto implica que el modelo procesa el audio mediante una proyeccion directa hacia el espacio de representaciones del transformer, sin un codificador de audio separado.

Los datos de entrenamiento son Mozilla Common Voice en catalan y cuatro corpus del Projecte AINA: `LaFrescat`, `festcat_trimmed_denoised`, `openslr-slr69-ca-trimmed-denoised` y `parlament_parla_v3`. Todos los audios se presentan en fragmentos de menos de 30 segundos, mono, a 16 kHz. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco documenta innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Transcripcion automatica del habla (ASR) en catalan, con audio de entrada en mono a 16 kHz.
- Comprension de audio en catalan dentro de conversaciones multimodal (pipeline `any-to-any`).
- Generacion de texto en catalan y, por herencia del modelo base, en otros idiomas del modelo original.
- Capacidades de vision y procesamiento image-text-to-text heredadas de Gemma 4.
- Razonamiento y generacion de codigo heredados del modelo base, aunque no especializados.
- Soporte de plantilla de chat mediante `apply_chat_template`, con opcion `enable_thinking=False` para desactivar el modo de razonamiento.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Transcripcion de actas parlamentarias: el modelo se ha entrenado con `parlament_parla_v3`, por lo que es adecuado para transcribir sesiones del Parlament de Catalunya y generar actas en catalan a partir de fragmentos de audio de menos de 30 segundos.
- Subtitulado y transcripcion de contenido audiovisual en catalan: integrado en un pipeline que trocea el audio en segmentos de 30 segundos, permite generar subtitulos para television, radio o video bajo demanda en catalan.
- Atencion al cliente en catalan: al conservar la plantilla de chat y las capacidades de Gemma 4, puede gestionar conversaciones multi-turno en catalan, incluyendo entrada de voz del usuario.
- Documentacion accesible: transcripcion de grabaciones de reuniones, entrevistas o clases en catalan para producir texto indexable y buscable.
- Evaluacion de calidad de ASR en catalan: el ajuste con Common Voice y corpus AINA lo hace util como referencia para comparar sistemas de reconocimiento de voz en catalan.
- Procesamiento de audio combinado con imagen: al ser `any-to-any`, puede recibir una imagen y un audio en catalan en la misma conversacion, por ejemplo para describir una presentacion grabada.
- Generacion de texto en catalan en produccion: el modelo base aporta generacion de texto y razonamiento, y el ajuste refuerza el catalan como idioma de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB para 11,96B parametros, mas el overhead de activaciones y la proyeccion de audio. No se dispone de cifras oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para inferencia en bfloat16 sin cuantizar. En GPUs consumer, una RTX 4090 (24 GB) queda muy justa para bfloat16 completo y necesitaria cuantizacion.
- Cabe en GPU consumer solo con cuantizacion (por ejemplo, 8 bits o 4 bits), que no se documenta en la informacion proporcionada.
- Opciones de despliegue: la model card muestra `transformers` con `AutoProcessor` y `AutoModelForMultimodalLM` y `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bloodbare/gemma-4-12B-it-ca` | 11,96B | no disponible | ASR y audio en catalan | Apache 2.0 | Hugging Face |
| `google/gemma-4-12B-it` | 11,96B | no disponible | Multimodal general, multilingue | licencia de Gemma (no disponible en esta ficha) | Hugging Face |
| Modelos ASR especificos en catalan (p. ej. Whisper ajustado) | no disponible | no disponible | ASR en catalan | no disponible | no disponible |

La comparacion mas directa es con el modelo base `google/gemma-4-12B-it`: mismo numero de parametros y misma arquitectura, pero sin la especializacion en audio y ASR en catalan. Frente a modelos ASR dedicados como Whisper ajustado al catalan, este modelo ofrece un pipeline `any-to-any` que combina texto, imagen y audio, a cambio de un tamano de 12B parametros y unos requisitos de hardware mayores. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al entrenarse con Common Voice y corpus del Projecte AINA, puede heredar los sesgos de esos conjuntos (registros formales, voces parlamentarias, dominios limitados).
- Riesgo de alucinacion: no se documenta, pero es aplicable a un modelo generativo de 12B, especialmente en transcripciones con audio ruidoso o fuera de dominio.
- Limitaciones de contexto o idioma: el ajuste esta orientado al catalan; el rendimiento en otros idiomas depende del modelo base y no se ha evaluado. Los audios de entrenamiento son de menos de 30 segundos, por lo que la transcripcion de audio largo requiere troceado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-12B-it` tiene su propia licencia, que debe verificarse antes de uso comercial.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y se creo el 27 de diciembre de 2026; no hay evidencia publica de validacion en produccion. El repo ocupa 47,9 GB, lo que implica un coste de almacenamiento y descarga considerable.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia de alto rendimiento como vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/bloodbare/gemma-4-12B-it-ca
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Mozilla Common Voice: https://commonvoice.mozilla.org/ca
- Projecte AINA: https://projecteaina.cat/
- No se proporcionan papers, blogs, repositorios ni demos adicionales en la informacion disponible.
