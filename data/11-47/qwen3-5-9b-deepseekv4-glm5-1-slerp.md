# 11-47/Qwen3.5-9B-DeepSeekV4-GLM5.1-SLERP

## Resumen

Qwen3.5-9B-DeepSeekV4-GLM5.1-SLERP es un modelo de lenguaje de 9.409.813.744 parámetros publicado por el usuario 11-47 en Hugging Face. No se trata de un entrenamiento desde cero, sino de una fusión (merge) de dos modelos derivados de la familia Qwen3.5, generada con la herramienta mergekit mediante el método SLERP con un parámetro t de 0,5. Los dos modelos de origen son xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic y Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1, ambos a su vez destilaciones o variantes ajustadas sobre una base Qwen3.5 de 9B.

El objetivo declarado por los tags de la model card es combinar las capacidades de razonamiento destilado de DeepSeek-V4 y de GLM-5.1 sobre una misma arquitectura Qwen3.5, manteniendo además el carácter "uncensored" o "abliterated" que aporta uno de los progenitores. El resultado es un modelo orientado a generación de texto, razonamiento de cadena larga (long-CoT), matemáticas, STEM, uso de herramientas y function calling, con soporte multimodal de entrada imagen-texto según el tag image-text-to-text.

Es relevante en el ecosistema de modelos abiertos porque demuestra la práctica habitual de fusionar destilaciones de modelos propietarios grandes sobre arquitecturas abiertas pequeñas, y porque su licencia Apache 2.0 permite uso comercial. Sin embargo, la información publicada es muy escasa: la model card se limita a la plantilla automática de mergekit, sin datos de entrenamiento, benchmarks ni evaluación de la fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 (9,41 B) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo incluye safetensors en bfloat16. El tag "quantized" sugiere disponibilidad de cuantizaciones, pero no se detallan formatos |
| Idiomas soportados | Inglés (campo language: en). El tag "multilingual" aparece, pero no se enumeran idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); repo de 18,8 GB |

## Arquitectura y entrenamiento

El modelo es una fusión SLERP (spherical linear interpolation) entre dos checkpoints de 9B de la familia Qwen3.5. Según la configuración YAML publicada, se toma xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic como modelo base y se interpola con Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 con t = 0,5, en bfloat16 tanto en entrada como en salida. SLERP interpola los pesos capa por capa siguiendo una trayectoria esférica, lo que suele preservar mejor la coherencia que una media lineal simple cuando los checkpoints parten de una base común.

No hay información sobre el entrenamiento original de los progenitores más allá de lo que indican sus nombres y tags: DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic sugiere una destilación de DeepSeek-V4 con técnicas de abliteration o decensoring (tags heretic, uncensored, abliterated); Qwen3.5-9B-GLM5.1-Distill-v1 sugiere una destilación de GLM-5.1 con SFT, RL (GSPO), LoRA y Unsloth, y posiblemente MTP (multi-token prediction) y long-CoT. Los datasets citados en los tags (Jackrong/DeepSeek-V4-Distill-8000x, Jackrong/Qwen3.5-reasoning-700x, Jackrong/GLM-5.1-Reasoning-1M-Cleaned, Kassadin88/GLM-5.1-1000000x) corresponden a los progenitores, no a un entrenamiento propio de esta fusión. No se dispone de número de tokens, composición del dataset ni detalles de RLHF/DPO para este merge.

## Capacidades

- Generación de texto conversacional e instruccional en inglés.
- Razonamiento de cadena larga (long-CoT) y chain-of-thought, heredado de las destilaciones de DeepSeek-V4 y GLM-5.1.
- Razonamiento matemático y resolución de problemas STEM (tags math, stem).
- Generación y asistencia de código (tag coding).
- Uso de herramientas y function calling (tags tool-use, function-calling).
- Capacidad multimodal de entrada imagen-texto según el pipeline image-text-to-text y el tag correspondiente; no se detalla el codificador visual ni la resolución soportada.
- Modo "uncensored"/"abliterated": el modelo está deliberadamente desprovisto de parte de los filtros de rechazo de los modelos alineados originales.
- Multilingüismo declarado por tag, aunque el campo language solo lista inglés.
- No se documenta soporte de audio ni de thinking mode explícito más allá del razonamiento de cadena larga.

## Casos de uso

- Asistente de razonamiento matemático y STEM: el modelo puede resolver problemas paso a paso aprovechando el long-CoT destilado de DeepSeek-V4 y GLM-5.1, útil en entornos educativos o de investigación donde se necesita ver el razonamiento intermedio.
- Generación de código en pipelines locales: con function calling y tool use, puede integrarse en flujos de autocompletado, revisión o generación de tests dentro de un IDE o CI/CD, siempre con validación humana.
- Agente multi-paso con herramientas: su soporte de tool calling permite construir agentes que consulten APIs, ejecuten cálculos o recuperen información en varias iteraciones.
- Experimentación en investigación sobre fusiones de modelos: sirve como caso de estudio de mergekit y SLERP para estudiar cómo se combinan capacidades de dos destilaciones sobre una misma base.
- Despliegue local en hardware de consumo: con 9,4 B de parámetros, es candidato a ejecutarse cuantizado en GPUs consumer, útil para prototipos y demos sin depender de la nube.
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite tareas de descripción o pregunta-respuesta sobre imágenes, aunque sin documentación específica de rendimiento.
- Generación de contenido sin filtros de rechazo: para casos donde el modelo alineado bloquea respuestas legítimas (por ejemplo, ficción o temas sensibles), el carácter abliterated puede ser útil, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 9,41 B de parámetros ocupan aproximadamente 18,8 GB, por lo que se necesitan unos 20 GB de VRAM solo para pesos, más overhead de contexto. En cuantización de 8 bits, en torno a 10-11 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del tamaño, no verificadas por el autor).
- GPU recomendadas: para bfloat16 completo, A100 40 GB, H100 o RTX 4090 24 GB (ajustado). Para cuantizaciones de 4-8 bits, RTX 3090, RTX 4090, RTX 4080 o GPUs con 12-16 GB.
- Cabe en GPU consumer: sí, en cuantizaciones de 4-8 bits en tarjetas de 8-16 GB; en bfloat16 requiere 24 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), y por el tag local-inference y el formato safetensors, también llama.cpp/Ollama mediante conversión a GGUF y vLLM. No se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-DeepSeekV4-GLM5.1-SLERP | 9,41 B | No disponible | Apache 2.0 | Fusión SLERP de dos destilaciones Qwen3.5; sin benchmarks |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic | ~9 B (base) | No disponible | No disponible | Progenitor; destilación de DeepSeek-V4 con abliteration |
| Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1 | ~9 B (base) | No disponible | No disponible | Progenitor; destilación de GLM-5.1 con SFT/RL |
| Qwen3.5-9B (base de la familia) | ~9 B | No disponible | No disponible | Modelo original sobre el que se construyen las variantes |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- Modelo experimental: la model card es la plantilla automática de mergekit, sin evaluación ni documentación de calidad.
- Riesgo de alucinación: al ser una fusión de destilaciones, puede heredar y amplificar errores de los progenitores; no hay evaluación que lo cuantifique.
- Sesgos: el carácter "uncensored"/"abliterated" implica que se han eliminado filtros de seguridad, lo que aumenta el riesgo de generar contenido dañino, ofensivo o inexacto. No se documentan sesgos específicos.
- Idioma: el campo language solo declara inglés; el tag multilingual no está respaldado por una lista de idiomas, por lo que el rendimiento en castellano es incierto.
- Contexto: no se publica la longitud de contexto, dato crítico para aplicaciones de documentos largos o agentes.
- Licencia: Apache 2.0 permite uso comercial, pero las licencias de los modelos de origen y de los datos de destilación podrían imponer condiciones adicionales que no se detallan; conviene verificar los progenitores antes de un uso comercial.
- Capacidad multimodal declarada solo por tag, sin documentación del codificador visual ni de resolución o formatos de imagen soportados.
- Sin garantías de producción: no hay información sobre estabilidad, latencia ni comportamiento en despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/11-47/Qwen3.5-9B-DeepSeekV4-GLM5.1-SLERP
- Modelo base 1: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- Modelo base 2: https://huggingface.co/Jackrong/Qwen3.5-9B-GLM5.1-Distill-v1
- Herramienta de fusión mergekit: https://github.com/cg123/mergekit
- Referencia SLERP: https://en.wikipedia.org/wiki/Slerp
- Dataset citado: https://huggingface.co/datasets/Jackrong/DeepSeek-V4-Distill-8000x
- Dataset citado: https://huggingface.co/datasets/Jackrong/Qwen3.5-reasoning-700x
- Dataset citado: https://huggingface.co/datasets/Jackrong/GLM-5.1-Reasoning-1M-Cleaned
- Dataset citado: https://huggingface.co/datasets/Kassadin88/GLM-5.1-1000000x
- Paper referenciado en tags (arxiv:2604.06628): no disponible en la información proporcionada
