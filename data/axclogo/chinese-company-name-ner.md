# AxcLogo/chinese-company-name-ner

## Resumen

Chinese Company Name NER es un modelo compacto de reconocimiento de entidades con nombre (NER) especializado en la extracción de nombres de empresas chinas. Lo desarrolla el usuario AxcLogo y deriva del checkpoint `uer/roberta-mini-wwm-chinese-cluecorpussmall`, un transformer BERT/RoBERTa en miniatura preentrenado sobre corpus chino CLUECorpusSmall. El modelo resuelve un problema muy concreto: localizar nombres formales de empresas y candidatos a alias (marcas, tiendas, abreviaturas) en textos de reclutamiento, reclamaciones, noticias, licitaciones o documentos OCR.

La relevancia de este modelo radica en su extrema ligereza: se distribuye como un artefacto ONNX cuantizado a INT8 de solo 5,3 MiB, con un vocabulario podado de 8.014 tokens, y se ejecuta exclusivamente en CPU mediante ONNX Runtime, sin dependencia de PyTorch ni de Transformers en tiempo de inferencia. Esto lo hace adecuado para pipelines de extracción de información a gran escala donde el coste por documento y el consumo de memoria son críticos.

La versión del 5 de noviembre de 2026 mejora sustancialmente a la anterior: el F1 estricto de span y etiqueta pasa de 0,587 a 0,748 sobre un test ciego congelado, el recall sube de 0,500 a 0,735 y el artefacto se reduce de 24,3 MiB a 5,3 MiB. Incluye además lógica de decodificación, ventanas solapadas para documentos largos y offsets sobre el texto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de tokens BERT/RoBERTa a nivel de carácter con etiquetas BIO |
| Parametros totales | no disponible (modelo base mini; artefacto ONNX de 5,3 MiB tras poda y cuantización) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 200.000 puntos de código Unicode por llamada, con ventanas internas solapadas |
| Tipos de cuantizacion | INT8 (matrices y embeddings) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime, `CPUExecutionProvider`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de tokens a nivel de carácter construido sobre `uer/roberta-mini-wwm-chinese-cluecorpussmall`, un transformer tipo BERT/RoBERTa de tamaño reducido preentrenado con whole word masking sobre corpus chino. Sobre esa base se ha realizado un ajuste fino para la tarea de token classification con dos etiquetas: `COMPANY` (nombre formal de empresa o entidad empresarial) y `SUSPECTED_COMPANY` (marca, nombre de tienda, abreviatura o alias dependiente del contexto). La etiqueta `SUSPECTED_COMPANY` está deliberadamente orientada al recall.

La versión del 5 de noviembre de 2026 parte del modelo de dominio anterior (warm start), emplea un vocabulario podado de 8.014 tokens y se exporta como artefacto ONNX INT8. El repositorio incluye la lógica exacta de decodificación y de ventaneo solapado para documentos largos, además de recorte de espacios en blanco en los límites de las entidades y offsets referidos siempre a la cadena de entrada original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se detalla la innovación de decodificación más allá del ventaneo solapado.

## Capacidades

- Reconocimiento de entidades con nombre en chino, concretamente nombres formales de empresas y candidatos a alias.
- Extracción de marcas, nombres de tiendas, abreviaturas y alias dependientes del contexto mediante la etiqueta `SUSPECTED_COMPANY`.
- Procesamiento de documentos largos mediante ventanas solapadas, con offsets sobre el texto original en convención `[start, end)`.
- Recorte de espacios en blanco en los límites de las entidades devueltas.
- Ejecución en CPU pura con ONNX Runtime, sin PyTorch ni Transformers en inferencia.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento.
- No tiene capacidades de visión ni de audio.
- Capacidad multilingüe limitada al chino; no se declaran otros idiomas.

## Casos de uso

- Enriquecimiento de textos de reclutamiento: el modelo localiza el nombre formal de la empresa contratante y posibles marcas o abreviaturas en ofertas de empleo, alimentando un pipeline de normalización posterior.
- Procesamiento de reclamaciones y quejas: extrae la empresa denunciada y los nombres de tienda o marca mencionados, con la etiqueta de sospecha para que el sistema downstream valide candidatos cuando la precisión es crítica.
- Análisis de noticias y notas de prensa: identifica empresas mencionadas en textos periodísticos largos gracias al ventaneo solapado que cubre hasta 200.000 puntos de código por llamada.
- Extracción de entidades en documentos OCR: al operar sobre texto plano con offsets sobre la cadena original, permite mapear las entidades detectadas de vuelta a las posiciones del documento escaneado.
- Inteligencia de licitaciones y contratos: genera candidatos de organización antes de la resolución de entidades, deduplicación o enlace con un grafo de conocimiento.
- Inteligencia de negocio y riesgo: enriquece grandes volúmenes de texto empresarial con candidatos a organización, aprovechando su bajo coste por documento y su ejecución en CPU.
- Preprocesamiento para búsqueda y deduplicación: produce listas de nombres candidatos que después se resuelven contra un registro mercantil o un índice de búsqueda, sin que el modelo consulte ninguna fuente externa.

## Benchmarks y rendimiento

Evaluación sobre un test ciego congelado de dominio objetivo con 1.182 entradas de negocio, 3.011 unidades de texto procesadas de forma independiente y 2.680 entidades. Las métricas micro estrictas exigen coincidencia de límites de span y etiqueta.

| Metrica | Version anterior | Version 2026-11-05 |
|---|---:|---:|
| Precision | 0,712 | 0,761 |
| Recall | 0,500 | 0,735 |
| F1 | 0,587 | 0,748 |
| F1 de nombres deduplicados a nivel de entrada | 0,573 | 0,736 |
| Falsos positivos en 1.593 unidades solo negativas | 143 | 104 |
| Candidatos medios por entrada (oro: 2,27) | 1,59 | 2,19 |

Intervalo de confianza del 95 % por bootstrap pareado para el F1 estricto actual: 0,720-0,773.

| Etiqueta | Precision | Recall | F1 |
|---|---:|---:|---:|
| `COMPANY` | 0,858 | 0,896 | 0,877 |
| `SUSPECTED_COMPANY` | 0,717 | 0,670 | 0,692 |

Mediciones en CPU con Apple M4, dos hilos de ONNX Runtime y 1.500 unidades de texto de forma similar a producción procesadas de una en una:

| Medicion | Version anterior | Version 2026-11-05 |
|---|---:|---:|
| Tamano ONNX | 24,3 MiB | 5,3 MiB |
| Latencia p50 / p90 / p99 | 0,82 / 4,88 / 19,23 ms | 0,79 / 4,77 / 17,98 ms |
| RSS máximo del proceso | 142,3 MiB | 115,1 MiB |

Las métricas mostradas anteriormente en el repositorio (F1 de desarrollo 0,8115 y F1 de test de ingeniería 0,7207) usaban un protocolo diferente y no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- GPU recomendadas: no aplica; el artefacto ONNX de 5,3 MiB se ejecuta con `CPUExecutionProvider`.
- Cabe en cualquier CPU de consumo; el pico de RSS del proceso medido es de 115,1 MiB.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; el repositorio incluye `inference.py` y `requirements.txt`. No se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida en Apple M4 con dos hilos: p50 de 0,79 ms, p90 de 4,77 ms y p99 de 17,98 ms sobre unidades de texto de forma similar a producción. El throughput no se declara de forma explícita.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base `uer/roberta-mini-wwm-chinese-cluecorpussmall` es un transformer chino en miniatura de la familia RoBERTa; este modelo añade ajuste fino para NER de empresas, poda de vocabulario a 8.014 tokens y cuantización INT8. No se conocen en la información disponible alternativas específicas de NER de empresas chinas con las que comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Es un modelo de extracción, no un servicio de consulta de registro mercantil: un nombre extraído no demuestra que la entidad legal exista.
- La etiqueta `SUSPECTED_COMPANY` está orientada al recall; los sistemas downstream deben validar los candidatos cuando la precisión sea crítica.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos (104 sobre 1.593 unidades solo negativas en el test).
- Limitación de idioma: solo chino; no se declaran capacidades en otros idiomas.
- Limitación de contexto: aunque acepta hasta 200.000 puntos de código por llamada, el procesamiento interno es por ventanas solapadas, lo que puede afectar a entidades que crucen límites de ventana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `uer/roberta-mini-wwm-chinese-cluecorpussmall`.
- Requiere Python 3.10 o superior y la lógica de decodificación incluida en el repositorio para reproducir el comportamiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxcLogo/chinese-company-name-ner
- Modelo base: https://huggingface.co/uer/roberta-mini-wwm-chinese-cluecorpussmall
- README completo en chino: README_zh-CN.md (incluido en el repositorio)
