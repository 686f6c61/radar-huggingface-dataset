# JobOpportunitiesAPI/joa-deep

## Resumen

JOA Deep es un adaptador LoRA de extracción de información especializado en ofertas de empleo, desarrollado por Job Opportunities API (JOA), una empresa de datos con sede en Tesalónica (Grecia). A partir del texto de una única oferta de trabajo, el modelo devuelve un objeto JSON con once campos estructurados: título, empresa, ubicación, moneda, salario mínimo, máximo y periodo, seniority, tipo de trabajo remoto, fecha de publicación y si el anunciante es una agencia de colocación. Cuando un campo no aparece en el texto, lo deja vacío en lugar de inventarlo.

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros de Alibaba Cloud bajo licencia Apache 2.0, sobre el que se aplica un adaptador LoRA de rango 16 entrenado durante una época con 60.000 ejemplos. El repositorio pesa solo 0,3 GB, lo que confirma que se distribuyen únicamente los pesos del adaptador y no el modelo base completo. La propuesta de valor es la eficiencia: respuestas de 111 tokens medianos frente a los 2.517 del modelo base sin ajustar, con una puntuación superior en la arena de extracción del propio autor.

Es relevante ahora porque demuestra un patrón habitual en la industria: especializar un modelo generalista grande mediante LoRA para una tarea acotada, reduciendo coste de inferencia y latencia sin sacrificar precisión. No obstante, el propio autor advierte de que el modelo es estadísticamente inferior a su variante pequeña (JOA Small) en la arena de evaluación y de que el campo de fecha de publicación es claramente deficitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.8-27B) con adaptador LoRA de rango 16 |
| Parametros totales | 27.000 millones (modelo base); adaptador LoRA de rango 16 (tamaño exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors del adaptador) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el entrenamiento se hizo sobre ofertas de empleo de JOA) |
| Licencia | JOA Model License (uso comercial permitido con atribución visible y enlace); modelo base Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un fine-tune mediante LoRA (rango 16, una época, 60.000 ejemplos) sobre Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros. No se modifica la arquitectura del modelo base: el adaptador inyecta matrices de bajo rango en las capas existentes, de modo que la inferencia requiere cargar el modelo base completo más el adaptador. El repositorio de 0,3 GB contiene únicamente los pesos del adaptador.

Los datos de entrenamiento se generaron de forma sintética pero anclada al texto: Qwen/Qwen3.5-27B (Apache 2.0) extrajo los once campos de ofertas recopiladas por JOA y solo se conservaron los ejemplos en los que el valor estaba literalmente respaldado por el texto de la oferta (por ejemplo, un título o un salario que aparece en él). Se excluyeron las 250 ofertas de la arena y las 250 del conjunto de verificación. El entrenamiento se ejecutó en el supercomputador EuroHPC Discoverer+ (Sofía Tech Park, Bulgaria) con GPUs NVIDIA H200, dentro de la asignación EHPC-AIF-2026PG01-1124. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida JSON. La innovación destacable es el formato de salida directa sin traza de razonamiento larga, que reduce drásticamente los tokens generados.

## Capacidades

- Extracción de información estructurada: devuelve un JSON con once campos (título, empresa, ubicación, moneda, salario mínimo, máximo y periodo, seniority, tipo remoto, fecha de publicación, indicador de agencia).
- Manejo explícito de campos ausentes: deja el valor vacío cuando la oferta no lo declara, en lugar de alucinar un dato.
- Salida directa sin cadena de razonamiento extensa: 111 tokens medianos por respuesta frente a 2.517 del modelo base.
- Generación de texto conversacional (pipeline declarado: text-generation, con tag conversational).
- Capacidad multilingüe: no disponible; no se documenta qué idiomas cubre el entrenamiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor lo describe explícitamente como modelo de una sola tarea.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Ingesta masiva de ofertas de empleo: procesar lotes de descripciones textuales y normalizarlas a JSON para alimentar un índice de búsqueda o un data warehouse; el bajo número de tokens de salida abarata el procesamiento a escala.
- Enriquecimiento de agregadores y bolsas de trabajo: completar campos estructurados (salario, seniority, modalidad remota) que en origen solo existen como texto libre, permitiendo filtros facetados en la interfaz.
- Detección de agencias de colocación: el campo de agencia (puntuación 96 en la arena) permite marcar anuncios de intermediarios y separarlos de las ofertas directas del empleador.
- Normalización salarial: extraer moneda, mínimo, máximo y periodo (puntuaciones 92, 93, 93 y 96) para construir comparativas salariales entre regiones y sectores.
- Pipelines de análisis del mercado laboral: alimentar dashboards de tendencias de contratación por rol, ubicación y modalidad a partir de corpus de anuncios.
- Clasificación de modalidad de trabajo: identificar remoto, híbrido o presencial (92 en la arena) para segmentar ofertas en portales y recomendadores.
- Preprocesado para sistemas de recomendación de empleo: convertir descripciones heterogéneas en vectores de atributos consistentes antes de aplicar modelos de matching candidato-oferta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (arena de 250 ofertas reales, once campos, dos modelos juez, bootstrap emparejado, evaluado el 2 de octubre de 2026):

| Modelo | Puntuación (regla A) | Rango 95% | Posición de 84 | Tokens de salida medianos |
|---|---|---|---|---|
| JOA Deep | 92,2 | 91,0–93,4 | 3 | 111 |
| Qwen3.8-27B sin ajustar | 88,7 | 86,5–90,8 | 9 | 2.517 |
| Qwen3.5-27B (generador de datos) | 89,2 | 86,9–91,4 | 4 | 2.946 |

Puntuación por campo (regla A): título 99, empresa 96, ubicación 90, moneda 92, salario mínimo 93, salario máximo 93, periodo salarial 96, seniority 86, tipo remoto 92, fecha de publicación 72, agencia 96.

Conjunto de verificación (250 ofertas recientes, verificadas dos veces por Claude Opus contra la página en vivo, coincidencia exacta sobre las ofertas abiertas que los tres modelos respondieron, n = 240): Qwen3.8-27B sin ajustar 82,2 %, JOA Deep 85,3 %, Qwen3.5-27B 86,1 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,3 GB, pero requiere cargar el modelo base de 27.000 millones de parámetros. En FP16/BF16 se estiman aproximadamente 54 GB de VRAM; en cuantización de 8 bits, unos 27 GB; en 4 bits, unos 14-16 GB (estimaciones a partir del tamaño del modelo base, no publicadas por el autor).
- GPUs recomendadas: NVIDIA H200 o H100 para FP16/BF16; A100 80 GB como alternativa; RTX 4090 (24 GB) solo con cuantización de 4 u 8 bits.
- Cabe en GPU de consumo: sí, con cuantización agresiva (4 bits) en tarjetas de 16 GB o más, siempre que se aplique el adaptador sobre el modelo base cuantizado.
- Opciones de despliegue: vLLM o TGI para servir el modelo base con el adaptador LoRA; llama.cpp u Ollama si se convierte el adaptador a GGUF; el pipeline declarado es text-generation.
- Latencia y throughput: no disponibles de forma directa; el dato de 111 tokens de salida medianos frente a 2.517 del modelo base implica una reducción superior a 20 veces en tokens generados por petición, lo que se traduce en un coste de decodificación proporcionalmente menor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JOA Deep | 27.000 M (base) + LoRA r16 | No disponible | 92,2 | JOA Model License (comercial con atribución) | Pesos del adaptador en HF |
| JOA Small | No disponible | No disponible | Superior a JOA Deep según el autor (sin cifra publicada) | No disponible | No disponible en esta información |
| Qwen3.8-27B sin ajustar | 27.000 M | No disponible | 88,7 | Apache 2.0 | Pesos completos en HF |
| Qwen3.5-27B | 27.000 M | No disponible | 89,2 | Apache 2.0 | Pesos completos en HF |

## Limitaciones y advertencias

- El modelo lee el texto almacenado por JOA, no la página en vivo: la cabecera de la página (donde suelen estar título, ubicación y fecha) puede faltar, y un campo ausente en la entrada no puede extraerse.
- No detecta ofertas cerradas: en el conjunto de verificación clasificó algunas ofertas muertas como abiertas, porque el texto almacenado no contiene señal de cierre. JOA comprueba la vigencia por separado.
- La fecha de publicación es un punto débil claro (72 frente a 92 del modelo base y 89 de JOA Small); no debe usarse para ese campo hasta un reentrenamiento.
- Mayor tamaño no implica mejor resultado: según el autor, está estadísticamente por detrás de JOA Small en la arena y cuesta mucho más ejecutarlo.
- Las respuestas de referencia y los jueces son modelos, no anotadores humanos; los dos jueces, la referencia verificada y los intervalos de confianza reducen el riesgo pero no lo eliminan.
- Es un modelo de una sola tarea: no es un asistente general y no debe emplearse fuera de la extracción de ofertas de empleo.
- Licencia: el uso comercial está permitido, pero exige mostrar "Built with JOA Deep by Job Opportunities API" con enlace a jobopportunitiesapi.org en documentación, página about o interfaz, y en la model card de cualquier derivado; además hay que conservar la licencia Apache 2.0 del modelo base y no implicar respaldo.
- Riesgo de alucinación en campos no presentes en el texto, mitigado por el entrenamiento anclado pero no eliminado; conviene validar la salida contra el texto original en producción.
- Idiomas cubiertos no documentados; el rendimiento fuera del dominio de las ofertas de JOA (otros portales, otros países) no está evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobOpportunitiesAPI/joa-deep
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de la arena de extracción: https://huggingface.co/datasets/JobOpportunitiesAPI/joa-extraction-arena
- Sitio del autor: https://jobopportunitiesapi.org
- Contacto general: hello@jobopportunitiesapi.org
- Asuntos legales: luca@tzekos.eu
