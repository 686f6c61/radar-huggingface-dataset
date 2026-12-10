# CohereLabs/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2 es un modelo de reconocimiento automatico del habla (ASR) de pesos abiertos desarrollado por Cohere y Cohere Labs. Con 2.147 millones de parametros, es el sucesor de `cohere-transcribe-03-2026` y anade funcionalidades clave: marcas de tiempo a nivel de palabra con resolucion de 10 ms, deteccion automatica del idioma hablado y la posibilidad de generar transcripciones literales (con muletillas y repeticiones) o limpias. Ademas, funciona como alineador forzado de audio y texto.

El modelo emplea una arquitectura encoder-decoder basada en Conformer: un encoder FastConformer (con embeddings posicionales rotatorios, normalizacion QK, SwiGLU y RMSNorm) extrae representaciones acusticas, y un decoder Transformer ligero con atencion de grupos de consultas (GQA) genera los tokens. Dos cabezas auxiliares sobre el encoder se encargan de la temporizacion de palabras mediante CTC con riesgo de Bayes y entropia cruzada binaria.

Es relevante porque cubre 14 idiomas (incluido el espanol) con una licencia Apache 2.0 plenamente permisiva, se integra de forma nativa en `transformers` y ofrece una variante Nano de 450 millones de parametros con las mismas capacidades, lo que facilita su despliegue tanto en servidores como en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer + decoder Transformer con GQA) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el audio superior a 35 s se divide automaticamente en puntos silenciosos y se reensambla) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno encoder-decoder. El encoder es un FastConformer que incorpora embeddings posicionales rotatorios, normalizacion QK, activacion SwiGLU y RMSNorm para extraer representaciones acusticas a partir de espectrogramas log-Mel de 16 kHz. El decoder es un Transformer ligero con atencion de grupos de consultas que genera los tokens de texto. Dos cabezas pequenas situadas sobre el encoder proporcionan la temporizacion de palabras con una resolucion de 10 ms, reutilizando la misma pasada del encoder que transcribe.

El entrenamiento se realizo desde cero con un objetivo supervisado de entropia cruzada sobre los tokens de salida. Las dos cabezas de marcas de tiempo se entrenaron con CTC con riesgo de Bayes y entropia cruzada binaria. La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo admite decodificacion greedy por defecto o busqueda por haces si se pasa `num_beams` a `generate`.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas con deteccion automatica del idioma o seleccion manual.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms.
- Dos modos de transcripcion: literal (conserva muletillas y repeticiones) y limpia.
- Alineacion forzada de audio y texto (funciona como forced aligner).
- Procesamiento de audio en formato de ruta de archivo, URL o array mono a 16 kHz.
- Division automatica de audio superior a 35 segundos en puntos silenciosos y reensamblado mediante `audio_chunk_index`.
- Soporte de entrada por lotes (listas de audios).
- Integracion nativa en `transformers` (requiere Python 3.11+).

## Casos de uso

- Subtitulado automatico de video: el modelo genera marcas de tiempo por palabra con resolucion de 10 ms, lo que permite crear subtitulos sincronizados en plataformas de video o herramientas de accesibilidad sin necesidad de un alineador externo.
- Transcripcion de reuniones y actas: con deteccion automatica de idioma y modo de transcripcion limpia, puede procesar conversaciones multi-participante en entornos corporativos multilingues (por ejemplo, equipos con miembros en espanol, ingles y aleman).
- Atencion al cliente y analitica de llamadas: la transcripcion literal permite conservar muletillas y repeticiones para analisis de sentimiento y calidad, mientras que el modo limpio sirve para generar resumenes y busquedas posteriores.
- Generacion de corpus para entrenamiento de modelos de lenguaje: al cubrir 14 idiomas con licencia Apache 2.0, es adecuado para crear datasets de texto a partir de audio de forma legal y a escala.
- Accesibilidad y documentacion clinica: transcripcion de consultas medicas o entrevistas con marcas de tiempo para revisar fragmentos concretos, gracias a la alineacion forzada y a la resolucion temporal de 10 ms.
- Investigacion en ASR y linguistica: el modelo sirve como linea base reproducible para experimentos de reconocimiento del habla, deteccion de idioma y alineacion fonetica en 14 idiomas, con la ventaja de su licencia permisiva y su integracion en `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 2.147 millones de parametros y pesos en safetensors (repo de 4,3 GB), una estimacion orientativa en precision de 16 bits ronda los 4-5 GB de VRAM, y en 8 bits podria reducirse a unos 2-3 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU de 8 GB o superior deberia ser suficiente para inferencia en 16 bits; para lotes grandes o alta concurrencia se recomiendan GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070 o superiores), aunque el autor no lo confirma.
- Opciones de despliegue: `transformers` de forma nativa (requiere Python 3.11+ y la rama principal del repositorio); la model card menciona una seccion de "Serving and high-throughput inference" para servicio en linea e inferencia por lotes de alto rendimiento, pero no detalla las herramientas concretas (vLLM, TGI, llama.cpp u Ollama no se mencionan).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Marcas de tiempo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 | 2.147 M | 14 | Si, a nivel de palabra (10 ms) | Apache 2.0 | Hugging Face, transformers |
| Cohere Transcribe 2.0 Nano | 450 M | 14 | Si, a nivel de palabra | Apache 2.0 | Hugging Face, transformers |
| Whisper large-v3 (referencia) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

La model card unicamente menciona como alternativa el modelo Nano de la misma familia, con 450 millones de parametros y las mismas funcionalidades. No se proporcionan datos de rendimiento comparativo con otros modelos ASR.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado con datos no especificados, puede heredar sesgos acusticos y linguisticos de su corpus de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo modelo generativo de ASR, puede producir texto no presente en el audio en condiciones de ruido o audio de baja calidad.
- Limitacion de contexto: el audio superior a 35 segundos se divide automaticamente en puntos silenciosos; audios con ruido continuo o sin pausas claras pueden dividirse de forma suboptima.
- Cobertura limitada a 14 idiomas; no soporta otros idiomas fuera de la lista.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias explicitas sobre el rendimiento en produccion.
- Requiere Python 3.11+ y la rama principal de `transformers` en el momento de la publicacion, lo que puede implicar inestabilidad hasta la siguiente release.
- No se han publicado benchmarks oficiales, por lo que la evaluacion de calidad en produccion debe realizarse de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo predecesor: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Repositorio de transformers: https://github.com/huggingface/transformers
