# ibrahima2222/mmbert-toxicity-guard-small

## Resumen

mmbert-toxicity-guard-small es un clasificador de toxicidad y moderación de contenido publicado por el usuario ibrahima2222 sobre el modelo base `jhu-clsp/mmBERT-small` (140,6M de parámetros, arquitectura ModernBERT). Su propósito es filtrar contenido tóxico tanto en entradas de usuario como en respuestas de modelos de lenguaje, actuando como capa de guardrails en aplicaciones de IA generativa.

El modelo se entrenó de forma conjunta con tres fuentes: `google/civil_comments` para moderación social, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` para seguridad de prompts y respuestas de LLM, y `textdetox/multilingual_toxicity_dataset` para cobertura multilingüe. Cubre 15 idiomas (inglés, alemán, francés, español, italiano, ruso, ucraniano, chino, japonés, árabe, hindi, hebreo, amárico, tártaro, además de `hin` como etiqueta) y exporta versiones ONNX en FP32 y QUInt8 con una latencia en CPU de 54–74 ms para 128 tokens.

Es relevante por su relación rendimiento/tamaño: con 140,6M de parámetros logra un macro ROC-AUC de 0,9355 en cuatro benchmarks estrictamente reservados, superando a modelos de 307M–560M en seguridad de LLM (Aegis 2.0) y manteniendo una licencia Apache-2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, ModernBERT (base `jhu-clsp/mmBERT-small`) |
| Parametros totales | 140,6M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (RoPE nativo de 8.192) |
| Tipos de cuantizacion | FP32 y QUInt8 (exportaciones ONNX) |
| Idiomas soportados | Multilingüe: en, de, fr, es, it, ru, uk, zh, ja, ar, hi, he, am, tt, hin |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y QUInt8) |
| Pipeline | text-classification |
| Libreria | transformers (compatible con transformers.js y text-embeddings-inference) |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a ModernBERT: un encoder transformer denso de 140,6M de parámetros con embeddings posicionales rotatorios (RoPE nativo de 8.192 tokens, con ventana de inferencia configurada a 1.024). Se trata de un clasificador de una sola cabeza orientada a texto tóxico y seguridad de contenido, y no un modelo generativo.

El entrenamiento combinó 260.620 ejemplos deduplicados procedentes de `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0` y `textdetox/multilingual_toxicity_dataset`, con cero solapamiento con los conjuntos de test reservados (Jigsaw se usó íntegramente como evaluación zero-shot no vista). El autor publica código reproducible en `github.com/ibusnowden/cookbook`. No se detalla en la información disponible si se aplicó RLHF, DPO u otra fase de alineación, ni la composición exacta de tokens por idioma.

## Capacidades

- Clasificación binaria de toxicidad y seguridad de contenido en 15 idiomas.
- Moderación de entradas de usuario (prompts) y de salidas de LLM, así como de contenido social (comentarios, foros).
- Detección de toxicidad en contextos de seguridad de IA mediante el entrenamiento con Aegis 2.0.
- Cobertura multilingüe real, con ROC-AUC por idioma entre 0,8032 (`hin`) y 0,9925 (`en`).
- Inferencia rápida en CPU y despliegue vía ONNX (FP32 y QUInt8) y transformers.js.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Guardrails de entrada en asistentes conversacionales: el modelo puede filtrar prompts tóxicos antes de enviarlos al LLM con una latencia en CPU de 54–74 ms por petición de 128 tokens.
- Moderación de salidas de LLM: clasificación de respuestas generadas (entrenado con Aegis 2.0) para bloquear contenido inseguro antes de mostrarlo al usuario.
- Moderación de comentarios en plataformas sociales multilingües: con cobertura en 15 idiomas y ROC-AUC de 0,9341 en TextDetox, permite filtrar en foros y secciones de comentarios sin depender de un modelo por idioma.
- Filtrado de conjuntos de datos: clasificación a escala de corpora de texto para eliminar muestras tóxicas antes de entrenar modelos, aprovechando la inferencia CPU rápida y la exportación ONNX.
- Moderación de revisiones y feedback de producto: aplicación en pipelines de reseñas y tickets de soporte para detectar lenguaje abusivo por debajo de los 100 ms.
- Despliegue en entornos edge o navegador: la exportación ONNX QUInt8 (268,4 MB) y el soporte de transformers.js permiten ejecutar la clasificación en cliente sin servidor.
- Evaluación de seguridad en pipelines de IA (red teaming): clasificación automática de prompts y respuestas en pruebas de adversarios con 0,8776 ROC-AUC en Aegis 2.0.

## Benchmarks y rendimiento

Resultados publicados por el autor en cuatro benchmarks estrictamente reservados:

| Benchmark (ROC-AUC) | mmbert-toxicity-guard-small (140,6M) | mmbert-toxicity-guard-base (307,5M) | Horizon base (307,5M) | TextDetox XLM-R-L (560M) | Unitary XLM-R (278M) | Unitary BERT (109,5M, EN) | s-nlp RoBERTa (124,6M, EN) |
|---|---:|---:|---:|---:|---:|---:|---:|
| CivilComments test oficial (2.500) | 0,9635 | 0,9581 | 0,9834 | 0,9235 | 0,9754 | 0,9444 | **0,9877** |
| Aegis 2.0 LLM Safety test (2.500) | **0,8776** | 0,8701 | 0,7425 | 0,6808 | 0,6935 | 0,7145 | 0,7238 |
| TextDetox multilingüe held-out | 0,9341 | 0,9344 | 0,8600 | **0,9926** | 0,7210 | 0,5895 | 0,5910 |
| Jigsaw Toxic Comments zero-shot (2.000) | 0,9668 | 0,9704 | 0,9826 | 0,9655 | 0,9905 | **0,9964** | 0,9896 |
| Macro ROC-AUC (4 benchmarks) | **0,9355** | 0,9333 | 0,8921 | 0,8906 | 0,8451 | 0,8112 | 0,8230 |
| Macro F1 @ 0,50 (4 benchmarks) | 0,8622 | **0,8647** | 0,5313 | 0,7753 | 0,5957 | 0,5035 | 0,5581 |

ROC-AUC por idioma en TextDetox held-out (modelo / TextDetox XLM-R-L 560M / Unitary XLM-R 560M):

| Idioma | Este modelo | TextDetox XLM-R-L | Unitary XLM-R |
|---|---:|---:|---:|
| am | 0,8342 | 0,9756 | 0,5512 |
| ar | 0,8531 | 0,9806 | 0,4496 |
| de | 0,9521 | 0,9963 | 0,6719 |
| en | 0,9925 | 0,9985 | 0,9900 |
| es | 0,9392 | 0,9990 | 0,8531 |
| fr | 0,9903 | 0,9995 | 0,9859 |
| he | 0,8332 | 0,9668 | 0,4683 |
| hi | 0,9773 | 0,9950 | 0,6497 |
| hin | 0,8032 | 0,9694 | 0,6489 |
| it | 0,9172 | 0,9931 | 0,8358 |
| ja | 0,9231 | 0,9899 | 0,5412 |
| ru | 0,9891 | 1,0000 | 0,8019 |
| tt | 0,9633 | 0,9959 | 0,5857 |
| uk | 0,9478 | 0,9964 | 0,6620 |
| zh | 0,8149 | 0,9647 | 0,5712 |

Latencia y tamaño de las exportaciones ONNX (CPU, 128 tokens, 4 hilos):

| Artefacto | Tamano | Concordancia con PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | 100,00% | 73,78 ms |
| `onnx/model_quantized.onnx` (QUInt8) | 268,4 MB | 100,00% | 54,25 ms |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (140,6M de parámetros); alrededor de 300–400 MB en QUInt8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1650, T4, L4, A10, A100, H100); el cuello de botella no es el modelo sino el throughput de lote.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer de 4–8 GB (RTX 3060, RTX 4090, entre otras) y en CPU exclusiva.
- Opciones de despliegue: transformers (pipeline de `text-classification`), ONNX Runtime (FP32 o QUInt8), transformers.js en navegador y text-embeddings-inference.
- Latencia estimada: 54,25 ms por petición de 128 tokens en CPU con 4 hilos (QUInt8) y 73,78 ms en FP32; en GPU la latencia será menor, aunque el autor no publica cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento clave (macro ROC-AUC 4 benchmarks) |
|---|---:|---|---|---|---:|
| mmbert-toxicity-guard-small (este modelo) | 140,6M | 1.024 | 15 | Apache-2.0 | 0,9355 |
| mmbert-toxicity-guard-base | 307,5M | no disponible | 15 | Apache-2.0 | 0,9333 |
| TextDetox XLM-R-Large | 560M | no disponible | 15 | no disponible | 0,8906 |
| Unitary XLM-R | 278M | no disponible | multilingüe | no disponible | 0,8451 |
| Unitary BERT | 109,5M | no disponible | inglés | no disponible | 0,8112 |
| s-nlp RoBERTa | 124,6M | no disponible | inglés | no disponible | 0,8230 |

El modelo pequeño supera a su hermano base en macro ROC-AUC (0,9355 frente a 0,9333) y aventaja a los modelos XLM-R y a los clasificadores monolingües en inglés en la media de los cuatro benchmarks, aunque TextDetox XLM-R-Large mantiene el mejor resultado individual en TextDetox multilingüe (0,9926 frente a 0,9341).

## Limitaciones y advertencias

- Riesgo de falsos positivos y negativos: es un clasificador de una sola etiqueta; en contenido ambiguo (ironía, jerga, discurso de recuperación) la decisión a umbral 0,50 puede no ser fiable. Los scores de macro F1 @ 0,50 oscilan entre 0,86 y 0,53 según el modelo comparado, por lo que conviene calibrar el umbral según el caso de uso.
- Idiomas con rendimiento menor: en hebreo (0,8332), amárico (0,8342), hindi transliterado (`hin`, 0,8032) y chino (0,8149) el ROC-AUC es claramente inferior al de inglés o francés; el filtrado en esos idiomas debe tratarse con cautela.
- Contexto limitado a 1.024 tokens pese a que el modelo base tiene RoPE nativo de 8.192; documentos más largos deben fragmentarse.
- Sesgos del corpus: entrenado fundamentalmente con datos de moderación en inglés (CivilComments) y un corpus de seguridad de LLM (Aegis 2.0); los sesgos de esas fuentes pueden trasladarse a la clasificación en otros idiomas.
- No se documenta calibración de probabilidades ni umbrales recomendados para producción; debe validarse sobre un conjunto representativo propio antes de desplegar.
- Licencia Apache-2.0: permisiva para uso comercial, siempre que se mantenga la atribución y el aviso de licencia. No obstante, el modelo base y los datasets de entrenamiento tienen sus propias condiciones que deben revisarse.
- El modelo no es un generador ni un filtro completo de seguridad: no detecta otras categorías (PII, jailbreaks específicos, sesgo de género) salvo en la medida en que estén representadas en los datos de entrenamiento.
- Dato de adopción muy bajo (0 descargas y 0 likes en el momento de la consulta) y fecha de creación reciente: no hay validación independiente de terceros de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-toxicity-guard-small
- Modelo hermano (307M): https://huggingface.co/ibrahima2222/mmbert-toxicity-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Código de reproducción: https://github.com/ibusnowden/cookbook
- Dataset google/civil_comments: https://huggingface.co/datasets/google/civil_comments
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset textdetox/multilingual_toxicity_dataset: https://huggingface.co/datasets/textdetox/multilingual_toxicity_dataset
