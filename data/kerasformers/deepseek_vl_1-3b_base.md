# kerasformers/deepseek_vl_1.3b_base

## Resumen

DeepSeek-VL 1.3B Base es un modelo de visión y lenguaje (image-text-to-text) desarrollado originalmente por DeepSeek AI, publicado en el artículo "DeepSeek-VL: Towards Real-World Vision-Language Understanding" (arXiv:2403.05525). El modelo combina un codificador visual SigLIP a resolución 384, un alineador de dos capas lineales con activación GELU y un decodificador basado en Llama, con un total de aproximadamente 1.300 millones de parámetros. Esta ficha describe la conversión a Keras 3 publicada por el usuario kerasformers bajo el paquete `zeromodels`, que permite ejecutar el mismo checkpoint sin modificaciones sobre TensorFlow, PyTorch o JAX.

La relevancia de esta conversión radica en la portabilidad: una única implementación en Keras 3 abstrae el backend de ejecución, lo que facilita la integración en entornos heterogéneos y reduce el trabajo de mantenimiento frente a mantener tres implementaciones separadas. El checkpoint es la variante "base", es decir, sin ajuste fino conversacional, por lo que está orientada a extracción de características multimodales y a servir como punto de partida para ajustes posteriores, no a diálogo directo.

Al tratarse de un modelo de 1.3B parámetros, es viable en hardware de consumo y adecuado para prototipado rápido, investigación en alineación visión-lenguaje y despliegues con requisitos de latencia estrictos. La información pública disponible sobre esta conversión concreta es limitada, por lo que varios campos técnicos se indican como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual SigLIP @384 + alineador 2-linear GELU + decodificador Llama |
| Parametros totales | 1.3B (aproximadamente) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en formato nativo del paquete zeromodels) |
| Idiomas soportados | no disponible |
| Licencia | DeepSeek (etiqueta `other`, `license_name: deepseek`) |
| Formato de pesos | Pesos nativos del paquete zeromodels; safetensors de la versión upstream accesibles mediante prefijo `hf:` |
| Tamano del repo | 3.5 GB |
| Pipeline | image-text-to-text |
| Libreria | zeromodels (Keras 3) |
| Modelo base | deepseek-ai/deepseek-vl-1.3b-base |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño publicado por DeepSeek AI para la familia DeepSeek-VL. El modelo procesa la imagen mediante una torre SigLIP a 384 píxeles de resolución, cuyas representaciones se proyectan al espacio del decodificador mediante un alineador compuesto por dos capas lineales con activación GELU. El decodificador es un transformer tipo Llama que recibe la secuencia multimodal (tokens visuales concatenados con tokens de texto) y genera texto de forma autorregresiva. La variante de 1.3B usa el decodificador Llama, mientras que la variante de 7B emplea una arquitectura híbrida según la model card.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en esta variante base. El artículo de referencia (arXiv:2403.05525) documenta el entrenamiento de la familia, pero esta ficha no incluye cifras concretas porque no se han proporcionado en la información disponible. La innovación técnica principal de esta publicación concreta no está en el modelo en sí, sino en la conversión a Keras 3: una implementación única que se ejecuta sobre TensorFlow, PyTorch y JAX seleccionando el backend mediante la variable de entorno `KERAS_BACKEND`.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) mediante el pipeline `DeepseekVLConditionalGenerate`.
- Comprensión visual básica: descripción de imágenes, respuesta a preguntas sobre el contenido visual y extracción de información de la escena.
- Procesamiento multimodal con un procesador dedicado (`DeepseekVLProcessor`) que gestiona conjuntamente imagen y tokenizador.
- Ejecución multiplataforma: el mismo código funciona sin cambios en TensorFlow, PyTorch y JAX.
- Al ser un checkpoint base, no incorpora ajuste conversacional; las capacidades de diálogo multi-turno y de seguir instrucciones complejas son limitadas en comparación con la variante chat.
- Soporte de tool calling / function calling: no disponible en esta variante base.
- Soporte de agentes y razonamiento multi-paso: no disponible en esta variante base.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidades especiales (modo thinking, audio, vídeo): no disponibles.

## Casos de uso

- Prototipado de pipelines visión-lenguaje: sirve como base para validar arquitecturas de dos torres (SigLIP + Llama) en entornos de investigación antes de escalar a variantes mayores o a modelos propietarios.
- Extracción de metadatos de imágenes: dado un lote de imágenes, el modelo puede generar descripciones cortas que alimenten índices de búsqueda o sistemas de catalogación, aprovechando su reducido tamaño para procesar grandes volúmenes.
- Punto de partida para ajuste fino: al ser un checkpoint base, es adecuado para fine-tuning supervisado en dominios específicos (por ejemplo, imágenes médicas o industriales) sin partir de cero.
- Despliegue en hardware de consumo: con 1.3B parámetros, cabe en GPUs de gama media y permite experimentar con inferencia multimodal en estaciones de trabajo sin aceleradores de datacenter.
- Evaluación comparativa de backends: útil para medir diferencias de rendimiento entre TensorFlow, PyTorch y JAX sobre el mismo grafo, gracias a la abstracción de Keras 3.
- Educación y demostraciones: su tamaño contenido y su API sencilla (`from_weights` y `generate`) lo hacen apropiado para talleres y tutoriales sobre modelos multimodales.
- Investigación en alineación visión-lenguaje: permite estudiar el comportamiento del alineador de dos capas y del decodificador Llama en tareas controladas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 3.5 GB, por lo que en precisión nativa (probablemente fp32 o bf16) se requiere del orden de 4 a 6 GB de VRAM; en cuantizaciones de 8 bits podría reducirse a unos 2-3 GB, aunque no se documentan formatos cuantizados en esta publicación.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 son suficientes; el modelo es holgado en cualquiera de ellas.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en precisión nativa; con cuantización, en tarjetas de 4 GB.
- Opciones de despliegue: el paquete `zeromodels` con backend Keras 3 (TensorFlow, PyTorch o JAX). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deepseek_vl_1.3b_base (esta ficha) | 1.3B | no disponible | DeepSeek (`other`) | Hugging Face, paquete zeromodels | Conversión Keras 3 multiplataforma |
| deepseek-ai/deepseek-vl-1.3b-base (upstream) | 1.3B | no disponible | DeepSeek (`other`) | Hugging Face | Pesos originales en safetensors, ecosistema PyTorch |
| deepseek_vl_1.3b_chat | 1.3B | no disponible | DeepSeek (`other`) | Hugging Face, paquete zeromodels | Variante ajustada para diálogo |
| deepseek_vl_7b_base | 7B | no disponible | DeepSeek (`other`) | Hugging Face, paquete zeromodels | Variante híbrida de mayor tamaño, paquete distinto |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Al ser un checkpoint base, no está ajustado para seguir instrucciones ni para mantener conversaciones multi-turno; las respuestas pueden ser incoherentes o incompletas en tareas de diálogo.
- Riesgo de alucinación inherente a los modelos generativos: puede describir objetos o relaciones ausentes en la imagen, especialmente en escenas complejas o con oclusión.
- No se documentan sesgos conocidos, pero al no disponer de información sobre la composición del dataset de entrenamiento no es posible evaluar sesgos de género, etnia o culturales.
- La licencia DeepSeek (`other`) debe revisarse antes de cualquier uso comercial; no se garantiza su compatibilidad con productos propietarios sin consultar el texto completo de la licencia enlazada.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con entradas largas o múltiples imágenes por petición.
- El soporte de idiomas no está documentado; no se recomienda asumir un rendimiento multilingüe sin validación previa.
- La implementación depende del paquete `zeromodels`; su mantenimiento y compatibilidad futura con versiones de Keras 3 no están garantizados por el autor original del modelo.
- No se documentan opciones de cuantización ni integración con servidores de inferencia de alto rendimiento (vLLM, TGI), lo que limita su uso en producción a gran escala.
- El modelo de 7B híbrido es un paquete distinto; mezclar importaciones entre variantes puede provocar errores silenciosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kerasformers/deepseek_vl_1.3b_base
- Modelo upstream: https://huggingface.co/deepseek-ai/deepseek-vl-1.3b-base
- Licencia DeepSeek: https://huggingface.co/deepseek-ai/deepseek-vl-1.3b-base/blob/main/LICENSE
- Artículo: https://arxiv.org/abs/2403.05525
- HF Papers: https://huggingface.co/papers/2403.05525
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación DeepSeek-VL en ZeroModels: https://imvision12.github.io/ZeroModels/deepseek_vl/
- Guía de carga de pesos: https://imvision12.github.io/ZeroModels/loading_weights/
- Colección DeepSeek-VL en Hugging Face: https://huggingface.co/collections/zeromodels/deepseek-vl-6a8eae46513968553cfd826d
