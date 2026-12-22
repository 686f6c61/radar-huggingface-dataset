# dreamcun/gpt-oss-20b

## Resumen

`dreamcun/gpt-oss-20b` es una réplica publicada en Hugging Face del modelo abierto `gpt-oss-20b` de OpenAI, una familia de pesos abiertos orientada a razonamiento, tareas agénticas y uso general por parte de desarrolladores. El modelo original pertenece a la serie gpt-oss de OpenAI y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones de copyleft. Esta ficha describe el modelo tal como aparece referenciado en el repositorio de `dreamcun`, cuya model card reproduce la documentación oficial de OpenAI.

Arquitectura MoE (mixture-of-experts) con 21.000 millones de parámetros totales y 3.600 millones activos por token, cuantización MXFP4 en los pesos del router de expertos y entrenamiento sobre el formato de respuesta harmony. El modelo está pensado para ejecutarse en menos de 16 GB de memoria, lo que lo sitúa en el rango de GPU de consumo de gama alta y de servidores de una sola GPU.

La relevancia actual radica en que OpenAI ha liberado pesos abiertos con licencia permisiva, capacidades agénticas nativas (function calling, ejecución de código Python, navegación web y salidas estructuradas) y un modo de razonamiento configurable. El repositorio `dreamcun/gpt-oss-20b` tiene 41 descargas y 0 likes en el momento de la consulta, y su tamaño de 41,3 GB sugiere que contiene los pesos en varios formatos o precisiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) |
| Parametros totales | 21B (21.000 millones) |
| Parametros activos | 3,6B (3.600 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (8-bit, según tags del repo), safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 41,3 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE): 21.000 millones de parámetros totales de los cuales 3.600 millones se activan por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de tamaño equivalente. Los pesos del MoE se cuantizaron en MXFP4 durante el post-entrenamiento, de modo que el modelo completo cabe en menos de 16 GB de memoria. Todas las evaluaciones publicadas por OpenAI se realizaron con esa misma cuantización MXFP4.

El entrenamiento se llevó a cabo sobre el formato de respuesta harmony de OpenAI, y el modelo debe usarse con ese formato para funcionar correctamente. La model card menciona ajuste fino de parámetros (fine-tuning) como capacidad soportada, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica la innovación técnica concreta más allá de la cuantización MXFP4 y del modo de razonamiento configurable (low, medium, high).

## Capacidades

- Generación de texto conversacional y razonamiento en cadena de pensamiento completa (chain-of-thought accesible al desarrollador, no pensada para mostrarse al usuario final).
- Esfuerzo de razonamiento configurable en tres niveles: low, medium y high, para ajustar latencia y calidad.
- Capacidades agénticas nativas: function calling, navegación web, ejecución de código Python y salidas estructuradas (Structured Outputs).
- Soporte de tool calling y razonamiento multi-paso orientado a agentes.
- Ajuste fino de parámetros para personalización por caso de uso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de visión, audio u otras modalidades: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento configurable en nivel bajo para respuestas rápidas y en nivel alto para consultas complejas, reduciendo latencia en producción.
- Generación de código en producción: soporta tool calling y ejecución de código Python, por lo que puede integrarse en pipelines de CI/CD para generar, revisar y ejecutar fragmentos de código de forma controlada.
- Agentes autónomos con navegación web: las capacidades nativas de browsing permiten construir agentes que consultan fuentes externas y sintetizan información en un solo bucle de razonamiento.
- Salidas estructuradas para extracción de datos: el soporte de Structured Outputs facilita la generación de JSON validado para pipelines de ingesta y ETL.
- Asistentes de razonamiento local en estaciones de trabajo: al caber en menos de 16 GB, puede desplegarse en una RTX 4090 o similar para tareas de análisis y resumen sin depender de la nube.
- Evaluación e investigación de modelos abiertos: la licencia Apache 2.0 y la cadena de pensamiento accesible permiten estudiar el comportamiento del razonamiento y comparar niveles de esfuerzo.
- Prototipado de productos con fine-tuning: el modelo es ajustable por parámetros, lo que permite adaptarlo a dominios específicos antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 16 GB con cuantización MXFP4, según la model card oficial.
- GPU recomendadas: NVIDIA H100 o AMD MI300X para el modelo hermano `gpt-oss-120b`; para `gpt-oss-20b` la model card indica que cabe en menos de 16 GB, lo que incluye GPU de consumo de gama alta.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM (por ejemplo, RTX 4090 o RTX 4080 con 16 GB).
- Opciones de despliegue: Transformers (pipeline y `transformers serve`), vLLM (versión `0.10.1+gptoss` con índice de wheels específico), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`), PyTorch/Triton con implementaciones de referencia del repositorio `openai/gpt-oss`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b (este modelo) | 21B / 3,6B | no disponible | Apache 2.0 | Hugging Face, Ollama, LM Studio, vLLM |
| gpt-oss-120b | 117B / 5,1B | no disponible | Apache 2.0 | Hugging Face, vLLM, una GPU de 80 GB |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada en la información proporcionada es con el modelo hermano `gpt-oss-120b`, de mayor tamaño y orientado a producción en una sola GPU de 80 GB. No se dispone de datos de benchmarks ni de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo debe usarse con el formato de respuesta harmony; no funciona correctamente con otros formatos.
- La cadena de pensamiento completa es accesible al desarrollador, pero no está pensada para mostrarse a usuarios finales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado métricas en la información disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones de copyleft, pero conviene revisar los términos completos del repositorio original de OpenAI.
- El repositorio `dreamcun/gpt-oss-20b` es una réplica de terceros con 41 descargas y 0 likes; para producción se recomienda verificar la integridad de los pesos frente al repositorio oficial `openai/gpt-oss-20b`.
- El tamaño del repo (41,3 GB) es superior al esperado para una única cuantización MXFP4, lo que sugiere que puede contener múltiples formatos o precisiones; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dreamcun/gpt-oss-20b
- Repositorio oficial del modelo: https://huggingface.co/openai/gpt-oss-20b
- Colección gpt-oss en Hugging Face: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio oficial: https://gpt-oss.com
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Artículo (arXiv): https://arxiv.org/abs/2508.10925
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guías (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
