# cocotofficial/Qwen3.5-4B-CoCoT-DPO-Step33

## Resumen

Qwen3.5-4B-CoCoT-DPO-Step33 es un checkpoint de cocotofficial derivado del modelo multimodal Qwen3.5-4B tras un ajuste de optimización de preferencias directas (DPO). El modelo está especializado en generación de escenas Three.js a partir de imágenes de referencia, pensadas para tareas de razonamiento visual y espacial. Hereda la base de su predecesor Qwen3.5-4B-CoCoT-SFT-final, sobre el que se aplicó una época completa de DPO de parámetros completos.

El modelo resuelve la tarea de reconstrucción de escenas 3D en JavaScript (Three.js) dado un conjunto ordenado de imágenes y una pregunta asociada, combinando capacidades de visión por computador con generación de código. Su relevancia estriba en que extiende el razonamiento espacial multimodal más allá de descripciones textuales, produciendo código ejecutable para reconstrucción escénica. El checkpoint se publicó el 29 de diciembre de 2026, cuenta con 5.174.964.736 parámetros almacenados en BF16 y un tamaño de repositorio de 10,4 GB. No se especifican en la información disponible ni la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5, pipeline image-text-to-text) |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (exportado en BF16; safetensors en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-CoCoT-SFT-final, un modelo multimodal transformer orientado al pipeline image-text-to-text. Sobre esa base se aplicó una época de DPO de parámetros completos (full-parameter direct preference optimization), con 33 actualizaciones de optimizador. La política entrenada y la referencia congelada arrancaron ambas desde el checkpoint SFT-final.

El conjunto de entrenamiento contiene 312 pares de preferencia correspondientes a 260 prompts de reconstrucción. El conjunto DPO original aporta 112 pares provenientes de 60 prompts, y Spatial200 aporta 200 pares procedentes de 200 prompts. Los pesos de cada par suman uno dentro de cada prompt. Cada época mezcla los 260 prompts y realiza 32 actualizaciones de 8 prompts más una actualización final de 4. Se emplea AdamW con tasa de aprendizaje 5e-7 y objetivo DPO con beta 0,1. Las preferencias supervisan la generación de escenas; algunas proceden de juicios automatizados y pueden contener errores. El pipeline conserva el preprocesado de imágenes del SFT original.

## Capacidades

- Generación de código Three.js para reconstrucción de escenas a partir de imágenes de referencia presentadas en orden.
- Razonamiento visual y espacial sobre escenas 2D/3D, incluyendo la relación entre componentes visuales y su representación en código.
- Procesamiento multimodal image-text-to-text (visión + lenguaje).
- Soporte de modo pensamiento (thinking) habilitado junto con un system prompt específico ("Coder system prompt").
- Generación de escenas que responden a una "downstream question" asociada a las imágenes.
- Conversación multimodal multi-turno con contexto visual (se infiere del pipeline y del formato de mensajes soportado por transformers; no se detalla en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning explícitas: no disponibles (no se describen en la información).
- Capacidades multilingües: no disponible.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Reconstrucción de escenas Three.js para prototipado visual: el modelo genera código Three.js a partir de un conjunto de imágenes de referencia, sirviendo como base para demos interactivas o maquetas 3D en el navegador.
- Evaluación de razonamiento espacial en pipelines de investigación: se puede usar como componente dentro de benchmarks de razonamiento visual-espacial, dado que el checkpoint proviene de una línea de trabajo denominada Spatial200 y CoCoT.
- Generación asistida de escenas para contenidos educativos 3D: a partir de fotografías de un experimento o estructura, el modelo produce una reconstrucción básica en Three.js que el usuario revisa y corrige.
- Extracción de estructura espacial para anotación: el código generado puede servir como anotación estructurada (posiciones, tipos de objeto, relaciones) para conjuntos de datos visuales, con revisión humana posterior.
- Prototipado rápido de escenas para entornos XR o web: el desarrollador pasa varias imágenes de una escena real y obtiene una aproximación ejecutable en Three.js para iterar sobre disposición y jerarquía de objetos.
- Integración en asistentes multimodales de dominio específico con salida estructurada en código: utilizable en flujos donde la salida esperada es un artefacto de código (Three.js) en lugar de una descripción textual, siguiendo el system prompt Coder y el formato de mensaje indicado.
- Investigación en DPO multimodal: el checkpoint sirve como referencia reproducible para estudiar el efecto del DPO en tareas de reconstrucción escénica, dado que la receta (beta, lr, actualizaciones) está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 10,4 GB solo para pesos (5,17 mil millones de parámetros × 2 bytes), más overhead de activaciones y memoria de KV. En la práctica, se necesitan del orden de 12-16 GB de VRAM para inferencia con contexto moderado, aunque la longitud de contexto no está documentada.
- Cuantización: no se documenta un formato cuantizado del checkpoint; el repo está en safetensors BF16. La cuantización a 8 bits o 4 bits reduciría la VRAM a aproximadamente 5-3 GB de pesos, pero es un procedimiento a realizar por el usuario y no está validado por el autor.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB como opciones holgadas para BF16. GPU consumer de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) podrían ser suficientes en BF16 con contexto reducido.
- GPU consumer de 8-12 GB: viable sólo tras cuantización, no suministrada oficialmente.
- Opciones de despliegue: la etiqueta library_name indica transformers; el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints del Hub. Otros motores (vLLM, TGI, llama.cpp, Ollama) no están documentados en la información disponible, y llama.cpp/GGUF requeriría conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cocotofficial/Qwen3.5-4B-CoCoT-DPO-Step33 | 5.174.964.736 | no disponible | Multimodal image-text-to-text + Three.js (DPO) | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| cocotofficial/Qwen3.5-4B-CoCoT-SFT-final | no disponible en la información | no disponible | Multimodal CoCoT (SFT) | no disponible en la información | Hugging Face (modelo base declarado) |
| Qwen3.5-4B (base general) | ~4B nominales | no disponible | LLM multimodal general | no disponible en la información | no disponible |
| Otros modelos de razonamiento espacial específicos (p. ej. para Three.js) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite construir una comparativa numérica fiable con alternativas concretas. Los dos modelos directamente emparentados son el SFT-final (base) y el propio Qwen3.5-4B, pero no se facilitan parámetros, contexto ni resultados de evaluación de ellos en la fuente.

## Limitaciones y advertencias

- Las preferencias usadas en DPO incluyen juicios automatizados que pueden contener errores, según la propia model card; esto puede sesgar el comportamiento del modelo en escenas similares a las del conjunto.
- Riesgo de alucinación: la model card advierte explícitamente de que las escenas generadas pueden omitir o inventar detalles.
- El código Three.js generado debe tratarse como no confiable; conviene aislar cualquier ejecución (sandbox, revisión humana) antes de integrarlo en producción.
- No se documenta la longitud de contexto soportada ni la distribución de idiomas; no se debe asumir comportamiento óptimo fuera de las condiciones de entrenamiento.
- Los resultados pueden variar según la configuración de evaluación (lo indica el autor); no existen benchmarks públicos reproducibles en la fuente.
- Requiere un system prompt específico ("Coder system prompt") y activar el modo pensamiento; fuera de ese formato de mensaje y preprocesado de imágenes, el rendimiento no está garantizado.
- Licencia Apache 2.0: uso comercial permitido en los términos estándar de la licencia. No obstante, la ausencia de documentación sobre procedencia de los datos de entrenamiento es una consideración a tener en cuenta en un despliegue en producción.
- Repositorio sin descargas ni likes en el momento de redactar la ficha; disponibilidad procedimental y soporte de la comunidad no verificables.
- El pipeline image-text-to-text requiere múltiples imágenes en un orden concreto; invertir el orden de las imágenes puede degradar el resultado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-DPO-Step33
- Modelo base (SFT-final): https://huggingface.co/cocotofficial/Qwen3.5-4B-CoCoT-SFT-final/tree/3aa02128f3248f37d288ca7d8c9bdc1c4d4346aa
- System prompt del autor ("system-prompt.txt"): referenciado dentro de la model card del repositorio (ruta relativa en la raíz del repo).
