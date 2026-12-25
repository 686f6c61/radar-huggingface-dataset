# jvkceberg/DriftTTS

## Resumen

DriftTTS es un sistema de síntesis de voz (text-to-speech) de una sola etapa basado en una técnica que el autor denomina "generative drifting", descrito en un artículo arXiv. Lo publica el usuario `jvkceberg` y los checkpoints están alojados en Hugging Face bajo la tarea `text-to-speech`.

El modelo se presenta como una alternativa de inferencia en un único paso, incluido en el espacio de modelos TTS de código abierto con licencia MIT y soporte solo para inglés. Los checkpoints incluidos corresponden a un entrenamiento sobre el conjunto LJSpeech durante 2000 épocas, lo que orienta su uso principal a la síntesis de voz en inglés.

El modelo ocupa aproximadamente 0,1 GB en el repositorio, no requiere vocoder propio porque depende de un HiFi-GAN externo, y se distribuye junto con código de inferencia y utilidades de entrenamiento. Su relevancia actual estriba en la propuesta metodológica (generative drifting) y en la licencia permisiva, aunque la información técnica disponible es muy escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con enfoque generative drifting; no se detalla la arquitectura interna) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint `.pt` del repositorio) + vocoder HiFi-GAN externo (`LJ_V1`) |

## Arquitectura y entrenamiento

La model card indica que DriftTTS es un sistema TTS "de una sola etapa y un solo paso" mediante *generative drifting*, y remite al artículo arXiv:2610.22960 para los detalles arquitectónicos. No se especifican en la información disponible el tipo de backbone, el número de parámetros ni el diseño del encoder de texto, por lo que no se puede caracterizar la arquitectura más allá de lo indicado.

El entrenamiento documentado corresponde a los checkpoints en `ckpts/drifttts/inference/`, entrenados sobre LJSpeech durante 2000 épocas. El repositorio incluye un extractor de características MAE (`ckpts/mel_mae/mae_resnet.pt`) que, según la model card, solo se necesita para entrenar, así como las particiones `train.txt`, `val.txt` y `test.txt` de LJSpeech-1.1. El vocoder no se distribuye: el usuario debe descargar el generador `LJ_V1` del repositorio oficial de HiFi-GAN. No hay información sobre RLHF, DPO u otros procedimientos de ajuste.

## Capacidades

- Síntesis de texto a voz en inglés (pipeline `text-to-speech`).
- Inferencia en una sola etapa y un solo paso según la descripción del autor.
- Uso con frases cortas mediante la línea de comandos `drifttts inference`.
- Reentrenamiento sobre LJSpeech-1.1 con las particiones incluidas y el extractor MAE.
- No se documentan capacidades de clonación de voz, control de estilo, multilingüismo, tool calling, razonamiento ni agentes.

## Casos de uso

- Generación de avisos y respuestas de voz en inglés para sistemas IVR o asistentes telefónicos, aprovechando la inferencia en un solo paso para reducir la latencia percibida.
- Narración de contenidos breves (noticias, resúmenes, avisos) en aplicaciones web, dado que el modelo produce audio en inglés a partir de texto plano.
- Prototipado de interfaces conversacionales en investigación, con la ventaja de que los checkpoints y el código son abiertos y la licencia MIT facilita la experimentación.
- Generación de audio para pruebas automatizadas de calidad perceptual (MOS) sobre subconjuntos de prueba de LJSpeech-1.1 incluidos en el repositorio.
- Integración en pipelines de datos sintéticos para entrenar modelos de reconocimiento de voz, usando el checkpoint preentrenado sobre LJSpeech para producir pares texto-audio en inglés.
- Reproducción de resultados académicos: el código, los checkpoints y las particiones permiten reproducir el experimento de 2000 épocas sobre LJSpeech.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del checkpoint de inferencia no se detalla y el repositorio completo ocupa 0,1 GB, lo que sugiere que el checkpoint es pequeño.
- GPU recomendadas: no disponible; por el tamaño del repositorio, cualquier GPU consumer con unos pocos GB de VRAM debería ser suficiente, pero no hay mediciones publicadas.
- Compatibilidad con consumer GPU: no se especifica, pero es razonable asumir que cabe en GPU consumer dado el tamaño del repositorio.
- Opciones de despliegue: paquete de código del repositorio de GitHub con línea de comandos `drifttts inference`, descarga de checkpoints mediante `huggingface_hub`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| DriftTTS | TTS one-stage, un paso | en | MIT | Hugging Face + GitHub |
| VITS / VITS-based TTS | TTS neuronal | Multilenguaje en variantes | Varía según repo | Amplia (open source) |
| Bark | TTS generativo | Multilingüe | MIT | Hugging Face |

No se dispone de comparativas de benchmarks ni de datos objetivos que permitan contrastar DriftTTS con los modelos anteriores en la información proporcionada. Las alternativas se listan solo como referencia de categoría; no hay datos de parámetros ni contexto para DriftTTS que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo está entrenado y documentado para inglés.
- No se distribuye el vocoder; el usuario debe descargar `LJ_V1` de HiFi-GAN y alojarlo en `ckpts/LJ_V1` de forma manual.
- No hay información sobre parámetros, contexto, cuantización ni rendimiento, lo que impide evaluar su calidad frente a otros sistemas TTS.
- Al estar entrenado sobre LJSpeech (un solo hablante en inglés), no se documenta capacidad de cambios de hablante, estilo ni emoción.
- Riesgo de artefactos y pronunciaciones incorrectas en texto no visto: no hay benchmarks publicados que lo cuantifiquen.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias del vocoder HiFi-GAN y del código del repositorio antes de produccion.
- El modelo se ha publicado recientemente (2026-12-25) con 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni de estabilidad de la API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jvkceberg/DriftTTS
- Artículo arXiv: https://arxiv.org/abs/2610.22960
- Código: https://github.com/jvkceberg/DriftTTS
- Demo: https://drifttts.github.io/
- HiFi-GAN (vocoder): https://github.com/jik876/hifi-gan
