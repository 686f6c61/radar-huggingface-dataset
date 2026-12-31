# MerrinLabs/arielnet-gst-e4b-gguf

## Resumen

ArielNet GST E4B es un ajuste fino con LoRA del modelo google/gemma-4-E4B-it, desarrollado por MerrinLabs para tareas de contabilidad india y documentos GST (Goods and Services Tax, el impuesto indio sobre bienes y servicios). Treinta herramientas y un pipeline RAG lo usan como asistente en Merrin Base, el producto de automatización documental de Merrin Labs. La versión actual es v5 y es la primera que integra mejoras de recall en listados y de precisión en preguntas reformuladas.

El modelo se entrenó con QLoRA (rango 16, alpha 16) sobre Unsloth y después se fusionó con los pesos base y se cuantizó a Q4_K_M para llama.cpp. La ventana de contexto de entrenamiento es de 9.728 tokens y la distribución de los archivos contiene únicamente la cuantización Q4_K_M de 5,34 GB; no incluye proyección de visión ni audio. Es relevante ahora porque plantea un caso de uso muy concreto y acotado, la extracción y consulta de datos fiscales en documentos, con métricas de evaluación parciales pero reproducibles (respuesta, fuentes citadas, cifras exactas y rechazo ante preguntas sin respuesta).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible explícitamente; el modelo base google/gemma-4-E4B-it es un transformer de la familia Gemma 4 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 9.728 tokens de entrenamiento; contextos mayores pueden funcionar pero no se validan |
| Tipos de cuantizacion | Q4_K_M (única versión publicada) |
| Idiomas soportados | Inglés, hindi, tamil y árabe en entrenamiento; las evaluaciones cubren inglés principalmente |
| Licencia | Apache 2.0 (misma licencia que el modelo base; enlace a la licencia de Gemma 4 incluido en la model card) |
| Formato de pesos | GGUF (llama.cpp), chat template de Gemma 4 incrustado en el archivo |
| Tamaño del repositorio | 21,3 GB totales; archivo Q4_K_M de 5,34 GB |
| Método de ajuste | QLoRA (r 16, alpha 16), fusionado en los pesos base |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ajusta mediante QLoRA con las siguientes hiperparámetros: base en 4 bits, r 16, alpha 16, learning rate 2e-4, acumulación de gradiente 16, 2 épocas (452 pasos) y longitud máxima de secuencia de 9.728 tokens. Todo el ajuste se hizo en una única RTX 4070 de 12 GB con un pico de 9,29 GB de VRAM y aproximadamente 5,5 horas de entrenamiento. Los pesos resultantes se convirtieron a GGUF con la utilidad de llama.cpp en la revisión `d812350`.

El entrenamiento está orientado exclusivamente al dominio: preguntas sobre contabilidad y GST indias, recuperación de documentos, listado exhaustivo de coincidencias y redacción de SQL sobre tablas de libros contables. La model card indica que la mayor parte de los datos son preguntas en inglés, con algo de hindi, tamil y árabe, y que el modelo no se evaluó como modelo de chat general. No se documentan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Respuesta a preguntas sobre documentos contables y GST recuperados por un pipeline RAG, con citas de las fuentes.
- Rechazo explícito cuando los documentos no contienen la respuesta.
- Listado de todas las filas o pasajes que coinciden con un criterio, una línea por coincidencia, cada una con su fuente.
- Redacción de SQL consultando tablas de libros contables, o indicación de que las tablas no pueden responder la pregunta.
- Manejo de valores en conflicto: cuando dos documentos contienen cifras distintas, entrega ambos valores con su cita correspondiente (40/41 casos cuando el segundo valor está en otro documento).
- Capacidad multilingüe limitada a inglés, hindi, tamil y árabe, con predominancia de inglés.
- Soporte de tool calling / function calling: no documentado explícitamente en la model card.
- Agentes y razonamiento multi-paso: no documentado.
- Modo pensamiento (thinking): no documentado.
- Vision ni audio: no incluidos.

## Casos de uso

- Asistencia contable con RAG sobre documentos propios de un despacho: el modelo responde preguntas sobre facturas, extractos bancarios y declaraciones, cita cada fuente y se niega a responder cuando los documentos no cubren la pregunta. Es adecuado porque se ajustó específicamente para ese flujo.
- Verificación de totales GST: compara cifras de facturas, recibos bancarios y declaraciones; útil para detectar incoherencias, aunque las cifras deben revisarse contra los documentos fuente.
- Generación de consultas SQL sobre tablas de libros contables: el modelo traduce preguntas en lenguaje natural a SQL y avisa cuando las tablas disponibles no contienen la información necesaria.
- Listados exhaustivos de movimientos: "enumera todas las facturas relacionadas con X" o "todos los documentos de un periodo", devolviendo una línea por coincidencia con su referencia. Es más útil con puzzles de alcance moderado, ya que el recall de "find-all" baja en grandes volumenes.
- Auditoría y detección de discrepancias: ante dos documentos con cifras distintas, entrega ambos valores citados, lo que facilita la conciliación manual.
- Automatización en Merrin Base: el modelo es el asistente por defecto de Merrin Base, así que sirve como backend de un producto en producción (descargas: 1.321 en la fecha del registro).
- Soporte en hindi y otras lenguas indias: atención a contables o contribuyentes en hindi, tamil y árabe en consultas acotadas al dominio fiscal.

## Benchmarks y rendimiento

La model card publica una evaluación comparativa entre el modelo base cuantizado a Q4_K_M ("Stock") y las versiones v4 y v5, medida en Merrin Base 0.3.2. Todas las métricas se calculan sobre conjuntos pequeños (entre 1 y 775 elementos) y los conjuntos GST y "disagreeing documents" proceden del mismo generador que los datos de entrenamiento.

| Conjunto | Métrica | Stock | v4 | v5 |
|---|---|---|---|---|
| gst | respuesta | 23/25 | 24/25 | 23/25 |
| gst | fuentes | 16/36 | 28/36 | 29/36 |
| gst | numérica | 13/22 | 21/22 | 21/22 |
| gst | rechazos | 7/9 | 9/9 | 9/9 |
| gst reformuladas (cuatro meses nuevos) | respuesta | 180/224 | 208/224 | 213/224 |
| accounting | todas las métricas | todas | todas | todas |
| attacks | respuesta, fuentes, numérica, rechazos | todas | todas | todas |
| attacks | conflict recall | 1/1 | 1/1 | 0/1 |
| legal | respuesta, numérica, rechazos | todas | todas | todas |
| legal | fuentes | 38/38 | 37/38 | 37/38 |
| versions | fuentes | 13/13 | 13/13 | 12/13 |
| tally | respuesta | 2/2 | 1/2 | 2/2 |
| tally | numérica | 5/5 | 5/5 | 4/5 |
| wide (cartas en seis idiomas) | find-all recall | 387/775 | 331/775 | 353/775 |
| documentos en conflicto, valor en otro documento | ambos valores citados | 33/41 | 38/41 | 40/41 |
| documentos en conflicto, valor en el mismo documento | ambos valores citados | 15/41 | 31/41 | 26/41 |

No se publican resultados de MMLU, HumanEval, GSM8K ni de benchmarks generalistas; la model card indica explícitamente que el modelo no se evaluó como chat general.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M (5,34 GB de pesos): alrededor de 6-8 GB con contexto moderado; la model card no publica cifras exactas.
- Cabe en GPUs de consumo: se desarrolla y publica como versión Q4_K_M para llama.cpp y puede ejecutarse en tarjetas como la RTX 4070 de 12 GB usada en el entrenamiento.
- GPU recomendadas: no disponibles de forma específica; al ser un modelo pequeño en GGUF, funciona en GPUs consumer con ≥6-8 GB.
- Opciones de despliegue: `llama-server` con soporte de gemma4 (probado con build d812350), directamente vía `llama.cpp`. Ollama, vLLM o TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles. La model card solo documenta el coste de entrenamiento (≈5,5 h en una RTX 4070).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArielNet GST E4B v5 (este modelo) | No disponible; base google/gemma-4-E4B-it | 9.728 tokens | Ajuste QLoRA para contabilidad y GST india con RAG | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | Modelo generalista | Apache 2.0 | Pesos originales y cuantizaciones comunitarias |
| ArielNet GST E4B v4 | No disponible | 9.728 tokens | Versión anterior; menor recall en find-all y menor precisión en preguntas reformuladas | Apache 2.0 | Tag v4 en el mismo repositorio |
| AriNet GST E4B v2/v3 | No disponible | No disponible | Versiones previas | Apache 2.0 | Tags v2 y v3 en el mismo repositorio |

La comparativa con otros modelos de contabilidad india es "no disponible" en la información proporcionada. En las métricas publicadas frente al base stock, ArielNet GST gana en fuentes citadas (29/36 frente a 16/36), cifras exactas (21/22 frente a 13/22) y rechazos (9/9 frente a 7/9), pero el stock obtiene mejor recall en listados amplios ("wide" 387/775 frente a 353/775) y en documentos con valores en conflicto dentro del mismo documento (15/41 frente a 26/41 de v5).

## Limitaciones y advertencias

- Cifras erróneas con alta confianza en algunas preguntas GST: a veces suma cobros de facturas en lugar de recibos bancarios, o toma impuesto en efectivo de tablas de libros en lugar de la declaración presentada. Verificar totales contra los documentos fuente.
- Documentos en conflicto: si ambos valores están en el mismo documento, falla al citar el segundo en aproximadamente cuatro de cada diez casos (v4 fallaba en uno de cada cuatro; v5 empeora respecto a v4 en esta métrica).
- Listas largas: el recall de "find-all" en conjuntos amplios es inferior al del modelo base (353/775 frente a 387/775).
- Inyección de prompts: la model card indica que superó un conjunto reducido de ataques en tres ejecuciones, y advierte de que no es prueba de resistencia. Recomienda usar controles externos (checklist de 30 controles publicado por Merrin).
- Rechazo excesivo: a veces se niega a responder preguntas que los documentos o tablas sí responden.
- Evaluación pequeña: cada métrica cuenta entre 1 y 775 elementos; los conjuntos GST y de "documentos en conflicto" proceden del mismo generador que los datos de entrenamiento, así que el rendimiento en documentos reales puede ser peor.
- Idioma: el entrenamiento está dominado por inglés; hindi, tamil y árabe aparecen de forma parcial y sin evaluación cuantitativa detallada.
- No es asesoramiento fiscal ni legal.
- Conflicto de licencias: la model card cita Apache 2.0 y enlaza la licencia de Gemma 4; conviene revisar los términos de la licencia de Gemma 4 antes de uso comercial.
- Base en un modelo "E4B" del que no se han publicado parámetros totales ni activos en la información suministrada; no debe usarse el recuento de parámetros sin verificar para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/MerrinLabs/arielnet-gst-e4b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Merrin Base: https://merrin.xyz/base/
- Merrin Base para despachos contables: https://merrin.xyz/base/articles/ai-for-accounting-firms/
- Checklist de inyección de prompts: https://merrin.xyz/base/articles/prompt-injection-checklist/
- Versiones anteriores: tags `v2`, `v3` y `v4` en el mismo repositorio de Hugging Face.
