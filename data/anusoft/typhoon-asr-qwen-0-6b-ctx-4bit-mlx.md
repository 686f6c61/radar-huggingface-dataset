# anusoft/typhoon-asr-qwen-0.6b-ctx-4bit-mlx

## Resumen

typhoon-asr-qwen-0.6b-ctx-4bit-mlx es una conversion al formato MLX, cuantizada a 4 bits, del modelo de reconocimiento automatico del habla (ASR) typhoon-ai/typhoon-asr-qwen-0.6b-ctx, un ajuste fino en tailandes de Qwen3-ASR-0.6B. Lo publica el usuario anusoft y su unico aporte es el cambio de formato de pesos: el layout de tensores, nombres, formas y dtypes son identicos a los de mlx-community/Qwen3-ASR-0.6B-4bit, por lo que funciona como sustituto directo en cualquier punto donde cargue ese modelo (mlx-audio, dominio `qwen3_asr`).

El modelo resuelve transcripcion de voz a texto en tailandes sobre hardware Apple Silicon, con un tamano de repositorio de 0,7 GB y 782.426.112 parametros reales. Frente al modelo base Qwen3-ASR-0.6B sin ajustar, reduce el character error rate de 16,96 a 8,99 en TVSpeech y de 16,54 a 10,37 en FLEURS (tailandes), segun mediciones del autor sobre las primeras 100 locuciones de cada conjunto.

Es relevante ahora porque permite ejecutar un ASR especializado en tailandes con unos 2 GB de memoria pico en un Apple M1 Max, sin GPU dedicada, y con una licencia Apache-2.0 que facilita su integracion comercial. La contrapartida es clara: el ajuste fino ha degradado la transcripcion de otros idiomas, de modo que solo es util para tailandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (encoder de audio + modelo de lenguaje tipo Qwen3, layout `thinker.audio_tower` / `thinker.model`) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, dtype bfloat16 (formato MLX) |
| Idiomas soportados | tailandes (th) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen3-ASR: un encoder de audio (`thinker.audio_tower`) conectado a un modelo de lenguaje Qwen3 (`thinker.model`) mediante un proyector multimodal (`thinker.audio_tower.projN`). El checkpoint original emplea el layout de claves de Transformers; en esta conversion se renombraron las claves al layout nativo de Qwen3-ASR (`model.language_model.*` → `thinker.model.*`, `model.multi_modal_projector.linear_N` → `thinker.audio_tower.projN`, `model.audio_tower.*` → `thinker.audio_tower.*`, con `lm_head` atado) y despues se convirtio con `mlx_audio.convert` usando `--model-domain stt --dtype bfloat16 -q --q-bits 4`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el ajuste fino. El autor indica que el modelo base es un fine-tune en tailandes de Qwen3-ASR-0.6B, pero no detalla el corpus utilizado. La innovacion tecnica de este repositorio es exclusivamente la cuantizacion a 4 bits en MLX con group size 64, que reduce el peso a 0,68 GB manteniendo el rendimiento medido del modelo original.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en tailandes.
- Reconocimiento automatico del habla con salida en escritura tailandesa.
- Ejecucion local en Apple Silicon mediante la libreria mlx-audio (dominio `qwen3_asr`).
- Carga como sustituto directo de mlx-community/Qwen3-ASR-0.6B-4bit sin cambios en el codigo de integracion.
- Inferencia cuantizada a 4 bits con memoria pico de aproximadamente 2 GB.
- No soporta de forma util otros idiomas: el ajuste fino tiende a emitir escritura tailandesa incluso con audio en ingles o chino.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en tailandes: el modelo convierte audio a texto en local sobre un Mac, con ~2 GB de memoria, adecuado para entornos donde no se quiere enviar audio a servicios en la nube.
- Subtitulado de contenido audiovisual tailandes: dado su CER de 8,99 en TVSpeech, es apropiado para generar subtitulos preliminares de videos y programas de television en tailandes que luego se revisan manualmente.
- Procesamiento por lotes de archivos de audio: mediante `python -m mlx_audio.stt.generate` se puede automatizar la transcripcion de carpetas de clips en un pipeline local.
- Asistentes de voz para aplicaciones dirigidas al mercado tailandes: integrado en una app de escritorio o servidor Mac, transcribe la entrada de voz del usuario antes de pasarla a un modulo de comprension.
- Analisis de entrevistas y material de investigacion en tailandes: permite obtener transcripciones para analisis cualitativo sin depender de APIs externas y con licencia Apache-2.0.
- Prototipado rapido en macOS: al ser un drop-in replacement del modelo base en MLX, sirve para evaluar la calidad del ASR tailandes en un Mac antes de decidir un despliegue mayor.
- Archivado y busqueda de grabaciones: transcripcion de un archivo historico de audio tailandes para indexarlo y hacerlo consultable por texto.

## Benchmarks y rendimiento

Datos medidos por el autor sobre las primeras 100 locuciones de cada conjunto de test, en Apple M1 Max con mlx-audio 0.6.10 y mlx 0.32.5. Normalizacion de texto: NFKC, minusculas, solo letras, marcas y digitos Unicode (sin espacios ni puntuacion). Muestras pequenas, por lo que son indicativas.

| Modelo | Tamano | TVSpeech (th) CER | FLEURS th CER | Memoria pico |
|---|---|---|---|---|
| mlx-community/Qwen3-ASR-0.6B-4bit (base) | 0,68 GB | 16,96 | 16,54 | ~2,0 GB |
| este modelo | 0,68 GB | 8,99 | 10,37 | ~2,0 GB |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni mediciones en iPhone o iPad.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,0 GB de memoria pico medida en Apple M1 Max.
- GPU recomendadas: Apple Silicon (M1 Max verificado por el autor); no se documentan pruebas en GPU NVIDIA ni AMD.
- Cabe en hardware de consumo: si, en equipos Apple Silicon; no se han medido resultados en iPhone ni iPad.
- Opciones de despliegue: mlx-audio (libreria `mlx`, dominio `qwen3_asr`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta la memoria pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER TVSpeech (th) | CER FLEURS th | Licencia | Formato |
|---|---|---|---|---|---|---|
| este modelo (typhoon-asr-qwen-0.6b-ctx-4bit-mlx) | 782.426.112 | no disponible | 8,99 | 10,37 | Apache-2.0 | MLX safetensors 4-bit |
| mlx-community/Qwen3-ASR-0.6B-4bit (base) | ~0,6B | no disponible | 16,96 | 16,54 | no disponible en la informacion | MLX safetensors 4-bit |
| typhoon-ai/typhoon-asr-qwen-0.6b-ctx (original) | ~0,6B | no disponible | no disponible | no disponible | Apache-2.0 | Transformers safetensors |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de otros sistemas ASR tailandeses para contrastar.

## Limitaciones y advertencias

- Solo tailandes: el ajuste fino ya no transcribe de forma util ingles ni chino, y tiende a emitir escritura tailandesa con audio en otros idiomas.
- Riesgo de alucinacion y errores de transcripcion: el CER medido es de 8,99 en TVSpeech y 10,37 en FLEURS, por lo que la salida requiere revision en usos sensibles.
- Los benchmarks se basan en las primeras 100 locuciones de cada conjunto y en un unico equipo (M1 Max); el propio autor los califica de indicativos.
- No hay mediciones en iPhone ni iPad, por lo que el rendimiento en dispositivos moviles Apple es desconocido.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla condiciones adicionales del modelo base; conviene verificar la licencia del checkpoint original.
- Al ser una conversion de formato, cualquier limitacion del modelo original (sesgos del corpus tailandes, dominio acustico, ruido de fondo) se hereda sin cambios.
- No se documentan limitaciones de longitud de contexto ni de duracion maxima de audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anusoft/typhoon-asr-qwen-0.6b-ctx-4bit-mlx
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-asr-qwen-0.6b-ctx
- Referencia de layout MLX: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit
