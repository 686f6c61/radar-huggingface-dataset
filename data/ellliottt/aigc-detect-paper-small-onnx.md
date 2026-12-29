# Ellliottt/aigc-detect-paper-small-onnx

## Resumen
`Ellliottt/aigc-detect-paper-small-onnx` es un detector compacto de texto generado por IA (AIGC) especializado en articulos academicos en chino, distribuido en formato ONNX y con soporte para ejecucion en navegador via WebGPU/transformers.js. Deriva de `jhu-clsp/mmBERT-small`, un encoder bidireccional ModernBERT de 22 capas, hidden size 384 y contexto maximo de 8192 tokens, ajustado con LoRA (r=16, alpha=32, fusionado) sobre un corpus academico chino de 592 documentos que combina textos humanos, textos generados por multiples modelos, textos humanizados, reescrituras y traducciones de ida y vuelta.

El modelo resuelve un problema muy concreto: distinguir prosa academica humana de prosa generada o reescrita por LLM en articulos en chino, tanto a nivel de documento completo como a nivel de fragmento (localizacion por token). Su interes actual reside en que ofrece deteccion de texto IA con calidad competitiva (AUROC 0.9841 en el conjunto de test chino) en un artefacto de 135 MiB INT8, ejecutable en CPU y en cliente web sin GPU dedicada. Incluye dos cabezas de salida (`doc_logit` y `token_logits`) y una configuracion `webgpu_config.json` que recomienda usar la media de logits por token como puntuacion principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT bidireccional (encoder), backbone `jhu-clsp/mmBERT-small`; 22 capas, hidden size 384, RoPE |
| Parametros totales | no disponible (no se indica cifra explicita; el artefacto BF16 ocupa 268.9 MiB, INT8 135.1 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens maximos del backbone; evaluado con `max_length=2048` y `stride=512` |
| Tipos de cuantizacion | ONNX INT8 dinamico (`onnx/model.int8.onnx`) y BF16 con computo FP32 (`onnx/model.bf16.onnx`) |
| Idiomas soportados | zh (entrenamiento) y en (evaluado en regimen zero-shot); vocabulario de 256,000 tokens |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y BF16); no se distribuyen safetensors en este repo |

## Arquitectura y entrenamiento
El nucleo es `jhu-clsp/mmBERT-small`, un encoder ModernBERT bidireccional con 22 capas, dimension oculta de 384, embedding posicional rotatorio (RoPE), vocabulario de 256,000 tokens y ventana maxima de 8192 tokens. Sobre ese backbone se anade una cabeza de documento (`doc_logit`, entrenada con BCE puro) y una cabeza de token (`token_logits`, logits por token de probabilidad de ser IA). El ajuste se hizo con LoRA r=16, alpha=32, posteriormente fusionado en los pesos. La senal de supervision es "teacher signal" `qwen3.5-4b-contrast`, un blend de z-score token a token con proporcion 65/35 entre `delta_neg_fdg_norm` y `lapd_norm`, winsorizado y recortado a ±3 y suavizado con ventana centrada de 5.

El entrenamiento uso la receta Wave-2 sobre el corpus academico chino completo de 592 documentos (articulos CNKI limpios mas texto generado por varios modelos, texto humanizado, reescrito por skill y traducido de ida y vuelta). La receta combina ventanas deslizantes 2048/512, un 20% de recortes cortos puros (256/512/1024), un 30% de chunks empalmados `[H|AI]` con etiqueta `y_doc = ai_frac`, ponderacion suave `sw=moderate` y una perdida `L_consist` por segmentos con compuerta, durante 4 epocas. La puntuacion recomendada para pasajes completos es `sigmoid(mean(token_logits))` sobre tokens de contenido, mas robusta fuera de dominio que el `doc_logit` de BCE puro.

## Capacidades
- Deteccion binaria de texto generado por IA en articulos academicos en chino (y en menor medida en ingles).
- Localizacion por token: `token_logits` permite identificar fragmentos concretos de origen IA dentro de un documento mixto.
- Puntuacion agregada de documento mediante `sigmoid` de la media de logits de token (`doc_score_mode: "token_mean_logit"`).
- Procesamiento de documentos largos mediante ventanas deslizantes (`max_length=2048`, `stride=512`).
- Inferencia en navegador con ONNX + WebGPU/transformers.js y en servidor con `onnxruntime` (CPU/AVX2, ARM64).
- Manejo de texto mixto humano/IA con chunks empalmados (`[H|AI]`) y mascara `content_mask` para excluir tokens especiales, prefijos y padding.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni vision.

## Casos de uso
- Revision editorial de revistas academicas en chino: integrar el modelo en el flujo de pre-review para calcular una probabilidad preliminar de texto IA por articulo y por seccion, usando ventanas 2048/512 sobre PDFs convertidos a texto.
- Triage de trabajos de fin de grado o TFM: procesar lotes de memorias y ordenar por probabilidad de AIGC para revision humana prioritaria, aprovechando el artefacto INT8 de 135 MiB que cabe en un contenedor modesto.
- Modulo de extension de navegador o web editor: ejecutar `onnx/model.int8.onnx` in situ con WebGPU/transformers.js para indicar al usuario fragmentos con alta probabilidad de generacion IA sin subir el texto a un servidor.
- Analisis de integridad en revistas y preprints: combinar `token_logits` con un umbral de FPR (por ejemplo 5%) para senalar parrafos concretos en los que revisar citas y afirmaciones factuales.
- Deteccion de reescritura tipo "humanizador": gracias a que el entrenamiento incluye variantes humanizadas y de traduccion de ida y vuelta, se usa para cribar textos reescritos para evadir otros detectores.
- Investigacion en deteccion AIGC: usar el modelo como baseline reproducible en conjuntos academicos chinos (comparando `token_mean_logit` frente a `doc_logit`) y para estudiar transferencia cross-lingual a ingles.
- Moderacion de plataformas de texto largo en chino: como segunda senal estadistica junto a revisores humanos en entornos donde no hay GPU dedicada, dado que el modelo corre en CPU x86/ARM.

## Benchmarks y rendimiento

Evaluacion con `token_mean_logit`, `max_length=2048`, `stride=512`, `prompt_mode="off"`:

| Evaluacion | n | AUROC | TPR@5% FPR | TPR@1% FPR | Mejor F1 |
|---|---:|---:|---:|---:|---:|
| DetectRL-X ZH Academic (test, completo) | 1,999 | 0.9841 | 94.1% | 88.4% | 0.9468 |
| DetectRL-X EN Academic (test, zero-shot cross-lingual) | 2,000 | 0.9647 | 82.9% | 31.6% | 0.9184 |

Paridad INT8 vs BF16 (Mac ARM64, `onnxruntime`, 40 validaciones puras + 16 chunks empalmados):
- Pure: `doc_r = 0.99990`, `tok_r = 0.99748`, `tok_mean_r = 0.99939`.
- Spliced: `doc_r = 0.96772`, `tok_r = 0.98472`.

Nota del autor: el hermano en distribucion (`split3to1`, `mmBERT-small`) alcanzo AUROC 1.0000 y 100% TPR@5% y TPR@1% en los 7 buckets de ataque retenidos de `val146`, con `mix_tok_auc = 0.9381`, `bGap = 0.755` y `mix_doc_mean = 0.500 (mae=0.025)`. No se reportan benchmarks de MMLU, HumanEval ni GSM8K porque el modelo no es generativo.

## Requisitos de hardware
- Inferencia CPU: el artefacto INT8 (135.1 MiB) ejecuta en `CPUExecutionProvider` de `onnxruntime`; el BF16 (268.9 MiB) se recomienda cuando se requiere fidelidad por token exacta en servidores x86.
- GPU: no requiere GPU dedicada. WebGPU permite ejecutar el modelo en navegador en equipos con GPU integrada o graficas consumer (no se especifican modelos concretos en la informacion disponible).
- Cabe en cualquier GPU consumer (e incluso sin GPU) por el tamano de 135-269 MiB mas overhead de activaciones a contexto 2048; no se proporciona VRAM estimada explicita.
- Opciones de despliegue: `onnxruntime` (Python/C++), ONNX Runtime Web con WebGPU y `transformers.js`.
- Latencia y throughput: no disponibles.
- `attention_mask` y `content_mask` a `[batch, seq_len]` de `int64`/`float32`; el modelo acepta procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Backbone | Tamano artefacto | Contexto | AUROC ZH | AUROC EN | Licencia |
|---|---|---|---|---|---|---|
| `Ellliottt/aigc-detect-paper-small-onnx` (este) | mmBERT-small (22 capas, 384) | 135.1 MiB INT8 / 268.9 MiB BF16 | 8192 (evaluado 2048/512) | 0.9841 | 0.9647 (zero-shot) | Apache 2.0 |
| `Ellliottt/aigc-detect-paper-base-onnx` | mmBERT-base (Wave-2, `split3to1`) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |
| Prototipo `mmBERT-base` "clean-only" (sustituido en este repo) | mmBERT-base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han documentado en la informacion disponible otros detectores AIGC comparables con metricas publicadas.

## Limitaciones y advertencias
- Entrenado estrictamente sobre articulos academicos en chino; el rendimiento en ingles es zero-shot y cae fuerte a FPR bajo (TPR@1% = 31.6% frente al 88.4% en chino).
- Los datos de entrenamiento incluyen texto humanizado, reescrito y traducido, por lo que puede haber falsos positivos sobre textos academicos humanos con estilos escritos por IA o traducciones.
- En CPUs x86_64 con AVX2, la cuantizacion INT8 dinamica (`reduce_range=False`) puede mostrar menor correlacion por token que en ARM64; para fidelidad exacta preferir `onnx/model.bf16.onnx`.
- Las probabilidades son estimaciones estadisticas; el autor advierte explicitamente que no deben usarse como evidencia unica en decisiones academicas o disciplinarias de alto impacto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso como detector en contextos de sanccion es del integrador.
- No es un modelo generativo: no ofrece razonamiento, codigo ni tool calling; su utilidad se limita a clasificacion y localizacion de texto IA.
- No se publican curvas de calibracion por dominio ni matriz de confusion completa en el repo; el umbral debe ajustarse a cada corpus.
- El tamano del repo (0.8 GB) incluye ficheros auxiliares no detallados en la info disponible (tokenizer, configuracoines), lo que puede inflar el coste de descarga frente al artefacto util de 135 MiB.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Ellliottt/aigc-detect-paper-small-onnx
- Backbone `jhu-clsp/mmBERT-small`: https://huggingface.co/jhu-clsp/mmBERT-small
- Hermano Wave-2 base: https://huggingface.co/Ellliottt/aigc-detect-paper-base-onnx
- Resultado de busqueda web recuperado: https://www.tenforums.com/software-apps/39717-windows-powershell-detect-docking-stations-attached-monitors.html (no relacionado con el modelo; se incluye solo por transparencia)
