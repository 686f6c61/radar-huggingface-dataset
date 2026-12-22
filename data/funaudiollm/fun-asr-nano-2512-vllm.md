# FunAudioLLM/Fun-ASR-Nano-2512-vllm

## Resumen

Fun-ASR-Nano-2512-vllm es el empaquetado oficial nativo para vLLM del modelo de reconocimiento automático del habla (ASR) Fun-ASR-Nano-2512, desarrollado por FunAudioLLM. Su funcion es transcribir audio a texto en chino, ingles y japones, ofreciendo un endpoint compatible con la API de OpenAI (`/v1/audio/transcriptions`) listo para desplegar en servidores de inferencia vLLM.

El modelo contiene 985.374.304 parametros y conserva los 1.261 tensores de transcripcion en el layout requerido por la implementacion `FunASRForConditionalGeneration` de vLLM. Esta etiquetado con `qwen3` entre sus tags, lo que sugiere una arquitectura basada en Qwen3 adaptada a tareas de audio, aunque la model card no detalla la arquitectura interna. Su relevancia actual radica en que permite servir un modelo ASR de forma estandarizada mediante vLLM, con soporte de `vllm[audio]`, y con pesos verificables criptograficamente (SHA-256 documentados para cada artefacto).

La version nativa del checkpoint incluye una cabeza CTC entrenada para timestamps a nivel de token, pero el empaquetado vLLM omite los 84 tensores `ctc_decoder.` y los 2 tensores `ctc.` del checkpoint original; para obtener timestamps por token hay que usar el ejemplo nativo de FunASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3 (tag `qwen3`), con implementacion `FunASRForConditionalGeneration` en vLLM; detalles internos no disponibles |
| Parametros totales | 985.374.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo de despliegue usa `--dtype float32` |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (convertido desde `model.pt` oficial); 1.261 tensores, 0 tensores LoRA |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens empleados ni si hubo etapas de RLHF o DPO. Los tags indican `qwen3` y `funasr`, y el modelo se sirve en vLLM mediante `FunASRForConditionalGeneration`, lo que indica un modelo multimodal de audio a texto construido sobre un backbone tipo Qwen3.

El empaquetado vLLM se genera con `convert_from_official.py`, que verifica el SHA-256 del `model.pt` de entrada antes de cargarlo. El checkpoint original tiene 1.347 tensores; el convertidor omite 84 tensores `ctc_decoder.` y 2 tensores `ctc.`, y los 1.261 restantes coinciden bit a bit con el checkpoint original. El layout nativo para vLLM se origino en el trabajo comunitario `allendou/Fun-ASR-Nano-2512-vllm` y en los PRs de vLLM #33247, #36108 y #44215. La version nativa del checkpoint incorpora una cabeza CTC entrenada para timestamps de token, pero esa cabeza no se incluye en el empaquetado vLLM.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en chino, ingles y japones.
- Endpoint compatible con OpenAI (`/v1/audio/transcriptions`) con parametros como `language`, `temperature` y `response_format`.
- Transcripcion determinista: la muestra fijada en chino devolvio el texto esperado en tres peticiones consecutivas con `temperature=0`.
- Soporte de timestamps a nivel de token mediante la cabeza CTC del checkpoint nativo (no disponible en el empaquetado vLLM; requiere el runtime FunASR).
- Servicio via vLLM con `vllm[audio]>=0.27.1`.
- Capacidades de generacion de texto, razonamiento, codigo, tool calling o agentes: no documentadas en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y llamadas en chino, ingles o japones: el modelo puede servir un endpoint OpenAI-compatible en vLLM y procesar audios por lotes mediante peticiones HTTP, integrándose en pipelines de actas automaticas.
- Subtitulado y transcripcion de contenido multimedia: usando la API de transcripcion con `response_format=json` se obtiene el texto de cada audio; para timestamps por token habria que recurrir al runtime nativo de FunASR con la cabeza CTC.
- Atencion al cliente con voz: el endpoint `/v1/audio/transcriptions` permite convertir grabaciones de clientes a texto antes de pasarlas a un LLM de analisis o enrutado, con un despliegue unico en vLLM.
- Archivado y busqueda de audio historico: transcripcion masiva de grabaciones en tres idiomas para indexar contenido y habilitar busqueda textual sobre audio.
- Accesibilidad: generacion de transcripciones para videos o podcasts en chino, ingles y japones, desplegando el modelo en un servidor con GPU y consumiendo la API desde la aplicacion de subtitulos.
- Investigacion en ASR: evaluacion y comparacion de un modelo de ~985M parametros con pesos reproducibles (SHA-256 documentados) y conversion verificable, util para experimentos reproducibles.
- Integracion en pipelines de datos: transcripcion de audio como paso previo en sistemas de analisis de conversaciones o generacion de datasets etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es funcional: con vLLM 0.27.1, PyTorch 2.13.0+cu129, Transformers 5.15.0 y una NVIDIA H100 80 GB, la muestra `example/zh.mp3` devolvio el texto esperado ("开饭时间早上九点至下午五点。") en tres peticiones deterministas consecutivas. En una NVIDIA L20Z, con instalacion base de vLLM, la misma subida devolvio HTTP 400; tras instalar el extra de audio, las tres peticiones devolvieron HTTP 200 con el texto esperado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo oficial usa `--gpu-memory-utilization 0.40` con `--dtype float32` en una H100 de 80 GB, lo que sugiere un consumo en torno a 32 GB con esa configuracion (estimacion basada en el parametro de utilizacion, no en medicion publicada).
- GPU recomendadas: NVIDIA H100 80 GB (validada oficialmente) y NVIDIA L20Z (validada para el caso de exito tras instalar el extra de audio).
- Cabe en GPU consumer: no disponible; no se han publicado pruebas en GPU consumer.
- Opciones de despliegue: vLLM con `vllm[audio]>=0.27.1` y la revision `vllm-0.27.1-20260830`; runtime FunASR para timestamps por token, diarizacion de hablantes y servicios de streaming.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. No hay datos de benchmarks ni de otros modelos ASR en la model card que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El empaquetado vLLM omite la cabeza CTC (84 tensores `ctc_decoder.` y 2 tensores `ctc.`), por lo que no ofrece timestamps por token; para ello hay que usar el ejemplo nativo de FunASR.
- Solo se han validado vLLM 0.27.1, PyTorch 2.13.0, Transformers 5.15.0 y dos aceleradores (H100 80 GB y L20Z); otras versiones de vLLM, aceleradores, cuantizaciones y la calidad en datasets mas amplios requieren validacion separada.
- La instalacion base de vLLM devolvio HTTP 400 en la subida de audio en L20Z hasta instalar el extra de audio; es necesario instalar `vllm[audio]`.
- El ejemplo de despliegue usa `--dtype float32` y `--enforce-eager`, lo que limita el rendimiento frente a configuraciones con cuantizacion o grafo capturado; no se documentan alternativas.
- La conversion de pesos debe ejecutarse en un entorno separado para no alterar la version de PyTorch del entorno de servicio.
- Idiomas limitados a chino, ingles y japones; no se documenta soporte para otros idiomas.
- No hay informacion sobre sesgos, riesgo de alucinacion en transcripcion o calidad en audio ruidoso.
- Licencia Apache 2.0 para el modelo; el software de terceros como vLLM queda sujeto a su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm
- Modelo base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Ejemplo nativo de timestamps: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512#read-token-timestamps
- Checkpoint oficial en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512/tree/ed5c98c5b042d340472622e03ae56e40ff752bb2
- Checkpoint oficial en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-2512
- Convertidor: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/convert_from_official.py
- Registro de procedencia: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/MODEL_PROVENANCE.json
- Empaquetado comunitario previo: https://huggingface.co/allendou/Fun-ASR-Nano-2512-vllm
- vLLM PR #33247: https://github.com/vllm-project/vllm/pull/33247
- vLLM PR #36108: https://github.com/vllm-project/vllm/pull/36108
- vLLM PR #44215: https://github.com/vllm-project/vllm/pull/44215
- Toolkit FunASR: https://github.com/modelscope/FunASR
- Licencia: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-vllm/blob/main/LICENSE
