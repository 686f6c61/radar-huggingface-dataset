# japan-opendata/ja-doc-classify-v2

## Resumen

`ja-doc-classify-v2` es un modelo encoder de clasificación de documentos empresariales en japonés desarrollado por `japan-opendata` a partir de `sbintuitions/modernbert-ja-130m`. Resuelve una tarea de clasificación multietiqueta —dominio (8 clases), tipo de documento (43 clases) y formato (2 clases)— y añade una capa de enrutado de riesgo alto (high-risk routing) orientada a decidir si un documento requiere revisión humana. Es relevante porque combina un backbone ModernBERT de 132 millones de parámetros con una calibración post-hoc que controla el exceso de confianza fuera de dominio sin reentrenar el modelo.

El paquete se distribuye íntegramente en ONNX, con un artefacto de referencia FP32 (504,63 MiB) y una variante de precisión mixta selectiva INT8/FP32 (151,46 MiB) que permite ejecutarlo con `onnxruntime` sin PyTorch. El modelo tiene una cabeza de tres salidas sobre arquitectura ModernBERT de 19 capas, ventana nativa de 8.192 tokens y licencia Apache 2.0, lo que facilita su integración en pipelines de triaje documental en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, 19 capas, pooling mediante `[CLS]`, cabeza triple: dominio, tipo, formato) |
| Parámetros totales | 132.167.733 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens nativos; la evaluación y el quickstart usan `max_length = 512` |
| Tipos de cuantización | FP32 (referencia ONNX) y precisión mixta selectiva INT8/FP32 (`model_selective_mp.onnx`) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, `onnx/model_selective_mp.onnx`), más `safetensors` y `tokenizer.json`; sin ficheros `.data` externos |
| Modelo base | `sbintuitions/modernbert-ja-130m` |
| Pipeline | `text-classification` |
| Tamaño del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El backbone es `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT de 19 capas y ~132 M de parámetros adaptado al japonés. Sobre él se monta una cabeza de clasificación de tres salidas independientes: 8 dominios, 43 tipos de documento y 2 formatos. El proceso de inferencia devuelve logits por cabeza (`ld`, `lt`, `lf`), que se calibran de forma post-hoc mediante escalado de temperatura (`T_domain = 2.065513`, `T_type = 1.745825`) y umbrales de rechazo por confianza (`domain_reject = 0.7776`, `type_reject = 0.80`).

El enrutado de riesgo alto no utiliza la probabilidad del tipo directamente, sino un clasificador logístico L2-regularizado sobre 54 características (`C4_l2_logreg_head`, `hr_thr = 0.28`, `logreg_C = 0.3`). El vector de entrada al logístico concatena los logits de tipo y dominio, los logits de formato y una característica derivada `z_hr = logsumexp(logits de tipos de riesgo alto) − logsumexp(logits de tipos no riesgo alto)`, estandarizada con `feat_mean` y `feat_scale` congelados en `routing_config_v2.json`. Todos los parámetros de calibración y enrutado están congelados y versionados, de modo que el modelo puede ejecutarse de forma determinista sin reentrenamiento. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación de documentos en japonés en tres ejes simultáneos: dominio (8 clases), tipo de documento (43 clases) y formato (2 clases).
- Enrutado de riesgo alto mediante probabilidad calibrada y umbral configurable (`high_risk_threshold = 0.28`), pensado para derivar documentos a revisión humana.
- Rechazo por baja confianza (confidence-based rejection) en dominio y tipo, útil para detectar entradas fuera de distribución.
- Calibración explícita de confianza: probabilidades ajustadas con temperatura y métricas ECE documentadas en evaluación.
- Inferencia sin PyTorch: el paquete ONNX funciona con `onnxruntime` y `tokenizers`.
- Soporte multilingüe: no disponible; el modelo está entrenado únicamente para japonés.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponible; es un clasificador, no un modelo generativo.
- Visión, audio y modo de razonamiento explícito (etiquetas think): no disponibles.

## Casos de uso

- Triaje de documentos médicos y administrativos japoneses: clasificar formularios como "診療情報提供書" por dominio, tipo y formato antes de enrutarlos al sistema de gestión correspondiente.
- Revisión documental asistida en banca o seguros: usar la salida de riesgo alto para priorizar expedientes que requieren revisión humana, reduciendo el volumen de revisión manual con una tasa de falsos positivos documentada del 0,02 % sobre documentos estándar en el conjunto `pilot`.
- Detección de documentos fuera de dominio: el umbral de rechazo (`domain_reject = 0.7776`) permite descartar entradas que no pertenecen a las 8 clases soportadas antes de procesarlas aguas abajo.
- Clasificación por lotes en entorno sin GPU: el artefacto `model_selective_mp.onnx` de 151,46 MiB se ejecuta en CPU con `onnxruntime`, adecuado para procesar archivos administrativos en servidores sin aceleración.
- Enrutado previo a OCR o extracción de campos: el identificador de tipo de documento (43 clases) puede usarse para seleccionar la plantilla de extracción y el validador de estructura adecuados.
- Monitorización de confianza y calibración en producción: las métricas ECE y los umbrales de rechazo permiten construir alertas cuando la proporción de documentos rechazados o marcados como riesgo alto se desvía de lo esperado.
- Gestión de archivo documental a escala: la arquitectura encoder de 132 M de parámetros ofrece un coste de inferencia bajo por documento, viable para volúmenes altos en pipelines batch.

## Benchmarks y rendimiento

Evaluación one-shot Wave 2B sobre la partición `pilot` (n = 9.977), con logits SMP emparejados y `max_length = 512`. El autor advierte de que no existe una partición `prod` de test y que la partición `pilot` se divulga explícitamente.

| Modo de enrutado | Mean MacF1 dominio/tipo | Domain ECE15 | Type ECE15 | High-Risk F1 | High-Risk recall | Std-Doc FPR (FP/4.486) | High-Risk ECE10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `v1` enrutado bruto (`T=1.0`, `hr_thr=0.12`) | 1,0000 | 0,0000 | 0,0000 | 1,0000 | 1,0000 | 0,00 % (0/4486) | 0,0000 |
| `v2` calibrado + router C4 | 1,0000 | 0,0048 | 0,0039 | 0,9999 (p = 1,0000) | 1,0000 | 0,02 % (1/4486) | 0,0081 |

Ganancia de calibración OOD (Phase 4 P3, documentos legítimos difíciles / fuera de dominio): el Type ECE baja de 0,161 a 0,036 y se reducen las alarmas falsas sobre documentos legítimos difíciles manteniendo el recall de riesgo alto.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto FP32 ocupa 504,63 MiB y el de precisión mixta selectiva INT8/FP32 ocupa 151,46 MiB; ambos son compatibles con CPUs y GPU de gama baja.
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU con más de ~1 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Caben en GPU de consumo: sí, en cualquier GPU de consumo reciente.
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider mostrado en el quickstart); no se documentan integraciones con vLLM, Ollama o TGI, y el paquete está diseñado para no requerir PyTorch.
- Latencia y throughput: no disponibles. El quickstart configura `intra_op_num_threads = 4`, pero no se publican mediciones de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Estado |
|---|---:|---:|---|---|---|
| `japan-opendata/ja-doc-classify-v2` | 132,2 M | 8.192 tokens (eval a 512) | Clasificación multietiqueta de documentos en japonés + enrutado de riesgo | Apache 2.0 | Publicado en Hugging Face |
| `sbintuitions/modernbert-ja-130m` | ~130 M | No disponible en esta información | Modelo base encoder en japonés | No disponible | Modelo base de este derivado |
| Otros clasificadores japoneses similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la información disponible otros modelos comparables con el mismo propósito específico de clasificación documental jerárquica en japonés combinada con enrutado de riesgo calibrado.

## Limitaciones y advertencias

- Compromiso calibración ID/OOD: sobre la distribución `pilot` saturada en dominio, donde `v1` logra 1,0000 de exactitud y 0,0000 de ECE, las temperaturas diseñadas para suprimir la sobreconfianza fuera de dominio introducen ligera infraconfianza (Type ECE15 de 0,0000 a 0,0039; Domain ECE15 de 0,0000 a 0,0048; HR ECE10 de 0,0000 a 0,0081).
- Documentos largos (>1.024 tokens): al usar pooling `[CLS]`, la inferencia nativa a 8K sufre degradación "Lost-in-the-Middle" (+33,3 pp en SMP y +50,0 pp en FP32 sobre `Wild-8K-NIAH`). Para documentos de 4K-8K se recomienda trocear con `chunk_512_max` o `chunk_1024_max` y calibrar umbrales por fragmento.
- El modelo solo cubre japonés; entradas en otros idiomas pueden quedar fuera de distribución.
- No hay partición `prod` de test público; los resultados reportados corresponden a la partición `pilot` (n = 9.977).
- La tarea es de clasificación: no genera texto ni explica las decisiones; no sustituye a revisión humana en decisiones regulatorias o de riesgo.
- Licencia Apache 2.0: permite uso comercial con atribución, siempre que se mantenga el aviso de licencia; el autor declara que es un modelo derivado y no afiliado al proveedor del modelo base.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero las probabilidades pueden estar mal calibradas fuera de las distribuciones de entrenamiento; los umbrales deben validarse en el corpus propio.

## Enlaces

- Hugging Face: https://huggingface.co/japan-opendata/ja-doc-classify-v2
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m (referenciado en los metadatos del Hub)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
