# faceless33/cranslate-models

## Resumen

El repositorio `faceless33/cranslate-models` no es un modelo de IA unico, sino un espejo ("mirror") de ficheros GGUF y fuentes tipograficas CJK distribuidos originalmente por el proyecto Cranslate, una aplicacion de traduccion y reconocimiento automatico del habla. El autor del repositorio (faceless33) se limita a replicar de forma byte a byte los artefactos publicados en los releases de GitHub de `samoylenkodmitry/cranslate-models`, de modo que cada fichero conserva su licencia upstream original. La licencia global del repo se declara como `mixed-per-file` (otra), precisamente porque conviven modelos con Apache 2.0, CC BY 4.0 y SIL OFL 1.1.

El contenido agrupa cinco artefactos ejecutables y dos fuentes: un modelo de traduccion de 2B (Index-Translate-2B, en cuantizacion Q4_K_M con vocabulario reordenado por script), dos modelos ASR (thewhisper-large-v3-turbo en Q8_0 y typhoon-asr-realtime en Q8_0), un modelo adicional Rumble-2-Flash en Q8_0, y las fuentes Noto Sans CJK SC en formato variable y en peso Medium comprimido con zstd para Wear OS. El dato de "1.942.653.248 parametros" que reporta Hugging Face no corresponde a un unico modelo, sino a la suma agregada de los ficheros safetensors/GGUF del repo.

Es relevante ahora porque sirve como fallback de descarga para usuarios de Cranslate cuando el origen principal no esta disponible, y porque ejemplifica un patron de distribucion de modelos donde conviven licencias heterogeneas por fichero. No se trata de un modelo entrenado por el autor del mirror, sino de una copia de artefactos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (mezcla de modelos transformer de traduccion y ASR en formato GGUF) |
| Parametros totales | 1.942.653.248 (suma agregada de los ficheros del repo; no corresponde a un modelo unico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (Index-Translate-2B), Q8_0 (thewhisper, rumble-2-flash, typhoon-asr) |
| Idiomas soportados | No disponibles (los modelos upstream cubren traduccion multilingue y ASR; el mirror no lo detalla) |
| Licencia | Mixta por fichero: Apache 2.0, CC BY 4.0, SIL OFL 1.1 (global: `other` / `mixed-per-file`) |
| Formato de pesos | GGUF; fuentes TTF y TTF.zst |

Desglose por fichero:

| Fichero | Origen upstream | Modificacion | Licencia | Bytes |
|---|---|---|---|---|
| `Index-Translate-2B-Q4_K_M-scripts.gguf` | IndexTeam/Index-Translate-2B-GGUF | Vocabulario reordenado por script (`scripts/reorder_vocab.py`) | Apache 2.0 | 1.312.164.416 |
| `thewhisper-large-v3-turbo-Q8_0.gguf` | TheStageAI/thewhisper-large-v3-turbo | Conversion a GGUF con chunk dinamico (Q8_0) | CC BY 4.0 | 886.385.344 |
| `rumble-2-flash-Q8_0.gguf` | Reson8/Rumble-2-Flash | Conversion a GGUF (Q8_0) | Apache 2.0 | 557.330.144 |
| `typhoon-asr-realtime-Q8_0.gguf` | typhoon-ai/typhoon-asr-realtime | Conversion a GGUF (Q8_0) | CC BY 4.0 | 136.802.048 |
| `NotoSansCJKsc-VF.ttf` | notofonts/noto-cjk | Ninguna | SIL OFL 1.1 | 36.144.788 |
| `NotoSansCJKsc-Medium.ttf.zst` | notofonts/noto-cjk | Instancia Medium unica, comprimida con zstd para Wear OS | SIL OFL 1.1 | 9.382.327 |

## Arquitectura y entrenamiento

No disponible. El mirror no entrena ningun modelo ni documenta la arquitectura de los artefactos que replica; solo indica la procedencia y las modificaciones aplicadas (reordenacion de vocabulario en Index-Translate-2B y conversion a GGUF con chunk dinamico en thewhisper). Para conocer arquitectura, datos de entrenamiento y tecnicas de alineacion (RLHF/DPO) hay que consultar las model cards upstream enlazadas en la tabla anterior. La unica innovacion tecnica documentada en este repo es operativa, no de entrenamiento: el reordenamiento del vocabulario por script en Index-Translate-2B para mejorar la tokenizacion en Cranslate, y la conversion a chunk dinamico de thewhisper para el pipeline de ASR de la aplicacion.

## Capacidades

- Traduccion automatica multilingue mediante Index-Translate-2B (2B parametros, Q4_K_M), con vocabulario reordenado por script para favorecer la compresion de tokens en idiomas no latinos.
- Reconocimiento automatico del habla (ASR) con thewhisper-large-v3-turbo, variante turbo del modelo Whisper de OpenAI convertida a GGUF Q8_0 con chunk dinamico.
- ASR en tiempo real con typhoon-asr-realtime (Q8_0), orientado a transcripcion de baja latencia.
- Modelo adicional Rumble-2-Flash (Q8_0) cuyo proposito concreto no se detalla en la informacion disponible.
- Renderizado de caracteres CJK (chino, japones, coreano) mediante las fuentes Noto Sans CJK SC, incluida una instancia comprimida para Wear OS.
- Tag `endpoints_compatible` y `conversational` en el repo, lo que sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Traduccion integrada en la aplicacion Cranslate: el fichero Index-Translate-2B-Q4_K_M-scripts.gguf esta pensado para cargarse directamente en Cranslate y traducir texto entre idiomas, con el vocabulario reordenado por script para reducir el coste de tokenizacion en idiomas CJK y otros alfabetos no latinos.
- Transcripcion de audio de alta calidad: thewhisper-large-v3-turbo en Q8_0 permite transcribir reuniones, entrevistas o notas de voz con una perdida de precision minima respecto al modelo original en fp16, a un coste de 886 MB en disco.
- Subtitulado en tiempo real: typhoon-asr-realtime (136 MB en Q8_0) esta disenado para transcripcion de baja latencia, adecuado para subtitulos en directo o asistentes de voz embebidos.
- Fallback de descarga para usuarios de Cranslate: el proposito declarado del repo es servir de espejo byte a byte cuando el origen principal (releases de GitHub) no esta accesible, garantizando integridad mediante SHA-256.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q4_K_M y Q8_0 permiten ejecutar los modelos en CPU o GPUs de gama media sin necesidad de VRAM elevada.
- Renderizado multilingue en Wear OS: la fuente NotoSansCJKsc-Medium.ttf.zst (9,3 MB comprimida) permite mostrar caracteres CJK en relojes inteligentes con almacenamiento reducido.
- Verificacion de integridad en pipelines de distribucion: los hashes SHA-256 documentados por fichero permiten validar descargas en sistemas de empaquetado o CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia por tamano de fichero, Index-Translate-2B en Q4_K_M ocupa 1,31 GB, thewhisper-large-v3-turbo en Q8_0 ocupa 886 MB, rumble-2-flash en Q8_0 ocupa 557 MB y typhoon-asr-realtime en Q8_0 ocupa 137 MB.
- GPU recomendadas: no disponibles. Por tamano, caben en GPUs consumer con 4-8 GB de VRAM; los modelos ASR pequenos pueden ejecutarse incluso en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM para los modelos ASR y 2 GB para el traductor de 2B en Q4_K_M (estimacion por tamano de fichero, no confirmada por el autor).
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, koboldcpp). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. Para thewhisper y typhoon-asr se requiere un runtime con soporte de audio (por ejemplo, llama.cpp con soporte de audio o el binario especifico de Cranslate).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Index-Translate-2B (via mirror) | 2B | No disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face (este repo y upstream) |
| thewhisper-large-v3-turbo (via mirror) | No disponible (derivado de Whisper large-v3-turbo) | No disponible | CC BY 4.0 | GGUF Q8_0 | Hugging Face (este repo y upstream) |
| typhoon-asr-realtime (via mirror) | No disponible | No disponible | CC BY 4.0 | GGUF Q8_0 | Hugging Face (este repo y upstream) |
| rumble-2-flash (via mirror) | No disponible | No disponible | Apache 2.0 | GGUF Q8_0 | Hugging Face (este repo y upstream) |

No se dispone de datos de rendimiento comparativo entre estos modelos y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por su autor: es un espejo de artefactos de terceros. Cualquier garantia de calidad, sesgos o comportamiento depende de los modelos upstream.
- La licencia es mixta por fichero (`mixed-per-file`): antes de uso comercial hay que verificar la licencia de cada artefacto concreto (Apache 2.0, CC BY 4.0 o SIL OFL 1.1). No se puede asumir una licencia unica para todo el repo.
- El dato de parametros totales (1.942.653.248) es una suma agregada de los ficheros, no los parametros de un modelo individual; usarlo como referencia de tamano de un solo modelo induce a error.
- No se documentan idiomas soportados, longitud de contexto ni composicion de los datasets de entrenamiento en este repo.
- Riesgo de alucinacion: inherente a los modelos de traduccion y ASR upstream; no cuantificado en la informacion disponible.
- El mirror puede quedar desactualizado respecto a los releases originales de GitHub; los hashes SHA-256 permiten detectar divergencias, pero no se garantiza su actualizacion.
- Las fuentes Noto Sans CJK SC tienen licencia SIL OFL 1.1, que impone condiciones de atribucion y redistribucion; no confundir con la licencia de los modelos.
- No se dispone de informacion sobre sesgos conocidos, limitaciones de contexto o caveats de produccion especificos de estos artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/faceless33/cranslate-models
- Releases originales de Cranslate models: https://github.com/samoylenkodmitry/cranslate-models/releases
- Aplicacion Cranslate: https://github.com/samoylenkodmitry/cranslate
- Index-Translate-2B-GGUF (upstream): https://huggingface.co/IndexTeam/Index-Translate-2B-GGUF
- thewhisper-large-v3-turbo (upstream): https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Rumble-2-Flash (upstream): https://huggingface.co/Reson8/Rumble-2-Flash
- typhoon-asr-realtime (upstream): https://huggingface.co/typhoon-ai/typhoon-asr-realtime
- Noto CJK (fuentes): https://github.com/notofonts/noto-cjk
