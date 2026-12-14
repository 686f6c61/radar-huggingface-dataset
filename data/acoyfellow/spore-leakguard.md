# acoyfellow/spore-leakguard

## Resumen

`acoyfellow/spore-leakguard` es un clasificador de texto basado en `answerdotai/ModernBERT-base` (un encoder transformer de ~149,6 millones de parámetros) afinado para detectar fugas de información en artefactos de desarrollo: diffs, pull requests y documentación. Su tarea es asignar cada fragmento de texto a una de cuatro clases de riesgo: contenido público seguro, información interna de baja criticidad, fugas operativas o de telemetría, y secretos o datos personales de clientes.

El modelo está pensado para integrarse en flujos de seguridad de agentes y automatizaciones (el autor lo etiqueta con `agent-safety` y `cloudflare`), de modo que un pipeline pueda bloquear o revisar publicaciones antes de que salgan a un repositorio público. Se entrenó sobre grupos contrafactuales emparejados, con separación estricta por `group_id` para evitar fugas entre particiones, y se calibró con un fichero de calibración que reporta umbrales para tasas de falsos positivos del 1 % y del 0,1 %.

Es relevante porque propone un enfoque ligero (encoder, no un LLM generativo) para una tarea de moderación de seguridad concreta, con latencias de milisegundos y licencia MIT, lo que facilita su despliegue en entornos con recursos limitados. No obstante, el propio autor advierte de que se trata de un checkpoint v0.1 entrenado con datos sintéticos y generados por Workers AI, por lo que sus métricas de evaluación deben interpretarse con cautela antes de usarlo como control de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuned desde `answerdotai/ModernBERT-base` |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de uso trunca a `max_length=256` |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `answerdotai/ModernBERT-base`, un encoder transformer de 149,6 millones de parámetros. La tarea es clasificación de secuencias con cuatro etiquetas: `public_safe` (id 0), `soft_internal` (id 1), `op_telemetry_leak` (id 2) y `secret_pii` (id 3). El checkpoint se almacena en `safetensors` en precisión fp16 y ocupa aproximadamente 289 MB, con un repositorio de 0,3 GB.

El entrenamiento se realizó sobre 1.236 documentos contrafactuales emparejados (893 de entrenamiento, 170 de validación y 173 de test), generados con datos sintéticos y aumentados mediante Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). La partición se hizo estrictamente por `group_id` contrafactual, con comprobación de solapamientos: `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0`. El autor reporta además una calibración con temperatura de 1,4383 y un umbral de 0,771384995509372 para las tasas de falsos positivos evaluadas. No se detalla en la información disponible si hubo fases de RLHF, DPO u otras técnicas de alineación, ni la composición exacta del corpus más allá de la descripción de los cuatro tipos de contenido.

## Capacidades

- Clasificación de texto en cuatro clases de riesgo de fuga de información: público seguro, interno suave, fuga operativa/telemetría y secretos/datos personales.
- Detección de contenido sensible en diffs, pull requests y documentación técnica.
- Identificación de marcadores concretos por clase: nombres en clave internos, flags no publicados, handles de empleados, URLs internas, trace IDs, métricas privadas, claves de API, tokens bearer, claves privadas y PII de clientes.
- Salida con distribución de probabilidad por clase (logits + softmax), apta para umbralización configurable.
- Calibración incluida para operar a tasas de falsos positivos del 1 % y del 0,1 %.
- No es un modelo generativo: no soporta tool calling, function calling, razonamiento multi-paso ni agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Revisión previa a publicación en GitHub: integrar el clasificador como paso de un workflow de CI que puntúe el texto de cada PR o diff antes del merge o de hacer público un repositorio, bloqueando automáticamente los que caigan en `op_telemetry_leak` o `secret_pii`.
- Puerta de seguridad en agentes de código: usar el modelo como filtro entre la salida de un agente que genera parches o documentación y el repositorio remoto, aprovechando su latencia de ~15,8 ms por muestra en Apple Silicon MPS para no penalizar el bucle del agente.
- Escaneo de documentación interna antes de publicarla: clasificar páginas de wiki o README que mencionan nombres en clave, flags no liberados o procesos internos (`soft_internal`) para decidir si requieren redacción o aprobación humana.
- Detección de secretos en logs y trazas: aplicar el modelo sobre fragmentos de logs donde puedan aparecer claves de API, tokens bearer o claves privadas, usando el umbral calibrado a 1 % o 0,1 % de FPR según la tolerancia del entorno.
- Auditoría de telemetría y métricas: identificar textos que expongan IDs de cuentas internas, URLs privadas o métricas de producción antes de compartirlos con terceros o en informes públicos.
- Moderación de contenido en plataformas de colaboración: filtrar comentarios, issues o descripciones enviadas por usuarios que puedan contener PII de clientes, con revisión humana posterior para los casos en la zona gris.
- Clasificación por lotes en pipelines de compliance: procesar grandes volúmenes de artefactos de texto con un encoder de 149,6 M de parámetros, viable en CPU o en GPU consumer, para generar informes de exposición de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del dataset | 1236 documentos contrafactuales (train=893, val=170, test=173) |
| Solapamientos exactos / de grupo / casi duplicados | 0 / 0 / 0 |
| Macro-F1 en test reservado | 1.0000 |
| Accuracy en test reservado | 1.0000 |
| TPR calibrado @ 1% FPR | 1.0000 (umbral 0.771384995509372) |
| TPR calibrado @ 0.1% FPR | 1.0000 (umbral 0.771384995509372) |
| Temperatura de calibracion | 1.4383 |
| Latencia p50 por muestra (Apple Silicon MPS) | 15.8 ms |
| Presets escritos a mano no vistos | 6/6 coincidencia exacta |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; las métricas anteriores proceden del conjunto de test propio del autor y de su receta de calibración.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,3 GB en fp16 para los pesos; con activaciones y overhead de PyTorch, el consumo real ronda 0,5–1 GB según el tamaño de lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM libre; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100, H100 y similares. También es viable en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en Apple Silicon vía MPS (el autor reporta 15,8 ms p50 por muestra en MPS).
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (ejemplo oficial de la model card); exportación a ONNX o TorchScript para servir con FastAPI o Triton; conversión a GGUF para llama.cpp si se requiere despliegue en CPU, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: 15,8 ms p50 por muestra en Apple Silicon MPS según el autor; no se reportan cifras de throughput ni latencias en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `acoyfellow/spore-leakguard` | 149,6 M | no disponible (ejemplo a 256 tokens) | Clasificacion de fugas en 4 clases | MIT | Hugging Face |
| `answerdotai/ModernBERT-base` (modelo base) | ~149,6 M | 8.192 tokens (según el modelo base) | Encoder general, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| Clasificadores de secretos tipo `gitleaks` / reglas regex | no aplica (no es ML) | no aplica | Deteccion de secretos por patrones | MIT / Apache 2.0 | GitHub |

No se dispone en la información proporcionada de comparativas con otros clasificadores ML de fugas de información. Frente al modelo base, `spore-leakguard` añade una cabeza de clasificación de cuatro clases específica del dominio; frente a herramientas basadas en regex como `gitleaks`, aporta capacidad de detectar fugas semánticas (nombres en clave, URLs internas, telemetría) que los patrones fijos no capturan, a cambio de requerir un modelo entrenado y calibración.

## Limitaciones y advertencias

- El propio autor califica el checkpoint como v0.1, entrenado sobre datos sintéticos y generados por Workers AI (~1,2k–1,5k documentos), por lo que las métricas perfectas en test no deben extrapolarse a tráfico real.
- Para uso en producción con exigencia de 0,1 % de FPR, el autor recomienda ampliar con tráfico real específico del dominio y recalibrar `calibration.json` sobre al menos 2.000 ejemplos de validación limpios.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir falsos positivos o falsos negativos en textos fuera de la distribución de entrenamiento (por ejemplo, idiomas distintos del inglés o jerga interna no vista).
- Idiomas soportados: no disponibles en la información proporcionada; no hay garantía de rendimiento fuera del inglés.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; no obstante, el modelo base `answerdotai/ModernBERT-base` tiene su propia licencia (Apache 2.0 según la información pública del modelo base) que conviene verificar.
- Longitud de contexto: no documentada para este fine-tune; el ejemplo oficial trunca a 256 tokens, por lo que textos más largos pueden perder información relevante.
- En producción conviene combinarlo con reglas deterministas (regex para claves y tokens) y revisión humana para los casos en zona gris, dado el tamaño reducido del conjunto de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/spore-leakguard
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
