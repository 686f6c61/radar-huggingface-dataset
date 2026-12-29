# ibrahima2222/mmbert-adverse-drug-event-base

## Resumen

`mmbert-adverse-drug-event-base` es un modelo de clasificación de texto en el dominio biomédico desarrollado por el usuario `ibrahima2222`, especializado en la detección de eventos adversos a medicamentos (ADE, por sus siglas en inglés) en literatura científica, notas clínicas y notificaciones de farmacovigilancia. Se construye mediante fine-tuning del modelo base `jhu-clsp/mmBERT-base`, un transformer de arquitectura ModernBERT con 307,5 millones de parámetros y una ventana de contexto de 8.192 tokens, e incluye exportaciones ONNX en FP32 y QUInt8 para inferencia en CPU y en el navegador mediante Transformers.js.

El modelo resuelve una tarea binaria concreta: distinguir si un fragmento de texto describe un evento adverso farmacológico (`ADVERSE_DRUG_EVENT`) o no (`NO_ADE`). Se entrenó exclusivamente sobre el corpus público ADE-Corpus-v2, sin datos clínicos restringidos, y su código y pesos se distribuyen bajo licencia Apache-2.0, lo que facilita su reutilización en proyectos de investigación y en pipelines de triaje farmacológico. Su relevancia actual reside en la combinación de contexto largo (8.192 tokens frente a los 512 habituales en modelos biomédicos comparables) con despliegue ligero vía ONNX y soporte multilingüe declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT, base `jhu-clsp/mmBERT-base`) |
| Parámetros totales | 307.531.778 (307,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | FP32 (ONNX) y QUInt8 (ONNX) |
| Idiomas soportados | Inglés (`en`) y multilingüe (según metadatos; sin listado cerrado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, ONNX (FP32 y QUInt8), compatible con Transformers.js |
| Pipeline | `text-classification` |
| Etiquetas de salida | `ADVERSE_DRUG_EVENT`, `NO_ADE` |
| Tamaño del repositorio | 2,2 GB |
| Librería | Transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `jhu-clsp/mmBERT-base`, una familia ModernBERT optimizada para contexto largo mediante atención lineal/rotativa y mejoras de eficiencia en el encoder. Cuenta con 307,5 millones de parámetros y una ventana efectiva de 8.192 tokens, lo que permite procesar documentos clínicos completos o fragmentos extensos de literatura biomédica sin truncar en 512 tokens como ocurre con arquitecturas anteriores tipo BERT o PubMedBERT.

El fine-tuning se realizó sobre los conjuntos públicos `SetFit/ade_corpus_v2_classification` y `ade-benchmark-corpus/ade_corpus_v2`, con particiones e hiperparámetros documentados como idénticos a los empleados para el baseline PubMedBERT. Los datos son exclusivamente públicos (sin registros clínicos restringidos). La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO; en tareas de clasificación supervisada como esta no suele haberlo. Sí se documenta la exportación verificada a ONNX con paridad del 100,00 % respecto a PyTorch tanto en FP32 como en QUInt8.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: `ADVERSE_DRUG_EVENT` y `NO_ADE`.
- Procesamiento de contexto largo de hasta 8.192 tokens, útil para notas clínicas extensas o párrafos de artículos científicos.
- Inferencia en CPU mediante ONNX (FP32 y QUInt8) y en el navegador con Transformers.js.
- Despliegue en servidores con endpoints compatibles con Text Embeddings Inference (`text-embeddings-inference`, `endpoints_compatible`).
- Soporte declarado multilingüe además del inglés, aunque sin lista explícita de idiomas validados.
- Integración directa con la API `pipeline` de Transformers y con el ecosistema `safetensors`.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni visión: es un modelo exclusivamente discriminativo.

## Casos de uso

- Triaje automatizado de notificaciones de sospecha de reacciones adversas: cada notificación del sistema de farmacovigilancia se clasifica como ADE o texto sin evento adverso antes de escalar a un revisor humano, reduciendo el volumen manual.
- Minería de literatura biomédica: procesar resúmenes y párrafos de PubMed con la ventana de 8.192 tokens para filtrar artículos que describan reacciones adversas concretas de un fármaco.
- Preprocesado de registros clínicos en sistemas de vigilancia postcomercialización: identificar menciones implícitas de eventos adversos en notas narrativas para su posterior extracción de spans con el modelo hermano `mmbert-ade-extractor-base`.
- Monitorización en tiempo real en el navegador: integrar la exportación ONNX QUInt8 (309,3 MB) mediante Transformers.js para clasificar texto introducido por un profesional sanitario sin enviar datos a un servidor.
- Enriquecimiento de bases de datos de reacciones adversas: clasificar bases de informes regulatorios o de ensayos clínicos para construir índices de eventos adversos por fármaco.
- Filtrado previo en pipelines de búsqueda biomédica: ordenar resultados de búsquedas sobre farmacovigilancia descartando documentos que no describen eventos adversos antes de aplicar modelos más costosos.
- Investigación académica reproducible: el repositorio `github.com/ibusnowden/cookbook` contienen el código de entrenamiento y evaluación con splits idénticos, lo que permite reutilizarlo como baseline en experimentos sobre ADE-Corpus-v2.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test oficial de `SetFit/ade_corpus_v2_classification` (5.879 frases), comparados con `BiomedBERT / PubMedBERT`:

| Modelo | F1 | Precision | Recall | ROC-AUC | Accuracy |
|---|---:|---:|---:|---:|---:|
| `mmbert-adverse-drug-event-base` (307 M, 8k ctx) | 0,8833 | 0,9075 | 0,8604 | 0,9803 | 0,9352 |
| `mmbert-adverse-drug-event-small` (141 M, 8k ctx) | 0,8693 | 0,9083 | 0,8335 | 0,9775 | 0,9286 |
| BiomedBERT / PubMedBERT (110 M, 512 ctx, inglés) | 0,8890 | 0,8801 | 0,8980 | 0,9792 | 0,9360 |

Latencia del artefacto exportado en CPU (128 tokens, 4 hilos):

| Artefacto | Tamaño | Paridad vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 1.230,7 MB | 100,00 % | 123,33 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 309,3 MB | 100,00 % | 107,0 ms |

El modelo base obtiene un F1 ligeramente inferior al de PubMedBERT (0,8833 frente a 0,8890), a cambio de mayor contexto (8.192 frente a 512 tokens) y soporte multilingüe declarado.

## Requisitos de hardware

- VRAM aproximada en FP16/BF16: alrededor de 1,5 GB (dos veces los ~615 MB de pesos en BF16), más overhead de activaciones y batch.
- En FP32 completo: ~1,3 GB de pesos, ~2,5 GB efectivos con activaciones.
- Cabe con holgura en GPU consumer: RTX 3060 Ti (8 GB), RTX 4060 Ti, RTX 4080 y RTX 4090; también en AMD o en Apple Silicon vía MPS.
- GPU de centro de datos recomendadas (A100, H100, L40) solo si se requiere throughput masivo o batched inference; el modelo es pequeño para ellas.
- CPU: viable gracias a las exportaciones ONNX; 107 ms por secuencia de 128 tokens en QUInt8 con 4 hilos.
- Opciones de despliegue: `transformers`, ONNX Runtime, Transformers.js, Text Embeddings Inference, vLLM (encoder model), llama.cpp no (no es GGUF), Ollama no.
- Latencia y throughput detallados en GPU no están disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 test | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `mmbert-adverse-drug-event-base` | 307 M | 8.192 | 0,8833 | Apache-2.0 | Hugging Face + ONNX |
| `mmbert-adverse-drug-event-small` | 141 M | 8.192 | 0,8693 | Apache-2.0 | Hugging Face |
| BiomedBERT / PubMedBERT | 110 M | 512 | 0,8890 | MIT (según model card del proveedor; no verificada aquí) | Hugging Face |
| `mmbert-ade-extractor-base` | No disponible (span extraction) | 8.192 | No disponible | Apache-2.0 | Hugging Face |

Frente al baseline PubMedBERT, este modelo ofrece 16 veces más contexto y coarse-grain multilingüe a costa de algo menos de F1 y un tamaño 2,8 veces mayor. Frente a su variante `small`, el modelo `base` gana 1,4 puntos de F1 con el doble de parámetros. El `mmbert-ade-extractor-base` complementa la tarea con extracción de spans, pero no es directamente comparable en la misma métrica.

## Limitaciones y advertencias

- Solo clasifica fragmentos como ADE o no ADE; no identifica el fármaco, el tipo de reacción ni su gravedad. Para eso es necesario complementarlo con el extractor de spans hermano o con modelos NER.
- El entrenamiento se realizó únicamente sobre ADE-Corpus-v2, que está altamente centrado en literatura biomédica en inglés; el rendimiento fuera de esa distribución (notas electrónicas reales, idiomas distintos del inglés) no está documentado.
- Aunque los metadatos declaran soporte multilingüe, no hay evaluación publicada en idiomas distintos del inglés.
- Riesgo de alucinación bajo en clasificación, pero posibilidad de falsos positivos en textos que mencionan fármacos sin evento adverso (Precision 0,9075).
- Licencia Apache-2.0: permite uso comercial sin restricciones significativas, incluyendo redistribución, siempre manteniendo avisos.
- La model card advierte explícitamente de que no sustituye el juicio clínico ni cuenta con certificación regulatoria de dispositivo médico.
- El modelo no debe usarse como sistema diagnóstico ni en decisiones terapéuticas sin supervisión humana.
- Existen muy pocas descargas (54) y ningún like, lo que indica que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo hermano small: https://huggingface.co/ibrahima2222/mmbert-adverse-drug-event-small
- Extractor de spans: https://huggingface.co/ibrahima2222/mmbert-ade-extractor-base
- Código reproducible: https://github.com/ibusnowden/cookbook
- Dataset: https://huggingface.co/datasets/SetFit/ade_corpus_v2_classification
- Dataset (mirror): https://huggingface.co/datasets/ade-benchmark-corpus/ade_corpus_v2
