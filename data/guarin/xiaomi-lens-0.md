# guarin/Xiaomi-Lens-0

## Resumen

Xiaomi-Lens-0 es un modelo de lenguaje multimodal de 4B parámetros construido sobre Qwen3.5-4B mediante fine-tuning. Lo desarrolla el laboratorio SeerRay-Lab (el repositorio de Hugging Face figura bajo la cuenta `guarin`, pero la model card y los enlaces apuntan a SeerRay-Lab). Su rasgo distintivo es que añade un decodificador ligero de máscaras de píxeles y se entrena con supervisión conjunta de lenguaje y máscaras: cada token `<|mask|>` que genera el modelo identifica una región de la imagen que el decodificador convierte en una máscara de segmentación.

El modelo resuelve tareas de comprensión y segmentación de expresiones referidas (referring expression comprehension y segmentation), grounding multi-instancia, segmentación con razonamiento, referring encarnado (embodied referring) y percepción visual de grano fino. Puede emitir máscaras tanto en la respuesta final como durante el razonamiento, lo que lo hace útil para pipelines que necesitan localizar objetos y razonar sobre ellos en el mismo paso.

Es relevante ahora porque combina en un único modelo de 4B tareas que tradicionalmente requerían un VLM más un segmentador separado (tipo SAM), reduciendo la complejidad del stack. Con licencia Apache-2.0 y pesos en safetensors, es desplegable en hardware modesto, aunque la inferencia requiere el paquete de código específico `XiaomiLensQwen3_5ForConditionalGeneration`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con decodificador ligero de máscaras de píxeles |
| Parametros totales | 4.622.144.192 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Pipeline | image-text-to-text |
| Tamaño del repo | 9,3 GB |

## Arquitectura y entrenamiento

Xiaomi-Lens-0 parte de Qwen3.5-4B, un transformer de 4B parámetros, y le añade un decodificador ligero de máscaras de píxeles. El entrenamiento combina supervisión de lenguaje y de máscaras de forma conjunta: el modelo aprende a emitir tokens especiales `<|mask|>` que el decodificador traduce a máscaras de segmentación sobre la imagen de entrada. Esta integración permite que el modelo produzca máscaras dentro de su razonamiento o en la respuesta final, sin un módulo de segmentación externo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO. La model card no detalla innovaciones adicionales como decodificación especulativa o atención lineal. La inferencia requiere cargar el modelo mediante la clase `XiaomiLensQwen3_5ForConditionalGeneration` del repositorio de código asociado, que gestiona la decodificación de máscaras.

## Capacidades

- Comprensión de expresiones referidas (referring expression comprehension): localiza el objeto descrito por una frase.
- Segmentación de expresiones referidas (referring expression segmentation): genera máscaras de píxeles del objeto referido.
- Grounding multi-instancia: identifica y segmenta varias instancias en la misma imagen.
- Segmentación con razonamiento (reasoning segmentation): emite máscaras durante el razonamiento, no solo en la respuesta final.
- Referring encarnado (embodied referring): localización de objetivos en contextos de agente encarnado.
- Percepción visual de grano fino.
- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Emisión de máscaras tanto en la respuesta final como en pasos intermedios de razonamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Anotación automática de datasets de segmentación: dado un dataset de imágenes con descripciones en lenguaje natural, el modelo genera máscaras de los objetos referidos, acelerando el etiquetado para entrenar segmentadores o detectores.
- Robótica y agentes encarnados: el referring encarnado permite que un agente localice el objeto descrito por una instrucción ("la taza roja junto a la nevera") y obtenga su máscara para planificar la manipulación.
- Edición de imagen asistida por lenguaje: la segmentación de expresiones referidas permite aislar regiones concretas ("el segundo gajo de pomelo de izquierda a derecha") para aplicar ediciones localizadas en herramientas de retoque.
- Control de calidad visual en industria: grounding multi-instancia para localizar y segmentar múltiples defectos o componentes en una imagen de inspección, con la ventaja de razonar sobre la escena.
- Asistentes de accesibilidad: describir y localizar objetos en una imagen para usuarios con discapacidad visual, combinando generación de texto y máscaras de los objetos mencionados.
- Búsqueda visual y recuperación: generar máscaras de objetos referidos para indexar y recuperar imágenes por descripción de regiones concretas.
- Investigación en percepción visual: modelo de 4B con licencia Apache-2.0 para experimentar con segmentación con razonamiento sin depender de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 9-10 GB solo para pesos, más el decodificador de máscaras y las activaciones; se recomienda al menos 16 GB para margen.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para desarrollo e inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización, aunque los tipos de cuantización no están documentados.
- Opciones de despliegue: la inferencia requiere el paquete `XiaomiLensQwen3_5ForConditionalGeneration` del repositorio de código; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-Lens-0 | 4,6B | no disponible | VLM + segmentación con máscaras | Apache-2.0 | Hugging Face + código |
| Qwen3.5-4B (base) | ~4B | no disponible | VLM general | según Qwen | Hugging Face |
| Segmentadores dedicados (p. ej. SAM) | variable | no aplica | Segmentación sin lenguaje | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al derivar de Qwen3.5-4B, puede heredar los sesgos del modelo base.
- Riesgo de alucinación en la localización: puede generar máscaras para objetos inexistentes o mal localizados, especialmente en escenas densas.
- Idiomas soportados no documentados; la capacidad multilingüe es incierta.
- Longitud de contexto no documentada, lo que dificulta planificar casos con muchas imágenes o conversaciones largas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.
- La inferencia depende de un paquete de código específico; no hay soporte documentado para runtimes estándar como vLLM o llama.cpp, lo que limita el despliegue en producción.
- Modelo con pocas descargas (90) y sin likes: ecosistema y validación comunitaria muy limitados.
- No se documentan tipos de cuantización, lo que complica el despliegue en hardware restringido.

## Enlaces

- Hugging Face: https://huggingface.co/guarin/Xiaomi-Lens-0
- Página del proyecto: https://seerray-lab.github.io/Xiaomi-Lens-0/
- Repositorio de código: https://github.com/SeerRay-Lab/Xiaomi-Lens-0
- Paper (arXiv): https://arxiv.org/abs/2610.23279
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/xiaomi-lens-0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
