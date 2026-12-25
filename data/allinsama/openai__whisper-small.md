# Allinsama/openai__whisper-small

## Resumen

Whisper small es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por OpenAI, distribuido en este repositorio de Hugging Face por el usuario Allinsama bajo el identificador `Allinsama/openai__whisper-small`. Se trata de una réplica del checkpoint oficial `openai/whisper-small`, con 241.734.912 parámetros y un tamaño de repositorio de 3,9 GB.

El modelo resuelve la transcripción de audio a texto en el mismo idioma y la traducción de audio a texto en otro idioma, sin necesidad de ajuste fino, gracias a un entrenamiento con 680.000 horas de datos etiquetados mediante supervisión débil a gran escala. Es relevante porque ofrece un equilibrio entre precisión y coste computacional: con 244 M de parámetros obtiene un WER de 3,43 en LibriSpeech clean, lo que permite desplegarlo en GPU de consumo y en entornos de producción con latencia baja.

Pertenece a la familia Whisper, que cubre cinco configuraciones (tiny, base, small, medium y large). La variante small es multilingüe y admite alrededor de 100 idiomas, incluido el castellano, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos por segmento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 90 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien etiquetado con pytorch, tf y jax) |

## Arquitectura y entrenamiento

Whisper small es un Transformer encoder-decoder, tambien denominado modelo sequence-to-sequence. El encoder procesa espectrogramas log-Mel del audio de entrada y el decoder genera la secuencia de tokens de texto. El modelo se controla mediante tokens de contexto al inicio de la decodificacion: el token de inicio de transcripcion, el token de idioma y el token de tarea (transcribir o traducir), lo que permite seleccionar el idioma y la tarea sin cambiar los pesos.

El entrenamiento se realizo sobre 680.000 horas de audio etiquetado con supervisión débil a gran escala, segun el articulo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., OpenAI, arXiv:2212.04356). Los checkpoints multilingues, como este, se entrenaron conjuntamente para reconocimiento del habla y traduccion del habla. La informacion disponible no detalla el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El repositorio declara pesos en safetensors y etiquetas de framework para pytorch, tf y jax.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en el mismo idioma que el audio.
- Traduccion del habla a texto en otro idioma.
- Cobertura multilingue de mas de 90 idiomas, con castellano incluido.
- Robustez ante distintos dominios y conjuntos de datos sin ajuste fino, segun la model card.
- Procesamiento de audio mediante `WhisperProcessor` (preprocesado a espectrogramas log-Mel y postprocesado de tokens a texto).
- Capacidad de segmentacion de audio mediante la ventana de 30 segundos del modelo.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio generativo; es un modelo exclusivamente ASR y traduccion de voz.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte el audio en actas o subtitulos en castellano, con la ventaja de no requerir ajuste fino para dominios nuevos y de ejecutarse en GPU de consumo.
- Subtitulado automatico de video: se procesa el audio por segmentos de 30 segundos y se generan subtitulos en el idioma original o traducidos a otro idioma con el token de tarea correspondiente.
- Atencion al cliente con voz: integrado en un pipeline de ASR previo a un LLM, permite transcribir llamadas en varios idiomas y alimentar sistemas de analisis de conversaciones.
- Accesibilidad y dictado: aplicaciones que transcriben voz a texto en tiempo casi real para personas con discapacidad motriz o para toma de notas por voz.
- Generacion de datos etiquetados: transcripcion masiva de archivos de audio para crear conjuntos de datos de entrenamiento o para indexar contenido audiovisual y hacerlo buscable.
- Traduccion de contenido audiovisual: el modelo puede traducir directamente audio en ingles, castellano u otros idiomas a texto en otro idioma, util para localizacion de podcasts y formacion.
- Analisis de llamadas de soporte y compliance: transcripcion de grabaciones para auditoria, busqueda de palabras clave y deteccion de incidencias, aprovechando el soporte multilingue.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), split test | en | Test WER | 3,4322 |
| LibriSpeech (other), split test | en | Test WER | 7,6283 |
| Common Voice 11.0, config hi, split test | hi | Test WER | 87,3 |
| Common Voice 13.0, config dv, split test | dv | WER | 125,6981 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, al no ser un modelo de generacion de texto. Los valores de WER elevados en hindi y divehi reflejan el rendimiento declarado para esos idiomas en los conjuntos indicados.

## Requisitos de hardware

- VRAM estimada para inferencia: con 241,7 M de parametros, los pesos en precisión completa ocupan menos de 1 GB; en cuantizacion de 8 bits o 16 bits el consumo es inferior a 1 GB, por lo que cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 o cualquier GPU con al menos 2 GB de VRAM; el modelo es pequeno y no necesita aceleradores de gama alta.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o incluso en CPU con suficiente RAM.
- Opciones de despliegue: transformers con `WhisperProcessor`, el repositorio oficial `openai/whisper`, llama.cpp y Ollama para variantes cuantizadas, y servidores de inferencia compatibles con modelos de transformers; la informacion no confirma soporte especifico en vLLM o TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small (este) | 241,7 M | Segmentos de 30 s | 3,43 | Apache 2.0 | Hugging Face Hub |
| whisper-base | 74 M | Segmentos de 30 s | No disponible | Apache 2.0 | Hugging Face Hub |
| whisper-medium | 769 M | Segmentos de 30 s | No disponible | Apache 2.0 | Hugging Face Hub |
| whisper-large-v2 | 1550 M | Segmentos de 30 s | No disponible | Apache 2.0 | Hugging Face Hub |

La familia Whisper comparte arquitectura y licencia; whisper-small ocupa la posicion intermedia en la escala de tamanos. En la informacion disponible noconstan resultados comparativos de WER para base, medium o large-v2.

## Limitaciones y advertencias

- La model card advierte de que parte del contenido ha sido redactado por el equipo de Hugging Face y copiado de la model card original; el repositorio es una replica de un tercero (Allinsama) y no el oficial de OpenAI.
- Los resultados de benchmarks del model-index estan marcados como no verificados (`verified: false`), por lo que deben tomarse como declarados por el autor.
- El WER declarado en hindi (87,3) y divehi (125,7) muestra un rendimiento muy limitado en esos idiomas; el rendimiento en idiomas de bajos recursos puede degradarse considerablemente.
- Riesgo de alucinacion en audio con ruido, silencios o musica: los modelos Whisper pueden generar transcripciones inventadas en segmentos sin habla, por lo que se recomienda aplicar deteccion de voz (VAD) y validacion posterior.
- Sesgos conocidos: el modelo puede mostrar sesgos derivados de los datos de entrenamiento web; la informacion disponible no detalla una evaluacion especifica de sesgos.
- El audio se procesa en ventanas de 30 segundos; audios mas largos requieren segmentacion y concatenacion, con riesgo de errores en los cortes.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones, con atribucion y aviso de cambios.
- No es un modelo de generacion de texto ni de razonamiento: no debe usarse para tareas fuera de ASR y traduccion del habla.
- En produccion conviene fijar el token de idioma adecuado para evitar deteccion automatica erronea del idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Allinsama/openai__whisper-small
- Modelo oficial Whisper small: https://huggingface.co/openai/whisper-small
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Articulo: Robust Speech Recognition via Large-Scale Weak Supervision: https://arxiv.org/abs/2212.04356
- Documentacion de WhisperProcessor: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
- Catalogo de modelos Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
