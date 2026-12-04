# JobOpportunitiesAPI/joa-advance-v2

## Resumen

JOA Advance v2 es un adaptador LoRA de extracción de información especializado en el procesamiento de ofertas de empleo. Lo desarrolla Job Opportunities API (JOA), una empresa independiente dedicada a la venta de acceso API a datos de ofertas de empleo. El modelo parte de ibm-granite/granite-3.3-8b-instruct, un transformer denso de 8.000 millones de parámetros de IBM con licencia Apache 2.0, y se ha ajustado para una tarea muy concreta: leer el texto de una oferta de empleo y devolver 11 campos estructurados en JSON.

El modelo resuelve el problema de la normalización y extracción de datos no estructurados en el dominio del empleo: título, empresa, ubicación, moneda y rango salarial, antigüedad, modalidad remota, fecha de publicación y si el anunciante es una agencia de colocación. Cuando un campo no aparece en el texto, lo deja vacío, lo que reduce el riesgo de inferencia no fundamentada. Responde de forma directa, sin trazas largas de razonamiento.

La relevancia de esta versión es limitada y debe interpretarse con cautela: se trata de un reentrenamiento de segunda pasada (JOA Advance v1) con la misma receta, entrenado entre el 10 y el 18 de octubre de 2026, pero cuyos pesos no han vuelto a evaluarse en el banco de pruebas de extracción. El autor reconoce explícitamente que la calidad de esta variante es desconocida hasta que se repita la evaluación. El repositorio ocupa 0,2 GB, lo que corresponde únicamente a los pesos del adaptador, no al modelo base completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 3.3 8B Instruct) con adaptador LoRA de rango 16 |
| Parámetros totales | 8.000 millones en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros no especificado |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no declarada en la model card) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | JOA Model License (licencia propia basada en el modelo base Apache 2.0) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 16 sobre ibm-granite/granite-3.3-8b-instruct, un transformer denso de IBM. El entrenamiento consistió en una única época sobre 38.488 ejemplos de entrenamiento. Los datos se generaron extrayendo campos con Qwen/Qwen3.5-27B (licencia Apache 2.0) a partir de ofertas de empleo recopiladas por JOA, y se conservaron únicamente aquellos ejemplos cuyos campos estaban fundamentados en el texto de la oferta (por ejemplo, un título o un salario que aparecía literalmente en el anuncio). Se excluyeron del conjunto de entrenamiento las 250 ofertas del banco de evaluación y las 250 de verificación.

El cómputo de entrenamiento se realizó en el supercomputador EuroHPC Discoverer+ en Bulgaria, con GPUs NVIDIA H200, a través de una asignación de acceso AI Factories Playground (proyecto EHPC-AIF-2026PG01-1124). No se documenta en la model card el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del ajuste supervisado con LoRA.

## Capacidades

- Extracción de información estructurada: devuelve 11 campos en JSON a partir del texto de una oferta de empleo (título, empresa, ubicación, moneda, salario mínimo, máximo y periodo, antigüedad, modalidad remota, fecha de publicación y detección de agencia de colocación).
- Extracción conservadora: deja vacío un campo cuando la oferta no lo declara, en lugar de inferirlo.
- Respuesta directa sin cadena de razonamiento larga.
- Generación de texto conversacional, heredada del modelo base Granite 3.3 8B Instruct.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (aunque el modelo base lo soporta, no se declara para este adaptador).
- Capacidades de agente y razonamiento multi-paso: no disponibles; el adaptador está diseñado para una tarea de extracción puntual.
- Capacidades multilingües: no disponibles; no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Normalización de ofertas de empleo en pipelines de agregación: el modelo convierte texto libre de anuncios en registros JSON con campos homogéneos, lo que permite indexar y comparar ofertas en una base de datos estructurada.
- Enriquecimiento de datasets de ofertas para análisis de mercado laboral: al extraer salario, antigüedad y modalidad remota de forma consistente, facilita estudios sobre rangos salariales por sector o región.
- Detección de anuncios de agencias de colocación: el campo específico permite filtrar ofertas publicadas por intermediarios y separarlas de las de empleadores directos.
- Construcción de motores de búsqueda de empleo: los campos extraídos alimentan filtros facetados (ubicación, salario, remoto, antigüedad) sobre el corpus de ofertas.
- Monitorización de tendencias salariales: la extracción de moneda, mínimo, máximo y periodo permite agregar y comparar rangos salariales a lo largo del tiempo.
- Integración en productos de API de datos de empleo: dado que la licencia permite uso comercial y productos alojados, el adaptador puede incorporarse a servicios de pago que ofrezcan extracción estructurada a terceros.
- Evaluación y control de calidad de datos: el comportamiento conservador (campos vacíos cuando no hay evidencia) lo hace adecuado para procesos donde la precisión prima sobre la cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para esta versión. La model card indica explícitamente que estos pesos no han vuelto a evaluarse en el banco de extracción y que las cifras publicadas corresponden únicamente a la versión v1. No se dispone de resultados de MMLU, HumanEval, GSM8K ni de métricas de extracción para JOA Advance v2.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA (0,2 GB) debe cargarse junto con el modelo base Granite 3.3 8B. Para el modelo base en precisión completa (FP16) se estiman en torno a 16 GB de VRAM; con cuantización de 8 bits, unos 8-9 GB; con 4 bits, unos 5-6 GB. Estas cifras son estimaciones para el modelo base y no están confirmadas en la model card.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento), A100, H100 para despliegue en producción; RTX 4090 (24 GB) puede alojar el modelo base en FP16 o cuantizado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 y en GPUs con 8 GB o más si se cuantiza el modelo base, aunque no se documenta en la model card.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base con el adaptador cargado; no se especifican opciones oficiales en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JOA Advance v2 | 8B (base) + LoRA r16 | no disponible | Extracción de ofertas de empleo | JOA Model License (atribución obligatoria) | Pesos publicados, sin evaluación |
| JOA Advance v1 | 8B (base) + LoRA | no disponible | Extracción de ofertas de empleo | JOA Model License | Pesos publicados, con evaluación publicada |
| ibm-granite/granite-3.3-8b-instruct | 8B | no disponible en esta ficha | Generación de texto general e instrucciones | Apache 2.0 | Público en Hugging Face |

La comparación con alternativas de la misma categoría (modelos de extracción de información para ofertas de empleo) no está disponible en la información proporcionada. El modelo base Granite 3.3 8B Instruct es la referencia natural, pero no se dispone de sus especificaciones completas ni de resultados comparativos en esta ficha.

## Limitaciones y advertencias

- Calidad no verificada: los pesos de esta versión no han sido evaluados en el banco de extracción; el autor declara que su calidad es desconocida hasta que se repita la evaluación. Para uso en producción se recomienda la versión v1, que sí tiene métricas publicadas.
- Riesgo de alucinación: aunque el entrenamiento filtró ejemplos no fundamentados, el modelo puede generar valores plausibles pero ausentes en el texto; el comportamiento conservador no está garantizado en todos los casos.
- Sesgos conocidos: no se documentan análisis de sesgo en la model card; el modelo hereda los sesgos del modelo base y de los datos de ofertas de empleo recopilados por JOA.
- Limitaciones de idioma: no se declaran idiomas soportados; no hay garantía de rendimiento fuera del idioma o idiomas de los datos de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no se declara; ofertas muy largas podrían truncarse según la configuración del modelo base.
- Restricciones de licencia: la JOA Model License exige mostrar "Built with JOA Advance v2 by Job Opportunities API" con enlace en documentación, página about o interfaz de usuario, y en la model card de cualquier derivado. Se debe conservar la licencia Apache 2.0 del modelo base y no implicar respaldo de IBM ni de JOA.
- Caveat de producción: al ser un adaptador LoRA, requiere cargar el modelo base Granite 3.3 8B, lo que implica dependencia de la disponibilidad y licencia de IBM.
- Fecha de creación futura: la model card indica fechas de 2026; verificar la vigencia y el estado real del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobOpportunitiesAPI/joa-advance-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Banco de evaluación de extracción: https://huggingface.co/datasets/JobOpportunitiesAPI/joa-extraction-arena
- Sitio web de Job Opportunities API: https://jobopportunitiesapi.org
- Contacto general: hello@jobopportunitiesapi.org
- Contacto legal: luca@tzekos.eu
