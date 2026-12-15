# AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc

## Resumen

`AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc` es un checkpoint de investigacion de generacion de imagen a partir de texto (text-to-image) de 256x256 pixeles, desarrollado por AbstractPhil dentro de la biblioteca geometrica de difusion AbstractEyes/geofractal. Emplea una arquitectura `UnifiedFlowDiT` (Diffusion Transformer con rectified flow) de 12 capas, dimension 512 y 8 cabezas de atencion, con 91.274.276 parametros en total, acoplada a un VAE de FLUX.2-klein-4B y a un codificador de texto Qwen3.5-2B con un LoRA simbolico.

El modelo esta especializado en condicionamiento por "documento de escena" (scene document): un texto estructurado que describe la escena, con o sin cajas delimitadoras (BBox). Su relevancia radica en que introduce mecanismos de atencion hibrida (`Golden_HybridChordal`, con RoPE axial 2D de irracionales dorados y alternancia chordal/softmax) y atencion cruzada rotacional `FIND` en las capas impares, evaluados con ablaciones sistematicas sobre COCO 2017.

Se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso a fines de investigacion y no comerciales, ya que se entreno sobre imagenes de COCO 2017 (aproximadamente el 69 % de las cuales tienen licencias Creative Commons no comerciales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8 |
| Parametros totales | 91.274.276 (trunk); metadatos del Hub: 91.274.276 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por texto de Qwen3.5-2B; sin dato explicito) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 (archivos `*.py`) |
| Formato de pesos | safetensors (libreria `transformers`, `trust_remote_code=True`) |
| Resolucion de salida | 256x256 RGB (latente 32x32x32, parches 2x2 -> 256 tokens x 128-d) |
| VAE | `black-forest-labs/FLUX.2-klein-4B` (`subfolder="vae"`) |
| Codificador de texto | `Qwen/Qwen3.5-2B` + LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (`cond_dim=2048`) |
| Dataset de entrenamiento | `detection-datasets/coco` (COCO 2017) |
| Tamano del repositorio | 0,4 GB |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El trunk es un `UnifiedFlowDiT` de 12 capas con dimension 512 y 8 cabezas, que aplica RoPE axial 2D basado en irracionales dorados (`GoldenIrrational`) y alterna atencion chordal y softmax (`Golden_HybridChordal`). La atencion cruzada utiliza un mecanismo rotacional denominado `FIND` (Unit-Carrier Rotary `FIND` cross-attention) activado en las capas `[1, 3, 5, 7, 9, 11]`. La condicion textual proviene de Qwen3.5-2B con un LoRA simbolico (`cond_dim=2048`), y la decodificacion de latentes se realiza con el VAE de FLUX.2-klein-4B.

El entrenamiento emplea un optimizador AdamW con weight decay diferenciado (`wd=0.1` para transporte y readout, `wd=0.0` para normas, sesgos y compuertas), EMA parcial (`pHEMA`, g=8) y GEMM en `bf16` con logits de atencion estrictamente en `fp32`. El checkpoint se entreno sobre COCO 2017 en resolucion 256x256 y se evalua con muestreo midpoint de 25 pasos y `CFG=3.0`. El autor documenta ademas una propiedad de "zero-birth / toggle-off" con error maximo 0.0, es decir, que al desactivar el modulo de condicionamiento de escena la salida coincide exactamente con el trunk base congelado.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) a 256x256 RGB.
- Condicionamiento por "documento de escena" estructurado, con soporte de cajas delimitadoras (BBox) o sin ellas.
- Expansion de prompt sin imagen (`SPEC_T2I`, "picture-free prompt expansion").
- Atencion cruzada rotacional `FIND` activable/desactivable en capas impares para modular el anclaje al texto.
- Modo de abstencion KL (`kl-abstention`) y etiquetado `zero-born-specialist`.
- No dispone de capacidades de vision, audio, tool calling ni razonamiento multi-paso: es un modelo puramente generativo de imagen.
- Multilingue: no disponible (no se documentan idiomas soportados).

## Casos de uso

- Investigacion en arquitecturas de difusion: el checkpoint permite reproducir las ablaciones publicadas (`VISION_ON`, `SPEC_T2I`, `SCENE_OFF`, `FIND_ON`) para estudiar el efecto de la atencion hibrida chordal/softmax y de la atencion cruzada `FIND` sobre FID/KID/CLIP.
- Generacion condicionada por escena estructurada: uso de documentos de escena con cajas delimitadoras para generar imagenes 256x256 alineadas con la descripcion, aprovechando la mejora de `Paired Grounding` de 0,0507 (`SCENE_OFF`) a 0,0813 (`VISION_ON`).
- Prototipado rapido de pipelines text-to-image: al ser un modelo de 91 M de parametros con repo de 0,4 GB, sirve para iterar sobre prompts y configuraciones de CFG en entornos con recursos limitados antes de escalar a modelos mayores.
- Evaluacion comparativa de codificadores de texto: el autor compara el condicionamiento con Qwen3.5-2B frente a FLAN-T5, por lo que el checkpoint es util para estudios controlados de codificadores en difusion.
- Docencia y demostraciones academicas: su tamano reducido y la disponibilidad de `example_inference.py` facilitan su uso en cursos sobre diffusion transformers y rectified flow.
- Generacion de conjuntos sinteticos de investigacion: util para aumentar datos de entrenamiento o validacion en tareas de vision por computador no comerciales, siempre respetando la licencia CC BY-NC-SA 4.0.

## Benchmarks y rendimiento

Evaluacion medida por el autor con condicionamiento secundario "Lucia Scene Document", muestreo midpoint de 25 pasos y `CFG=3.0`:

| Condicion | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| `VISION_ON` (Lucia Scene Doc, 0 BBox) | 161,416 | 0,00984 | 22,091 | 0,0813 |
| `SPEC_T2I` (Picture-Free Prompt Expansion) | 170,511 | 0,01474 | 22,054 | 0,0718 |
| `SCENE_OFF` (trunk base congelado, scale=0.0) | 191,063 | 0,02681 | 19,291 | 0,0507 |
| Zero-Birth / Toggle-Off Max Err | 0,0 | — | — | — |

Comparaciones adicionales con `FIND_ON` y con FLAN-T5 emparejado:

| Condicion | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| `VISION_ON + FIND_ON` | 152,458 | 0,00798 | 23,092 | 0,0938 |
| `SPEC_T2I + FIND_ON` | 159,092 | 0,01192 | 22,738 | 0,0837 |
| `FLAN-T5 (0 BBox)` | 187,716 | 0,02359 | 19,969 | 0,0424 |
| `FLAN-T5 + FIND_ON` | 144,763 | 0,00557 | 23,298 | 0,1016 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje, sino de generacion de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 91.274.276 parametros en `bf16` el trunk ocupa aproximadamente 0,18 GB, a lo que hay que sumar el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B con LoRA.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer con al menos 8 GB de VRAM deberia poder cargar el conjunto completo en `bf16`.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 (8 GB) o superiores, aunque el autor no publica requisitos minimos.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificar; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son orientados a LLM, no a diffusion transformers).
- Latencia y throughput estimados: no disponible; el autor indica 25 pasos de muestreo midpoint con `CFG=3.0` como configuracion de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-flow-dit-coco256-lucia-2b-scene-doc` | 91,27 M (trunk) | 256x256, cond. Qwen3.5-2B | FID 161,4 (`VISION_ON`); 152,5 con `FIND_ON` | CC BY-NC-SA 4.0 | Hugging Face, `trust_remote_code` |
| `AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2` (modelo base) | no disponible | 256x256 | no disponible | no disponible | Hugging Face |
| `Qwen/Qwen3.5-2B` (codificador de texto) | ~2B | LLM de texto | no aplica (no genera imagen) | Apache 2.0 | Hugging Face |
| `black-forest-labs/FLUX.2-klein-4B` (VAE) | ~4B (modelo completo) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| FLAN-T5 (comparativa del autor) | no disponible | condicionamiento de texto | FID 187,7 sin `FIND_ON`; 144,8 con `FIND_ON` | no disponible | no disponible |

No se dispone de comparativas con modelos text-to-image de proposito general (por ejemplo, Stable Diffusion o FLUX) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohibido el uso comercial. El autor justifica la restriccion porque aproximadamente el 69 % de las fotos de COCO 2017 tienen licencias Creative Commons no comerciales.
- Entrenado exclusivamente sobre COCO 2017: el dominio de imagenes y anotaciones esta sesgado hacia las categorias y distribuciones de COCO, lo que limita la generalizacion fuera de ese dominio.
- Resolucion fija de 256x256: no se documenta soporte para resoluciones superiores.
- Riesgo de alucinacion visual y de desalineacion con el prompt, coherente con los valores de FID (152-191) y CLIP (19-23) reportados, propios de un checkpoint de investigacion y no de un modelo de produccion.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingue del condicionamiento.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor al cargar el modelo.
- Sesgos conocidos: no disponibles de forma explicita, aunque hereda los sesgos de COCO y de los modelos base Qwen3.5-2B y FLUX.2-klein-4B.
- Las imagenes de COCO estan sujetas a los Terminos de Uso de Flickr; las anotaciones son CC BY 4.0.
- Es un checkpoint de investigacion ("research checkpoint") con 66 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc
- Modelo base v1.2: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA simbolico: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Repositorio de la biblioteca: https://github.com/AbstractEyes/geofractal
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` (incluido en el repositorio del modelo)
