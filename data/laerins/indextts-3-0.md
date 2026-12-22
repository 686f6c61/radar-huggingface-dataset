# Laerins/IndexTTS-3.0

## Resumen

IndexTTS-3.0 es un modelo de sintesis de voz (text-to-speech) zero-shot desarrollado por IndexTeam (Bilibili) que clona una voz a partir de un unico clip de audio de referencia. La ficha de Hugging Face corresponde al repositorio `Laerins/IndexTTS-3.0`, aunque la model card describe el modelo como IndexTTS-2.5 y remite al repositorio oficial `IndexTeam/IndexTTS-2.5`. Soporta chino, ingles, japones, espanol y arabe, con transferencia de voz entre idiomas y control de emocion desacoplado del timbre.

La arquitectura es autoregresiva: un backbone GPT de aproximadamente 0,8B de parametros, un decodificador speech-to-mel basado en flow matching y un vocoder BigVGAN que produce audio a 22,05 kHz. Frente a IndexTTS-2 anade japones, espanol y arabe, mejora la velocidad de inferencia, incorpora control de velocidad de habla y refina el control de pronunciacion mediante Pinyin, fonemas CMU y Kana.

Su relevancia radica en que ofrece clonacion de voz multilingue y control emocional en un modelo de menos de 1B de parametros que cabe en GPUs de consumo con unos 6 GB de VRAM, lo que lo hace viable para prototipado y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS autoregresivo: backbone GPT + decodificador speech-to-mel con flow matching + vocoder BigVGAN |
| Parametros totales | ~0,8B (solo backbone GPT; el total con decodificador y vocoder no esta disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona `use_bf16=True` para inferencia en bf16) |
| Idiomas soportados | Chino, ingles, japones, espanol y arabe |
| Licencia | bilibili-model-license (Bilibili Model Use License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseno en tres etapas: un backbone GPT autoregresivo que genera tokens semanticos, un decodificador speech-to-mel basado en flow matching que convierte esas representaciones en mel-espectrogramas y un vocoder BigVGAN que sintetiza la forma de onda final a 22,05 kHz. La clonacion de voz es zero-shot: se condiciona la generacion con un unico clip de audio de referencia, sin necesidad de ajuste fino.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que el control emocional se desacopla del timbre y que se puede especificar mediante un vector de 8 valores en el orden [happy, angry, sad, afraid, disgusted, melancholic, surprised, calm], o mediante descripcion textual si se carga el modelo auxiliar QwenEmotion. Tambien se incorpora control de pronunciacion con la sintaxis `<word|reading>` para Pinyin, fonemas CMU y Kana, y control de velocidad mediante `duration_factor` en el rango 0,5-2,0. Los modelos auxiliares necesarios (w2v-bert-2.0, MaskGCT semantic codec, CAMPPlus y BigVGAN) no forman parte del repositorio y se descargan en `checkpoints/hf_cache/` en la primera ejecucion.

## Capacidades

- Sintesis de voz zero-shot con clonacion a partir de un unico clip de referencia.
- Generacion multilingue en chino, ingles, japones, espanol y arabe.
- Transferencia de voz entre idiomas (cross-lingual): clonar una voz de un idioma y sintetizar habla en otro.
- Control de emocion mediante vector de 8 dimensiones o descripcion textual (esta ultima requiere el modelo QwenEmotion con `use_qwen_emo=True`).
- Control de pronunciacion con Pinyin, fonemas CMU y Kana mediante la sintaxis `<word|reading>`.
- Control de velocidad de habla con `duration_factor` (rango valido 0,5-2,0).
- Interfaz web incluida (`webui.py`) para pruebas interactivas.
- Salida de audio a 22,05 kHz.
- No dispone de tool calling, soporte de agentes ni capacidades de vision o audio de entrada mas alla del clip de referencia.

## Casos de uso

- Audiolibros y narracion automatizada: el modelo puede narrar textos largos en cinco idiomas clonando la voz de un narrador concreto; el texto se segmenta y se concatena con breves silencios, por lo que es adecuado para contenido donde la prosodia entre segmentos no es critica.
- Doblaje y localizacion de contenido: la transferencia de voz entre idiomas permite mantener el timbre de un hablante original al generar la version en espanol, ingles o japones de un video, reduciendo el coste frente a doblaje tradicional.
- Asistentes de voz multilingues: con ~0,8B de parametros y unos 6 GB de VRAM, puede desplegarse en GPUs de consumo para prototipos de asistentes conversacionales con voz personalizada y control de emocion.
- Accesibilidad y lectura de textos: conversion de articulos, correos o documentos a audio con una voz clonada del propio usuario, util para personas con discapacidad visual o para consumo en movilidad.
- Prototipado de personajes y videojuegos: el control emocional por vector de 8 dimensiones permite generar lineas de dialogo con emociones especificas (tristeza, sorpresa, calma) para personajes sin grabar a un actor por cada estado emocional.
- Investigacion en TTS y clonacion de voz: el modelo y su informe tecnico (arXiv:2601.03888) sirven como base para experimentos de control prosodico, transferencia cross-lingual y evaluacion de fidelidad de clonacion.
- Generacion de avisos y locuciones dinamicas: integrado en un pipeline que recibe texto y un clip de referencia, puede producir locuciones para sistemas de megafonia, IVR o notificaciones con la voz corporativa de una organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB segun la model card.
- GPU recomendadas: la model card solo exige una GPU NVIDIA; no especifica modelos concretos. Por el consumo de VRAM, GPUs como RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son compatibles, aunque no hay datos oficiales de rendimiento por modelo.
- Cabe en GPU de consumo: si, con al menos 6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 Ti o superiores).
- Opciones de despliegue: el repositorio oficial `index-tts` con Python 3.10-3.11 y el extra `uv sync --all-extras`; interfaz web mediante `uv run webui.py`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card solo indica que IndexTTS-2.5 infiere mas rapido que IndexTTS-2, sin cifras.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas oficiales con otros modelos TTS en la informacion disponible. La unica comparacion explicita de la model card es con IndexTTS-2, del que se indica que IndexTTS-2.5 anade japones, espanol y arabe, infiere mas rapido, incorpora control de velocidad y mejora el control de pronunciacion.

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndexTTS-3.0 (IndexTTS-2.5) | ~0,8B (backbone GPT) | zh, en, ja, es, ar | No disponible | bilibili-model-license | Hugging Face y ModelScope |
| IndexTTS-2 | No disponible | No disponible | No disponible | No disponible | Repositorio index-tts |
| Otras alternativas TTS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los textos largos se dividen en segmentos que se concatenan con un silencio breve, por lo que la prosodia no se modela a traves de los limites entre segmentos.
- El control de emocion por descripcion textual requiere el modelo QwenEmotion, que solo se carga si se construye IndexTTS2 con `use_qwen_emo=True`; usar `use_emo_text=True` sin el provoca un error en inferencia.
- Activar el muestreo aleatorio de emocion (`use_random=True`) reduce la fidelidad de la clonacion de voz.
- El modelo no verifica que el hablante del clip de referencia haya dado su consentimiento para ser clonado; obtener dicho consentimiento es responsabilidad del usuario.
- La licencia es la Bilibili Model Use License Agreement, no una licencia open source estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- El repositorio de Hugging Face consultado (`Laerins/IndexTTS-3.0`) tiene 9 descargas y 0 likes, y la model card describe IndexTTS-2.5; conviene verificar la procedencia de los pesos frente al repositorio oficial `IndexTeam/IndexTTS-2.5`.
- Requiere Python 3.10-3.11 y una GPU NVIDIA; no se documenta soporte para CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Laerins/IndexTTS-3.0
- Repositorio oficial en Hugging Face (referenciado en la model card): https://huggingface.co/IndexTeam/IndexTTS-2.5
- Repositorio de codigo: https://github.com/index-tts/index-tts
- Paper: https://arxiv.org/abs/2601.03888
- Licencia: https://huggingface.co/Laerins/IndexTTS-3.0/blob/main/LICENSE
