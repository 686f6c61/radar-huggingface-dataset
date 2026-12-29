# FlagRelease/Magi-2-BF16-hygon-FlagOS

## Resumen

Magi-2 (MAGI-2) es un modelo fundacional de generacion conjunta de audio y video desarrollado por Sand.ai (三呆科技), publicado el 29 de diciembre de 2026. El modelo genera video y audio sincronizado a partir de prompts de texto, y permite ademas condicionar la generacion con el primer fotograma, o con imagenes, videos y audio como referencias. La version publicada es un modelo base de 482.000 millones de parametros totales con unos 27.000 millones activados por token, lo que lo situa en la categoria de modelos dispersos de gran escala.

La relevancia de esta ficha concreta es que se trata de la adaptacion de FlagOS-Hygon, realizada por la comunidad FlagOS ZhongZhi (众智), que porta los pesos en BF16 a aceleradores Hygon DCU. La model card indica que el trabajo de FlagOS cubre siete fabricantes de chips (T-Head, NVIDIA, MetaX, Hygon, Huawei Ascend, Moore Threads y Kunlunxin) sobre pesos BF16, y que en dos nodos con 16 GPU NVIDIA H100 la version optimizada por FlagOS redujo un 21,5 % el tiempo mediano (P50) de generacion de un video de 10 segundos en 720p con audio. Tras 16 pasos de denoising, el modelo produce video en 540p o 720p junto con audio estereo a 44,1 kHz.

Esta ficha describe el repositorio FlagRelease/Magi-2-BF16-hygon-FlagOS, que el 29 de diciembre de 2026 registraba 0 descargas y 0 likes. El repositorio ocupa 965,1 GB y contiene pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion conjunta audio-video con columna vertebral DiT (transformer de difusion) y componente MoE; el text encoder asociado es Qwen/Qwen3.5-27B y los decodificadores incluyen VAE de video (Wan2.2-TI2V-5B), EAR_VAE de audio a 44 kHz y TurboVAED |
| Parametros totales | 482.259.460.480 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 27.000 millones por token (segun la model card oficial, no verificado de forma independiente) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan otros formatos cuantizados en la informacion disponible |
| Idiomas soportados | Zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (indice model.safetensors.index.json) mas ficheros adicionales solicitados por el pipeline: audio_latent_stats.safetensors, Wan2.2_VAE.pth, ear_vae_44k.pyt, tokenizer.json y config.json |

## Arquitectura y entrenamiento

MAGI-2 es un modelo de difusion multimodal que modela conjuntamente las modalidades de video y audio en lugar de encadenar dos modelos independientes. El grueso de parametros corresponde a un transformer de difusion (DiT) con mezcla de expertos (MoE), con 482.000 millones de parametros totales y unos 27.000 millones activos por token, segun la model card oficial. El pipeline completo de inferencia combina ese DiT con un text encoder (Qwen3.5-27B), un VAE de video (Wan2.2-TI2V-5B, fichero Wan2.2_VAE.pth), un VAE de audio a 44 kHz (EAR_VAE, earlab) y un TurboVAED alternativo.

El proceso de generacion emplea 16 pasos de denoising para producir video en 540p o 720p con audio estereo a 44,1 kHz. La adaptacion FlagOS-Hygon soporta una configuracion de 8 ranks en un host con Ulysses SP8 y MoE EP8, comunicacion RCCL (compatible con NCCL) y FlagCX deshabilitado en este preset. El entorno del contenedor documentado incluye DTK 26.04 (compatible con ROCm 6.4.0), PyTorch 2.10.0, LightX2V 0.5.0 con lightx2v-plugin-fl 0.1.0 y parches de MAGI-2, FlagGems 5.5.0.dev1 y FlagTree 0.7.1a1. Como referencia comparativa, la model card cita ejecuciones en dos nodos con 16 GPU NVIDIA H100 para medir la mejora del 21,5 % en latencia mediana.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto en resoluciones 540p y 720p, con 16 pasos de denoising.
- Generacion de audio estereo sincronizado a 44,1 kHz junto con el video, en una sola pasada de difusion.
- Condicionamiento por primer fotograma: permite fijar la imagen inicial del video generado.
- Condicionamiento multimodal de referencia: acepta imagenes, videos y audio como entradas de referencia, ademas del prompt de texto.
- Generacion de clips de al menos 10 segundos (dato de la evaluacion de latencia en 720p).
- Inferencia en pesos BF16 sobre aceleradores Hygon DCU, con soporte documentado de siete fabricantes de chips en el ecosistema FlagOS.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: chino e ingles como idiomas declarados.
- Capacidades de vision-lenguaje clasicas (VQA, OCR) o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de clips publicitarios cortos con banda sonora: un productor introduce un prompt de texto en chino o ingles y obtiene un video de 10 segundos en 720p con audio estereo ya sincronizado, sin necesidad de un pipeline separado de video y audio.
- Prototipado rapido de escenas para cine o animacion: fijando el primer fotograma con un concepto dibujado o renderizado, el modelo completa el movimiento y el sonido de la escena, lo que permite explorar variantes creativas antes de producir en alta calidad.
- Enriquecimiento de archivos audiovisuales existentes: al admitir imagenes, videos y audio como referencias, puede emplearse para extender o reestilizar metraje y audio ya disponibles.
- Generacion de material para formacion y simulacion: escenas con audio que ilustran procedimientos, situaciones de riesgo o montajes industriales, aprovechando la coherencia audio-video en una sola generacion.
- Creacion de contenido para redes sociales en mercados chino e ingles: el soporte nativo de ambos idiomas permite generar piezas localizadas sin traducir el prompt a una tercera lengua intermedia.
- Despliegue sobre infraestructura no NVIDIA: la adaptacion FlagOS-Hygon ejecuta el modelo en 8 Hygon DCU BW1101 (gfx938) de un solo host, lo que ofrece una via de despliegue en centros de datos con aceleradores Hygon en lugar de H100.
- Investigacion en modelos de difusion multimodal: la disponibilidad de pesos BF16, codigo de inferencia y un contenedor reproducible con versiones fijadas (LightX2V 0.5.0, FlagGems 5.5.0, DTK 26.04) facilita la reproduccion de experimentos sobre modelos MoE de difusion de gran escala.

## Benchmarks y rendimiento

| Metrica | Magi-2-Nvidia-Origin | Magi-2-Hygon-FlagOS |
|---|---|---|
| vbench++ (subconjunto de 30 entradas) | 87,77 | 87,86 |

La model card reporta ademas una mejora del 21,5 % en el tiempo mediano (P50) de generacion de video de 10 segundos en 720p con audio, medido en dos nodos con 16 GPU NVIDIA H100, para la version optimizada por FlagOS. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de texto en la informacion disponible, dado que el modelo es de generacion audiovisual.

## Requisitos de hardware

- VRAM/HBM: la guia de despliegue indica que el host de referencia dispone de 8 Hygon DCU BW1101 (gfx938) con 143,98 GiB (147.440 MiB) de HBM cada uno, lo que supone unos 1.151 GiB de HBM agregada. El checkpoint del transformer ocupa por si solo unos 965 GB.
- Memoria del host: se recomiendan unos 110,6 GiB por rank (aproximadamente 885 GiB en 8 ranks) para pesos DiT residentes en CPU y transmitidos por streaming, mas una reserva de 176 GiB para el text encoder, VAE, buffers fijados y sobrecarga del sistema operativo.
- Almacenamiento: el repositorio de pesos ocupa 965,1 GB; se debe prever espacio adicional para el modelo base, TurboVAED, text encoder Qwen3.5-27B, VAE de Wan2.2-TI2V-5B y EAR_VAE.
- GPU de referencia empleada en la medicion comparativa: dos nodos con 16 GPU NVIDIA H100.
- Encaje en GPU de consumo: no disponible; por el tamanio del checkpoint (965 GB) no es viable en una GPU de consumo individual.
- Entorno de ejecucion documentado: contenedor Docker con Ubuntu 22.04.5 LTS, DTK 26.04 (compatible con ROCm 6.4.0), CPython 3.10.12, PyTorch 2.10.0, Transformers 5.19.0, Diffusers 0.37.0, Tokenizers 0.23.3, LightX2V 0.5.0 y lightx2v-plugin-fl 0.1.0.
- Frameworks de inferencia: LightX2V 0.5.0 con parches de MAGI-2; el contenedor publica tambien versiones de vLLM 0.32.0 y SGLang 0.5.15 con integracion FlagGems. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Paralelismo: 8 ranks en un host con Ulysses SP8 y MoE EP8, comunicacion RCCL; FlagCX deshabilitado en el preset.
- Latencia y throughput: la model card solo reporta una reduccion del 21,5 % en la latencia mediana P50 para un clip de 10 segundos en 720p con audio, sin valores absolutos de latencia ni de throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 (esta ficha: FlagRelease/Magi-2-BF16-hygon-FlagOS) | 482.259.460.480 totales, ~27.000 millones activos | No disponible | Difusion audio-video conjunta, MoE | Apache 2.0 | Pesos BF16 safetensors en Hugging Face/ModelScope, contenedor Harbor FlagOS-Hygon |
| Wan2.2-TI2V-5B | 5.000 millones (aproximado, segun el nombre del checkpoint) | No disponible | Difusion de video (proveedor del VAE en el pipeline de MAGI-2) | No disponible en la informacion proporcionada | Checkpoint Wan2.2_VAE.pth usado como dependencia de MAGI-2 |
| Qwen3.5-27B | 27.000 millones (aproximado, segun el nombre del checkpoint) | No disponible | Modelo de lenguaje (text encoder del pipeline de MAGI-2) | No disponible en la informacion proporcionada | Disponible en Hugging Face (Qwen/Qwen3.5-27B) |

No se dispone en la informacion proporcionada de alternativas directas de generacion conjunta de audio y video a escala comparable que puedan contrastarse en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo genera audio y video a partir de texto; no es un modelo de lenguaje generalista y no hay datos de rendimiento en tareas de razonamiento, codigo o matematicas.
- El despliegue requiere infraestructura muy pesada: 965 GB de checkpoint, 8 aceleradores Hygon DCU BW1101 con 143,98 GiB de HBM cada uno y cerca de 885 GiB de memoria de host mas 176 GiB de reserva. No es desplegable en estaciones de trabajo convencionales.
- La model card no detalla datos de entrenamiento, composicion del dataset, ni etapas de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos y riesgos de contenido.
- Solo se declarana chino e ingles como idiomas soportados; el comportamiento en otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero se deben revisar las licencias y condiciones de acceso de los checkpoints adicionales del pipeline (Qwen/Qwen3.5-27B, Wan2.2-TI2V-5B, EAR_VAE y TurboVAED), cuyas condiciones no se detallan en la informacion proporcionada.
- El benchmark publicado (vbench++ sobre un subconjunto de 30 entradas) es de tamanio reducido y no permite extrapolar calidad general; la diferencia entre ambas versiones (87,77 frente a 87,86) es marginal.
- El repositorio registraba 0 descargas y 0 likes en el momento de la consulta (29 de diciembre de 2026), por lo que no hay evidencia comunitaria de robustez en produccion.
- En el preset Hygon, FlagCX esta deshabilitado y la comunicacion usa RCCL; cualquier cambio de topologia o de numero de ranks puede requerir reconfiguracion no documentada.
- La model card advierte de que la extraccion de pesos se hace desde ModelScope con el nombre FlagRelease/Magi-2-BF16-zhenwu-FlagOS, distinto del identificador de este repositorio en Hugging Face (FlagRelease/Magi-2-BF16-hygon-FlagOS); conviene verificar que los pesos descargados corresponden a la variante Hygon antes de desplegar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlagRelease/Magi-2-BF16-hygon-FlagOS
- Modelo base en Hugging Face: https://huggingface.co/sand-ai/MAGI-2
- TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- Text encoder Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- VAE de video Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- EAR_VAE: https://huggingface.co/earlab/EAR_VAE
- Imagen de contenedor FlagOS-Hygon: harbor.baai.ac.cn/flagrelease-public/magi2-hygon001-gems5.5.0-tree0.7.1-cxnone-plugin0.0.0-gemsvllm0.3.0-vllm0.32.0-sglang0.5.15-sglangflnone-gemssglangnone-lightx2v0.5.0-lightx2vfl0.1.0-cp310-pt210-dtk2604-x64-6.4.0-v1.7.0c:202612291514
- Descarga desde ModelScope: modelscope download --model FlagRelease/Magi-2-BF16-zhenwu-FlagOS (identificador citado en la model card)
- No se han proporcionado en la busqueda web enlaces adicionales relevantes (papers, blogs o demos) sobre MAGI-2.
