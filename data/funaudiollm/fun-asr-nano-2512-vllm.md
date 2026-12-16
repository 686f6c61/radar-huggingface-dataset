# FunAudioLLM/Fun-ASR-Nano-2512-vllm

## Resumen

Fun-ASR-Nano-2512-vllm es el empaquetado oficial nativo para vLLM del modelo de reconocimiento automático del habla `FunAudioLLM/Fun-ASR-Nano-2512`, desarrollado por el equipo FunAudioLLM (ecosistema FunASR/ModelScope). Su función es la transcripción de audio a texto en chino, inglés y japonés, exponiendo el modelo a través de un endpoint compatible con la API de transcripciones de OpenAI servido por vLLM.

El paquete conserva 1.261 tensores de transcripción en el layout que espera la implementación `FunASRForConditionalGeneration` de vLLM y está etiquetado con arquitectura `qwen3`, lo que indica un backbone tipo transformer Qwen3 combinado con módulos de audio de FunASR. El checkpoint pesa aproximadamente 985 millones de parámetros (tamaño de repositorio de 2,0 GB en safetensors) y la model card no documenta longitud de contexto ni número de tokens de entrenamiento.

Su relevancia actual radica en que permite desplegar ASR de forma reproducible y con API compatible con OpenAI usando únicamente vLLM, sin depender del runtime Python de FunASR, y con una procedencia de pesos verificable mediante SHA-256 y un script de conversión público. La versión nativa del checkpoint incorpora además una cabeza CTC entrenada para timestamps por token, aunque esa capacidad no está incluida en los pesos empaquetados para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Qwen3 (tag `qwen3`) con módulos de audio FunASR; implementación vLLM `FunASRForConditionalGeneration` |
| Parametros totales | 985.374.304 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la ruta validada usa `float32` |
| Idiomas soportados | Chino (`zh`), inglés (`en`), japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (1.261 tensores, 0 tensores LoRA) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal de reconocimiento del habla construida sobre un backbone tipo Qwen3, con 985 millones de parámetros totales y 1.261 tensores de transcripción en el layout nativo de vLLM. El checkpoint original de FunAudioLLM contiene 1.347 tensores; el conversor `convert_from_official.py` omite 84 tensores `ctc_decoder.` y 2 tensores `ctc.`, de modo que los 1.261 restantes coinciden bit a bit con el checkpoint oficial. El checkpoint nativo más reciente añade una cabeza CTC de alineamiento entrenada para timestamps por token, pero esa cabeza no forma parte de los pesos servidos por vLLM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable de este empaquetado es de ingeniería de despliegue: un layout de pesos verificado por SHA-256 (conversión reproducible desde `model.pt`), integración con el endpoint `/v1/audio/transcriptions` de vLLM y un tag de revisión fijado (`vllm-0.27.1-20260830`) para garantizar reproducibilidad. El layout nativo de vLLM se originó en trabajo comunitario (`allendou/Fun-ASR-Nano-2512-vllm`) y en los PR de vLLM #33247, #36108 y #44215.

## Capacidades

- Transcripción de audio a texto (ASR) en chino, inglés y japonés.
- Detección o especificación de idioma mediante el parámetro `language` en la petición.
- API compatible con OpenAI: endpoint `/v1/audio/transcriptions` con parámetros `file`, `model`, `language`, `temperature` y `response_format` (por ejemplo `json`).
- Servido nativo en vLLM con `vllm serve`, lo que habilita batching y gestión de memoria de GPU del motor de inferencia.
- Decodificación determinista con `temperature=0` (validada con tres peticiones consecutivas idénticas).
- Timestamps por token: disponibles únicamente en el checkpoint nativo con cabeza CTC, no en este empaquetado vLLM; requieren el ejemplo nativo de FunASR.
- Diarización de hablantes y streaming: no incluidos en este paquete; se remiten al toolkit FunASR.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y llamadas en chino, inglés o japonés: el modelo puede servir un endpoint HTTP compatible con OpenAI al que enviar ficheros de audio y obtener JSON con el texto transcrito, integrándose en pipelines existentes que ya consumen la API de Whisper.
- Subtitulado y generación de actas: usando `temperature=0` se obtienen transcripciones deterministas y reproducibles, adecuadas para flujos donde el mismo audio debe producir siempre el mismo texto antes de pasar a un sistema de resumen.
- Atención al cliente con grabaciones: el servido en vLLM permite procesar lotes de grabaciones en una GPU, con `--gpu-memory-utilization` ajustable para convivir con otros servicios en el mismo acelerador.
- Indexación y búsqueda de contenido audiovisual: transcribir archivos de audio a texto para alimentar índices de búsqueda o sistemas RAG sobre grabaciones en los tres idiomas soportados.
- Evaluación y benchmarking interno de ASR: al fijar la revisión `vllm-0.27.1-20260830` y verificar el SHA-256 de los pesos, el modelo sirve como referencia reproducible en comparativas de calidad de transcripción.
- Despliegue en infraestructura propia sin el runtime FunASR: equipos que ya operan vLLM para modelos de lenguaje pueden añadir ASR con el mismo motor, evitando mantener un stack Python adicional (la model card advierte de que la conversión de pesos debe hacerse en un entorno separado para no alterar la versión de PyTorch del servidor).
- Procesamiento de audio en japonés o chino para mercados asiáticos: el soporte nativo de `zh`, `en` y `ja` cubre casos de transcripción multilingüe sin modelos separados por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es cualitativa: con la muestra fijada `example/zh.mp3`, el modelo devuelve el texto esperado («开饭时间早上九点至下午五点。») en tres peticiones deterministas consecutivas sobre una NVIDIA H100 80 GB, y también con HTTP 200 en una NVIDIA L20Z tras instalar el extra de audio de vLLM.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 985 millones de parámetros en `float32` (unos 4 bytes por parámetro) el peso ronda los 4 GB, a los que hay que sumar la caché KV y los buffers de audio; la configuración validada usa `--gpu-memory-utilization 0.40`, lo que sugiere que el modelo cabe holgadamente en GPUs de 24 GB o menos con ese margen.
- GPU recomendadas: la model card valida NVIDIA H100 80 GB (entorno original) y NVIDIA L20Z; no se han validado otros aceleradores.
- GPU de consumo: no hay validación publicada en RTX 4090 u otras consumer; por tamaño de pesos es plausible, pero requiere validación propia según la model card.
- Opciones de despliegue: vLLM 0.27.1 con el extra de audio (`pip install "vllm[audio]==0.27.1"`) y `transformers==5.15.0`; comando validado con `--dtype float32 --gpu-memory-utilization 0.40 --enforce-eager`. El runtime FunASR (toolkit) es una alternativa para diarización y streaming.
- Latencia y throughput: no disponibles. La model card no publica métricas de latencia ni de throughput; solo confirma respuestas correctas en tres peticiones consecutivas.
- Nota de entorno: la instalación base de vLLM sin el extra de audio devolvió HTTP 400 en una instalación limpia sobre L20Z; instalar `vllm[audio]` lo resolvió.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. A modo de referencia estructural, este modelo se sitúa en la categoría de ASR de ~1.000 millones de parámetros con licencia Apache 2.0 y servido vía vLLM; no se dispone de cifras de parámetros, contexto ni rendimiento de alternativas en la información proporcionada, por lo que no se incluye tabla comparativa con valores.

## Limitaciones y advertencias

- Idiomas limitados a chino, inglés y japonés; no se documenta soporte para español ni otros idiomas.
- No se publican métricas de calidad (WER/CER) ni benchmarks; la única validación es una muestra en chino.
- La cabeza CTC para timestamps por token no está incluida en este empaquetado vLLM; para timestamps hay que usar el ejemplo nativo de FunASR.
- Diarización de hablantes y streaming no están soportados por este paquete; requieren el toolkit FunASR.
- Versiones fijadas: la ruta validada exige vLLM 0.27.1, Transformers 5.15.0 y la revisión `vllm-0.27.1-20260830`; otras versiones, aceleradores y cuantizaciones requieren validación separada.
- La conversión de pesos debe ejecutarse en un entorno separado para no alterar la versión de PyTorch del servidor (la model card cita PyTorch 2.13.0+cu129 en la validación original y torch 2.10.0 para la conversión).
- Licencia Apache 2.0 para el modelo; el software de terceros como vLLM queda sujeto a su propia licencia.
- No se documentan sesgos conocidos ni tasas de alucinación; en ASR el riesgo principal es la transcripción errónea en audio ruidoso o con acentos no representados en el entrenamiento, pero no hay datos publicados al respecto.
- La model card advierte de que la calidad en datasets más amplios no está validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Ejemplo nativo de timestamps: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512#read-token-timestamps
- README en chino: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/README_zh.md
- Script de conversión: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/convert_from_official.py
- Registro de procedencia: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/MODEL_PROVENANCE.json
- Checkpoint oficial en Hugging Face (revisión concreta): https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512/tree/ed5c98c5b042d340472622e03ae56e40ff752bb2
- Checkpoint oficial en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- Empaquetado comunitario original: https://huggingface.co/allendou/Fun-ASR-Nano-2512-vllm
- PR de vLLM #33247: https://github.com/vllm-project/vllm/pull/33247
- PR de vLLM #36108: https://github.com/vllm-project/vllm/pull/36108
- PR de vLLM #44215: https://github.com/vllm-project/vllm/pull/44215
- Toolkit FunASR: https://github.com/modelscope/FunASR
