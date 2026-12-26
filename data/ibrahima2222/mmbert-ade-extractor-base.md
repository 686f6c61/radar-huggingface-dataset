# ibrahima2222/mmbert-ade-extractor-base

## Resumen

`ibrahima2222/mmbert-ade-extractor-base` es un modelo de etiquetado de tokens (NER biomédico) publicado por el usuario ibrahima2222, orientado a farmacovigilancia: extrae de forma conjunta menciones de fármacos (`DRUG`) y de efectos adversos (`ADVERSE_EFFECT`) en texto clínico en inglés. Deriva de `jhu-clsp/mmBERT-base`, un encoder de la familia ModernBERT con 307,5 millones de parámetros y ventana de contexto de 8.192 tokens, y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en dos factores. Primero, su contexto de 8.192 tokens, muy superior a los 512 tokens habituales en encoders biomédicos como PubMedBERT, permite procesar notas clínicas largas o resúmenes de casos sin troceado agresivo. Segundo, se entrenó exclusivamente sobre el corpus público ADE-Corpus-v2 (`Ade_corpus_v2_drug_ade_relation`) ampliado con frases biomédicas no relacionadas con eventos adversos, lo que evita el uso de datos restringidos tipo MIMIC y reduce falsos positivos en texto clínico limpio.

El repositorio (2,2 GB) incluye pesos en `safetensors` y exportaciones ONNX en FP32 y cuantizada QUInt8, además de soporte declarado para transformers.js, lo que facilita su despliegue tanto en servidor como en navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) basado en `jhu-clsp/mmBERT-base` |
| Parámetros totales | 307.534.085 (307,5 M) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | FP32 (PyTorch y ONNX) y QUInt8 (ONNX `model_quantized.onnx`) |
| Idiomas soportados | inglés (`en`) y multilingüe según metadatos del modelo base |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors`, ONNX (FP32 y QUInt8), Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de estilo ModernBERT con 307,5 M de parámetros, inicializado desde `jhu-clsp/mmBERT-base` y adaptado a etiquetado de secuencias token a token con dos clases de entidad: `DRUG` y `ADVERSE_EFFECT`. No se emplea mezcla de expertos ni mecanismos recurrentes; la ventaja arquitectónica frente a Bert clásico es el soporte nativo de secuencias de 8.192 tokens con atención de tipo rotary e implementaciones optimizadas de atención.

El entrenamiento se realizó sobre `ade-benchmark-corpus/ade_corpus_v2`, concretamente el subconjunto `Ade_corpus_v2_drug_ade_relation`, complementado con frases biomédicas verificadas sin eventos adversos para que el modelo aprenda a no etiquetar texto clínico limpio. La model card no informa del número exacto de tokens de entrenamiento, la composición porcentual del dataset ni si se aplicaron etapas de ajuste por RLHF o DPO; conviene tratar esos datos como no disponibles. Tampoco se documentan innovaciones de inferencia como decodificación especulativa, dado que la tarea es extractiva y no generativa.

## Capacidades

- Extracción de spans de fármacos y de efectos adversos farmacológicos en un único pase de etiquetado de tokens.
- Reconocimiento de entidades biomédicas en formato con etiquetas de tipo (`DRUG`, `ADVERSE_EFFECT`) y puntuación de confianza por span.
- Procesamiento de secuencias largas de hasta 8.192 tokens, adecuado para notas clínicas o resúmenes de caso completos.
- Capacidad multilingüe heredada del modelo base, aunque los idiomas efectivamente cubiertos en la model card se declaran `en` y `multilingual` sin evaluación por idioma.
- Exportación ONNX con paridad de tokens del 99,32 % en cuantización QUInt8 respecto a FP32.
- Compatibilidad con transformers.js para inferencia en cliente.
- No dispone de generación de texto, tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de pares fármaco-efecto adverso en pipelines farmacovigilancia: el modelo etiqueta directamente spans de `DRUG` y `ADVERSE_EFFECT` sobre notas clínicas o resúmenes de caso, lo que permite construir tablas de asociaciones provisionales que luego se validan manualmente.
- Procesado de notas clínicas largas sin fragmentación: con 8.192 tokens de contexto puede analizar informes de hospitalización completos, a diferencia de encoders de 512 tokens que obligan a trocear y perder coherencia entre menciones.
- Filtrado de informes de seguridad de medicamentos: aplicado a resúmenes de eventos adversos o publicaciones, reduce el volumen de texto que los farmacéuticos deben revisar manualmente.
- Poblado de bases de datos estructuradas de eventos adversos: la salida en pares de spans puede integrarse en un proceso ETL que normalice fármacos con un diccionario externo (por ejemplo, RxNorm) y efectos con MedDRA.
- Análisis retrospectivo de literaturia biomédica en PubMed: la tarjeta muestra como ejemplo frases sobre carbamazepina y azitromicina; el modelo puede procesar abstracts para señalar interacciones o reacciones específicas.
- Despliegue en navegador o en dispositivos sin GPU para herramientas de anotación clínica: la exportación QUInt8 (309,3 MB) con 113 ms por secuencia de 128 tokens en 4 hilos de CPU permite prototipos de anotación rápida.
- Pre-anotación asistida para revisores humanos: se integra en interfaces de etiquetado donde el modelo propone spans y el revisor corrige, reduciendo el tiempo de anotación inicial.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un split de test de 1.140 frases (incluyendo 500 negativos duros no-ADE), con F1 exacto por `seqeval`:

| Modelo | Entity F1 global | `DRUG` F1 | `ADVERSE_EFFECT` F1 | Precisión | Recall |
|---|---:|---:|---:|---:|---:|
| `mmbert-ade-extractor-small` (141 M, 8k ctx) | 0.7972 | 0.8550 | 0.7453 | 0.7776 | 0.8178 |
| `mmbert-ade-extractor-base` (307 M, 8k ctx) | 0.7685 | 0.8456 | 0.6994 | 0.7362 | 0.8037 |
| `BiomedBERT / PubMedBERT` baseline (110 M, 512 ctx) | 0.7992 | 0.8758 | 0.7316 | 0.7457 | 0.8609 |

Latencia y tamaño de artefactos ONNX publicados:

| Artefacto | Tamaño | Paridad de tokens vs PyTorch | Latencia CPU (128 tok, 4 hilos) |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 1230,7 MB | 100,00 % | 130,86 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 309,3 MB | 99,32 % | 113,1 ms |

No hay datos publicados de MMLU, HumanEval, GSM8K ni de benchmarks de generación; la tarea es extractiva y esos benchmarks no aplican a esta familia.

## Requisitos de hardware

- Inferencia en FP32: los pesos suman unos 307,5 M de parámetros, aproximadamente 1,23 GB en ONNX FP32; el cálculo en GPU consume en torno a 2-3 GB de VRAM con batch pequeño.
- Inferencia cuantizada QUInt8: el artefacto ocupa 309,3 MB, por lo que el modelo cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPUs recomendadas: para servicios de alta concurrencia conviene A100, H100, L4 o L40S; para desarrollo y prototipado bastan RTX 3060, RTX 4060, RTX 4070 o superiores.
- CPU: viable para secuencias de 128 tokens con 113-131 ms de latencia medidos en 4 hilos en ONNX (FP32 y QUInt8); para Contextos de 8.192 tokens el coste crece de forma cuadrática en atención, por lo que se recomienda GPU.
- Despliegue: transformers (Hugging Face pipeline), ONNX Runtime, transformers.js; no se declara soporte específico para vLLM, llama.cpp, Ollama o TGI, porque son stacks orientados a modelos generativos y no aplican directamente a un encoder de etiquetado de tokens. Existe integración plausible con Text Embeddings Inference o servidores ONNX propios.
- Latencia publicada: 130,86 ms (FP32) y 113,1 ms (QUInt8) por secuencia de 128 tokens en CPU con 4 hilos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | F1 global publicado | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| `mmbert-ade-extractor-base` | 307,5 M | 8.192 | inglés y multilingüe declarado | 0.7685 | Apache-2.0 | Hugging Face, ONNX y transformers.js |
| `mmbert-ade-extractor-small` | 141 M | 8.192 | inglés y multilingüe declarado | 0.7972 | no disponible en la información (se asume Apache-2.0 por la familia) | Hugging Face |
| `BiomedBERT / PubMedBERT` (baseline citado en la model card) | 110 M | 512 | inglés | 0.7992 | licencia del modelo original (no detallada aquí) | Hugging Face |

Observaciones: pese a tener más parámetros y mayor contexto, el modelo base (307 M) obtiene un F1 global inferior al `small` (141 M) y muy cercano a PubMedBERT en el split publicado. La ventaja diferencial de la variante base no es la precisión, sino la ventana de 8.192 tokens frente a los 512 de PubMedBERT.

## Limitaciones y advertencias

- Precisión limitada: el F1 global publicado es 0.7685 con precisión 0.7362, lo que implica que aproximadamente una de cada cuatro predicciones positivas puede ser incorrecta. No es apto para uso clínico sin revisión humana.
- Rendimiento inferior al de la variante `small` en el split publicado, lo que cuestiona la elección de la variante base salvo que la necesidad principal sea la ventana de 8.192 tokens o el multilingüismo.
- Sesgos y cobertura: entrenado sobre ADE-Corpus-v2, que tiene una distribución específica de fármacos y efectos adversos; su generalización a nuevos dominios (por ejemplo, noticias farmacéuticas o redes sociales) no está medida.
- Riesgo de falsos positivos y falsos negativos: no hay evaluación pública de errores por tipo de entidad más allá de los F1 publicados; los 500 negativos duros del test sugieren cierta cautela, pero no equivalen a una evaluación exhaustiva.
- Idiomas: aunque la model card declara `en` y `multilingual`, no se publican métricas por idioma, por lo que no hay garantías sobre su calidad en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar también la licencia de `jhu-clsp/mmBERT-base` y del dataset ADE-Corpus-v2 (no detallada en la información proporcionada).
- Repositorio muy reciente y sin tracción (0 descargas, 0 likes en el momento de la consulta): no hay comunidad, issues ni validación externa independiente del autor.
- Uso clínico: no debe emplearse como sistema diagnóstico ni como única fuente en decisiones de farmacovigilancia regulatoria; cualquier salida debe ser revisada por personal cualificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano (small): https://huggingface.co/ibrahima2222/mmbert-ade-extractor-small
- Clasificador de frases relacionado: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Dataset: https://huggingface.co/datasets/ade-benchmark-corpus/ade_corpus_v2
- Código reproducible: https://github.com/ibusnowden/cookbook
- Baseline citado (PubMedBERT): https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
