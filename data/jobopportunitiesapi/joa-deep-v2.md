# JobOpportunitiesAPI/joa-deep-v2

## Resumen

JOA Deep v2 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por Job Opportunities API (JOA), una empresa independiente que comercializa acceso por API a datos de ofertas de empleo. El modelo resuelve una tarea muy concreta de extracción de información: recibe el texto de una oferta de trabajo y devuelve un objeto JSON con 11 campos estructurados (título, empresa, ubicación, moneda y rango salarial, antigüedad, tipo de trabajo remoto, fecha de publicación y si el anunciante es una agencia de contratación). Su relevancia radica en que aborda la extracción estructurada de ofertas de empleo como tarea de dominio específico, con un adaptador pequeño (repo de 0,3 GB) sobre un modelo base grande.

El modelo se entrenó del 10 al 18 de octubre de 2026 con la misma receta que la primera versión: LoRA de rango 16, una época y 60.000 ejemplos de entrenamiento. La versión 2 es un reentrenamiento de segunda pasada; los pesos están publicados, pero el autor indica explícitamente que esta variante no se ha vuelto a evaluar en el banco de pruebas de extracción, por lo que su calidad medida es desconocida. La evaluación publicada corresponde solo a los pesos de la v1.

La licencia es propia (JOA Model License) y permite uso comercial, modificación y redistribución a cambio de atribución visible con enlace a jobopportunitiesapi.org. El modelo base Qwen/Qwen3.8-27B se usa bajo Apache 2.0. El entrenamiento se realizó en el supercomputador EuroHPC Discoverer+ (GPUs NVIDIA H200) en Sofía Tech Park, Bulgaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | no disponible (adaptador LoRA; el base es de 27B según su denominación) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | JOA Model License (uso comercial con atribución); base Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen/Qwen3.8-27B, un transformer denso del equipo Qwen (Alibaba Cloud) bajo licencia Apache 2.0. El adaptador se entrenó durante una época sobre 60.000 ejemplos. Los datos de entrenamiento se generaron extrayendo los 11 campos objetivo con Qwen/Qwen3.5-27B a partir de ofertas de empleo recopiladas por JOA, conservando únicamente los ejemplos en los que el valor extraído estaba fundamentado en el texto de la oferta (por ejemplo, un título o un salario que aparece literalmente en el anuncio). Se excluyeron del entrenamiento las 250 ofertas del banco de evaluación (arena) y las 250 de verificación.

No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO) ni la composición detallada del dataset más allá de la descripción anterior. El modelo responde de forma directa, sin traza de razonamiento larga, lo que sugiere un ajuste orientado a la salida estructurada inmediata. El cómputo de entrenamiento se realizó en el supercomputador EuroHPC Discoverer+ con GPUs NVIDIA H200.

## Capacidades

- Extracción de información estructurada: devuelve un JSON con 11 campos (título, empresa, ubicación, moneda salarial, salario mínimo, máximo y periodo, antigüedad, tipo de trabajo remoto, fecha de publicación y si el anunciante es agencia de contratación).
- Manejo de campos ausentes: deja vacío el campo cuando la oferta no lo declara, en lugar de inventarlo.
- Salida directa sin traza de razonamiento prolongada.
- Especialización en texto de ofertas de empleo en el dominio de JOA.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enriquecimiento de agregadores de empleo: procesar en lote el texto de ofertas y obtener campos estructurados (salario, antigüedad, modalidad remota) para filtrar y comparar vacantes de forma automática.
- Normalización de salarios: extraer moneda, mínimo, máximo y periodo de cada oferta para construir series salariales comparables entre países y sectores.
- Detección de agencias de contratación: marcar las ofertas publicadas por intermediarios frente a las publicadas por la empresa contratante, útil para limpiar duplicados y sesgos en paneles de datos.
- Alimentación de motores de búsqueda de empleo: convertir texto libre en campos indexables para búsquedas facetadas por ubicación, seniority o modalidad remota.
- Monitorización de mercado laboral: agregar ofertas a lo largo del tiempo y calcular tendencias de salarios y demanda por rol a partir de los campos extraídos.
- Integración en pipelines de datos con la API de JOA: usar el adaptador para estructurar ofertas propias o de terceros antes de almacenarlas en bases de datos relacionales o almacenes analíticos.
- Validación de anuncios: comprobar que una oferta contiene la información mínima exigida (título, empresa, ubicación) antes de publicarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para esta variante en la información disponible. El autor indica explícitamente que los pesos de la v2 no se han vuelto a evaluar en el banco de extracción y que la evaluación publicada corresponde únicamente a la v1, por lo que no se traslada a estos pesos.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.8-27B completo.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; depende de la cuantización elegida para el base de 27B.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en NVIDIA H200; para inferencia se desconoce la recomendación del autor.
- Viabilidad en GPU de consumo: no disponible; dependerá de la cuantización del modelo base.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no documentadas por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de esta variante ni de alternativas comparables documentadas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Base | Tarea | Contexto | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| JOA Deep v2 | Qwen/Qwen3.8-27B (LoRA r16) | Extracción de campos de ofertas de empleo | no disponible | JOA Model License | No (pendiente de arena) |
| JOA Deep v1 | Qwen/Qwen3.8-27B (LoRA) | Extracción de campos de ofertas de empleo | no disponible | JOA Model License | Sí (250 ofertas, dos jueces) |
| Alternativas genéricas de extracción | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad no medida: los pesos de la v2 no se han evaluado en el banco de extracción; el autor advierte que su calidad es desconocida y recomienda usar la v1 si se necesita una puntuación publicada.
- Dominio restringido: diseñado exclusivamente para extraer campos de ofertas de empleo; no es un modelo de propósito general.
- Riesgo de alucinación: aunque se entrenó con ejemplos fundamentados en el texto, no hay garantía de que no rellene campos con valores no presentes en la oferta; conviene validar la salida contra el texto original.
- Idiomas: no se documenta qué idiomas soporta; el rendimiento fuera del dominio o idioma de entrenamiento es incierto.
- Contexto: no se especifica la longitud máxima de entrada; ofertas muy largas podrían truncarse.
- Licencia: el uso comercial exige atribución visible ("Built with JOA Deep v2 by Job Opportunities API") con enlace, en documentación, página "about" o interfaz, y en la model card de cualquier derivado; además hay que conservar la licencia Apache 2.0 del base y no implicar respaldo.
- Dependencia del base: hereda las limitaciones y sesgos de Qwen/Qwen3.8-27B, no documentados en esta ficha.
- Reproducibilidad: el adaptador requiere el modelo base exacto para funcionar; no se documentan cuantizaciones ni formatos alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobOpportunitiesAPI/joa-deep-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset del banco de evaluación (arena): https://huggingface.co/datasets/JobOpportunitiesAPI/joa-extraction-arena
- Sitio del autor: https://jobopportunitiesapi.org
- Contacto: hello@jobopportunitiesapi.org
- Contacto legal: luca@tzekos.eu
