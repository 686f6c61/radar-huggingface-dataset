# BricksDisplay/parakeet-tdt_ctc-110m-ONNX

## Resumen

Parakeet TDT-CTC 110M (ONNX) es una conversion al formato ONNX del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-tdt_ctc-110m` de NVIDIA, realizado por el usuario BricksDisplay. Se trata de un modelo FastConformer hibrido que combina una rama TDT (token-and-duration transducer) y una rama CTC, aunque en esta exportacion solo se incluye la rama TDT. El modelo original esta disenado para transcripcion de audio en ingles con un tamano compacto de 110 millones de parametros.

La relevancia de esta version reside en su formato: al estar exportado a ONNX con variantes de cuantizacion (fp32, fp16, int8 dinamico y q4), puede ejecutarse en entornos donde no hay soporte para el checkpoint `.nemo` original, como navegadores o runtimes de inferencia ligeros mediante `@fugood/bricks-transformers` (BRICKS) y transformers.js. Esto facilita el despliegue en produccion de transcripcion en tiempo real con requisitos de hardware modestos.

El repositorio ocupa aproximadamente 1,0 GB e incluye el extractor de caracteristicas log-mel de NeMo (`preprocessor_config.json`), el tokenizador SentencePiece Unigram (`tokenizer.json`) y la configuracion del modelo (`config.json` con `model_type: parakeet_tdt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido TDT/CTC (solo rama TDT exportada) |
| Parametros totales | 110 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana dependiente del encoder) |
| Tipos de cuantizacion | fp32, fp16, int8 dinamico (`_quantized`) y q4 (`_q4`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (graficos `encoder_model.onnx`, `decoder_model.onnx`, `joint_model.onnx`) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante del Conformer que emplea atencion con pooling por subsampling para reducir la longitud de la secuencia de entrada antes de procesarla. Sobre esta arquitectura, NVIDIA construye un modelo hibrido que combina dos cabezas de decodificacion: CTC (Connectionist Temporal Classification) y TDT (Token-and-Duration Transducer). En esta exportacion ONNX solo se incluye la rama TDT, que predice conjuntamente el token y su duracion en frames del encoder.

La arquitectura exportada se compone de tres grafos ONNX: un encoder que recibe `input_features [B,T,80]` y `attention_mask [B,T]` y produce `last_hidden_state [B,T',512]` junto con `encoder_lengths [B]`; una red de prediccion (decoder) con estado LSTM (`past_state.h`, `past_state.c` de dimension `[1,B,640]`) que procesa `input_ids [B,1]`; y un joint network que combina las salidas del encoder y del decoder para producir `token_logits [B,1025]` y `duration_logits [B,5]`. El vocabulario tiene 1025 entradas (con id de blank 1024) y cinco duraciones posibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La decodificacion es greedy TDT: se parte del token blank y estado LSTM nulo, se ejecuta el joint sobre el frame `t` del encoder y la ultima salida de la red de prediccion, y se avanza `t` segun la duracion predicha (con un maximo de `max_symbols_per_step` tokens por frame cuando la duracion es 0).

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, con transcripcion de audio a texto.
- Decodificacion TDT greedy con prediccion conjunta de token y duracion, lo que permite manejar silencios y variaciones de velocidad del habla de forma mas eficiente que CTC puro.
- Entrada de caracteristicas log-mel de 80 dimensiones mediante el extractor NeMo incluido (`ParakeetFeatureExtractor`).
- Tokenizacion SentencePiece Unigram incluida en el repositorio.
- Ejecucion en multiples precisiones (fp32, fp16, int8, q4) para adaptarse a distintos presupuestos de computo.
- Compatibilidad con el pipeline `automatic-speech-recognition` de `@fugood/bricks-transformers` (BRICKS) y transformers.js.
- No soporta tool calling, agentes, vision ni audio de salida; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en tiempo real: el modelo procesa audio en ingles con un encoder compacto de 110M, adecuado para ejecucion en el navegador o en dispositivos con recursos limitados mediante ONNX Runtime y las variantes cuantizadas.
- Subtitulado de video en ingles: la variante int8 o q4 permite integrar la transcripcion en pipelines de procesamiento de video sin necesidad de GPU dedicada, generando subtitulos sincronizados a partir de la salida TDT con marcas de duracion.
- Asistentes de voz en aplicaciones web: al ejecutarse via transformers.js y `@fugood/bricks-transformers`, puede embeberse en aplicaciones cliente que transcriben comandos de voz localmente sin enviar audio a servidores.
- Sistemas de atencion al cliente con grabaciones: la rama TDT maneja silencios y pausas de forma eficiente, lo que resulta util para transcribir conversaciones telefonicas con turnos de habla irregulares.
- Indexacion y busqueda de contenido hablado: transcripcion de archivos de audio en ingles para alimentar motores de busqueda textual o sistemas de recuperacion de informacion.
- Prototipado rapido de pipelines ASR: al estar en ONNX con configuracion y tokenizador incluidos, permite validar flujos de transcripcion en entornos sin soporte para NeMo ni PyTorch.
- Procesamiento por lotes en CPU: las variantes cuantizadas int8 y q4 reducen el coste computacional, haciendo viable la transcripcion de grandes volumenes de audio en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 110M de parametros, la variante fp32 ocupa aproximadamente 440 MB en pesos, fp16 unos 220 MB, int8 unos 110 MB y q4 alrededor de 55-70 MB (estimacion basada en el tamano de parametros, no confirmada en la documentacion).
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente, y el modelo esta pensado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y en CPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, transformers.js, `@fugood/bricks-transformers` (BRICKS), y cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia ONNX). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BricksDisplay/parakeet-tdt_ctc-110m-ONNX | 110M | no disponible | en | CC BY 4.0 | ONNX (fp32, fp16, int8, q4) |
| nvidia/parakeet-tdt_ctc-110m | 110M | no disponible | en | CC BY 4.0 | NeMo (`.nemo`) |
| Whisper small (OpenAI) | 244M | 30 s de audio | multilingue | MIT | safetensors, GGUF, ONNX |
| Wav2Vec2 base (Meta) | 95M | no disponible | multilingue | MIT | safetensors, ONNX |

La comparativa se basa en datos publicos generales de los modelos alternativos; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada para esta ficha. La principal diferencia frente al modelo original de NVIDIA es el formato (ONNX frente a `.nemo`) y la ausencia de la rama CTC en esta exportacion.

## Limitaciones y advertencias

- Solo soporta ingles; no esta entrenado ni validado para otros idiomas.
- La exportacion ONNX omite la rama CTC del modelo hibrido original, por lo que no es posible usar decodificacion CTC con esta version.
- Al ser una conversion de terceros (BricksDisplay) y no la publicacion oficial de NVIDIA, puede haber diferencias de comportamiento frente al checkpoint `.nemo` original.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos marcados o vocabulario tecnico no visto en entrenamiento; no se dispone de tasas de error (WER) en la informacion proporcionada.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero exige citar la autoria; conviene revisar los terminos del modelo base de NVIDIA para asegurar el cumplimiento.
- El repositorio tiene solo 21 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; para produccion se recomienda evaluar el modelo en el dominio objetivo antes de desplegarlo.
- No se dispone de informacion sobre el proceso de entrenamiento, datos utilizados ni evaluaciones de sesgo.

## Enlaces

- [BricksDisplay/parakeet-tdt_ctc-110m-ONNX en Hugging Face](https://huggingface.co/BricksDisplay/parakeet-tdt_ctc-110m-ONNX)
- [nvidia/parakeet-tdt_ctc-110m (modelo base)](https://huggingface.co/nvidia/parakeet-tdt_ctc-110m)
- [Paquete @fugood/bricks-transformers (BRICKS)](https://www.npmjs.com/package/@fugood/bricks-transformers)
