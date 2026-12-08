# diogocarapito/text-to-icpc2-v2

## Resumen

`diogocarapito/text-to-icpc2-v2` es un modelo de embeddings de frases (retriever) especializado en el mapeo de texto clínico libre a códigos de la clasificación ICPC-2, el estándar de codificación de problemas de salud usado en atención primaria. Lo desarrolla Diogo Carapito y se construye mediante fine-tuning de `intfloat/multilingual-e5-base` sobre 62.149 pares texto-código, combinado con un índice kNN sobre las descripciones de los 686 códigos ICPC-2 (componentes 1 y 7: síntomas y diagnósticos) y los ejemplos etiquetados.

El modelo resuelve un problema concreto: un médico de familia escribe un problema en la lista de problemas ("HTA não controlada", "type 2 diabetes") y el sistema devuelve los códigos ICPC-2 candidatos con puntuación de similitud. Frente al modelo v1 de 2024 basado en BERT portugués, que obtenía un top-1 de 0,346 en el conjunto `gold_test`, esta versión alcanza 0,922, con un salto especialmente marcado en inglés (de 0,035 a 0,907).

Arquitectónicamente es un transformer encoder XLM-RoBERTa con 278 millones de parámetros, ventana de contexto de 512 tokens y pesos en safetensors. No es un modelo generativo: produce vectores de 768 dimensiones que se comparan contra un índice vectorial. El autor lo publica como software de investigación, no como dispositivo médico, y mantiene el repositorio antiguo sin cambios tras mover el proyecto a `diogocarapito/text-to-icpc2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), fine-tuned para sentence-similarity |
| Parametros totales | 278.043.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; el autor no documenta cuantizaciones GGUF/ONNX) |
| Idiomas soportados | Portugués europeo (pt) e inglés (en) |
| Licencia | Apache-2.0 (pesos y código); las rúbricas ICPC-2 son (c) WONCA y su uso comercial requiere consultar sus términos |
| Formato de pesos | safetensors (librería sentence-transformers) |
| Dimension del embedding | no disponible en la información proporcionada (modelo base e5-base: 768) |
| Tamano del repositorio | 1,2 GB |
| Dataset de entrenamiento | diogocarapito/text-to-icpc2-v2-dataset (62.149 filas) |
| Descargas / likes | 50 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-base`, un encoder XLM-RoBERTa de 12 capas y 278 millones de parámetros entrenado originalmente con objetivos de contrastive learning multilingüe. Sobre esa base se aplica un fine-tuning de similitud de frases para alinear la representación de textos clínicos libres con la de las descripciones de códigos ICPC-2. El sistema completo no es solo el encoder: es un retriever que combina el embedding con un índice kNN construido sobre las descripciones de los 686 códigos y todos los ejemplos etiquetados, agregados por código. Esto permite incorporar feedback confirmado al índice sin reentrenar el modelo.

Los datos de entrenamiento son 62.149 filas del dataset `diogocarapito/text-to-icpc2-v2-dataset`, con entradas en portugués europeo e inglés. La model card no detalla la composición exacta del corpus ni si hubo etapas de RLHF o DPO (no aplicables a un encoder de similitud). El autor documenta el pipeline completo, los experimentos y el cuaderno de laboratorio en el repositorio de GitHub (commit `ab6069d`). La selección del tipo de modelo se hizo sobre los splits `gold_dev` y `val`.

## Capacidades

- Recuperación semántica de códigos ICPC-2 a partir de texto clínico libre en portugués europeo e inglés.
- Mapeo a los 686 códigos de los componentes 1 (síntomas) y 7 (diagnósticos) de ICPC-2.
- Salida con ranking top-k y puntuación de similitud por código candidato.
- Indexación incremental: el feedback confirmado por el clínico puede añadirse al índice kNN sin reentrenar.
- Multilingüe limitado a pt y en, con rendimiento equilibrado entre ambos (top-1 de 0,925 en PT y 0,907 en EN sobre `gold_test`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es un encoder de recuperación, no un modelo generativo.
- No cubre códigos de proceso (rango -30 a -69), fuera del alcance declarado.

## Casos de uso

- Codificación automática en la lista de problemas de la historia clínica electrónica: el médico escribe el problema en texto libre y el sistema sugiere los códigos ICPC-2 con puntuación, reduciendo el tiempo de codificación manual en consultas de atención primaria.
- Asistencia a la codificación en sistemas de registro sanitario: integrado como paso previo a la validación del clínico, permite procesar lotes de descripciones de problemas y proponer códigos para revisión.
- Normalización de datos retrospectivos: mapear listas de problemas históricas en texto libre a códigos ICPC-2 para explotación estadística y estudios de prevalencia en atención primaria.
- Búsqueda semántica sobre el catálogo ICPC-2: dado un término clínico, recuperar los códigos más próximos semánticamente aunque la formulación no coincida literalmente con la rúbrica oficial.
- Soporte bilingüe en entornos clínicos mixtos: el rendimiento equilibrado pt/en permite usar el mismo sistema en registros portugueses y en documentación clínica en inglés sin pipeline separado.
- Aprendizaje del índice con feedback del clínico: en un despliegue piloto, las correcciones confirmadas se añaden al índice kNN, mejorando las sugerencias sin reentrenar el modelo.
- Investigación en procesamiento de lenguaje clínico: base reproducible (dataset, código y cuaderno de laboratorio publicados) para experimentos de mapeo terminológico a clasificaciones sanitarias.

## Benchmarks y rendimiento

Datos de evaluación publicados en la model card. `gold_dev` y `gold_test` son entradas redactadas por Claude y verificadas (o recodificadas o descartadas) por un médico de familia; no se usaron en entrenamiento. `val` es una partición hash de la distribución de entrenamiento.

| split | n | top-1 | top-3 | top-5 | macro-F1 | PT top-1 | EN top-1 |
|---|---|---|---|---|---|---|---|
| gold_dev | 142 | 0,930 | 0,965 | 0,965 | 0,869 | 0,912 | 1,000 |
| gold_test | 460 | 0,922 | 0,980 | 0,985 | 0,879 | 0,925 | 0,907 |
| val | 3.568 | 0,861 | 0,961 | 0,972 | 0,844 | 0,862 | 0,860 |

Comparación con el modelo v1 de 2024 (`text-to-icpc2-bert-base-portuguese-cased`) sobre el mismo `gold_test`:

| modelo | top-1 global | PT top-1 | EN top-1 |
|---|---|---|---|
| text-to-icpc2-v2 (este) | 0,922 | 0,925 | 0,907 |
| text-to-icpc2 v1 (bert-base-portuguese) | 0,346 | 0,417 | 0,035 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 M parámetros) y unos 0,6 GB en fp16. El índice kNN añade un consumo adicional pequeño y dependiente del número de vectores indexados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4, T4 o RTX 4090 no aportan ventaja por capacidad y solo mejoran el throughput.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, GTX 1660 y similares; también funciona en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (librería nativa), Text Embeddings Inference (el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`), y el paquete propio `icpc2[infer]` instalable desde GitHub.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, la codificación de una consulta individual es del orden de milisegundos en GPU, pero no se han publicado cifras medidas.

## Comparativa con modelos similares

| modelo | parámetros | contexto | tarea | top-1 gold_test | licencia | disponibilidad |
|---|---|---|---|---|---|---|
| text-to-icpc2-v2 (este) | 278 M | 512 | mapeo texto a ICPC-2 | 0,922 | Apache-2.0 (rúbricas WONCA restringidas) | Hugging Face + demo |
| text-to-icpc2 v1 (bert-base-portuguese) | no disponible en la información | no disponible | mapeo texto a ICPC-2 | 0,346 | no disponible en la información | Hugging Face |
| intfloat/multilingual-e5-base (base) | 278 M | 512 | embeddings multilingües genéricos | no evaluado en esta tarea | MIT (según el modelo base, no confirmado aquí) | Hugging Face |

No se dispone de datos de otros modelos especializados en codificación ICPC-2 en la información proporcionada.

## Limitaciones y advertencias

- El conjunto `gold_test` fue redactado por la misma familia de modelos que generó los datos sintéticos de entrenamiento, por lo que las puntuaciones son probablemente optimistas.
- La verificación del gold set la realizó un único evaluador, sin acuerdo interanotador.
- Entradas que mencionan varios problemas a la vez ("HTA e DM2") reciben un único código.
- Los códigos de proceso (rango -30 a -69) quedan fuera del alcance.
- Es software de investigación, no un dispositivo médico: toda sugerencia debe ser validada por el clínico.
- La licencia Apache-2.0 cubre pesos y código, pero las rúbricas ICPC-2 son propiedad de WONCA y su reproducción está limitada a uso de investigación y no comercial; cualquier uso comercial requiere consultar los términos de WONCA.
- Contexto limitado a 512 tokens: descripciones muy largas se truncan.
- Solo pt y en; no hay soporte documentado para otras lenguas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos: el retriever siempre devuelve k códigos con puntuación, sin umbral de abstención documentado.
- El repositorio ha sido movido a `diogocarapito/text-to-icpc2`; esta versión se mantiene sin cambios solo por compatibilidad de enlaces y revisiones fijadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diogocarapito/text-to-icpc2-v2
- Repositorio nuevo: https://huggingface.co/diogocarapito/text-to-icpc2
- Dataset: https://huggingface.co/datasets/diogocarapito/text-to-icpc2-v2-dataset
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo v1: https://huggingface.co/diogocarapito/text-to-icpc2-bert-base-portuguese-cased
- Código, pipeline y cuaderno de laboratorio: https://github.com/diogocarapito/text-to-icpc2-v2
- Demo: https://text-to-icpc2.com
