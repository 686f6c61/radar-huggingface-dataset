# Ellliottt/aigc-detect-paper-base-onnx

## Resumen

`aigc-detect-paper-base-onnx` es un modelo de deteccion de texto generado por IA (AIGC) especializado en articulos academicos, publicado por el usuario Ellliottt en Hugging Face. Se construye sobre el backbone `jhu-clsp/mmBERT-base`, un encoder bidireccional ModernBERT de 22 capas, tamano oculto 768, vocabulario de 256.000 tokens y longitud maxima de contexto de 8.192 tokens, adaptado mediante LoRA (`r=16`, `alpha=32`) integrada en los pesos finales.

El modelo resuelve un problema concreto: distinguir texto humano de texto sintetico a nivel de documento y de token en papers academicos en chino, con capacidad de localizacion de fragmentos cuando se mezclan segmentos humanos y de IA. Se distribuye en formato ONNX (INT8 y BF16) con configuracion para WebGPU y Transformers.js, lo que lo hace ejecutable en navegador y en CPU sin depender de un stack de entrenamiento completo.

Su relevancia ahora radica en que combina un modelo de 149 millones de parametros aproximados con una receta de entrenamiento supervisada con senal de profesor ("teacher signal") derivada de `qwen3.5-4b-contrast`, alcanzando AUROC de 0.9900 en el conjunto de test chino de DetectRL-X y 0.9848 en ingles en modo zero-shot, con artefactos ligeros (294 MiB en INT8) listos para despliegue en frontend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (encoder transformer), 22 capas, hidden size 768, vocab 256.000, RoPE |
| Parametros totales | No disponible explicitamente; el backbone `jhu-clsp/mmBERT-base` tiene aproximadamente 149 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en el backbone; evaluado con `max_length=2048` y `stride=512` |
| Tipos de cuantizacion | INT8 dinamico (artefacto `model.int8.onnx`) y BF16 con computo FP32 (`model.bf16.onnx`) |
| Idiomas soportados | Chino (`zh`) y ingles (`en`); el entrenamiento fue en chino y el ingles es zero-shot |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y BF16); tokenizer compatible con Hugging Face |

## Arquitectura y entrenamiento

El modelo es un encoder bidireccional ModernBERT con dos cabezas: `doc_logit` (cabeza de documento entrenada con BCE puro) y `token_logits` (logits por token de pertenencia a texto IA). El backbone `jhu-clsp/mmBERT-base` aporta 22 capas, hidden size 768, vocabulario de 256.000 tokens, RoPE y 8.192 tokens de contexto maximo. Sobre el se aplico LoRA con rango 16 y alpha 32, fusionada en los pesos finales del ONNX exportado.

El entrenamiento usa una senal de profesor derivada de `qwen3.5-4b-contrast`: un blend z-score 65/35 de `delta_neg_fdg_norm` y `lapd_norm`, con winsorizacion robusta y recorte a +-3, y suavizado centrado con ventana de 5. La receta "Wave-2" se aplico sobre el split `3:1` estratificado por grupo (446 documentos de entrenamiento y 146 de validacion, todos provenientes de un corpus chino de 592 documentos academicos libres de fuga). Se emplearon ventanas deslizantes de 2048/512, un 20% de recortes cortos puros de 256/512/1024 tokens, un 30% de fragmentos empalmados `[H|AI]` con `y_doc = ai_frac`, ponderacion suave `sw=moderate`, una perdida de consistencia `L_consist` por segmentos con compuerta y 4 epocas. La puntuacion recomienda `sigmoid(mean(token_logits))` sobre los tokens de contenido (`doc_score_mode: "token_mean_logit"`), mas robusta en dominios fuera de distribucion que la cabeza `doc_logit` pura.

## Capacidades

- Deteccion de texto generado por IA a nivel de documento (score agregado) y a nivel de token (localizacion de fragmentos).
- Localizacion de fronteras en textos mixtos humano/IA mediante el empalme `[H|AI]` durante el entrenamiento.
- Clasificacion con marcado de contenido: recibe `input_ids`, `attention_mask` y `content_mask` para ignorar tokens especiales, prefijos y padding.
- Modelo de relleno de mascara (`fill-mask`) segun el pipeline declarado en Hugging Face, aunque el uso principal documentado es la deteccion.
- Soporte multilingue limitado: chino nativo (`zh`) e ingles zero-shot (`en`).
- Ejecucion en navegador via WebGPU y Transformers.js; tambien mediante `onnxruntime` en Python y en CPU x86_64/ARM64.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento; es un clasificador puro.

## Casos de uso

- Revision academica asistida: filtrar articulos enviados a una revista o conferencia y marcar fragmentos sospechosos de haber sido generados con IA, usando `token_logits` para localizar las zonas afectadas y `token_mean_logit` para la puntuacion global.
- Deteccion en preprints de repositorios publicos: procesar en lote textos en chino con ventanas de 2048 tokens y stride 512 para cubrir articulos largos sin perder contexto.
- Integracion en un editor academico basado en navegador: el artefacto INT8 de 294 MiB y la configuracion WebGPU/Transformers.js permiten ejecutar la deteccion en cliente sin enviar el texto a servidores externos.
- Deteccion en flujos de evaluacion de trabajos fin de grado y tesis: aplicar el modelo como primera senal para priorizar revision humana, no como evidencia unica.
- Control de calidad en plataformas de contenido en chino: marcar automaticamente texto sintetico en articulos de divulgacion cientifica en ingles (modo zero-shot) como senal auxiliar.
- Investigacion en deteccion de IA: usar el modelo como baseline reproducible con artefactos ONNX (hashes SHA-256 publicados) para comparar nuevas tecnicas de deteccion en el corpus academic-zh.
- Localizacion de ataques de parafraseo: la capacidad de segmentacion (`mix_tok_auc = 0.9443` en validacion) permite aislar que porcentaje de un documento es de origen humano frente a IA en documentos hibridos.

## Benchmarks y rendimiento

Evaluacion principal con `token_mean_logit`, `max_length=2048`, `stride=512`, `prompt_mode="off"`:

| Conjunto de evaluacion | n | AUROC | TPR@5% FPR | TPR@1% FPR | Mejor F1 |
|---|---:|---:|---:|---:|---:|
| `val146` (held-out, los 7 buckets de ataque) | 146 (50 H / 96 AI) | 1.0000 | 100.0% | 100.0% | 1.0000 |
| DetectRL-X ZH Academic (test completo) | 1.999 | 0.9900 | 95.0% | 91.0% | 0.9562 |
| DetectRL-X EN Academic (test, zero-shot cross-lingual) | 2.000 | 0.9848 | 93.8% | 77.8% | 0.9464 |

Localizacion sobre `val146` + 60 empalmes 50/50 `[H|AI]` (epoca 4):

| Metrica | Valor |
|---|---:|
| `mix_tok_auc` | 0.9443 |
| `boundary_gap` | 0.8644 |
| `bleed_h` | +0.0134 |
| `bleed_ai` | +0.0207 |
| `mix_doc_mean` | 0.4851 (MAE 0.039) |
| `rCent` | 0.3674 |
| `pStd` | 0.0858 |
| `sat5` | 0.0045 |

Paridad INT8 vs BF16 en ONNX Runtime (Mac ARM64, 40 documentos puros + 16 empalmados):

| Regimen | `doc_r` | `tok_r` | `tok_mean_r` |
|---|---:|---:|---:|
| Documentos puros | 0.99994 | 0.99752 | 0.99954 |
| Fragmentos empalmados | 0.97939 | 0.99667 | no disponible |

## Requisitos de hardware

- VRAM estimada: el artefacto INT8 ocupa 294,4 MiB (308.711.665 bytes) en disco; el BF16 ocupa 587,3 MiB (615.846.631 bytes). Para inferencia con `max_length=2048` y batch pequeno, el pico de memoria en CPU/GPU suele quedar por debajo de 1,5 GB.
- GPU recomendadas: cualquier GPU moderna con soporte WebGPU para entorno navegador (Chrome, Edge con WebGPU habilitado) o con ONNX Runtime con proveedor CUDA/TensorRT (A100, H100, RTX 4090, L40S). El modelo no requiere GPUs de gama alta; es totalmente funcional en consumer.
- Cabe en GPU consumer: si, sin restricciones practicas. La cuantizacion INT8 permite incluso ejecucion integra en CPU AVX2.
- Opciones de despliegue: ONNX Runtime (Python `CPUExecutionProvider` o proveedor CUDA), Transformers.js con WebGPU, y cualquier runtime que consuma ONNX (por ejemplo, ONNX Runtime Web). El repo incluye `webgpu_config.json` para el flujo navegador.
- Latencia y throughput estimados: no disponibles de forma numerica en la informacion proporcionada. La documentacion menciona una ligera perdida de correlacion por token en `x86_64 AVX2` frente a ARM64 al aplicar cuantizacion INT8 dinamica con `reduce_range=False`.

## Comparativa con modelos similares

| Modelo | Backbone / tamano | Contexto | AUROC (test chino) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `Ellliottt/aigc-detect-paper-base-onnx` | `mmBERT-base` (aprox. 149M) | 8.192 | 0.9900 | Apache 2.0 | ONNX INT8 y BF16 en HF |
| `Ellliottt/aigc-detect-paper-small-onnx` | Variante pequena, entrenada con los 592 documentos | No disponible | No disponible | Apache 2.0 (segun repo) | ONNX en HF |
| Clasificadores AIGC genericos tipo RoBERTa | Encoder tipo BERT-base (aprox. 110M) | 512 | No disponible | Variable | Variable |
| Detectores basados en watermark | No son modelos de pesos | No aplica | No disponible | No aplica | Requieren control del generador |

La comparativa directa con otros detectores publicos no se puede completar con los datos disponibles: la model card solo enlaza a la variante `small` del mismo autor.

## Limitaciones y advertencias

- Entrenado estrictamente con articulos academicos en chino (592 documentos, 446 de entrenamiento y 146 de validacion); el rendimiento en ingles es zero-shot cross-lingual y no se garantiza en dominios no academicos.
- El conjunto de validacion held-out (`val146`) es pequeno, por lo que el AUROC de 1.0000 no debe extrapolarse sin reevaluacion sobre corpus independientes.
- Los resultados INT8 son ligeramente peores que BF16 en fragmentos empalmados (`doc_r = 0.97939`); usar BF16 si se necesita fidelidad por token en servidores `x86_64`.
- Las probabilidades de salida son estimaciones estadisticas y no deben usarse como evidencia unica en decisiones academicas o disciplinarias de alto impacto.
- Riesgo de alucinacion no aplica en sentido generativo (el modelo es un clasificador), pero hay riesgo de falsos positivos y falsos negativos en textos de escritura muy estilizada o traducidos.
- Licencia Apache 2.0 permite uso comercial con atribucion y manteniendo avisos de licencia; el modelo base `jhu-clsp/mmBERT-base` tambien se distribuye bajo licencia compatible, aunque conviene verificar la licencia efectiva del backbone en produccion.
- No dispone de interfaz de chat, tool calling ni agentes; no debe usarse como LLM.
- No hay informacion publicada sobre sesgos demograficos ni sobre comportamiento ante ataques adversariales especificos mas alla de los 7 buckets reportados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Ellliottt/aigc-detect-paper-base-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante pequena del mismo autor: https://huggingface.co/Ellliottt/aigc-detect-paper-small-onnx
