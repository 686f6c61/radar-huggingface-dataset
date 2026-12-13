# JobOpportunitiesAPI/joa-advance

## Resumen

JOA Advance es un adaptador LoRA de extracción de información especializado en ofertas de empleo, desarrollado por Job Opportunities API (JOA), una empresa independiente con sede en Tesalónica (Grecia) que comercializa acceso por API a datos de ofertas de trabajo. El modelo parte de ibm-granite/granite-3.3-8b-instruct, un transformer de 8.000 millones de parámetros de IBM bajo licencia Apache 2.0, y se ha afinado con 38.488 ejemplos para una única tarea: leer el texto de una oferta de empleo y devolver 11 campos estructurados en JSON (título, empresa, ubicación, moneda, salario mínimo, máximo y periodo, seniority, tipo de remoto, fecha de publicación y si el anunciante es una agencia de colocación).

La relevancia del modelo es acotada pero clara: sustituye un prompt genérico sobre un modelo base por un extractor afinado que obtiene 92,7 puntos frente a 86,4 del granite sin ajustar en un arena de 250 ofertas reales evaluadas con dos modelos juez, y reduce la salida mediana de 266 a 123 tokens al responder directamente sin traza de razonamiento. Es, por tanto, un caso de estudio de destilación de tarea sobre un modelo abierto, no un asistente general.

El repositorio ocupa 0,2 GB (solo los pesos del adaptador, no el modelo base completo), no registra descargas ni likes en el momento de la consulta, y se publicó con fecha de creación del 6 de octubre de 2026 y última actualización del 4 de diciembre de 2026. La licencia es propia (JOA Model License), no Apache 2.0, aunque mantiene las obligaciones de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Granite 3.3) con adaptador LoRA de rango 16 |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 16 sobre el base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el repo solo contiene pesos safetensors del adaptador |
| Idiomas soportados | No disponible en la model card; el modelo base Granite 3.3 es multilingue, pero el afinado se ha evaluado solo sobre ofertas en el conjunto de JOA |
| Licencia | JOA Model License (licencia propia, con obligacion de atribucion visible); el base mantiene Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado durante una sola época sobre 38.488 ejemplos, aplicado sobre ibm-granite/granite-3.3-8b-instruct, un transformer decoder-only de 8.000 millones de parámetros. No se modifica la arquitectura del base: el adaptador inyecta matrices de bajo rango en las capas del modelo, de modo que en inferencia hay que cargar el base completo más el adaptador, o fusionarlos previamente.

Los datos de entrenamiento no son anotaciones humanas directas: los 11 campos se extrajeron con Qwen/Qwen3.5-27B (Apache 2.0) a partir de ofertas recopiladas por JOA, y solo se conservaron los ejemplos en los que el valor estaba fundamentado en el texto de la oferta (por ejemplo, un título o un salario que aparece literalmente). Se excluyeron las 250 ofertas del arena de evaluación y las 250 del conjunto de verificación. El entrenamiento se ejecutó en el supercomputador EuroHPC Discoverer+ (Sofia Tech Park, Bulgaria) con GPUs NVIDIA H200, mediante una asignación del programa AI Factories Playground (proyecto EHPC-AIF-2026PG01-1124). No se documenta RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida JSON.

## Capacidades

- Extracción de 11 campos estructurados en JSON a partir del texto de una oferta de empleo: título, empresa, ubicación, moneda salarial, salario mínimo, salario máximo, periodo salarial, seniority, tipo de remoto, fecha de publicación y condición de agencia de colocación.
- Respuesta directa sin traza de razonamiento larga: salida mediana de 123 tokens frente a 2.946 del modelo maestro Qwen3.5-27B en el mismo arena.
- Omisión controlada: deja vacío el campo cuando la oferta no lo declara, en lugar de inventarlo.
- Generación de texto conversacional heredada del base Granite 3.3, aunque no es el propósito del ajuste.
- Soporte de tool calling y function calling: no documentado para este adaptador; el base Granite 3.3 lo soporta, pero el afinado no se ha evaluado en esa capacidad.
- Capacidades de agente y razonamiento multi-paso: no evaluadas ni documentadas.
- Capacidades multilingües: no evaluadas; el conjunto de evaluación son ofertas de JOA y la model card no especifica idiomas.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enriquecimiento de un agregador de ofertas de empleo: dado el texto almacenado de cada oferta, el modelo devuelve el JSON con los 11 campos y permite construir índices filtrables por salario, seniority o remoto sin intervención manual. Es adecuado porque el ajuste se ha validado precisamente sobre texto almacenado de JOA, no sobre la página renderizada.
- Normalización de salarios para comparativas de mercado: extrae moneda, mínimo, máximo y periodo, lo que permite convertir rangos dispares a una unidad común y alimentar informes de bandas salariales por puesto y región.
- Detección de anunciantes que son agencias de colocación: el campo de agencia (96 puntos de precisión en la evaluación por campo) sirve para separar ofertas de empleadores finales de las de intermediarios en un pipeline de calidad de datos.
- Clasificación de modalidad de trabajo: el campo de tipo de remoto (91 puntos) permite etiquetar automáticamente ofertas como presenciales, híbridas o remotas para motores de búsqueda y alertas.
- Deduplicación y control de calidad de un feed: al extraer título y empresa de forma consistente se pueden agrupar ofertas duplicadas entre portales y detectar publicaciones repetidas por el mismo empleador.
- Alimentación de una API de datos de empleo: JOA comercializa acceso a datos de ofertas; este modelo puede procesar lotes de texto almacenado y devolver registros estructurados listos para servir por API, con la ventaja de una salida corta (123 tokens de mediana) que abarata el coste por registro.
- Extracción previa a un pipeline de moderación o cumplimiento: la fecha de publicación y la ubicación permiten filtrar ofertas caducadas o fuera de jurisdicción antes de otras comprobaciones, aunque la liveness debe verificarse por separado.

## Benchmarks y rendimiento

Datos publicados en la model card (arena de 250 ofertas reales, 11 campos, dos modelos juez, bootstrap emparejado, evaluado el 29 de septiembre de 2026; regla A):

| Modelo | Puntuación (regla A) | Rango 95% | Puesto de 84 | Tokens de salida (mediana) |
|---|---|---|---|---|
| JOA Advance | 92,7 | 91,6–93,9 | 2 | 123 |
| granite-3.3-8b-instruct sin ajustar | 86,4 | 84,4–88,2 | 20 | 266 |
| Qwen/Qwen3.5-27B (maestro) | 89,2 | 86,9–91,4 | 4 | 2.946 |

Puntuación por campo (regla A): título 99, empresa 96, ubicación 90, moneda salarial 93, salario mínimo 94, salario máximo 94, periodo salarial 95, seniority 83, tipo de remoto 91, fecha de publicación 84, agencia 96.

Conjunto de verificación (250 ofertas recientes, cada una verificada dos veces por Claude Opus contra la página en vivo y el flujo de solicitud; coincidencia exacta sobre las ofertas abiertas que los tres modelos respondieron; evaluado el 2 de octubre de 2026, n = 237): granite sin ajustar 71,4%, JOA Advance 84,7%, Qwen3.5-27B 86,3%. Sobre las 244 ofertas del arena que respondió el maestro, JOA Advance quedó 1,9 puntos por delante (rango 95% +0,5 a +3,5).

## Requisitos de hardware

- El repositorio solo contiene el adaptador LoRA (0,2 GB); para inferencia hay que cargar además el modelo base granite-3.3-8b-instruct completo.
- VRAM estimada para el base en precisión completa (BF16): aproximadamente 16 GB solo para pesos, más memoria para el contexto y el adaptador; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. Estas cifras son estimaciones a partir del tamaño del base, no datos publicados por el autor.
- GPU recomendadas: NVIDIA H200 (usada en el entrenamiento), A100 80 GB o H100 para servicio en BF16 con lotes grandes; RTX 4090 (24 GB) para BF16 con contexto moderado o para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 y en GPUs de 16 GB o más si se cuantiza el base; en 8 GB solo con cuantizaciones agresivas de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM o TGI con el base más el adaptador LoRA (ambos soportan adaptadores); llama.cpp u Ollama si se fusiona el adaptador en el base y se convierte a GGUF.
- Latencia y throughput: no publicados; la salida mediana de 123 tokens sugiere una generación corta, pero no hay cifras de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en extracción de ofertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JOA Advance | 8.000 M (base) + LoRA r16 | No disponible | 92,7 (arena), 84,7% (verificación) | JOA Model License (atribución obligatoria) | Pesos del adaptador en Hugging Face |
| granite-3.3-8b-instruct | 8.000 M | No disponible en esta ficha | 86,4 (arena), 71,4% (verificación) | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen/Qwen3.5-27B | 27.000 M (no confirmado) | No disponible en esta ficha | 89,2 (arena), 86,3% (verificación) | Apache 2.0 | Pesos completos en Hugging Face |

La comparación se limita a los tres modelos evaluados en la model card; no se dispone de datos de otros extractores especializados de ofertas de empleo.

## Limitaciones y advertencias

- El modelo lee el texto almacenado por JOA, no la página en vivo: la cabecera de la página, donde suelen estar el título, la ubicación y la fecha de publicación, puede faltar en la entrada, y un campo ausente no se puede extraer.
- No detecta ofertas cerradas: en el conjunto de verificación marcó algunas ofertas muertas como abiertas, porque el texto almacenado no contiene señal de cierre; la comprobación de vigencia debe hacerse por separado.
- La fecha de publicación es su campo más débil (84 frente a 88 del maestro Qwen3.5-27B).
- Las respuestas de referencia del entrenamiento provienen de un modelo (Qwen3.5-27B) y los jueces de evaluación también son modelos; los dos jueces, la referencia comprobada y los intervalos de confianza reducen el riesgo, pero no lo eliminan.
- Es un modelo de una sola tarea: extracción de ofertas de empleo, no un asistente general; su uso fuera de ese dominio no está validado.
- La licencia JOA Model License exige mostrar "Built with JOA Advance by Job Opportunities API" con enlace a https://jobopportunitiesapi.org en documentación, página about o interfaz, y en la model card de cualquier derivado; además obliga a mantener la licencia Apache 2.0 del base y prohíbe implicar respaldo de JOA.
- El modelo no está hecho, respaldado ni soportado por IBM.
- No hay datos publicados sobre sesgos, comportamiento multilingüe ni robustez ante texto adversarial.
- El repositorio no registra descargas ni likes, y la fecha de creación indicada (octubre de 2026) es posterior a la de los benchmarks citados; conviene verificar la vigencia de los artefactos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobOpportunitiesAPI/joa-advance
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Dataset del arena de extracción: https://huggingface.co/datasets/JobOpportunitiesAPI/joa-extraction-arena
- Sitio de Job Opportunities API: https://jobopportunitiesapi.org
- Licencia del modelo: LICENSE.md en el repositorio de Hugging Face
- Contacto general: hello@jobopportunitiesapi.org
- Contacto legal: luca@tzekos.eu
