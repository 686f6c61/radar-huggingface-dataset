# AbstractPowered/lucia-diffusion-chicken-run-768

## Resumen

Lucia Diffusion Chicken-Run 768 (v1.1 Base) es un modelo de difusion de tipo transformer (DiT) para generacion de texto a imagen, desarrollado por AbstractPowered. Se trata de un modelo de 711 millones de parametros con arquitectura UnifiedFlowDiT de 24 capas, entrenado desde inicializacion aleatoria con rectified flow sobre latentes FLUX.2 de 32 canales, e integra embeddings de texto de Qwen3.5-2B junto con representaciones SceneDoc y una columna vertebral de geometria 3D interna (con correlacion RGB-a-3D de r = 0,9496).

Su relevancia radica en que es un modelo fundacional compacto (~1,42 GB en bf16) que combina generacion de imagen con conciencia 3D, enrutamiento causal de objetos a blobs (SceneBlobBridge) y soporte de edicion de escena en su variante companion. El modelo se distribuye bajo licencia CC BY-NC-SA 4.0 (solo uso no comercial), tras una reclasificacion desde Apache-2.0 motivada por una auditoria de procedencia de datos de entrenamiento (OmniEdit/Flickr2K con linaje LAION-5B y OpenImages V6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (diffusion transformer, rectified flow), 24 capas |
| Parametros totales | 711.329.305 (~711M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | No disponible (pesos en bf16, ~1,42 GB) |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC-SA 4.0 (pesos, no comercial); codigo Apache-2.0 |
| Formato de pesos | safetensors |
| Resoluciones de generacion | 768x768, 896x640, 640x896, 960x576, 576x960 |
| Latentes | FLUX.2 de 32 canales (black-forest-labs/FLUX.2-klein-4B) |
| Text encoder | Qwen/Qwen3.5-2B + embeddings Lucia 2B / SceneDoc |
| Tamano del repo | 2,9 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura UnifiedFlowDiT (diffusion transformer) de 24 capas entrenada con rectified flow sobre latentes de 32 canales de FLUX.2-klein-4B. El entrenamiento se realizo desde inicializacion aleatoria en una progresion integrada de resoluciones: 256px, 512px, 768px v1.0 y 768px v1.1, sin uso de LoRA, constituyendo un modelo fundacional unico. Integra embeddings de texto de Qwen3.5-2B con representaciones Lucia 2B y SceneDoc (5 facetas), undertones espaciales CoreImprint3D, enrutamiento causal objeto-a-blob mediante SceneBlobBridge y una columna vertebral de geometria 3D interna ciega (r_raw = 0,9496; r_detrend = 0,9445).

Los datos de entrenamiento provienen de cuatro conjuntos enlazados: train-lucia-diffusion-chicken-run-256, 512 y 768, mas lucia-9b-synth-scene-pretrain. La etapa 768 v1.0 contiene 103.448 filas, de las cuales 28.044 (27,1%) proceden de OmniEdit-Filtered-1.2M y Flickr2K, con linaje LAION-5B, OpenImages V6 y fotos de Flickr. El modelo incluye un anchor_pack con 720 anclas estratificadas (Stage-1-4 + 24-Arquetipos, 9 ejes de estilo y claymation) y helpers para fine-tuning (OPLoRA, NP-LoRA, DCO, L_vel_anchor, L_3D_lock, WiSE-FT). No se indica uso de RLHF o DPO.

## Capacidades

- Generacion de texto a imagen en multiples aspect ratios a 768px (768x768, 896x640, 640x896, 960x576, 576x960).
- Conciencia 3D: columna vertebral de geometria 3D interna con correlacion RGB-a-3D r = 0,9496.
- Enrutamiento causal objeto-a-blob (SceneBlobBridge) con selectividad 5,22x en intercambio de 3 blobs.
- Representaciones SceneDoc de 5 facetas para escenas.
- Estilo claymation y control de "looseness" para recuperacion de formas (recuperacion limpia con looseness >= 0,70).
- Integracion via AutoModel de transformers con trust_remote_code=True.
- Variante companion de edicion de escena en contexto con control de camara 3D 5D (lucia-diffusion-chicken-run-768-edit).
- Fine-tuning soportado mediante OPLoRA, NP-LoRA y DCO.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni audio.

## Casos de uso

- Generacion de ilustraciones para proyectos de investigacion: el modelo produce imagenes 768px en varios aspect ratios con un footprint compacto (~1,42 GB bf16), adecuado para entornos de investigacion con recursos limitados y uso no comercial.
- Prototipado de escenas con coherencia 3D: gracias a su columna vertebral de geometria 3D interna (r = 0,9496), permite generar imagenes donde la consistencia espacial de objetos es relevante, como composiciones de escena o fondos con perspectiva.
- Experimentacion con estilos claymation y tactiles: el anchor pack de 24 arquetipos y 9 ejes de estilo permite explorar estilos de arcilla y medios impresos, aunque el autor advierte que los medios tactiles nicho son mas suaves que en modelos dedicados.
- Investigacion en enrutamiento objeto-a-blob: SceneBlobBridge con selectividad 5,22x sirve para estudiar control composicional de objetos en modelos de difusion.
- Fine-tuning academico con OPLoRA/NP-LoRA/DCO: los helpers incluidos (preserve_helpers.py) permiten adaptar el modelo a dominios especificos manteniendo anclas de preservacion.
- Edicion de escena en contexto: mediante la variante companion -edit, se pueden realizar ediciones de escena con control de camara 3D 5D, util para flujos de postproduccion no comercial.
- Validacion de pipelines de difusion: el modelo sirve como banco de pruebas para rectified flow, latentes FLUX.2 y arquitecturas DiT compactas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible. Los unicos datos cuantitativos reportados por el autor son metricas internas:

| Metrica | Valor |
|---|---|
| Correlacion RGB-a-3D (r_raw) | 0,9496 |
| Correlacion RGB-a-3D (r_detrend) | 0,9445 |
| Selectividad de intercambio de 3 blobs (SceneBlobBridge) | 5,22x |
| Recuperacion de looseness | Limpia con l >= 0,70 |

No se proporcionan comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,42 GB en bf16 solo para pesos; con el text encoder Qwen3.5-2B y overhead de inferencia, se estima un rango de 4-8 GB en funcion de la resolucion y el batch.
- GPU recomendadas: no especificadas por el autor; por tamano, cabe en GPUs consumer como RTX 3060 12GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, dado el tamano compacto de 711M parametros (~1,42 GB bf16).
- Opciones de despliegue: transformers AutoModel con trust_remote_code=True (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo opera sobre latentes de FLUX.2-klein-4B y usa Qwen3.5-2B como text encoder, pero no se ofrecen metricas comparativas con otros modelos de difusion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lucia Diffusion Chicken-Run 768 | 711M | No disponible | CC BY-NC-SA 4.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no comercial: los pesos estan bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial; solo el codigo Python asociado es Apache-2.0.
- Procedencia de datos: el 27,1% de las filas de la etapa 768 v1.0 (28.044 de 103.448) proceden de OmniEdit-Filtered-1.2M y Flickr2K, con linaje LAION-5B, OpenImages V6 y fotos de Flickr, lo que motivo la reclasificacion de licencia.
- No escalado nativamente a 1024x1024.
- Sesgo de retratos adultos sinteticos: el autor reconoce un sesgo hacia retratos adultos sinteticos antes de una futura expansion con fotos reales.
- Estilos claymation y medios tactiles/impresos nicho mas suaves que en modelos dedicados con entrenamiento de estilo 9 ejes Wave-5.
- Riesgo de quimeras: forzar prompts semanticamente incompatibles sobre siluetas 3D rigidas con looseness = 0,0 produce quimeras; se recomienda looseness >= 0,70.
- Riesgo de alucinacion visual: no documentado explicitamente, pero inherente a modelos generativos de difusion.
- Idiomas soportados: no disponibles; el text encoder Qwen3.5-2B sugiere soporte multilingue, pero no se confirma.
- Modelo distribuido "as-is" sin garantias de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768
- Variante de edicion: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768-edit
- Dataset train-256: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-256
- Dataset train-512: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-512
- Dataset train-768: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-768
- Dataset pretrain: https://huggingface.co/datasets/AbstractPowered/lucia-9b-synth-scene-pretrain
- Paper citado (OmniEdit): https://arxiv.org/html/2411.07199v2
- Documentacion interna referenciada: GETTING_STARTED.md, TRAINING.md, example_inference.py (en el repositorio de Hugging Face)
