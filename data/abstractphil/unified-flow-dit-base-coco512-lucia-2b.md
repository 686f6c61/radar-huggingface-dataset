# AbstractPhil/unified-flow-dit-base-coco512-lucia-2b

## Resumen

`unified-flow-dit-base-coco512-lucia-2b` es un checkpoint de investigacion de generacion de imagenes reales desarrollado por AbstractPhil (AbstractEyes) dentro de la libreria de difusion geometrica geofractal. Se trata de un Diffusion Transformer (DiT) con flujo rectificado que combina un tronco propio de 16 capas con un VAE de FLUX.2-klein-4B y un codificador de texto Qwen3.5-2B con un LoRA especifico para expansion de prompts. El modelo esta empaquetado con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`.

El problema que aborda es el control fino de la generacion text-to-image mediante condicionamiento geometrico: incorpora atencion cruzada rotatoria "Unit-Carrier Rotary FIND" en capas alternas y un esquema de atencion hibrido que alterna entre atencion chordal y softmax (`Golden_HybridChordal`). El checkpoint esta entrenado sobre COCO 2017 y genera imagenes de 256x256 pixeles (pese al sufijo "512" del nombre, la configuracion documentada corresponde a 256x256 RGB).

Con 271.239.348 parametros totales en el tronco y un tamano de repositorio de 1,1 GB, es un modelo de escala media orientado a investigacion, no a produccion. Su relevancia actual reside en la experimentacion con mecanismos de control espacial (BBox) mediante rotaciones de fase en la atencion, un area activa de investigacion en difusion controlable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con flujo rectificado); 16 capas, d=768, h=12; RoPE axial 2D GoldenIrrational; atencion alterna [chordal, softmax]; cross-attention rotatoria FIND en capas [1,3,5,7,9,11,13,15] |
| Parametros totales | 271.239.348 (tronco); 271.239.332 segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto via Qwen3.5-2B, `cond_dim=2048`; latentes 256 tokens x 128-d) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con logits de atencion en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

El tronco es un Diffusion Transformer de 16 capas con dimension 768 y 12 cabezas de atencion, que procesa latentes del VAE de FLUX.2-klein-4B (latente 32x32x32, parches 2x2 que producen 256 tokens de 128 dimensiones). La innovacion principal es el esquema de atencion hibrido `Golden_HybridChordal`: alterna capas con atencion chordal y capas con softmax estandar. Ademas, incorpora RoPE axial 2D basado en proporciones irracionales (GoldenIrrational) y una atencion cruzada rotatoria "Unit-Carrier Rotary FIND" en las capas impares, que permite controlar la posicion de objetos mediante fases de rotacion derivadas de bounding boxes.

El condicionamiento de texto proviene de Qwen3.5-2B con un LoRA (`qwen3.5-2b-think-symbolic-image`) que proyecta a `cond_dim=2048`. El entrenamiento usa el dataset COCO 2017 y un optimizador Scoped Matrix AdamW con weight decay diferenciado (0,1 para transporte/readout, 0,0 para normas/sesgos/puertas), EMA `pHEMA (g=8)` y GEMMs en bf16 con logits de atencion estrictamente en fp32. El muestreo documentado es Midpoint de 25 pasos con CFG=3.0. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de COCO 2017.

## Capacidades

- Generacion de imagenes text-to-image a 256x256 pixeles mediante flujo rectificado.
- Condicionamiento por documento de escena ("Lucia Scene Doc") con o sin bounding boxes.
- Expansion de prompts sin imagen de referencia (`SPEC_T2I`).
- Control espacial de objetos mediante fases de rotacion en la atencion FIND (BBox control).
- Capacidad de "abstencion" mediante KL (`kl-abstention`) y especialista "zero-born" con error nulo al desactivar el toggle.
- Modo vision condicionado por documento de escena (`VISION_ON`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso de agentes.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en difusion controlable: el modelo permite estudiar como las fases de rotacion en la atencion cruzada (FIND) afectan al grounding espacial de objetos, comparando condiciones `FIND_ON`, `FIND_OFF` y `WRONG_PHASE` con metricas objetivas de MSE de velocidad y CLIP de grounding.
- Generacion de imagenes sinteticas para aumento de datos: al estar entrenado sobre COCO 2017, puede generar imagenes de escenas con objetos comunes para ampliar datasets de deteccion, aunque con FID elevado (~168-171) que limita su realismo.
- Experimentacion con atencion hibrida chordal/softmax: util como banco de pruebas para comparar mecanismos de atencion alternativos frente a softmax puro en tareas de generacion.
- Validacion de esquemas de EMA y optimizacion: el checkpoint documenta configuraciones de `pHEMA` y Scoped Matrix AdamW que pueden reproducirse o compararse en estudios de entrenamiento.
- Prototipado de condicionamiento por documento de escena: permite evaluar la diferencia entre condicionamiento visual (`VISION_ON`) y expansion de prompt (`SPEC_T2I`) en terminos de FID, KID y CLIP.
- Docencia y divulgacion: como ejemplo reproducible de DiT con flujo rectificado, VAE externo y codificador de texto con LoRA, cargable via `AutoModel` con `trust_remote_code=True`.

## Benchmarks y rendimiento

Evaluacion medida sobre condicionamiento por documento de escena Lucia (muestreo Midpoint de 25 pasos, CFG=3.0):

| Condicion | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON (0 BBox) | 169,117 | 0,00174 | 22,241 | 0,1184 |
| SPEC_T2I (0 Img, 0 BBox) | 170,937 | 0,00118 | 22,119 | 0,1166 |
| SCENE_OFF (tronco congelado, scale=0.0) | 171,47 | 1e-05 | 22,106 | 0,1162 |
| VISION_ON + FIND_ON | 168,1 | 0,00117 | 22,651 | 0,1352 |
| SPEC_T2I + FIND_ON | 168,037 | 0,00115 | 22,626 | 0,1345 |
| FLAN-T5 (0 BBox) | no disponible | no disponible | no disponible | no disponible |
| FLAN-T5 + FIND_ON | no disponible | no disponible | no disponible | no disponible |

Control causal de BBox con Unit-Carrier Rotary FIND (fotos reales multi-objeto):

| Condicion | Velocity MSE ↓ | BBox CLIP Grounding ↑ |
|---|---:|---:|
| FIND_ON (fases BBox emparejadas) | 0,91106 | 0,1549 |
| FIND_OFF (control fallido) | 0,91356 | 0,126 |
| WRONG_PHASE (control fallido) | 0,91409 | 0,1334 |

Error maximo de zero-birth / toggle-off: 0,0 / 0,0.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco tiene ~271 M de parametros (~0,54 GB en bf16, ~1,1 GB en fp32), pero hay que sumar el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B con LoRA; no se dispone de una cifra oficial de VRAM total.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del tronco, una GPU consumer moderna (RTX 3090/4090, 24 GB) deberia ser suficiente para el tronco, pero el VAE y el text encoder anaden requisitos no cuantificados.
- Cabe en GPU consumer: probablemente si, dado el tamano del tronco, aunque no confirmado para el pipeline completo.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; decodificacion via `AutoencoderKLFlux2`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| unified-flow-dit-base-coco512-lucia-2b | 271 M (tronco) | 256x256, latentes 256 tokens | Apache 2.0 | Hugging Face |
| FLUX.2-klein-4B (VAE y base referenciado) | 4 B (aproximado, segun nombre) | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (codificador de texto) | 2 B (aproximado, segun nombre) | no disponible | Apache 2.0 | Hugging Face |
| FLAN-T5 (comparacion en model card) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos con otros DiT de la misma escala en la informacion proporcionada.

## Limitaciones y advertencias

- FID elevado (168-171) en todas las condiciones evaluadas, lo que indica baja fidelidad visual frente a modelos de generacion de imagen de referencia.
- Resolucion limitada a 256x256 pixeles pese al sufijo "512" del nombre del checkpoint.
- Entrenado exclusivamente sobre COCO 2017, lo que restringe la diversidad de escenas y puede introducir sesgos del dataset (composicion de objetos, sesgos demograficos y geograficos de COCO).
- Riesgo de alucinacion visual: al ser un modelo de difusion, puede generar objetos inexistentes o mal posicionados, especialmente con condicionamiento de texto sin imagen.
- Idiomas soportados no documentados; el comportamiento multilingue del codificador Qwen3.5-2B no se ha evaluado en esta ficha.
- Checkpoint de investigacion: no se documenta robustez en produccion, latencia ni throughput.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; revisar el codigo antes de desplegar.
- Licencia Apache 2.0 en pesos y codigo, pero las imagenes de COCO 2017 estan sujetas a los terminos de Flickr; verificar el uso comercial de datos derivados.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que sugiere ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco512-lucia-2b
- Modelo base (checkpoint previo): https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco256-lucia-2b
- Codificador de texto base: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Repositorio de la libreria: https://github.com/AbstractEyes/geofractal
- Script de inferencia: https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco512-lucia-2b/blob/main/example_inference.py
- Licencia: https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco512-lucia-2b/blob/main/LICENSE
