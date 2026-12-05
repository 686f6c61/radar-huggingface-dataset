# Kaelyn01/VisAlloc-9B

## Resumen

VisAlloc-9B es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por Kaelyn01, construido sobre la familia Qwen3.5-9B y entrenado con el marco VisAlloc de autodestilación visual en política descrito en el artículo *VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation*. El modelo resuelve el problema de la comprensión visual de grano fino: en lugar de depender de herramientas de recorte o zoom en inferencia, aprende durante el entrenamiento a asignar supervisión visual selectiva por token.

La innovación central es el uso de dos vistas docentes emparejadas (un recorte centrado en la evidencia y un recorte desplazado espacialmente) que puntúan la misma respuesta generada por el alumno sobre la imagen completa. La sensibilidad entre vistas y el desacuerdo distribucional determinan el peso de destilación de cada token, de modo que el modelo final acepta la imagen completa en inferencia sin necesidad de recortes.

Con 9.409.813.744 parámetros y pesos en BF16 safetensors, se distribuye bajo licencia Apache 2.0 y soporta inglés y chino. Es relevante para quienes necesitan VQA de detalle sin pipelines de aumento de imagen en producción, y como referencia metodológica de destilación selectiva por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) sobre Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), configuracion, tokenizer, processor y chat template |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal, y se ajusta mediante el marco VisAlloc. El entrenamiento usa VisAlloc-6K, un conjunto derivado de Vision-OPD-6K del que se retuvieron 5.795 ejemplos de 6.241 pares originales tras filtrado de calidad de anotación. El alumno recibe la imagen completa y la pregunta; los docentes reciben recortes positivos centrados en la evidencia y recortes negativos desplazados espacialmente, compartiendo parámetros EMA separados (detached).

El objetivo es una JSD ponderada a nivel de token con coeficiente de mezcla 0.5, calculada sobre las 100 entradas de vocabulario principales seleccionadas por el alumno más un bucket residual de cola. La asignación de pesos combina una base continua de sensibilidad (diferencias absolutas de log-probabilidad de tokens realizados), peso adicional admitido por sensibilidad o por JSD docente-docente bajo compuertas de prior congelado, bigrama de plantilla y JSD alumno-docente, redistribución por frecuencia inversa para preservar el peso total por micro-lote y normalización por media. La fuerza del peso adicional es 2.0 y la tasa de actualización EMA del docente es 0.0. Los gradientes fluyen solo a través del alumno; el docente negativo determina los pesos.

## Capacidades

- Generación de texto y respuesta a preguntas visuales (VQA) sobre la imagen completa, sin recortes ni herramientas de zoom en inferencia.
- Comprensión visual de grano fino orientada a evidencia, gracias al entrenamiento con vistas docentes emparejadas.
- Conversación multimodal multi-turno mediante chat template estándar.
- Carga con `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y despliegue con vLLM mediante API compatible con OpenAI.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inspección visual de documentos y capturas: el modelo responde preguntas sobre la imagen completa, adecuado para extraer datos de formularios o gráficos sin preprocesar recortes.
- Moderación y descripción de imágenes en pipelines de contenido: la inferencia sobre imagen completa simplifica el despliegue frente a sistemas que requieren zoom iterativo.
- Asistencia en accesibilidad: generación de descripciones detalladas de imágenes para usuarios con discapacidad visual, apoyándose en la supervisión de evidencia fina.
- Análisis de imágenes médicas o técnicas de apoyo (no diagnóstico): preguntas dirigidas sobre regiones relevantes sin herramientas externas de recorte.
- E-commerce: respuesta automática a preguntas de clientes sobre productos a partir de fotos, con contexto conversacional multi-turno.
- Investigación en destilación multimodal: base reproducible para estudiar asignación selectiva de supervisión visual por token con el dataset VisAlloc-6K.
- Despliegue en servicio con vLLM: exposición como endpoint compatible con OpenAI para integrar VQA en aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos, más memoria para activaciones y caché KV; el repo ocupa 18,8 GB.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) puede ser ajustada para imágenes y respuestas cortas.
- Cuantización a 8 bits o 4 bits reduciría el requisito a unos 10 GB o 5-6 GB respectivamente, pero no se documentan pesos cuantizados oficiales.
- Opciones de despliegue: `transformers` (>=5.16.1) con accelerate, y vLLM (`vllm serve Kaelyn01/VisAlloc-9B`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VisAlloc-9B | 9,41 B | no disponible | Apache 2.0 | VQA de grano fino con autodestilación por token |
| VisAlloc-4B | no disponible | no disponible | no disponible | Variante menor del mismo marco, publicada por el mismo autor |
| Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | no disponible | Modelo base sin el ajuste VisAlloc |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos generativos multimodales; no se reportan evaluaciones de fidelidad factual.
- Sesgos no documentados; el dataset de entrenamiento (VisAlloc-6K) deriva de Vision-OPD-6K y su composición demográfica no se detalla.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones largas o imágenes de alta resolución.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-9B para uso comercial.
- El modelo está optimizado para inferencia sobre imagen completa; no se garantiza que funcione igual de bien con recortes en producción.
- Comunidad muy reducida (123 descargas, 1 like) y publicación reciente: menor validación externa y soporte.
- No se documentan pesos cuantizados oficiales ni benchmarks reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaelyn01/VisAlloc-9B
- Artículo: https://huggingface.co/papers/2611.25069
- Código: https://github.com/Kaelyn01/VisAlloc
- Dataset de entrenamiento: https://huggingface.co/datasets/Kaelyn01/VisAlloc-6K
- Variante 4B: https://huggingface.co/Kaelyn01/VisAlloc-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset origen: https://huggingface.co/datasets/yuanqianhao/Vision-OPD-6K
