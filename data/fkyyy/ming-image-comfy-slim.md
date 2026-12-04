# fkyyy/ming-image-comfy-slim

## Resumen

Ming Image Comfy Slim es un repositorio de redistribución de los pesos del modelo de difusión Ming-Image 0.1 Design, desarrollado originalmente por inclusionAI (equipo vinculado a Ant Group). Este repositorio, publicado por el usuario fkyyy, no entrena ni modifica el modelo: empaqueta los ficheros en formato single-file safetensors listos para cargarse directamente en ComfyUI, con variantes en bf16 e int8 con rotación de convolución (convrot), además de una versión cuantizada a w4a8 para el codificador de texto. El objetivo es facilitar el despliegue del modelo en flujos de trabajo de generación y edición de imágenes sin depender de la estructura de directorios original.

El modelo subyacente es un modelo de difusión texto-a-imagen orientado a diseño gráfico, con variantes 0.1 y 0.2, y una versión específica denominada "Layer". Incluye un codificador de texto Ling Mini 2.0 y un VAE propio, todos redistribuidos en este repositorio. La relevancia actual radica en que permite a usuarios de ComfyUI acceder a un modelo de generación de imágenes de origen chino con licencia MIT, algo poco habitual en esta categoría, donde predominan licencias restrictivas o de investigación.

El repositorio ocupa 25,9 GB e incluye múltiples archivos de pesos para distintas combinaciones de versión y precisión. No se dispone de información sobre el número de parámetros, la arquitectura interna del difusor ni los datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8 con convrot, w4a8 (solo text encoder) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del difusor (si es un transformer de difusión, un UNet o un modelo híbrido), ni el número de parámetros, ni el volumen de datos de entrenamiento. Lo que sí se deduce del repositorio es la composición del pipeline: un modelo de difusión principal (con variantes 0.1 Design, 0.1 Design Layer y 0.2 Design), un codificador de texto basado en Ling Mini 2.0 y un VAE dedicado (ming_image_vae_bf16). La existencia de una variante "Layer" sugiere un modo de generación por capas, probablemente orientado a composición gráfica o edición estructurada.

El repositorio incluye cuantizaciones int8 con "convrot" (rotación de convolución), una técnica de cuantización que rota los pesos antes de reducirlos a 8 bits para preservar la precisión en capas convolucionales, y una variante w4a8 para el codificador de texto (pesos a 4 bits, activaciones a 8 bits). No se dispone de información sobre el dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas del modelo original más allá de lo mencionado.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el workflow oficial de ComfyUI.
- Edición de imágenes (image edit), con pares antes/después documentados en los workflows oficiales.
- Generación por capas (variante Layer), orientada a composición estructurada de elementos gráficos.
- Enfoque en diseño gráfico, según la denominación "Design" del modelo.
- Integración nativa con ComfyUI mediante ficheros single-file y plantillas de workflow oficiales.
- Soporte de cuantización para reducir requisitos de VRAM (int8 convrot y w4a8 en el text encoder).
- No se dispone de información sobre soporte de tool calling, agentes, multilingüismo o modos de razonamiento, al tratarse de un modelo de difusión y no de un LLM.

## Casos de uso

- Generación de imágenes para diseño gráfico: el modelo, orientado a "Design", se usaría en ComfyUI con el workflow text-to-image para producir bocetos y composiciones gráficas a partir de descripciones textuales.
- Edición de imágenes existentes: mediante el workflow image edit, se pueden modificar imágenes de entrada (cambios de estilo, sustitución de elementos) manteniendo la estructura, útil en retoque y adaptación de material gráfico.
- Composición por capas: la variante Layer permitiría generar elementos separados por capas, adecuada para flujos de trabajo de diseño donde cada elemento debe editarse de forma independiente.
- Prototipado rápido en estudios de diseño: con los pesos en int8 convrot se reduce el consumo de VRAM, lo que facilita iterar en estaciones de trabajo con GPUs de gama alta consumer.
- Despliegue en pipelines de ComfyUI autoalojados: al ser ficheros single-file con licencia MIT, se pueden integrar en servidores internos de generación de imágenes sin restricciones de licencia comercial.
- Investigación en modelos de difusión: al estar los pesos en safetensors y con varias precisiones, sirve para experimentar con cuantización (comparar bf16 frente a int8 convrot) y medir el impacto en calidad.
- Automatización de contenido visual para marketing: combinando los workflows de ComfyUI con scripts, se pueden generar variaciones de imágenes de producto o banners de forma batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 25,9 GB, pero cada combinación de difusor + text encoder + VAE se carga por separado. La variante bf16 del difusor requerirá más VRAM que la int8 convrot.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño de los ficheros, se intuye necesidad de GPUs con 16 GB o más de VRAM para bf16, y posiblemente 8-12 GB para int8.
- Compatibilidad con GPU consumer: probable en tarjetas con suficiente VRAM (RTX 4090, 4080, 3090), aunque no confirmado en la documentación.
- Opciones de despliegue: ComfyUI (soporte nativo mediante single-file safetensors y plantillas oficiales). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ming Image 0.1 Design (este repo) | no disponible | no disponible | MIT | Hugging Face (single-file ComfyUI) | Orientado a diseño, con edición y capas |
| Stable Diffusion 3.5 | no disponible en esta ficha | no disponible | Stability Community License | Hugging Face, ComfyUI | Ecosistema amplio, licencia con restricciones |
| FLUX.1 | no disponible en esta ficha | no disponible | Apache 2.0 (schnell) / no comercial (dev) | Hugging Face, ComfyUI | Alta calidad, variantes con licencias distintas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a licencia y disponibilidad.

## Limitaciones y advertencias

- Este repositorio es una redistribución de pesos ajenos; no es el repositorio oficial del modelo. La autoría real corresponde a inclusionAI.
- No se dispone de información sobre sesgos del modelo, riesgo de alucinación visual (generación de contenido incoherente) ni limitaciones idiomáticas.
- La licencia MIT del repositorio de empaquetado no garantiza que los pesos originales tengan la misma licencia; conviene verificar la licencia en los repositorios de inclusionAI antes de uso comercial.
- Al tratarse de un modelo de difusión, no soporta texto conversacional, tool calling ni agentes; no debe evaluarse con los criterios de un LLM.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-03) es futura respecto a la fecha habitual de consulta, lo que puede indicar un error en los metadatos de Hugging Face.
- No hay información sobre la calidad de las cuantizaciones int8 convrot ni w4a8 frente a bf16; se recomienda validar empíricamente antes de producción.

## Enlaces

- Repositorio del empaquetado: https://huggingface.co/fkyyy/ming-image-comfy-slim
- Modelo original 0.1 Design: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design
- Modelo original 0.1 Design Layer: https://huggingface.co/inclusionAI/Ming-Image-0.1-Design-Layer
- Workflow text-to-image: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_ming_image_01_design_t2i.json
- Workflow image edit: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_ming_image_01_design_image_edit.json
