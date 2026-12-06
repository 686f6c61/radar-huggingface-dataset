# esilva/KapiCoder-Mongo-Nano-ONNX

## Resumen

KapiCoder-Mongo-Nano-ONNX es la distribución en formato ONNX del modelo KapiCoder-Mongo-Nano (versión v4b, etiqueta `v0.3.1-preview`), desarrollado por el usuario esilva. Se trata de un modelo de 0,5 mil millones de parámetros especializado en autocompletado de código fill-in-the-middle (FIM) para el editor Kapibara Studio, con especial atención a MongoDB. Deriva de Qwen2.5-Coder-0.5B mediante ajuste fino y posterior conversión y cuantización a ONNX para su uso con `onnxruntime-genai`.

El modelo resuelve un problema muy concreto: ofrecer sugerencias de código en el cursor dentro de un editor, con un contrato de contexto específico (`editor-context-v2`) que define la ventana recomendada (4.096 tokens), la salida (64 tokens) y una regla de cierre interno. No está pensado como un modelo de propósito general, sino como un componente de autocompletado integrado en un IDE.

La relevancia actual radica en su enfoque de despliegue en CPU y DirectML: se distribuye en tres variantes autocontenidas (`cpu-int4`, `cpu-int8` y `dml-fp16`), lo que permite ejecución local sin GPU dedicada en muchos casos. Su estado es explícitamente de vista previa experimental y no cualificado para producción. La licencia es Apache 2.0 con aviso de modificación respecto a Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), exportado a ONNX para onnxruntime-genai (`model.type=qwen2`) |
| Parametros totales | 0,5B (heredados de Qwen2.5-Coder-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `search.max_length` configurado a 8192; ventana recomendada por el contrato: 4096 tokens |
| Tipos de cuantizacion | INT4 (CPU), INT8 (CPU), FP16 (DirectML) |
| Idiomas soportados | en, pt |
| Licencia | Apache 2.0 (con aviso de modificación) |
| Formato de pesos | ONNX (`model.onnx` con `model.onnx.data` cuando los pesos son externos) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-0.5B (revisión `8123ea2e9354afb7ffcc6c8641d1b2f5ecf18301`), un transformer decoder-only de la familia Qwen2. Sobre esos pesos se realizó un ajuste fino para autocompletado fill-in-the-middle orientado a MongoDB, según se describe en el repositorio principal. Los detalles de composición del dataset de entrenamiento, número de tokens y uso de RLHF/DPO no están disponibles en la información proporcionada.

La innovación principal de esta distribución es la conversión a ONNX con `onnxruntime-genai` 0.15.2, generando tres carpetas autocontenidas con su `genai_config.json`, tokenizadores, `kapibarastudio-model.json`, `kapicoder_manifest.json` (con SHA-256 de cada archivo) y `export_manifest.json`. La paridad con los pesos bf16 se midió sobre 420 casos de la suite cursor-in-call con el prompt `editor-context-v2` (300 cortos, 120 largos de hasta 8k tokens), en modo greedy y 64 tokens. Los resultados muestran que las diferencias no fueron estadísticamente significativas (McNemar emparejado), aunque las divergencias a nivel de token crecen en prompts largos. La build DirectML solo se validó en una AMD Radeon RX 7800 XT (16 GB) bajo Windows 11.

## Capacidades

- Autocompletado de código fill-in-the-middle (FIM) para el editor Kapibara Studio.
- Generación de texto orientada a sugerencias en el cursor, con regla de cierre interno.
- Soporte del contrato de contexto `editor-context-v2` (ventana recomendada de 4.096 tokens, salida de 64 tokens).
- Capacidades multilingües limitadas a inglés y portugués.
- Ejecución en CPU mediante `onnxruntime-genai` (proveedor `cpu`) y en GPU mediante DirectML (proveedor `dml`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en el editor Kapibara Studio: el modelo está diseñado específicamente para sugerir código en la posición del cursor, consumiendo el contexto del editor según el contrato `editor-context-v2` y devolviendo hasta 64 tokens. Es su caso de uso nativo y principal.
- Asistencia de escritura de consultas MongoDB: el ajuste fino está orientado a MongoDB, por lo que resulta adecuado para completar filtros, pipelines de agregación y campos de documentos dentro de un editor.
- Despliegue en equipos sin GPU dedicada: las variantes `cpu-int4` y `cpu-int8` permiten ejecutar el modelo en CPU mediante `onnxruntime-genai`, útil para entornos de desarrollo ligeros o portátiles.
- Integración en pipelines de desarrollo internos: al ser un paquete ONNX autocontenido con manifiestos de integridad (SHA-256), puede distribuirse y verificarse dentro de herramientas internas que requieran sugerencias de código locales.
- Aceleración en GPU de consumo con DirectML: la build `dml-fp16` está pensada para ejecutarse en GPUs AMD bajo Windows 11, como la Radeon RX 7800 XT validada, para reducir latencia frente a CPU.
- Evaluación y experimentación con modelos FIM pequeños: investigadores pueden usar las builds para medir paridad frente a los pesos bf16 en sus propios prompts antes de adoptar una variante, tal como recomienda el autor.

## Benchmarks y rendimiento

Paridad con los pesos bf16 medida sobre 420 casos de la suite cursor-in-call (`editor-context-v2`, greedy, 64 tokens):

| Carpeta | Build | Tokens greedy idénticos a bf16 | Sufijo consistente bf16 / ONNX | Campo fundamentado bf16 / ONNX |
|---|---|---:|---|---|
| `cpu-int4/` | INT4, CPU | 63,3% | 94,5% / 94,3% | 86,9% / 86,7% |
| `cpu-int8/` | INT8, CPU | 88,6% | 94,5% / 94,8% | 86,9% / 87,3% |
| `dml-fp16/` | FP16, DirectML | 90,5% | 94,5% / 94,5% | 86,9% / 86,9% |

Evaluación interna sobre datos sintéticos. Las diferencias en estas métricas no fueron estadísticamente significativas (McNemar emparejado). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de 0,5B, las builds INT4 e INT8 están pensadas para CPU; la build FP16 DirectML requiere una GPU compatible con DirectML.
- GPU recomendadas: la build DirectML se validó únicamente en AMD Radeon RX 7800 XT (16 GB) bajo Windows 11.
- GPU de consumo: sí, la variante `dml-fp16` está orientada a GPUs de consumo con soporte DirectML; las variantes CPU no requieren GPU.
- Opciones de despliegue: `onnxruntime-genai` 0.15.2 con proveedor `cpu` o `dml`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no medidos para esta release; la latencia depende del host. La selección de GPU en DirectML se realiza mediante la preferencia gráfica de Windows del proceso anfitrión, no mediante `device_id`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Nano-ONNX | 0,5B | 8192 (`search.max_length`), ventana recomendada 4096 | ONNX | Apache 2.0 | Vista previa experimental |
| Qwen2.5-Coder-0.5B (base) | 0,5B | no disponible en la información | safetensors | Apache 2.0 | Modelo base publicado por Qwen |
| KapiCoder-Mongo-Nano (safetensors) | 0,5B | no disponible en la información | safetensors | Apache 2.0 | Repositorio principal del ajuste |

No se dispone de datos de rendimiento comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Estado explícito de vista previa experimental y no cualificado para producción.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: el modelo solo sugiere texto y nunca ejecuta nada; deben validarse los nombres de campo antes de ejecutar una sugerencia.
- Limitaciones de idioma: solo inglés y portugués.
- Restricciones de licencia: Apache 2.0 con aviso de modificación; no es un producto de Alibaba Cloud ni del equipo Qwen y no está respaldado por ellos.
- Las builds cuantizadas y convertidas pueden diferir de los pesos bf16; se recomienda medir sobre los propios prompts antes de confiar en una variante.
- Editores sin soporte de `editor-context-v2` rechazan estos paquetes; en ese caso debe usarse la etiqueta `v0.1.0-preview`.
- Requisito de integración EOS en GenAI 0.15.2: EOS puede finalizar la generación sin añadir un token; el IDE debe comprobar el crecimiento de `GetSequence(0)` tras `GenerateNextToken`, no solo `IsDone()`.
- En DirectML, `device_id` no cambió el adaptador en las pruebas del autor; es la preferencia gráfica de Windows del proceso anfitrión la que determina la GPU.
- La latencia de DirectML no se midió para esta release.

## Enlaces

- Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Nano-ONNX
- Modelo base (safetensors): https://huggingface.co/esilva/KapiCoder-Mongo-Nano
- Etiqueta `v0.3.0-preview`: https://huggingface.co/esilva/KapiCoder-Mongo-Nano-ONNX/tree/v0.3.0-preview
- Etiqueta `v0.2.0-preview`: https://huggingface.co/esilva/KapiCoder-Mongo-Nano-ONNX/tree/v0.2.0-preview
- Etiqueta `v0.1.0-preview`: https://huggingface.co/esilva/KapiCoder-Mongo-Nano-ONNX/tree/v0.1.0-preview
- Paper de Qwen2.5-Coder (Hui et al.): https://arxiv.org/abs/2409.12186
- Qwen2.5-Coder-0.5B en Hugging Face: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
