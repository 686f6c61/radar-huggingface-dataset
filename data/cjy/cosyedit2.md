# CJY/CosyEdit2

## Resumen

CosyEdit2 es un modelo de edicion de voz y sintesis de voz (TTS) de tipo zero-shot construido sobre CosyVoice2-0.5B, desarrollado por CJY (Junyang Chen y colaboradores) y aceptado en AAAI 2027. El modelo resuelve dos tareas con un unico sistema: edicion de segmentos de audio ya existentes y sintesis de voz zero-shot a partir de una muestra de referencia, ampliando el trabajo previo CosyEdit.

Su aportacion tecnica principal es un post-entrenamiento con GRPO orientado a edicion, que sustituye la supervision SFT a nivel de token por una recompensa a nivel de forma de onda evaluada por un reward model, sobre datos sin habla objetivo (target-speech-free). Ademas, incorpora un vocoder BigVGAN entrenado especificamente para edicion, intercambiable con el HiFT-GAN nativo de CosyVoice2.

El modelo se distribuye con licencia Apache 2.0 en un repositorio de 4,4 GB con pesos en safetensors y ONNX, y soporta chino, ingles, japones y coreano. Su relevancia actual radica en que demuestra que el RL orientado a edicion no solo habilita la edicion de voz, sino que tambien mejora el rendimiento del TTS zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en CosyVoice2 (LLM + flujo Matcha-TTS + vocoder), con vocoder BigVGAN o HiFT-GAN |
| Parametros totales | 0,5B (heredados de CosyVoice2-0.5B; no se detalla el desglose por componente) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye pesos ONNX y safetensors) |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX |

## Arquitectura y entrenamiento

CosyEdit2 se construye sobre la arquitectura de CosyVoice2-0.5B, que combina un modelo de lenguaje para la generacion de tokens de habla, un modelo de flujo basado en Matcha-TTS y un vocoder neuronal. Sobre esa base, el trabajo introduce un post-entrenamiento con GRPO (Group Relative Policy Optimization) cuyo objetivo es la edicion de voz: en lugar de supervisar token a token con SFT, se optimiza el modelo mediante una recompensa a nivel de forma de onda juzgada por un reward model, entrenando sobre datos sin habla objetivo.

El modelo soporta dos vocoders de forma intercambiable: un BigVGAN entrenado para edicion (mas fiel en escenarios in-the-wild) y el HiFT-GAN nativo de CosyVoice2, pensado para TTS zero-shot limpio. El dataset asociado es CJY/GigaEdit-S. Segun la model card, el BigVGAN liberado se entreno durante 460k pasos y permanece subentrenado. El modelo es compatible con el codigo base de CosyVoice.

## Capacidades

- Edicion de voz: modificacion de segmentos concretos de un audio existente manteniendo el resto intacto.
- Sintesis de voz zero-shot (TTS): generacion de habla a partir de una muestra de referencia del hablante.
- Capacidad unificada: un mismo modelo cubre edicion y sintesis, y el RL orientado a edicion mejora tambien el TTS zero-shot.
- Soporte multilingue en chino, ingles, japones y coreano.
- Composicion flexible de vocoder: BigVGAN para edicion fiel y HiFT-GAN para TTS zero-shot.
- Compatibilidad con el ecosistema CosyVoice (misma base de codigo).
- No se documentan capacidades de tool calling, agentes ni vision.

## Casos de uso

- Edicion de locuciones para doblaje y postproduccion: corregir una palabra o frase en una grabacion sin regrabar toda la pista, aprovechando la capacidad de edicion de segmentos del modelo.
- Correccion de errores en audiolibros y podcasts: sustituir frases mal pronunciadas o con ruido manteniendo la voz y prosodia del hablante original.
- Localizacion de contenido audiovisual: adaptar fragmentos de voz a otro idioma o corregir traducciones en chino, ingles, japones o coreano.
- Clonacion de voz para sintesis zero-shot: generar nuevas locuciones con la voz de una muestra de referencia para prototipos, demos o asistencia.
- Generacion de datos sinteticos de habla: producir audios editados y sinteticos para entrenar o evaluar otros sistemas de ASR o TTS.
- Investigacion en RL aplicado a audio: usar el pipeline GRPO y el reward model como referencia para experimentos de post-entrenamiento a nivel de forma de onda.
- Prototipado de asistentes de voz multilingues: integrar el TTS zero-shot en entornos de investigacion con soporte para cuatro idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 0,5B y el repositorio pesa 4,4 GB, por lo que cabria en GPU consumer, aunque no se confirma cifra exacta.
- GPU recomendadas: no disponible.
- Encaje en GPU consumer: previsiblemente si, dado el tamano de 0,5B, pero no se especifica.
- Opciones de despliegue: el repositorio se usa mediante la libreria `cosyvoice` y el script `example.py`; se descarga con `huggingface_hub` o `modelscope`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CosyEdit2 | 0,5B | No disponible | Edicion de voz + TTS zero-shot | Apache 2.0 | Hugging Face / ModelScope |
| CosyVoice2-0.5B | 0,5B | No disponible | TTS zero-shot | Apache 2.0 | Hugging Face (FunAudioLLM) |
| CosyEdit (v1) | No disponible | No disponible | Edicion de voz | No disponible | GitHub |
| BigVGAN v2 22kHz | No disponible | No disponible | Vocoder | No disponible | Hugging Face (NVIDIA) |

CosyEdit2 amplia CosyVoice2-0.5B anadiendo edicion de voz y RL con GRPO, y mejora sobre CosyEdit v1 al unificar edicion y TTS. El BigVGAN de NVIDIA se cita como inicializacion del vocoder, no como modelo comparable de tarea completa.

## Limitaciones y advertencias

- El vocoder BigVGAN liberado se entreno solo 460k pasos y permanece subentrenado; el audio generado puede presentar discontinuidades abruptas o artefactos metalicos y roboticos.
- Descargar un modelo CosyVoice sin modificar no habilita la edicion de voz: es necesario usar la configuracion y los recursos compatibles de la release de CosyEdit2.
- El modelo esta orientado a investigacion academica; la model card indica que el contenido es solo para fines academicos.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Cobertura idiomatica limitada a chino, ingles, japones y coreano.
- No se documentan restricciones adicionales de licencia para uso comercial mas alla de Apache 2.0, pero conviene revisar el aviso de uso academico del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CJY/CosyEdit2
- Repositorio de codigo: https://github.com/CJY1018/CosyEdit2
- Demo page: https://cjy1018.github.io/CosyEdit2DemoPage/
- Paper CosyEdit2 (arXiv 2605.25930): https://arxiv.org/abs/2605.25930
- Paper CosyEdit (arXiv 2601.05329): https://arxiv.org/abs/2601.05329
- CosyEdit v1: https://github.com/CJY1018/CosyEdit
- CosyVoice: https://github.com/FunAudioLLM/CosyVoice
- BigVGAN (NVIDIA): https://github.com/NVIDIA/BigVGAN
- BigVGAN v2 22kHz: https://huggingface.co/nvidia/bigvgan_v2_22khz_80band_256x
- Dataset: CJY/GigaEdit-S
- Modelo base: https://huggingface.co/FunAudioLLM/CosyVoice2-0.5B
