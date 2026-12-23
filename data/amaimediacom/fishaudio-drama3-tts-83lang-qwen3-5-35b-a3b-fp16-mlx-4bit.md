# AMAImediacom/FishAudio-Drama3-TTS-83Lang-Qwen3.5-35B-A3B-FP16-MLX-4bit

## Resumen
FishAudio-Drama3-TTS-83Lang-Qwen3.5-35B-A3B-FP16-MLX-4bit es una conversion no oficial a MLX (formato nativo de Apple Silicon) del modelo Fish Audio Drama 3, un sistema de texto a voz (TTS) multilingue con soporte para 83 idiomas. La publica el usuario AMAImediacom como parte de su plataforma NOESIS de doblaje automatico multilingue, y deriva del repositorio oficial fishaudio/drama-3.

El paquete es una cuantizacion mixta en precision FP16 con grupos afines de 4 y 8 bits (group_size=64), pensada para ejecutarse en macOS sobre chips Apple M-series mediante MLX y Metal, sin necesidad de GGUF ni de una segunda copia del modelo. El nombre del repo sugiere una base Qwen3.5-35B-A3B (arquitectura MoE con unos 35.000 millones de parametros totales y unos 3.000 millones activos), aunque la model card no confirma explicitamente esos datos y se limita a indicar la arquitectura `FishOmniModel`.

Su relevancia es practica: permite inferencia local de un TTS de gran tamano y 83 idiomas en hardware Apple Silicon, con un tamano en disco de unos 21 GB repartidos en 17 shards de safetensors. No obstante, se trata de una conversion comunitaria sin validacion oficial de Fish Audio y con escasa documentacion tecnica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FishOmniModel (MoE segun el nombre del repo, no confirmado en la model card) |
| Parametros totales | No disponible (el nombre del repo indica 35B; sin confirmar) |
| Parametros activos | No disponible (el nombre del repo indica A3B; sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 4 bits (expertos MoE enrutados) y 8 bits (denso, torre, atencion y codebook), grupos afines de tamano 64, escalas y sesgos en FP16 |
| Idiomas soportados | 83 idiomas (segun el nombre del repo y la model card) |
| Licencia | No disponible (remite a LICENSE incluido y a la model card upstream) |
| Formato de pesos | Safetensors (17 shards: codec.safetensors y model-00001 a model-00016) |

## Arquitectura y entrenamiento
La model card identifica la arquitectura como `FishOmniModel` y describe el modelo como un sistema TTS de 83 idiomas con componentes de codec y alineador (menciona "speech/TTS/aligner architectures"). El nombre del repositorio apunta a una base Qwen3.5-35B-A3B, es decir, un transformer con mezcla de expertos (MoE) de unos 35.000 millones de parametros totales y unos 3.000 millones activos, pero la informacion proporcionada no detalla la configuracion de capas, dimensiones ni la composicion del dataset de entrenamiento.

En cuanto al proceso de conversion, los expertos enrutados se cuantizan a 4 bits con almacenamiento afine y desquantizacion al vuelo en MLX, mientras que las proyecciones densas, de torre, de atencion y los codebooks se mantienen en 8 bits con escalas y sesgos en FP16. Los encabezados de los safetensors muestran 1921 tensores en F16 y 458 en U32. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, y no se aportan datos sobre el numero de tokens de entrenamiento.

## Capacidades
- Sintesis de voz (texto a voz) multilingue en 83 idiomas.
- Generacion de audio a partir de texto con soporte de codec y alineador propios de FishOmniModel.
- Integracion con el pipeline de doblaje automatico multilingue NOESIS (DHCF-FNO) del autor.
- Ejecucion local en Apple Silicon mediante MLX y Metal.
- Uso de plantillas de chat (incluye chat_template.jinja) y tokenizador propio.
- No se documentan capacidades de vision, tool calling, agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso
- Doblaje automatico multilingue: el modelo se integra en la plataforma NOESIS del autor para generar pistas de voz en 83 idiomas a partir de guiones de texto, aprovechando el alineador y el codec incluidos.
- Sintesis de voz local en macOS: desarrolladores con Macs M-series pueden generar audio sin depender de APIs en la nube, con un paquete de unos 21 GB que cabe en memoria unificada de configuraciones de 32 GB o superiores.
- Prototipado de asistentes de voz: permite construir demos de lectura de texto o respuestas habladas en aplicaciones de escritorio para macOS con el runtime mlx_audio.
- Generacion de audiolibros y narracion: el soporte de 83 idiomas facilita la produccion de contenido narrado en varios idiomas desde un mismo pipeline.
- Investigacion en TTS y cuantizacion: sirve como referencia para estudiar el impacto de la cuantizacion mixta 4/8 bits en modelos MoE de audio sobre MLX.
- Evaluacion comparativa de runtimes: util para medir latencia y consumo de memoria de MLX frente a otras rutas de despliegue en tareas de sintesis de voz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el paquete ocupa unos 21 GB en disco (23,0 GB segun el tamano del repo en Hugging Face); se recomienda al menos 24-32 GB de memoria unificada para cargar los 17 shards y el codec con margen.
- GPU recomendadas: chips Apple Silicon M-series (la model card menciona M1 Max como referencia). No aplica a GPU NVIDIA o AMD porque el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con memoria unificada de 32 GB o mas; en configuraciones de 16 GB el margen es muy ajustado o insuficiente.
- Opciones de despliegue: MLX / Metal mediante mlx_lm, mlx_audio o el loader MLX correspondiente para arquitecturas de voz/TTS/alineador. No se requiere GGUF ni copia adicional del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| FishAudio-Drama3-TTS-83Lang-Qwen3.5-35B-A3B-FP16-MLX-4bit (esta ficha) | No disponible (nombre: 35B/A3B) | No disponible | 83 | No disponible | Safetensors MLX 4/8 bits |
| fishaudio/drama-3 (upstream) | No disponible | No disponible | 83 | Ver LICENSE upstream | Safetensors (block-FP8/bfloat16) |
| mlx-community/fish-audio-drama-3-bf16 | No disponible | No disponible | 83 | Ver LICENSE upstream | Safetensors MLX bfloat16 (67 GB) |

La diferencia principal frente al upstream y a la conversion bf16 de mlx-community es el tamano y la precision: esta version reduce el paquete a unos 21 GB mediante cuantizacion mixta 4/8 bits, frente a los 67 GB de la conversion bf16 sin cuantizar. No hay datos de rendimiento comparado disponibles.

## Limitaciones y advertencias
- Conversion no oficial: Fish Audio no ha publicado ni respaldado esta version; los derechos sobre los pesos y la arquitectura originales permanecen en los autores upstream.
- Licencia no disponible en la ficha de Hugging Face; es imprescindible revisar el archivo LICENSE incluido y la model card de fishaudio/drama-3 antes de cualquier uso comercial.
- Cuantizacion mixta: no es 4 bits en todos los pesos; los expertos MoE usan 4 bits y el resto 8 bits, lo que puede introducir degradacion de calidad no cuantificada.
- Exclusivo para Apple Silicon: no es ejecutable en GPU NVIDIA/AMD ni en CPU convencional mediante MLX.
- Documentacion tecnica escasa: no se publican datos de contexto, parametros confirmados, dataset de entrenamiento ni benchmarks.
- Riesgo de alucinacion y artefactos de audio no evaluado; no hay informes de calidad subjetiva (MOS) ni de sesgos por idioma.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.
- La model card incluye llamadas a donaciones y enlaces externos; no deben interpretarse como instrucciones tecnicas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/FishAudio-Drama3-TTS-83Lang-Qwen3.5-35B-A3B-FP16-MLX-4bit
- Repositorio upstream: https://huggingface.co/fishaudio/drama-3
- Revision upstream citada: https://huggingface.co/fishaudio/drama-3/tree/78e5ab79e49aa9a25abe8799eff2c4d73a1c3216
- Conversion bf16 de mlx-community: https://huggingface.co/mlx-community/fish-audio-drama-3-bf16
- Revision de la conversion bf16: https://huggingface.co/mlx-community/fish-audio-drama-3-bf16/tree/d947126c6a85861382a89ba54067b1af0a1cd6e2
- Runtime mlx-audio: https://github.com/Blaizzy/mlx-audio
- Web del autor: https://www.amaimedia.com
