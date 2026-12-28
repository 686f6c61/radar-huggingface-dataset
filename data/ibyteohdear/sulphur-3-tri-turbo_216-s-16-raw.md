# ibyteohdear/Sulphur-3-tri-turbo_216-S-16-raw

## Resumen

Sulphur-3-tri-turbo_216-S-16-raw es un modelo de difusion para generacion de video a partir de texto, imagen y audio, distribuido en formato Diffusers por el usuario ibyteohdear. Se trata de un fine-tuning del modelo MiniMax-H3 en su variante podada (`multimodalart/MiniMax-H3-Pruned`), con unos 20.111 millones de parametros en los pesos completos y un repositorio de 80,5 GB, lo que indica pesos en precision completa (fp16/bf16) sin cuantizacion adicional en el propio repo.

El pipeline declarado es image-to-video, y las etiquetas del repositorio anaden text-to-video, audio-video y la integracion de un codificador de texto multimodal Qwen3-VL (en distintas variantes segun configuracion en el codigo de ejemplo: 8B, 4B o 32B en NF4). El modelo esta marcado como no apto para todos los publicos (`not-for-all-audiences`) y su licencia no esta declarada, lo que condiciona cualquier uso comercial.

Su relevancia practica es limitada fuera de entornos de experimentacion: el autor no publica documentacion tecnica detallada, no hay benchmarks y la model card se limita practicamente a un script de inferencia. Para un desarrollador que evalue modelos, la ficha debe entenderse como un registro de un derivado experimental con requisitos de hardware elevados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion multimodal (pipeline MiniMax-H3 modular en Diffusers); codificador de texto Qwen3-VL, VAE de video y VAE de audio |
| Parametros totales | 20.111.462.920 (segundos los metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en el repo; el script de ejemplo menciona Int8WeightOnlyConfig y Float8WeightOnlyConfig de torchao para el codificador de texto, y una variante del codificador Qwen3-VL 32B en NF4 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio en formato Diffusers) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de los pipelines modulares de Diffusers para MiniMax-H3: una etapa de codificacion de texto con Qwen3-VL, preparacion de latentes y layout, un bloque de denoising con VAE especifico de video (`AutoencoderKLMiniMaxH3`) y un VAE de audio (`AutoencoderKLMiniMaxH3Audio`), mas pasos de decodificacion y exportacion de video. Este diseno permite generar video condicionado por texto, imagen inicial y pista de audio.

Al tratarse de un fine-tuning de `multimodalart/MiniMax-H3-Pruned`, hereda la arquitectura del modelo base pero no se publica informacion sobre el conjunto de datos, el numero de tokens de entrenamiento, el tipo de ajuste (LoRA fusionada, full fine-tune, destilacion de pasos) ni si hubo etapas de RLHF o DPO. Los sufijos del nombre (`tri-turbo`, `216`, `S-16`, `raw`) sugieren, respectivamente, un esquema de destilacion hacia pocos pasos, una resolucion o duracion de referencia y una variante sin refinado, pero no hay documentacion que lo confirme. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de video a partir de texto (text-to-video) y a partir de imagen (image-to-video), segun las etiquetas y el pipeline declarado.
- Generacion conjunta de audio y video (etiqueta audio-video), con VAE de audio dedicado en el pipeline.
- Condicionamiento textual mediante Qwen3-VL en configuracion abliterated, lo que permite prompts descriptivos largos y potencialmente entrada de imagen como referencia.
- Flujo de trabajo en Gradio y Hugging Face Spaces habilitado en el script de ejemplo, con gestion de sesiones y logs.
- Posibilidad de cuantizar el codificador de texto a int8 o fp8 con torchao para reducir huella de VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Prototipado de clips cortos para redes sociales: el modelo permite generar tomas breves a partir de una imagen fija y un prompt textual, util para equipos que quieren validar conceptos visuales antes de producir con un modelo mayor.
- Creacion de fondos y b-roll en postproduccion: al condicionar por imagen inicial y audio, se pueden generar planos de refuerzo que encajen con una pista y una paleta ya definidas.
- Generacion de video con banda sonora integrada: el VAE de audio permite obtener pistas sincronizadas con el video en una sola pasada, evitando la composicion manual en tareas de maquetacion.
- Investigacion sobre destilacion de modelos de difusion: el sufijo turbo y la base podada lo convierten en un caso de estudio para analizar el compromiso entre pasos de muestreo y calidad.
- Entornos de demostracion en Spaces: el script incluye deteccion de `SPACES_ZERO_GPU` y gestion de sesiones, orientado a demos publicas con GPU compartida.
- Benchmarking interno de pipelines Diffusers modulares: sirve para probar extensiones del ecosistema Diffusers para MiniMax-H3 antes de integrarlas en produccion.
- Estudio de consumo de memoria en inferencia multimodal: con 20,1B de parametros y un codificador de texto de hasta 32B en NF4, es un escenario util para medir gestion de VRAM y segmentacion de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos completos suman unos 20.111 millones de parametros; en fp16/bf16 equivalen a unos 40 GB solo para el modelo de difusion, a los que se anaden los VAE de video y audio y el codificador Qwen3-VL (hasta 32B en NF4, varios GB adicionales).
- Entorno de produccion: se requiere al menos una GPU con 80 GB (A100 o H100) para ejecucion holgada en precision completa; con cuantizacion int8/fp8 del codificador de texto y gestion de memoria por segmentos se puede intentar en GPUs de 48 GB (A6000/L40S).
- GPU de consumo: no cabe en RTX 4090 (24 GB) sin cuantizacion agresiva de todos los componentes, y no hay evidencia en la model card de que se haya probado.
- Despliegue: el script usa Diffusers con bloques modulares (`MinimaxH3*Step`), `torchao` para cuantizacion y Gradio; no hay indicacion de soporte con vLLM, llama.cpp ni Ollama, que no aplican a un pipeline de difusion de video.
- Latencia y throughput: no disponibles; el codigo define un `miniters=1` en barras de progreso con `mininterval=0.5`, util solo para monitorizar, no para estimar rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-tri-turbo_216-S-16-raw | 20,1B | No disponible | Sin benchmarks | No disponible | Hugging Face (Diffusers) |
| multimodalart/MiniMax-H3-Pruned (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MiniMax-H3 (original) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Codificador Qwen3-VL-8B/4B/32B | 4B / 8B / 32B | No disponible | Publicado por Alibaba para Qwen3-VL | No verificada en esta ficha | Hugging Face |

El único modelo directamente comparable en el repositorio es el base `multimodalart/MiniMax-H3-Pruned`, del que este modelo es un fine-tune; no se detallan diferencias de calidad entre ambos.

## Limitaciones y advertencias

- Licencia no declarada: sin terminos explicitos no se puede asumir permiso para uso comercial ni redistribucion.
- Contenido marcado como `not-for-all-audiences`: el modelo puede generar material sensible y no es adecuado para productos sin filtrado y revision.
- Riesgo de alucinacion visual y artefactos propios de la difusion de video, que se agrava con destilacion turbo (pocas pasos) y con pesos base podados.
- Repositorio de 80,5 GB: la descarga y el almacenamiento en disco son un cuello de botella relevante.
- Falta de documentacion sobre datos de entrenamiento, sesgos, idiomas y evaluacion, lo que impide auditar su comportamiento.
- El script de la model card descarga un fork propio de Diffusers (`ibyteohdear/diffusers`) y un codificador Qwen3-VL abliterated: introduce dependencias y riesgos de seguridad no verificados.
- Dependencia de frameworks en evolucion rapida (Diffusers modular pipelines, torchao), lo que complica la reproducion a medio plazo.
- No hay soporte declarado para contextos largos ni para idiomas distintos del ingles en prompts.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-tri-turbo_216-S-16-raw
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Fork de Diffusers usado por el autor (mencionado en el script): https://huggingface.co/ibyteohdear/diffusers
- Codificador Qwen3-VL 32B NF4 (mencionado en el script): https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Codificador alternativo Qwen3-VL 8B abliterated: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador alternativo Qwen3-VL 4B abliterated: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
- Documentacion de Diffusers: https://huggingface.co/docs/diffusers
