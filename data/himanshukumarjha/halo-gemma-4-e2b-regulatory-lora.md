# HIMANSHUKUMARJHA/halo-gemma-4-e2b-regulatory-lora

## Resumen

Halo-gemma-4-e2b-regulatory-lora es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-4-E2B-it, desarrollado por el usuario HIMANSHUKUMARJHA para la competición White Circle Halo (categoría ft-gemma). El adaptador está especializado en una tarea muy concreta: dada una serie de extractos numerados de regulaciones federales de EE. UU. (36 CFR), rellena tres huecos numéricos y devuelve JSON estricto con los identificadores de cláusula que respaldan la respuesta, devolviendo null cuando ninguna cláusula coincide. No es un modelo de interpretación legal.

El interés del modelo es doble. Por un lado, demuestra cómo un ajuste fino pequeño (150 pasos, LoRA de rango 16 sobre atención, BF16) puede transformar un modelo generalista en un extractor de esquema estricto: la coincidencia exacta estricta pasa de 0/84 en el modelo base a 77/84 en el adaptador. Por otro lado, sirve como ejemplo reproducible de evaluación rigurosa con partición por partes completas del CFR y métricas pareadas entre base y adaptador.

El repositorio es de tamaño 0.0 GB (solo pesos del adaptador), con licencia Apache 2.0 y librería PEFT. No hay datos publicados sobre idiomas soportados ni sobre el número total de parámetros del modelo base en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base: google/gemma-4-E2B-it) |
| Parametros totales | no disponible (adaptador LoRA; parámetros del base no especificados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 sobre las capas de atención del modelo base google/gemma-4-E2B-it (commit 4adf15748de9e1a0097b6274cee9c15836c41c37), con alpha 32, atención en modo eager y precisión BF16. El entrenamiento SFT se ejecutó durante 150 pasos en una sola GPU H100, con batch size 4 y acumulación de gradiente 2, semillas de entrenamiento y de datos 64831. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO; se trata de un ajuste supervisado puro sobre una tarea de extracción.

Los datos provienen de extractos de dominio público del 36 CFR recopilados con Firecrawl. El dataset HIMANSHUKUMARJHA/halo-gemma-policy-extraction se divide por partes completas del CFR antes de generar ejemplos, de modo que ninguna parte usada en evaluación aparece en entrenamiento. La innovación técnica principal no está en la arquitectura sino en el formato de salida: el adaptador aprende a emitir un objeto JSON estricto con tres valores numéricos y los IDs de cláusula de evidencia, o null si no hay coincidencia, lo que lo convierte en un componente fiable para pipelines de extracción estructurada.

## Capacidades

- Extracción estructurada de valores numéricos a partir de extractos regulatorios numerados (36 CFR).
- Generación de JSON estricto con tres huecos numéricos y lista de IDs de cláusula de evidencia.
- Detección de ausencia de coincidencia: devuelve null cuando ninguna cláusula responde a la pregunta.
- Cumplimiento de esquema: 100% de JSON válido en modo greedy según la evaluación del autor.
- Tarea de extracción cerrada y acotada; no es un modelo de interpretación legal ni de asesoramiento jurídico.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Extracción de umbrales regulatorios en pipelines documentales: el adaptador recibe extractos numerados del 36 CFR y devuelve los valores numéricos junto con los IDs de cláusula, lo que permite poblar bases de datos de cumplimiento de forma automatizada.
- Auditoría de citas normativas: al devolver los IDs de evidencia en el propio JSON, un sistema posterior puede verificar que cada valor extraído está respaldado por una cláusula concreta, reduciendo el trabajo de revisión manual.
- Enriquecimiento de bases de conocimiento legales: integrado en un ETL que procesa partes completas del CFR, el adaptador genera registros estructurados listos para indexar en un motor de búsqueda o grafo de conocimiento.
- Control de calidad de extracciones previas: dado un conjunto de preguntas y extractos ya procesados, se puede ejecutar el adaptador para contrastar valores y detectar discrepancias en los registros existentes.
- Filtrado de preguntas sin respuesta: el comportamiento de devolver null ante preguntas sin cláusula coincidente lo hace útil como paso de descarte en pipelines que no deben inventar valores.
- Prototipado de asistentes de cumplimiento normativo: sirve como módulo de extracción dentro de un sistema mayor (RAG sobre normativa) donde la generación de lenguaje natural la realiza otro modelo y este adaptador se limita a la parte estructurada.
- Evaluación comparativa de ajuste fino: por su receta reproducible (150 pasos, LoRA rango 16, H100), es un caso de referencia para equipos que quieran medir cuánto mejora un adaptador pequeño en tareas de esquema estricto.

## Benchmarks y rendimiento

Resultados publicados por el autor. La coincidencia exacta estricta exige que el objeto completo, incluidos los IDs de evidencia, coincida; una respuesta inválida no recibe crédito parcial. Valores como media ± desviación estándar poblacional sobre las semillas 64831, 64832 y 64833.

| Metrica | Base greedy | Adaptador greedy | Base muestreado | Adaptador muestreado |
|---|---:|---:|---:|---:|
| Coincidencia exacta estricta | 0.00 ± 0.00% | 91.67 ± 0.00% | 0.00 ± 0.00% | 90.48 ± 0.97% |
| Coincidencia exacta laxa | 17.86 ± 0.00% | 91.67 ± 0.00% | 19.44 ± 1.12% | 90.48 ± 0.97% |
| JSON válido estricto | 0.00 ± 0.00% | 100.00 ± 0.00% | 0.00 ± 0.00% | 99.60 ± 0.56% |
| JSON válido laxo | 32.14 ± 0.00% | 100.00 ± 0.00% | 30.16 ± 1.12% | 99.60 ± 0.56% |
| Precisión GSM8K | 12.50 ± 0.00% | 12.50 ± 0.00% | 13.89 ± 1.96% | 12.50 ± 0.00% |

El conjunto de evaluación consta de 84 preguntas de extracción retenidas y 24 preguntas GSM8K. El autor advierte que la prueba GSM8K es un chequeo pequeño que solo pide el número final y no constituye una puntuación de benchmark completa. El parseo laxo recuperó 27/84 respuestas válidas según esquema del base, de las cuales 15/84 eran coincidencias exactas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende del modelo base google/gemma-4-E2B-it y de su cuantización, no del adaptador (que ocupa 0.0 GB en el repositorio).
- GPU recomendadas: el autor entrenó en una H100; para inferencia no se publican requisitos. Al ser un adaptador LoRA, la GPU necesaria viene determinada por el base.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño y cuantización del base.
- Opciones de despliegue: PEFT (carga del adaptador sobre el base), con posibilidad de fusionar el adaptador y servir con frameworks estándar de inferencia; no se documentan configuraciones concretas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparación más directa es contra su propio modelo base, google/gemma-4-E2B-it, sobre la tarea de extracción regulatoria:

| Modelo | Tipo | Coincidencia exacta estricta (greedy) | JSON válido estricto (greedy) | Licencia |
|---|---|---:|---:|---|
| google/gemma-4-E2B-it (base) | Modelo completo | 0/84 (0.00%) | 0/84 (0.00%) | no disponible en la información |
| Halo-gemma-4-e2b-regulatory-lora | Adaptador LoRA | 77/84 (91.67%) | 84/84 (100.00%) | apache-2.0 |

No se han identificado en la información disponible otros adaptadores o modelos de extracción regulatoria comparables.

## Limitaciones y advertencias

- El propio autor indica que no es un modelo de interpretación legal; no debe usarse para asesoramiento jurídico ni para decisiones de cumplimiento sin revisión humana.
- Dominio muy restringido: entrenado sobre extractos del 36 CFR de EE. UU.; su comportamiento fuera de ese corpus o de ese formato de pregunta no está validado.
- El rendimiento se mide con un conjunto de 84 preguntas; la varianza estadística es relevante y no se han publicado evaluaciones en otros dominios.
- El chequeo GSM8K (24 preguntas) no muestra mejora frente al base y no constituye una evaluación completa de razonamiento matemático.
- Riesgo de alucinación en valores numéricos: aunque el adaptador devuelve null cuando no hay coincidencia, no hay garantía formal de que los valores extraídos sean correctos en casos límite; la validación de los IDs de evidencia es imprescindible en producción.
- Idiomas soportados no documentados; no se recomienda asumir multilingüismo.
- Licencia Apache 2.0 para el adaptador, pero el uso del modelo base puede estar sujeto a sus propios términos, que no se detallan en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/halo-gemma-4-e2b-regulatory-lora
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/HIMANSHUKUMARJHA/halo-gemma-policy-extraction/tree/7995afd53e84a39512b3f68bcb0d3e7569900c53
- Receta y código de evaluación: https://github.com/himanshu748/halo/tree/ft-gemma/competition/ft_gemma
- Puntuaciones completas pareadas: https://github.com/himanshu748/halo/blob/ft-gemma/competition/ft_gemma/artifacts/scores.json
