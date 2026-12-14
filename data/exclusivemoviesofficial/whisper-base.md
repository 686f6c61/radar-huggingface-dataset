# ExclusiveMoviesOfficial/whisper-base

## Resumen

Whisper-base es un modelo de reconocimiento automatico del habla (ASR) publicado en Hugging Face bajo el identificador `ExclusiveMoviesOfficial/whisper-base`. Se trata de una instancia del conocido modelo Whisper de OpenAI en su variante "base", redistribuida por el usuario ExclusiveMoviesOfficial. El modelo resuelve el problema de transcripcion de audio a texto multilingue, incluyendo deteccion de idioma y traduccion al ingles, y es relevante por su tamano reducido (72,6 millones de parametros) que lo hace apto para despliegues con recursos limitados.

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder entrenado sobre 680.000 horas de audio supervisado procedente de internet. El repositorio incluye pesos en formatos PyTorch, TensorFlow, JAX y safetensors, lo que facilita su integracion en distintos ecosistemas. El acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

A pesar de su nombre generico, se trata de una redistribucion del checkpoint oficial de OpenAI, no de un modelo nuevo entrenado desde cero. Por tanto, sus capacidades y limitaciones coinciden con las del Whisper base original publicado en 2022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 72.593.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch, TensorFlow, JAX, safetensors |

## Arquitectura y entrenamiento

Whisper-base emplea una arquitectura transformer encoder-decoder. El encoder procesa espectrogramas Mel de 80 canales calculados sobre ventanas de 30 segundos, y el decoder genera tokens de texto de forma autorregresiva. El modelo base cuenta con 6 capas en encoder y 6 en decoder, con una dimension de modelo de 512 y 8 cabezas de atencion. El entrenamiento original de OpenAI se realizo sobre 680.000 horas de audio multilingue y multitarea, incluyendo transcripcion, traduccion al ingles y deteccion de idioma. No se dispone de informacion sobre procesos de RLHF o DPO en la informacion proporcionada. La innovacion principal de la familia Whisper es el entrenamiento conjunto multitarea sobre datos web a gran escala, que permite un rendimiento robusto sin fine-tuning especifico por dominio.

El repositorio redistribuye los pesos originales sin indicar modificaciones ni fine-tuning adicional. No se especifica en la informacion disponible si el autor realizo algun ajuste sobre el checkpoint original.

## Capacidades

- Transcripcion de audio a texto en 99 idiomas.
- Deteccion automatica del idioma del audio.
- Traduccion de audio en cualquier idioma soportado al ingles.
- Segmentacion temporal con marcas de tiempo a nivel de palabra y de segmento (mediante `return_timestamps`).
- Procesamiento de audio de hasta 30 segundos por ventana, con concatenacion para audios mas largos.
- No soporta tool calling ni function calling (no es un modelo de lenguaje generativo de proposito general).
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de vision ni de audio mas alla del ASR.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo puede convertir grabaciones de hasta 30 segundos por segmento en texto, encadenando ventanas para reuniones largas. Su tamano reducido permite ejecutarlo en CPU o GPU de gama baja.
- Subtitulado automatico de videos: genera marcas de tiempo por segmento que pueden exportarse a formatos SRT o VTT, util para plataformas de contenido.
- Asistentes de voz para aplicaciones moviles: al ser un modelo de 72 millones de parametros, puede desplegarse en dispositivos con recursos limitados o en el borde de la red.
- Analisis de llamadas de atencion al cliente: transcripcion de grabaciones para su posterior analisis de sentimiento o extraccion de temas, con soporte multilingue para mercados internacionales.
- Investigacion en lingüistica computacional: permite obtener transcripciones de corpus orales en 99 idiomas para estudios comparativos o anotacion de datasets.
- Prototipado rapido de pipelines ASR: su integracion con la libreria `transformers` y su licencia Apache 2.0 facilitan la experimentacion en entornos academicos y comerciales.
- Traduccion de audio a texto en ingles: util para consumir contenido en idiomas no dominados, aunque con la limitacion de que la salida es siempre en ingles.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son los siguientes (no verificados):

| Dataset | Configuracion | Idioma | Metrica | Valor |
|---|---|---|---|---|
| LibriSpeech | clean | en | Test WER | 5,01 % |
| LibriSpeech | other | en | Test WER | 12,85 % |
| Common Voice 11.0 | hi | hi | Test WER | 131 % |

El valor de WER del 131 % en hindi indica un rendimiento muy deficiente en ese idioma para esta variante, probablemente por la escasez de datos de entrenamiento para hindi en el modelo base o por un problema en la evaluacion declarada. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 290 MB solo para pesos, mas overhead de activaciones (tipicamente menos de 1 GB en total).
- VRAM estimada en FP16: aproximadamente 145 MB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluyendo GTX 1050 Ti, RTX 3050, RTX 4090, A100 o H100. El modelo es extremadamente ligero.
- Cabe en cualquier GPU de consumo actual e incluso en CPU con latencia aceptable para audios cortos.
- Opciones de despliegue: `transformers` (PyTorch, TensorFlow, JAX), `whisper.cpp`, `faster-whisper`, `OpenAI Whisper` original, `vLLM` no aplica (no es un modelo de lenguaje), `Ollama` no soportado de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En la practica, un audio de 30 segundos se transcribe en menos de un segundo en GPU moderna y en unos pocos segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base (este repo) | 72,6 M | 30 s | 99 | Apache 2.0 | Gated en HF |
| whisper-small | 244 M | 30 s | 99 | Apache 2.0 | Abierto en HF |
| whisper-tiny | 39 M | 30 s | 99 | Apache 2.0 | Abierto en HF |
| whisper-base original (OpenAI) | 72,6 M | 30 s | 99 | Apache 2.0 | Abierto en HF |

La diferencia principal con el checkpoint original de OpenAI es la disponibilidad: este repositorio esta restringido (gated) y requiere aceptar condiciones, mientras que el original es de acceso abierto. No se dispone de datos de rendimiento comparativo adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Rendimiento muy deficiente en hindi segun los datos declarados (WER del 131 %), lo que sugiere que no debe usarse para ese idioma sin validacion previa.
- Riesgo de alucinacion en segmentos de silencio o ruido: Whisper puede generar texto inventado cuando no hay habla clara.
- La ventana de contexto de audio es de 30 segundos; audios mas largos requieren segmentacion manual o mediante la pipeline, lo que puede introducir errores en las fronteras.
- No es un modelo de lenguaje generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el autor del repositorio no ofrece garantias sobre los pesos redistribuidos.
- Sesgos conocidos del modelo original de OpenAI: mejor rendimiento en ingles y en variedades estandar, con posibles sesgos de genero, acento y dialecto.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre el proceso de creacion del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/whisper-base
- Paper original de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio original de OpenAI Whisper: https://github.com/openai/whisper
- Checkpoint original en Hugging Face: https://huggingface.co/openai/whisper-base
- Documentacion de Whisper en transformers: https://huggingface.co/docs/transformers/model_doc/whisper
