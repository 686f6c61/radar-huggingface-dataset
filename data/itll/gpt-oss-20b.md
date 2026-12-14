# ITLL/gpt-oss-20b

## Resumen

El ITLL/gpt-oss-20b es una réplica alojada en Hugging Face del modelo gpt-oss-20b publicado por OpenAI, un modelo de lenguaje de pesos abiertos disenado para razonamiento, tareas agénticas y casos de uso generales para desarrolladores. Se trata de un modelo de arquitectura MoE (mixture of experts) con 21B parámetros totales y 3,6B parámetros activos, lo que permite una inferencia de baja latencia en hardware local o especializado. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y la experimentación sin restricciones de copyleft.

La relevancia de este modelo radica en su combinación de capacidad de razonamiento con un formato de respuesta específico (harmony) y soporte nativo para function calling, ejecución de código Python y navegación web. La cuantización MXFP4 aplicada durante el post-entrenamiento permite ejecutar el modelo en aproximadamente 16 GB de memoria, lo que lo hace accesible para GPUs de consumo. La model card indica que el modelo debe usarse exclusivamente con el formato harmony para funcionar correctamente.

Este repositorio concreto (ITLL/gpt-oss-20b) parece ser una copia o espejo del modelo original de OpenAI, alojado por el usuario ITLL, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer |
| Parametros totales | 21B |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (post-entrenamiento), 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 21B parámetros totales y 3,6B parámetros activos por token. La cuantización MXFP4 se aplicó durante el post-entrenamiento sobre los pesos de los expertos, lo que reduce el requisito de memoria a aproximadamente 16 GB para el modelo de 20B. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

El modelo fue entrenado con el formato de respuesta harmony de OpenAI, que debe aplicarse obligatoriamente para el correcto funcionamiento del modelo. Incluye la capacidad de ajustar el esfuerzo de razonamiento (low, medium, high) y expone la cadena de pensamiento completa (chain-of-thought) para depuración, aunque no está pensada para mostrarse a usuarios finales. El modelo es completamente ajustable mediante fine-tuning de parámetros.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento configurable (low, medium, high).
- Cadena de pensamiento completa accesible para depuración y verificación.
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas: navegación web, ejecución de código Python y salidas estructuradas (Structured Outputs).
- Razonamiento multi-paso para tareas complejas.
- Fine-tuning completo de parámetros.
- Compatible con endpoints de inferencia (endpoints_compatible).
- No se dispone de información sobre capacidades multilingües específicas ni sobre soporte de visión o audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento configurable para ajustar la latencia según la complejidad de la consulta, usando el modo low para respuestas rápidas y high para consultas complejas.
- Generación de código en producción: gracias al soporte de function calling y ejecución de código Python, puede integrarse en pipelines de CI/CD para generar, revisar y ejecutar pruebas automatizadas.
- Agentes autónomos con navegación web: el modelo puede actuar como agente que navega por la web para recopilar información y responder consultas, gracias a sus capacidades nativas de browsing.
- Extracción de datos estructurados: mediante Structured Outputs, puede transformar texto no estructurado en JSON u otros formatos estructurados para su integración en bases de datos o APIs.
- Asistente de razonamiento local: con 3,6B parámetros activos y cuantización MXFP4, puede ejecutarse en GPUs de consumo (aproximadamente 16 GB de memoria) para tareas de razonamiento y análisis en entornos sin conexión o con requisitos de privacidad.
- Depuración y auditoría de modelos: la cadena de pensamiento completa accesible permite a desarrolladores inspeccionar el proceso de razonamiento del modelo para identificar errores lógicos o sesgos en las respuestas.
- Prototipado rápido con fine-tuning: al ser completamente ajustable y tener licencia Apache 2.0, es adecuado para experimentación y personalización en dominios específicos sin restricciones legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con cuantización MXFP4 (según la model card).
- GPU recomendadas: no se especifican modelos concretos en la información disponible, aunque la model card menciona que el modelo de 120B cabe en una GPU de 80 GB (H100 o MI300X) y que el de 20B cabe en 16 GB de memoria.
- Cabe en GPU de consumo: sí, con cuantización MXFP4 (aproximadamente 16 GB), lo que incluye GPUs como RTX 4090 (24 GB) o superiores.
- Opciones de despliegue: Transformers, vLLM (con versión específica 0.10.1+gptoss), Ollama (ollama pull gpt-oss:20b), LM Studio (lms get openai/gpt-oss-20b), Transformers Serve.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b (ITLL) | 21B | 3,6B | no disponible | Apache 2.0 | Hugging Face |
| gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | Hugging Face (openai/gpt-oss-120b) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único modelo comparable identificado en la información proporcionada es el gpt-oss-120b de OpenAI, que comparte la misma familia, licencia y formato de respuesta harmony, pero con 117B parámetros totales y 5,1B activos, orientado a producción y casos de uso de alto razonamiento en una sola GPU de 80 GB.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato harmony; de lo contrario, no funcionará correctamente.
- La cadena de pensamiento completa no está pensada para mostrarse a usuarios finales.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft, pero se recomienda verificar los términos completos.
- Este repositorio concreto (ITLL/gpt-oss-20b) tiene 0 descargas y 0 likes, y parece ser una copia no oficial del modelo original de OpenAI; se recomienda usar el repositorio oficial openai/gpt-oss-20b para producción.
- El tamaño del repositorio es de 41,3 GB, lo que puede requerir espacio de almacenamiento considerable.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de aplicaciones que requieran ventanas de contexto largas.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/ITLL/gpt-oss-20b
- Hugging Face (modelo original): https://huggingface.co/openai/gpt-oss-20b
- Hugging Face (colección gpt-oss): https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Model card (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guías (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
- Sitio web: https://gpt-oss.com
