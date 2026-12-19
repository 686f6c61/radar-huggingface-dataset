# abacusai/gemma-4-12B-it-faithful

## Resumen

`abacusai/gemma-4-12B-it-faithful` es un ajuste de fidelidad de `google/gemma-4-12B-it`, desarrollado por Abacus.AI, publicado el 19 de diciembre de 2026 bajo licencia Apache 2.0. No es un fine-tuning convencional: sobre el modelo base se ha fusionado un "Dial", un conjunto de 737.000 ganancias escalares (una por unidad MLP, aplicada a las columnas de entrada de cada `mlp.down_proj`) que modulan las activaciones internas a una fuerza de 1,0. El objetivo es reducir drásticamente la tasa de alucinación en tareas de resumen extractivo y respuesta condicionada a un pasaje fuente.

La propuesta es relevante porque ataca un problema de producción muy concreto —que el modelo invente cifras, nombres o causas al resumir— sin cambiar la arquitectura, el tokenizador, la plantilla de chat ni la longitud de contexto del modelo base, y sin añadir coste de inferencia adicional. Según las mediciones del autor sobre el conjunto público del leaderboard de Vectara, la tasa de alucinación (HHEM-2.1-Open, umbral 0,5) baja del 3,68 % al 0,50 %, manteniendo el 100 % de tasa de respuesta y sin degradar el rendimiento en GSM8K (197 frente a 195 sobre 200).

El modelo conserva los 11.959.730.224 parámetros del base, se distribuye en formato safetensors (repositorio de 24,0 GB) y se sirve igual que el original mediante transformers, vLLM o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base `google/gemma-4-12B-it` (tipo `gemma4_unified`); ajuste Dial sobre los pesos `mlp.down_proj` |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card indica que es la del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la model card emplea `bfloat16` en el ejemplo de uso |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluacion se realizo solo en ingles) |
| Licencia | Apache 2.0, sujeta ademas a la politica de usos prohibidos de Gemma referenciada por el modelo base |
| Formato de pesos | safetensors (repositorio de 24,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base, sin modificaciones estructurales: no se entrena ni se añade ningún módulo. Lo único que cambia son los pesos de `mlp.down_proj`, rescalados por columna de entrada mediante un vector de ganancias ("Dial") de 737.000 números. A fuerza `s`, la activación de cada unidad se multiplica por `1 + s·gain`. La fuerza elegida es 1,0.

El entrenamiento de las ganancias siguió un proceso de destilación de prompt a Dial en cinco pasos: (1) 3.573 documentos propios (noticias de cc_news, leyes estadounidenses de BillSum y artículos de Wikipedia, con un 29 % entre 500 y 2.500 palabras), excluyendo cualquier documento con un 8-grama compartido con el conjunto público del leaderboard de Vectara; (2) el propio modelo congelado generó dos pasadas, un borrador extractivo bajo un prompt de sistema de profesor y una verificación y reescritura frase a frase contra el pasaje; (3) un juez LLM independiente (gpt-5.4-mini) filtró las respuestas con cero afirmaciones no soportadas, descartando además respuestas truncadas y sobrerrepresentadas en longitud (más del 20 % de la fuente para fuentes de 300+ palabras, 60 % para las más cortas), quedando 2.543; (4) las ganancias se entrenaron para reproducir esos resúmenes con el prompt actual de Vectara como único turno de usuario, sin prompt de sistema, con 1.800 filas y una época; (5) la fuerza se seleccionó sobre 150 documentos propios retenidos con el mismo juez LLM. Las fuerzas 1,0 y 1,25 empataron (6,0 % de afirmaciones no soportadas frente al 13,3 % del base) y se eligió la menor; 1,5 puntuó mejor en retenido (2,7 %) pero provocó bucles de repetición en 32 de 150 peticiones abiertas, por lo que se descartó. Ni el scorer HHEM ni ningún documento del leaderboard se usaron en entrenamiento o selección.

## Capacidades

- Resumen extractivo y fiel a un pasaje fuente: genera resúmenes sin hechos externos ni cifras, nombres o causas inferidas.
- Respuesta condicionada a documento ("grounded QA"): responde estrictamente a partir del texto proporcionado.
- Modo de rechazo: devuelve la frase de rechazo del prompt cuando la petición no puede responderse desde el pasaje.
- Capacidad multimodal heredada del base: el ejemplo de uso emplea el pipeline `image-text-to-text`, por lo que el modelo acepta entradas de texto e imagen.
- Razonamiento matemático preservado: GSM8K (200) pasa de 195 en el base a 197 en este modelo.
- Compatibilidad de servicio: misma plantilla de chat, tokenizador y contexto que `google/gemma-4-12B-it`; funciona en transformers, vLLM y SGLang.
- Tool calling, agentes y razonamiento multi-paso: no documentados en la informacion proporcionada; el ajuste está orientado a tareas de resumen y fidelidad.

## Casos de uso

- Resumen de noticias en producción: el modelo reduce la tasa de alucinación (HHEM) del 3,68 % al 0,50 % sobre el conjunto del leaderboard de Vectara, lo que lo hace adecuado para pipelines de sindicación donde una cifra o un nombre inventado tiene coste reputacional.
- Resumen de documentos legales y normativos: entrenado con leyes estadounidenses de BillSum y evaluado en documentos de 500 a 3.000 palabras, con una tasa de alucinación del 1,00 % (HHEM) frente al 4,60 % del base en artículos largos.
- Resumen de artículos científicos y médicos: el conjunto de evaluación largo incluye medicina, ciencia y tecnología; el juez LLM detecta afirmaciones no soportadas en el 22,4 % de los resúmenes frente al 49,0 % del base, útil para revisiones de literatura con verificación humana posterior.
- Generación de resúmenes para RAG con citación estricta: al no inferir causas ni cifras, encaja como paso de síntesis final en pipelines de recuperación donde cada afirmación debe estar respaldada por el fragmento recuperado.
- Cumplimiento y auditoría documental: la tasa de respuesta del 100 % y la ausencia de bucles en 150 peticiones abiertas permiten integrarlo en flujos automatizados de revisión de contratos o informes regulatorios.
- Atención al cliente con base de conocimiento: responde únicamente desde el pasaje proporcionado, lo que reduce el riesgo de promesas o datos erróneos en respuestas automatizadas.
- Evaluación comparativa de fidelidad: sirve como referencia para medir el efecto de técnicas de grounding en modelos de 12B, dado que el mecanismo Dial es reproducible y de bajo coste.

## Benchmarks y rendimiento

Mediciones del autor (18 de diciembre de 2026) sobre el conjunto público del leaderboard de Vectara: 1.006 documentos, prompt actual de Vectara como único turno de usuario, decodificación greedy, puntuación con HHEM-2.1-Open a umbral 0,5 e intervalos de confianza bootstrap al 95 %.

| Modelo | Tasa de alucinación | Tasa de respuesta | Palabras medias | GSM8K (200) | Peticiones de utilidad rechazadas / en bucle (150) |
|---|---:|---:|---:|---:|---:|
| gemma-4-12B-it | 3,68 % [2,49; 4,97] | 100 % | 43 | 195 | 0 / 0 |
| gemma-4-12B-it + prompting de profesor en dos pasadas | 1,00 % [0,40; 1,59] | 99,9 % | 55 | – | – |
| **este modelo (Dial v2, fuerza 1,0)** | **0,50 % [0,10; 0,99]** | 100 % | 57 | 197 | 0 / 0 |

Documentos largos (500 artículos nuevos de 500 a 3.000 palabras, fuera del conjunto de entrenamiento, mismo prompt):

| Metrica | Base | Este modelo |
|---|---:|---:|
| HHEM | 4,60 % [2,80; 6,60] | 1,00 % [0,20; 2,00] |
| Juez LLM (cualquier afirmación no soportada) | 49,0 % | 22,4 % |

Advertencia del autor sobre el scorer: el leaderboard oficial de Vectara usa HHEM-2.3 comercial sobre más de 7.700 artículos privados, por lo que sus números no son directamente comparables. Al re-puntuar nueve modelos del leaderboard con esta configuración, la tasa oficial resultó entre 1,2 y 3,6 veces la medida aquí (mediana 2,1 veces), con una correlación de rangos de Spearman de 0,42. Con esa ratio, el 0,50 % medido equivaldría a aproximadamente 1,0–1,2 % en el leaderboard oficial, frente al 1,8 % del primer puesto actual; el autor lo califica de "posible pero no seguro".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la informacion proporcionada. Con 11,96B parámetros, en `bfloat16` (24 GB de pesos) se necesitan aproximadamente 26–30 GB de VRAM contando caché KV; en cuantización de 8 bits, en torno a 14–16 GB; en 4 bits, en torno a 8–10 GB (estimaciones derivadas del tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en A100 40/80 GB, H100 y L40S; el ejemplo de la model card usa `device_map='auto'` con `bfloat16`.
- GPU de consumo: en `bfloat16` no cabe en tarjetas de 24 GB (RTX 4090) sin cuantización; con cuantización de 8 o 4 bits sería viable en RTX 4090 y, en 4 bits, en GPUs de 12–16 GB, aunque el autor no publica pesos cuantizados ni mediciones.
- Opciones de despliegue: transformers (pipeline `image-text-to-text`), vLLM y SGLang, según la model card; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (HHEM, conjunto Vectara) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abacusai/gemma-4-12B-it-faithful` | ~12B | el del base (no disponible) | 0,50 % [0,10; 0,99] | Apache 2.0 (+ política de uso de Gemma) | Hugging Face |
| `google/gemma-4-12B-it` | ~12B | no disponible | 3,68 % [2,49; 4,97] | Apache 2.0 (+ política de uso de Gemma) | Hugging Face |
| `google/gemma-4-12B-it` con prompting de profesor en dos pasadas | ~12B | no disponible | 1,00 % [0,40; 1,59] | Apache 2.0 | No aplica (configuración de prompt) |
| Llama-3.3-70B (re-puntuado por el autor) | 70B | no disponible | 2,1 % en esta configuración; 4,1 % en el leaderboard oficial | Licencia Llama | Hugging Face |

El modelo base y este ajuste comparten tamaño, licencia y requisitos de despliegue; la diferencia está exclusivamente en la tasa de alucinación y en una longitud media de resumen un 33 % mayor (57 frente a 43 palabras). Frente a Llama-3.3-70B, este modelo logra mejor fidelidad con una sexta parte de los parámetros, aunque la comparación procede de configuraciones de evaluación distintas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar los pesos del base, cabe esperar los sesgos del modelo original.
- Riesgo de alucinación: reducido pero no nulo (0,50 % medido con HHEM-2.1-Open; 22,4 % de resúmenes con alguna afirmación no soportada según juez LLM en documentos largos).
- Idioma: las mediciones se realizaron únicamente en inglés sobre noticias, textos legales, enciclopédicos y resúmenes; no hay evidencia de comportamiento en otros idiomas.
- Longitud de contexto: no se documenta en la ficha; se hereda la del modelo base.
- Longitud de salida: los resúmenes son aproximadamente un tercio más largos que los del base (57 frente a 43 palabras en el conjunto del leaderboard).
- No incrementar la fuerza del Dial: a 1,5 el modelo entra en bucles de repetición en torno a una quinta parte de las peticiones abiertas; a 2,0 se degrada el razonamiento (GSM8K 70/200).
- Licencia: Apache 2.0, pero el uso queda sujeto además a la política de usos prohibidos de Gemma referenciada por la model card del base. El archivo NOTICE documenta qué se modificó (rescalado por columna de entrada de `mlp.down_proj`).
- Caveat de producción: la comparación con el leaderboard oficial de Vectara no es directa; el propio autor advierte de que la posición estimada (1,0–1,2 %) es plausible pero no segura.
- El repositorio no presenta descargas ni "likes" en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Leaderboard de resumen de Vectara (referenciado en la model card): no disponible como URL en la informacion proporcionada
