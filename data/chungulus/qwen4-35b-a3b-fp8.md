# Chungulus/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una conversión cuantizada a FP8 del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una cuantización weight-only en formato E4M3FN con escalas inversas FP32 por fila de salida, generada mediante la librería GPTQModel. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de mezcla de expertos (MoE) con capacidad de procesamiento de imagen y texto, orientado a tareas multimodales de razonamiento y generación.

La relevancia de esta ficha radica en que ofrece una vía de despliegue del modelo base con menor huella de memoria, manteniendo la licencia Apache 2.0. El checkpoint empaqueta expertos individuales y requiere un runtime específico (`qwen4_vision_runtime.py`) junto con GPTQModel para cargar correctamente la torre de visión.

El repositorio tiene 80,2 GB y registra 56.823.261.843 parámetros totales según los safetensors, un dato que conviene contrastar con la nomenclatura "35B-A3B" del nombre, que sugiere 35 mil millones de parámetros totales y 3 mil millones activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), según modelo base; detalles no disponibles |
| Parametros totales | 56.823.261.843 (safetensors); el nombre indica "35B"; discrepancia no aclarada |
| Parametros activos | "A3B" en el nombre sugiere ~3B activos; no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN weight-only, escalas inversas FP32 por fila de salida; pesos no seleccionados conservan dtype original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería gptqmodel), 8-bit |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es, según la nomenclatura y el pipeline declarado, un transformer de mezcla de expertos con capacidad multimodal imagen-texto. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones como decodificación especulativa o atención lineal.

La conversión realizada por Chungulus aplica cuantización FP8 E4M3FN únicamente a los pesos, con escalas inversas en FP32 calculadas por fila de salida, siguiendo el esquema de su release previo Qwen3.8-27B-FP8. Los pesos no incluidos en la selección mantienen su tipo de dato original. El checkpoint contiene expertos empaquetados individualmente y exige el uso de `load_model` del runtime incluido junto con GPTQModel para seleccionar la torre de visión liberada. El autor indica que el inventario de tensores y las sumas de verificación de la subida fueron verificados.

## Capacidades

- Procesamiento multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, por lo que acepta imágenes y texto como entrada.
- Generación de texto y razonamiento: capacidades heredadas del modelo base Qwen4-35B-A3B; el alcance concreto no está detallado en la información disponible.
- Posible soporte de tool calling y agentes: no confirmado en la documentación proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión, audio u otras capacidades especiales: solo la visión está implícita por el pipeline; el resto no disponible.

## Casos de uso

- Análisis de documentos escaneados: el modelo puede recibir imágenes de páginas y generar texto descriptivo o extraído, aprovechando su pipeline imagen-texto.
- Descripción automática de imágenes en catálogos: integrable en pipelines de e-commerce para generar metadatos a partir de fotos de producto.
- Asistencia multimodal en entornos de investigación: permite experimentar con un modelo MoE de gran tamaño en FP8 sobre hardware con memoria limitada.
- Prototipado de agentes visuales: combinable con orquestadores que envíen capturas de pantalla y reciban instrucciones en texto, siempre que se valide el soporte de tool calling.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de FP8 frente al modelo base en tareas de visión y lenguaje.
- Despliegue en infraestructura con GPUs de memoria media: la cuantización FP8 reduce la huella frente a BF16, facilitando servir el modelo en nodos con menos VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 80,2 GB en FP8; la inferencia requiere al menos esa cantidad más overhead de activaciones y caché KV, por lo que se recomienda un nodo con 96 GB o más de VRAM.
- GPU recomendadas: H100 (80 GB) puede quedarse justa; se aconsejan H200 (141 GB) o múltiples A100/H100.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB; requiere configuración multi-GPU.
- Opciones de despliegue: GPTQModel con el runtime `qwen4_vision_runtime.py` incluido; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este) | 56,8B (safetensors) | no disponible | Apache 2.0 | safetensors FP8 | Cuantización comunitaria |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Chungulus Qwen3.8-27B-FP8 | no disponible | no disponible | no disponible | safetensors FP8 | Release previo del mismo autor, esquema similar |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantización FP8 puede introducir degradación de calidad frente al modelo base; no se han publicado evaluaciones que la cuantifiquen.
- Existe una discrepancia entre el nombre "35B" y los 56,8B parámetros de los safetensors que no se aclara en la documentación.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validación de la comunidad.
- Requiere un runtime específico y GPTQModel; no es un checkpoint estándar cargable directamente en todas las herramientas.
- Riesgo de alucinación y sesgos: propios del modelo base, no documentados en la información disponible.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y verificar las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release previo del autor: https://huggingface.co/Chungulus/Qwen3.8-27B-FP8
- GPTQModel: https://github.com/ModelCloud/GPTQModel
