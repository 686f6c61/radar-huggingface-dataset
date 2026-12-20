# HaihengLiu/HSPO-3B

## Resumen

HSPO-3B es un checkpoint completo en BF16 del modelo multimodal Qwen2.5-VL-3B-Instruct, ajustado por HaihengLiu sobre el conjunto de datos ViRL39K para razonamiento visual. El modelo emplea la arquitectura Qwen2.5-VL (transformer multimodal con torre de visión y proyección a tokens de texto) y conserva los 4.065.787.904 parámetros del modelo base, lo que lo sitúa en la categoría de 3B-4B parámetros.

La innovación principal es el metodo Horizon Segment Policy Optimization (HSPO), descrito en el articulo "From Pivotal Tokens to Visual Horizons: Dual-Scale Policy Optimization for Multimodal Reasoning". HSPO agrupa predicciones vecinas en "horizontes visuales" usando dependencia visual y entropia de tokens, de modo que cada horizonte comparte una actualizacion de politica con enfasis adicional en los tokens que dependen fuertemente de la imagen.

Es relevante porque aplica optimizacion de politica a nivel de segmento (en lugar de a nivel de token o de secuencia completa) sobre un modelo multimodal pequeno, un enfoque poco comun que busca mejorar el razonamiento visual con recursos de entrenamiento limitados. El repositorio ocupa 8,1 GB y esta pensado para investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal, vision-language) |
| Parametros totales | 4.065.787.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License Agreement (no comercial, solo investigacion y evaluacion) |
| Formato de pesos | safetensors (checkpoint completo BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-3B-Instruct, un transformer multimodal con torre de vision que procesa imagenes y las proyecta como tokens junto al texto. HSPO-3B es un ajuste completo (full fine-tune) en BF16 sobre el conjunto ViRL39K, orientado a razonamiento multimodal.

El metodo HSPO (Horizon Segment Policy Optimization) agrupa predicciones contiguas en horizontes visuales determinados por dependencia visual y entropia de tokens. Cada horizonte comparte una actualizacion de politica, con mayor peso en los tokens que dependen en gran medida de la imagen. El articulo asociado lo describe como "Dual-Scale Policy Optimization for Multimodal Reasoning". No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO mas alla del esquema de optimizacion de politica descrito.

## Capacidades

- Generacion de texto e image-text-to-text (entrada de imagen y texto, salida de texto).
- Razonamiento visual: el ajuste sobre ViRL39K esta orientado a tareas de razonamiento sobre imagenes.
- Conversacion multi-turno mediante plantilla de chat (apply_chat_template).
- Descripcion de imagenes y explicacion del razonamiento que respalda la respuesta (segun el ejemplo de la model card).
- Capacidades heredadas del modelo base Qwen2.5-VL-3B-Instruct, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en razonamiento visual: el modelo sirve como referencia para reproducir y evaluar el metodo HSPO frente al modelo base Qwen2.5-VL-3B-Instruct en tareas de ViRL39K.
- Descripcion de imagenes con justificacion: el ejemplo de la model card pide "Describe the image and explain what supports your answer", un caso de uso directo para generar descripciones acompanadas de la evidencia visual.
- Evaluacion academica de tecnicas de optimizacion de politica: al ser un checkpoint BF16 completo, permite comparar el efecto de HSPO a nivel de segmento frente al ajuste a nivel de token o de secuencia.
- Prototipado de asistentes visuales en entornos de investigacion: con 4.065 millones de parametros, puede ejecutarse en una unica GPU para pruebas de concepto de pregunta-respuesta sobre imagenes.
- Analisis de documentos o capturas en laboratorio: el pipeline image-text-to-text permite introducir una imagen y formular preguntas sobre su contenido en entornos no comerciales.
- Generacion de conjuntos de datos sinteticos de razonamiento visual: el modelo puede producir explicaciones paso a paso sobre imagenes para construir datasets de entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB solo para pesos (4.065 millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; el repositorio completo ocupa 8,1 GB.
- En cuantizacion de 8 bits: del orden de 4-5 GB de pesos; en 4 bits: del orden de 2-3 GB. Estas cifras son estimaciones a partir del tamano del checkpoint, no datos publicados.
- GPU recomendadas: el checkpoint BF16 cabe en una GPU consumer de gama alta con 16 GB o mas (por ejemplo, RTX 4090) y en GPUs de centro de datos como A100 o H100; en GPUs de 8 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (segun el ejemplo de la model card, con Transformers 4.57.0, PyTorch, Accelerate y Pillow); el tag text-generation-inference y endpoints_compatible sugieren compatibilidad con TGI y endpoints. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPO-3B | 4.065.787.904 | no disponible | Ajuste de Qwen2.5-VL-3B con HSPO sobre ViRL39K | Qwen Research License (no comercial) | Hugging Face, 15 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3B (modelo base) | no disponible | Modelo multimodal instructivo de referencia | Licencia Qwen (segun modelo base) | Hugging Face |
| Alternativas de 3B-4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con su modelo base Qwen2.5-VL-3B-Instruct, del que hereda arquitectura y parametros y sobre el que aplica el ajuste HSPO. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la Qwen Research License Agreement limita el uso a investigacion y evaluacion no comercial; no es apta para produccion comercial sin autorizacion.
- Los pesos fueron modificados por el entrenamiento HSPO y los archivos se reexportaron para Transformers, por lo que pueden existir diferencias de comportamiento frente al modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible; la model card no detalla la longitud de contexto ni los idiomas soportados.
- Adopcion muy baja: 15 descargas y 0 likes en el momento de la consulta, sin validacion externa conocida.
- No se documentan capacidades de tool calling, agentes ni cuantizaciones publicadas, lo que limita su uso directo en pipelines de produccion.
- El rendimiento en tareas fuera de ViRL39K no esta caracterizado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaihengLiu/HSPO-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Articulo asociado (referenciado en la model card): "From Pivotal Tokens to Visual Horizons: Dual-Scale Policy Optimization for Multimodal Reasoning" (sin URL en la informacion disponible)
- Licencia: archivo LICENSE en el repositorio del modelo
- Aviso legal: archivo Notice en el repositorio del modelo
