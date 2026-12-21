# crystalai35/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, publicado como parte de la familia gpt-oss junto al modelo mayor gpt-oss-120b. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 21.000 millones de parámetros totales y 3.600 millones de parámetros activos, diseñado para casos de uso locales, de baja latencia y especializados. El repositorio aquí referenciado es un espejo comunitario (crystalai35/gpt-oss-20b) del modelo original de OpenAI.

El modelo está pensado para razonamiento, tareas agénticas y uso general por parte de desarrolladores, con soporte nativo de function calling, navegación web, ejecución de código Python y salidas estructuradas. Su relevancia radica en que combina una licencia permisiva Apache 2.0 con cuantización MXFP4 aplicada durante el post-entrenamiento, lo que permite ejecutarlo en aproximadamente 16 GB de memoria, algo inusual para un modelo de su capacidad.

La arquitectura MoE con solo 3.600 millones de parámetros activos reduce el coste computacional por token frente a modelos densos de tamaño equivalente, lo que lo hace adecuado para despliegue en GPUs de consumo y entornos con restricciones de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parámetros totales | 21.000 millones (21B) |
| Parámetros activos | 3.600 millones (3,6B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (cuantización de pesos MoE aplicada en post-entrenamiento); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gpt-oss-20b emplea una arquitectura Mixture of Experts con 21.000 millones de parámetros totales de los que 3.600 millones permanecen activos por token. Los pesos de las capas MoE fueron cuantizados a MXFP4 durante el post-entrenamiento, y todas las evaluaciones publicadas se realizaron con esa misma cuantización. El modelo fue entrenado sobre el formato de respuesta harmony de OpenAI y, según la documentación del autor, debe usarse exclusivamente con ese formato para funcionar correctamente.

El modelo expone un mecanismo de esfuerzo de razonamiento configurable (bajo, medio, alto) que permite ajustar el equilibrio entre latencia y profundidad de razonamiento, además de dar acceso completo a la cadena de pensamiento del modelo (etiquetas think), lo que facilita la depuración. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento con esfuerzo configurable (bajo, medio, alto) y cadena de pensamiento accesible mediante etiquetas think.
- Capacidades agénticas: function calling, navegación web, ejecución de código Python y salidas estructuradas.
- Razonamiento multi-paso orientado a agentes.
- Ajuste fino mediante fine-tuning de parámetros.
- Compatibilidad con endpoints OpenAI-compatible (vLLM, Transformers Serve).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos con herramientas: el modelo puede encadenar llamadas a funciones y ejecutar código Python como parte de un flujo agéntico, lo que permite construir asistentes que consultan APIs, navegan y procesan resultados de forma iterativa.
- Atención al cliente automatizada: con soporte de conversación multi-turno y salidas estructuradas, puede gestionar diálogos con extracción de datos y derivación a sistemas internos mediante function calling.
- Generación y revisión de código en pipelines de CI/CD: la ejecución de Python y el razonamiento configurable permiten integrarlo como paso de análisis estático, generación de tests o corrección automática de errores.
- Despliegue local en estaciones de trabajo: al caber en aproximadamente 16 GB de memoria con MXFP4, es viable ejecutarlo en GPUs de consumo para prototipado y desarrollo sin depender de la nube.
- Procesamiento de documentos con salidas estructuradas: la capacidad de Structured Outputs facilita extraer información de texto no estructurado a esquemas JSON definidos.
- Asistentes de razonamiento con presupuesto de latencia: el ajuste de esfuerzo de razonamiento permite elegir entre respuestas rápidas (esfuerzo bajo) y análisis profundos (esfuerzo alto) según el caso.
- Fine-tuning especializado: la licencia Apache 2.0 y la disponibilidad de pesos permiten adaptar el modelo a dominios concretos sin restricciones copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con cuantización MXFP4, según la model card.
- GPU recomendadas: el modelo mayor de la familia (gpt-oss-120b) está pensado para una única GPU de 80 GB (NVIDIA H100 o AMD MI300X); para gpt-oss-20b la documentación indica que cabe en 16 GB de memoria, lo que incluye GPUs de consumo de gama alta.
- Cabe en GPU de consumo: sí, con cuantización MXFP4 en torno a 16 GB; no se especifican modelos concretos de GPU en la información disponible.
- Opciones de despliegue: Transformers (pipeline y `transformers serve`), vLLM (versión 0.10.1+gptoss con servidor OpenAI-compatible), Ollama (`ollama pull gpt-oss:20b`), LM Studio (`lms get openai/gpt-oss-20b`), y referencia PyTorch/Triton en el repositorio gpt-oss.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt-oss-20b | 21B / 3,6B (MoE) | no disponible | Apache 2.0 | Pesos abiertos en Hugging Face y Ollama |
| gpt-oss-120b | 117B / 5,1B (MoE) | no disponible | Apache 2.0 | Pesos abiertos; requiere GPU de 80 GB |
| Otros modelos de 20B de pesos abiertos | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa dentro de la misma familia es gpt-oss-120b, con 117.000 millones de parámetros totales y 5.100 millones activos, orientado a producción y razonamiento de alta capacidad en una sola GPU de 80 GB. gpt-oss-20b prioriza latencia baja y despliegue local. No se dispone en la información proporcionada de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato harmony; según la documentación, no funciona correctamente con otros formatos.
- La cadena de pensamiento (etiquetas think) está expuesta pero no debe mostrarse a usuarios finales.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje; conviene validar salidas en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe.
- Longitud de contexto: no disponible, lo que impide planificar cargas con ventanas largas sin verificación previa.
- Licencia Apache 2.0: permisiva para uso comercial, sin restricciones copyleft ni riesgo de patentes según la model card.
- El repositorio referenciado (crystalai35/gpt-oss-20b) es un espejo comunitario con 0 descargas y 0 likes; para producción conviene usar el repositorio oficial de OpenAI.
- El tamaño del repo (41,3 GB) corresponde a los pesos sin cuantizar; la inferencia con MXFP4 requiere aproximadamente 16 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crystalai35/gpt-oss-20b
- Modelo oficial: https://huggingface.co/openai/gpt-oss-20b
- Colección gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Model card (arXiv): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del proyecto: https://gpt-oss.com
- Repositorio GitHub: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guías (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
