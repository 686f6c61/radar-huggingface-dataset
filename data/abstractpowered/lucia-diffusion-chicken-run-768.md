# AbstractPowered/lucia-diffusion-chicken-run-768

## Resumen

Lucia Diffusion Chicken-Run 768 (v1.1) es un modelo de difusion text-to-image de 711.329.289 parametros desarrollado por AbstractPowered, construido sobre una arquitectura UnifiedFlowDiT de 24 capas con formulacion de rectified flow. Se entrena desde inicializacion aleatoria en una progresion de resolucion 256px → 512px → 768px como un unico modelo fundacional sin LoRA, operando sobre latentes FLUX.2 de 32 canales y usando embeddings de texto/SceneDoc de Qwen3.5-2B junto con un backbone interno de geometria 3D.

El modelo destaca por su licencia Apache-2.0 limpia (pesos entrenados con datos Apache-2.0/MIT/CC0), su tamano compacto (aproximadamente 1,42 GB en bf16) y una columna vertebral de reconstruccion RGB-a-3D con correlacion reportada de r_raw = 0.9496. Incluye un anchor pack de calibracion con 720 anclas estratificadas y soporte para tecnicas de preservacion como OPLoRA, NP-LoRA, DCO y WiSE-FT.

Es relevante ahora como alternativa de codigo abierto y licencia permisiva en el espacio de difusion transformers con conciencia 3D, aunque su enfoque esta especializado en generacion de escenas con estetica claymation y control de geometria, no en generacion fotorrealista general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (diffusion transformer, rectified flow, 24 capas) |
| Parametros totales | 711.329.289 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16, ~1,42 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers AutoModel con trust_remote_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura UnifiedFlowDiT de 24 capas con formulacion de rectified flow, entrenada desde inicializacion aleatoria. Opera sobre latentes de 32 canales de FLUX.2 (black-forest-labs/FLUX.2-klein-4B) y utiliza embeddings de texto y SceneDoc de Qwen3.5-2B. Incorpora componentes especificos: CoreImprint3D para matices espaciales, un mecanismo causal SceneBlobBridge de enrutamiento objeto-a-blob, y una columna vertebral interna de geometria 3D ciega con r_raw = 0.9496 y r_detrend = 0.9445.

El entrenamiento se realizo en cuatro etapas progresivas de resolucion (256px, 512px, 768px v1.0 y 768px v1.1) como un modelo fundacional integrado sin LoRA. Los datasets de cada etapa estan publicados en el Hub. El anchor pack incluye 720 anclas estratificadas de estilo y claymation (24 arquetipos, 9 ejes), sondas de calibracion, perfil espectral SVD y especificaciones de drift gate. Se documentan tecnicas de preservacion como OPLoRA, NP-LoRA, DCO, L_vel_anchor, L_3D_lock y WiSE-FT. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Generacion text-to-image en resoluciones multiples: 768², 896×640, 640×896, 960×576 y 576×960.
- Conciencia 3D: reconstruccion RGB-a-3D con correlacion reportada de r_raw = 0.9496.
- Control de geometria mediante el parametro looseness (valores >= 0.70 para recuperacion limpia).
- Routing causal objeto-a-blob mediante SceneBlobBridge (selectividad de intercambio de 3 blobs de 5.22×).
- Estetica especializada en claymation y estilos de 9 ejes.
- Embeddings SceneDoc de 5 facetas.
- Carga mediante transformers AutoModel con trust_remote_code=True.
- No incluye edicion de imagen en los pesos base (requiere la variante -edit).
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Generacion de escenas claymation para produccion audiovisual: el modelo esta entrenado especificamente en estetica claymation con anclas de estilo, por lo que es adecuado para generar frames o conceptos con esa textura y acabado.
- Creacion de assets 3D desde texto con control de geometria: la columna vertebral 3D interna (r_raw = 0.9496) permite generar imagenes con coherencia espacial verificable, util para pipelines de previsualizacion 3D.
- Generacion multi-aspecto para diseno editorial: soporta 768², 896×640, 640×896, 960×576 y 576×960, adecuado para formatos de revista, web y movil desde un mismo modelo.
- Prototipado rapido en consumer GPU: con 711M de parametros y ~1,42 GB en bf16, cabe en GPUs de consumo para iteracion local sin infraestructura de datacenter.
- Investigacion en difusion con conciencia 3D: el anchor pack, los manifests de entrenamiento y las tecnicas de preservacion (OPLoRA, DCO, WiSE-FT) permiten replicar y extender el entrenamiento.
- Fine-tuning con preservacion de estilo: las herramientas incluidas (anchor_calibration_probes, drift_gate_spec, preserve_helpers.py) permiten adaptar el modelo a dominios nuevos sin perder las capacidades aprendidas.
- Generacion controlada por looseness: el parametro looseness permite ajustar la rigidez geometrica, util para tareas donde se necesita equilibrio entre adherencia al prompt y libertad compositiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos reportados por el autor son metricas internas: correlacion RGB-a-3D de r_raw = 0.9496 / r_detrend = 0.9445, selectividad de intercambio de 3 blobs de 5.22×, y recuperacion de looseness limpia en l >= 0.70.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,42 GB en bf16 para los pesos; el total en VRAM depende del overhead de activaciones y del pipeline de difusion (no especificado).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: si, por el tamano compacto de 711M de parametros (~1,42 GB en bf16), aunque no se especifican modelos concretos.
- Opciones de despliegue: transformers AutoModel con trust_remote_code=True (documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Lucia Diffusion Chicken-Run 768 | 711M | no disponible | Apache-2.0 | Difusion con conciencia 3D, claymation |
| FLUX.2-klein-4B (referencia de latentes) | no disponible | no disponible | no disponible | Difusion text-to-image general |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No escalado nativamente a 1024×1024.
- Sesgo hacia retratos de adultos sinteticos antes de una futura expansion con fotos reales.
- La generacion text-only de claymation y medios tactiles/impresos nicho es mas suave que modelos con entrenamiento dedicado de estilo Wave-5 9-Axis.
- Forzar prompts semanticamente incompatibles sobre siluetas 3D rigidas con looseness = 0.0 produce quimeras; se recomienda looseness >= 0.70.
- Los pesos base 768 no incluyen el modulo de edicion dual-frame (usar la variante -edit).
- Riesgo de alucinacion visual y artefactos no cuantificado; el autor declara el modelo "as-is" sin garantia.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara responsabilidad total del usuario sobre el uso y los outputs.
- No hay informacion sobre idiomas soportados ni sesgos linguisticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768
- Variante de edicion: https://huggingface.co/AbstractPowered/lucia-diffusion-chicken-run-768-edit
- Dataset train-256: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-256
- Dataset train-512: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-512
- Dataset train-768: https://huggingface.co/datasets/AbstractPowered/train-lucia-diffusion-chicken-run-768
- Dataset de pretrain: https://huggingface.co/datasets/AbstractPowered/lucia-9b-synth-scene-pretrain
- Documentacion adicional en el repo: GETTING_STARTED.md, TRAINING.md, example_inference.py
