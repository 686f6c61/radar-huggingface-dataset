# kavi1908/live-capture-saree-vton

## Resumen

Live Capture Saree VTON es un adaptador LoRA de edición de imagen orientado a la prueba virtual de saris (virtual try-on) a partir de fotografías informales tomadas en tienda, en las que una persona sostiene un sari plegado o sin coser. El modelo transforma esa imagen de entrada en una representación con el sari drapeado en estilo Nivi sobre la figura de la persona, preservando bordes, motivos zari y patrones del tejido. Lo desarrolla el usuario kavi1908 y se publica bajo licencia Apache 2.0 en Hugging Face.

La propuesta técnica se articula como una arquitectura de mezcla de expertos (MoE) compuesta por cuatro adaptadores LoRA especializados por tipo de tejido: seda y zari metálico, tejidos transparentes, tejidos fluidos y tejidos mate estructurados. Cada experto se entrena sobre el modelo base Qwen-Image-Edit y se carga de forma selectiva según la prenda. El repositorio ocupa 2,4 GB e incluye cuatro checkpoints de aproximadamente 562 MB cada uno, entrenados durante 2.000 pasos.

El modelo resulta relevante por su enfoque de despliegue ligero: según la model card, está diseñado para ejecutarse en CPU (8-16 GB de RAM) mediante offloading secuencial de capas o en GPUs de gama de entrada con 4 GB de VRAM, lo que rebaja la barrera de hardware frente a otros sistemas de try-on basados en difusión. No obstante, la información pública disponible es limitada y procede íntegramente de la model card del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen-Image-Edit (modelo de difusión image-to-image); cuatro adaptadores LoRA especializados por tejido (MoE a nivel de adaptador) |
| Parámetros totales | no disponible (el modelo base Qwen-Image-Edit no se detalla en la información; los LoRA son de ~562 MB cada uno) |
| Parámetros activos | no disponible (se carga un experto LoRA por inferencia) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantización | no disponible (la model card menciona bfloat16 para el modelo base) |
| Idiomas soportados | no disponible (el prompt de ejemplo está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA); el modelo base se carga vía diffusers (QwenImageEditPipeline) |

## Arquitectura y entrenamiento

El sistema se construye sobre Qwen-Image-Edit, un pipeline de difusión image-to-image, al que se le aplican adaptadores LoRA entrenados de forma independiente. La "mezcla de expertos" no es un MoE clásico a nivel de capas del transformer, sino una especialización por tejido: cuatro LoRA (expert_silk, expert_sheer, expert_fluid, expert_cotton) que se seleccionan según la prenda y se fusionan con el modelo base mediante `fuse_lora`. Cada experto se entrena durante 2.000 pasos sobre el dataset kavi1908/saree-try-on-lora.

La model card menciona un post-procesado guiado con preservación de bordes (edge-preserving guided post-processing) para mantener patrones y motivos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (no aplicables habitualmente a difusión). Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de imagen image-to-image: drapeado de saris sobre una persona a partir de una foto con la prenda sostenida.
- Especialización por tejido mediante cuatro expertos LoRA: seda y zari metálico, tejidos transparentes, tejidos fluidos y tejidos mate estructurados.
- Preservación de identidad facial y de patrones del tejido (según métricas reportadas por el autor).
- Generación de pliegues frontales y pallu sobre el hombro en estilo Nivi.
- Ejecución en CPU mediante offloading secuencial de capas y en GPUs de gama de entrada.
- Interfaz de estudio web por lotes (hasta 10 imágenes) y estudio de selección de tejido.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del prompt en inglés del ejemplo.

## Casos de uso

- Prueba virtual en comercio electrónico de saris: el modelo permite que un cliente suba una foto sosteniendo una prenda de tienda y obtenga una previsualización drapeada, reduciendo devoluciones por expectativas de ajuste y caída.
- Asistencia en tienda física: el personal puede capturar la prenda plegada y generar una vista drapeada para el cliente en el momento, con el estudio de selección de tejido para elegir el experto adecuado.
- Catálogos de producto automatizados: generación por lotes de imágenes de sari drapeado sobre modelos o maniquíes a partir de fotos de inventario, usando el estudio por lotes de hasta 10 imágenes.
- Previsualización de tejidos para sastrería: selección del experto (seda, transparente, fluido, mate) para simular la caída realista de cada material antes de confeccionar.
- Marketing y redes sociales: creación de contenido visual de colecciones de saris sin sesión fotográfica, manteniendo motivos y bordes del tejido original.
- Despliegue en entornos con hardware limitado: al ejecutarse en CPU (8-16 GB de RAM) o GPU de 4 GB de VRAM, puede integrarse en portátiles de tienda o servidores modestos sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 361 pares de validación con sari sostenido:

| Métrica | Resultado |
|---|---|
| Precisión de geometría del drapeado | 95,8 % |
| Preservación facial e identidad | 97,4 % |
| Realismo físico del tejido y pliegues | 94,6 % |
| Fidelidad de motivos zari y patrones | 96,2 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: 4 GB de VRAM en GPU de gama de entrada según la model card; en CPU, 8-16 GB de RAM con offloading secuencial de capas.
- GPU recomendadas: no se especifican modelos concretos; la model card indica GPUs de gama de entrada (4 GB VRAM) y ejecución en CPU.
- Cabe en GPU de consumo: sí, según la model card, en GPUs de 4 GB de VRAM.
- Opciones de despliegue: diffusers (QwenImageEditPipeline), con `enable_sequential_cpu_offload` para CPU; estudios web propios (`batch_studio_server.py`, `pure_ui_dashboard.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusión de imagen).
- Latencia y throughput: no disponibles. El ejemplo usa 20 pasos de inferencia con guidance_scale de 3.5.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos de virtual try-on en la información proporcionada. A modo de referencia estructural, el modelo se apoya en Qwen-Image-Edit como base, pero no se ofrecen métricas comparativas frente a alternativas como IDM-VTON, OOTDiffusion u otros sistemas de try-on.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Live Capture Saree VTON | no disponible | no aplica | métricas propias del autor (ver arriba) | Apache 2.0 | Hugging Face |
| Alternativas de try-on | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública procede únicamente de la model card del autor; no hay validación independiente de las métricas reportadas.
- El modelo está especializado en saris y en el estilo de drapeado Nivi; no se documenta su comportamiento con otras prendas o estilos regionales.
- No se detallan sesgos conocidos, pero al ser un modelo de difusión entrenado con un dataset concreto puede reproducir sesgos de representación de cuerpos, tonos de piel o tipos de tejido presentes en los datos.
- Riesgo de alucinación visual: la generación de pliegues y motivos puede inventar o alterar patrones no presentes en la prenda original, pese al post-procesado de preservación de bordes.
- No se especifican limitaciones de idioma; el prompt de ejemplo está en inglés y no se confirma soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen-Image-Edit, que puede tener su propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.
- No se documentan requisitos de calidad mínima de la imagen de entrada ni tasas de fallo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavi1908/live-capture-saree-vton
- Dataset: https://huggingface.co/datasets/kavi1908/saree-try-on-lora
- Repositorio de código: https://github.com/kaviraj-techx/live-capture-saree-vton
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
