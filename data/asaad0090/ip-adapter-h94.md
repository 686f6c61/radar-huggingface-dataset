# Asaad0090/IP-Adapter-h94

## Resumen

IP-Adapter es un adaptador ligero que dota a los modelos de difusion texto-a-imagen preentrenados (Stable Diffusion 1.5 y SDXL 1.0) de capacidad de prompt de imagen, es decir, permite condicionar la generacion a partir de una imagen de referencia ademas del prompt textual. Lo desarrolla Tencent AI Lab y se describe en el articulo arXiv:2308.06721. El repositorio `Asaad0090/IP-Adapter-h94` es una redistribucion de los pesos originales publicados por el autor `h94`, empaquetada en formato `safetensors` y compatible con la libreria `diffusers`.

La innovacion clave es la eficiencia: un IP-Adapter de solo 22M parametros logra un rendimiento comparable o superior a un modelo de prompt de imagen afinado completo, porque desacopla el codificador de imagen del UNet mediante un mecanismo de atencion cruzada desacoplada. Esto permite reutilizar el adaptador sobre distintos modelos personalizados derivados de la misma base y combinarlo con herramientas de generacion controlable (ControlNet, etc.).

Es relevante para desarrolladores que necesitan generacion de imagenes guiada por referencia visual (estilo, identidad, composicion) sin reentrenar el modelo base ni asumir el coste de un fine-tuning completo. El adaptador se carga encima del pipeline de difusion y no sustituye al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de atencion cruzada desacoplada sobre UNet de difusion (Stable Diffusion 1.5 / SDXL 1.0) |
| Parametros totales | 22M en el adaptador (mas el codificador de imagen: 632,08M para OpenCLIP-ViT-H-14; 1844,9M para OpenCLIP-ViT-bigG-14) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la resolucion de imagen depende del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

IP-Adapter introduce un modulo de atencion cruzada desacoplada que inyecta embeddings de imagen procedentes de un codificador CLIP (OpenCLIP-ViT-H-14 o OpenCLIP-ViT-bigG-14) en las capas del UNet del modelo de difusion. En lugar de fusionar texto e imagen en una unica secuencia de atencion, el adaptador mantiene dos flujos de atencion cruzada separados, uno para el texto y otro para la imagen, lo que preserva la capacidad de seguir el prompt textual y permite ponderar la influencia de la imagen de referencia.

Existen variantes segun el tipo de condicionamiento: las versiones `ip-adapter` usan el embedding global de imagen; las `ip-adapter-plus` usan embeddings de parches (patch embeddings), lo que acerca el resultado a la imagen de referencia; y las `ip-adapter-plus-face` usan recortes faciales como condicion, orientadas a preservar identidad. La variante `light` es mas compatible con el prompt de texto. Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por una imagen de referencia (prompt de imagen).
- Combinacion de prompt textual y prompt de imagen para generacion multimodal.
- Transferencia de estilo y composicion desde una imagen de referencia.
- Preservacion de identidad facial mediante las variantes `plus-face`.
- Compatibilidad con modelos personalizados afinados desde la misma base (SD 1.5 o SDXL 1.0).
- Integracion con herramientas de generacion controlable como ControlNet.
- Variantes para SD 1.5 (global, light, plus, plus-face) y SDXL 1.0 (global, vit-h, plus vit-h, plus-face vit-h).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes con referencia de estilo: cargar el adaptador sobre SDXL y usar una imagen de referencia para fijar la estetica (paleta, textura, iluminacion) manteniendo la composicion dictada por el prompt de texto.
- Consistencia de personajes en produccion de contenido: usar `ip-adapter-plus-face` para mantener el rostro de un personaje entre ilustraciones de una serie o comic, reduciendo el retrabajo manual.
- Prototipado de diseno grafico: generar variaciones de un producto o cartel a partir de una foto de referencia y un prompt textual, sin reentrenar el modelo base.
- Control de composicion en pipelines de difusion: combinar el adaptador con ControlNet para fijar estructura (pose, profundidad) y referencia visual simultaneamente en flujos de generacion controlable.
- Personalizacion sobre modelos comunitarios: reutilizar el adaptador sobre checkpoints afinados de SD 1.5 o SDXL, ya que el adaptador se generaliza a modelos derivados de la misma base.
- Generacion de imagenes en entornos con recursos limitados: al anadir solo 22M parametros al pipeline, el coste adicional de memoria y computo es bajo frente a un fine-tuning completo del modelo base.
- Investigacion en generacion multimodal: servir de base para experimentos que combinen condicionamiento textual y visual en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El adaptador anade 22M parametros al pipeline, pero el consumo dominante lo determina el modelo base (SD 1.5 o SDXL 1.0) y el codificador de imagen (632,08M o 1844,9M parametros).
- GPU recomendadas: no disponible en la informacion proporcionada; depende del modelo base. SDXL requiere mas VRAM que SD 1.5.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; depende del modelo base y de la cuantizacion aplicada al pipeline.
- Opciones de despliegue: libreria `diffusers` (formato nativo del repo). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a modelos de difusion.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros del adaptador | Base soportada | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IP-Adapter (este repo) | 22M | SD 1.5 y SDXL 1.0 | No disponible | Apache 2.0 | Hugging Face, diffusers |
| IP-Adapter original (h94/IP-Adapter) | 22M | SD 1.5 y SDXL 1.0 | No disponible | Apache 2.0 | Hugging Face, diffusers |
| T2I-Adapter | No disponible | SD 1.5 y SDXL | No disponible | No disponible | Hugging Face, diffusers |
| ControlNet | No disponible | SD 1.5 y SDXL | No disponible | No disponible | Hugging Face, diffusers |

La comparativa se limita a adaptadores de condicionamiento para difusion; los datos de T2I-Adapter y ControlNet no estan disponibles en la informacion proporcionada y no se han verificado en esta ficha.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere cargar un modelo base de difusion (SD 1.5 o SDXL 1.0) y un codificador de imagen CLIP.
- El repositorio es una redistribucion de terceros (`Asaad0090`) de los pesos originales de `h94`; conviene verificar la integridad y procedencia de los pesos antes de usarlos en produccion.
- La model card declara solo ingles como idioma; el prompt textual en otros idiomas puede degradar el resultado.
- Riesgo de sobreajuste a la imagen de referencia: las variantes `plus` y `plus-face` pueden reducir la fidelidad al prompt textual.
- Sesgos conocidos: no documentados en la informacion proporcionada; los sesgos del modelo base y del codificador CLIP se heredan.
- Riesgo de alucinacion visual: el adaptador puede generar contenido no presente en la referencia ni en el prompt; no hay garantia de fidelidad.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base y del codificador de imagen utilizados.
- No soporta texto largo ni razonamiento; no es adecuado para tareas de lenguaje natural.
- Los datos de entrenamiento y las metricas de calidad no estan disponibles, lo que dificulta la evaluacion previa al despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asaad0090/IP-Adapter-h94
- Repositorio original de pesos: https://huggingface.co/h94/IP-Adapter
- Pagina del proyecto: https://ip-adapter.github.io
- Articulo (arXiv): https://arxiv.org/abs/2308.06721
- Codigo: https://github.com/tencent-ailab/IP-Adapter
- Codificador de imagen OpenCLIP-ViT-H-14: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- Blog de OpenCLIP: https://laion.ai/blog/giant-openclip/
