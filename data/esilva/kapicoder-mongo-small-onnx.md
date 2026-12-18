# esilva/KapiCoder-Mongo-Small-ONNX

## Resumen

KapiCoder-Mongo-Small-ONNX es una distribucion en formato ONNX del modelo KapiCoder-Stream-Mongo (version v4b, etiqueta `v0.3.1-preview`), un modelo de autocompletado de codigo especializado en consultas y pipelines de MongoDB mediante relleno intermedio (fill-in-the-middle, FIM). Lo desarrolla el usuario esilva y deriva del modelo base Qwen2.5-Coder-1.5B de la familia Qwen2, ajustado con datos sinteticos para el editor Kapibara Studio.

El paquete esta pensado para ejecutarse con `onnxruntime-genai` 0.15.2 en CPU (variante INT8) y en GPU mediante DirectML (variante FP16), con un contrato de contexto de editor (`editor-context-v2`) que fija una ventana recomendada de 8.192 tokens y 128 tokens de salida. Su relevancia radica en ofrecer una alternativa de inferencia local sin dependencias de CUDA, orientada a autocompletado sensible al cursor en entornos de edicion, con paridad medida frente a los pesos bf16 originales.

Se trata de un candidato experimental en vista previa publica, no cualificado para produccion, con licencia Apache 2.0 y soporte declarado de ingles y portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, `model.type=qwen2` en onnxruntime-genai) |
| Parametros totales | 1.5B (derivado de Qwen2.5-Coder-1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (`search.max_length` en `genai_config.json`; ventana recomendada de 8.192 y salida de 128) |
| Tipos de cuantizacion | INT8 (carpeta `cpu-int8/`) y FP16 (carpeta `dml-fp16/`) |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` y `model.onnx.data` cuando los pesos son externos), con `genai_config.json`, tokenizer y manifiestos JSON |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1.5B parametros basado en Qwen2.5-Coder-1.5B (revision `df3ce67c0e24480f20468b6ef2894622d69eb73b`), afinado para autocompletado fill-in-the-middle orientado a MongoDB y convertido a ONNX con `onnxruntime-genai` 0.15.2 a partir de los pesos safetensors del repositorio principal. El ajuste emplea datos sinteticos, segun indican las etiquetas del repositorio (`synthetic-data`), y la evaluacion interna se realizo tambien sobre datos sinteticos.

La distribucion ONNX incluye dos builds autocontenidos: `cpu-int8/` (INT8 sobre el proveedor `cpu`) y `dml-fp16/` (FP16 sobre el proveedor `dml` de DirectML). La paridad frente a los pesos bf16 se midio sobre 420 casos de la suite cursor-in-call con el prompt `editor-context-v2` (300 prompts cortos y 120 largos de hasta 8k tokens), con decodificacion greedy y 64 tokens generados. El build DirectML solo se valido en una AMD Radeon RX 7800 XT (16 GB) bajo Windows 11. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y autocompletado de codigo en modo fill-in-the-middle (FIM) sobre un punto de cursor.
- Autocompletado especializado en MongoDB: sugerencias de consultas, pipelines y campos dentro del contexto del editor.
- Contrato de contexto de editor `editor-context-v2`, con ventana recomendada de 8.192 tokens y hasta 128 tokens de salida, y regla de cierre interno (`inner-closer`).
- Soporte de prompts cortos y largos (hasta 8k tokens) con calidad medida frente a los pesos bf16.
- Capacidades multilingues limitadas a ingles y portugues.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.
- El modelo unicamente sugiere texto y nunca ejecuta nada.

## Casos de uso

- Autocompletado en el editor Kapibara Studio: el paquete incluye `kapibarastudio-model.json` (esquema `kapilab-kapi-model-v1`) con el contrato `editor-context-v2`, por lo que se integra directamente en el flujo de sugerencias del editor con ventana de 8.192 tokens y 128 tokens de salida.
- Asistencia a desarrolladores en consultas MongoDB: dado un cursor dentro de una llamada a la API de MongoDB, el modelo completa el campo o la expresion siguiente en modo FIM, lo que reduce la necesidad de consultar la documentacion.
- Edicion local sin GPU dedicada: la variante `cpu-int8/` ejecuta inferencia en CPU mediante onnxruntime-genai, adecuada para portatiles o equipos sin CUDA.
- Aceleracion en GPU de consumo con DirectML: la variante `dml-fp16/` permite ejecutar el modelo en Windows 11 sobre GPUs compatibles con DirectML (validado en AMD Radeon RX 7800 XT de 16 GB).
- Integracion en pipelines de generacion de codigo asistida: el formato ONNX con `genai_config.json` y manifiestos SHA-256 (`kapicoder_manifest.json`) facilita el empaquetado reproducible y la verificacion de integridad en despliegues internos.
- Evaluacion comparativa de cuantizacion: los manifiestos (`export_manifest.json`) y las metricas de paridad publicadas permiten reproducir la comparacion INT8/FP16 frente a bf16 sobre prompts propios antes de adoptar el modelo.
- Prototipado de autocompletado multilingue en ingles y portugues: el soporte declarado de ambos idiomas permite usarlo en entornos de desarrollo con documentacion o comentarios en portugues.

## Benchmarks y rendimiento

Paridad frente a los pesos bf16 medida sobre 420 casos de la suite cursor-in-call con el prompt `editor-context-v2` (300 cortos, 120 largos de hasta 8k tokens), decodificacion greedy y 64 tokens:

| Carpeta | Build | Tokens greedy identicos a bf16 | Sufijo consistente bf16 / ONNX | Campo fundamentado bf16 / ONNX |
|---|---|---:|---|---|
| `cpu-int8/` | INT8, CPU (onnxruntime-genai, proveedor `cpu`) | 83.1% | 94.5% / 94.5% | 93.0% / 93.0% |
| `dml-fp16/` | FP16, DirectML (onnxruntime-genai, proveedor `dml`) | 86.0% | 94.5% / 94.5% | 93.0% / 93.0% |

Segun la model card, ninguna diferencia en estas metricas fue estadisticamente significativa (McNemar emparejado) y las diferencias a nivel de token crecen en prompts largos. La evaluacion es interna y sobre datos sinteticos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 1.5B parametros y se distribuye en INT8 (CPU) y FP16 (DirectML). El repositorio completo ocupa 18.5 GB, aunque cada carpeta de variante es autocontenida y puede descargarse por separado.
- GPU recomendadas: la model card solo documenta validacion del build `dml-fp16` en una AMD Radeon RX 7800 XT (16 GB) bajo Windows 11. No se especifican requisitos para A100, H100 ni RTX 4090.
- GPU de consumo: el build DirectML esta orientado a GPUs compatibles con DirectML en Windows; no se confirma compatibilidad con GPUs integradas (de hecho, se advierte que DirectML puede seleccionar la GPU integrada si la preferencia grafica del proceso no se configura en "Alto rendimiento").
- Opciones de despliegue: `onnxruntime-genai` 0.15.2 con proveedores `cpu` y `dml`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se midieron la latencia de DirectML para esta version; la model card indica que la latencia depende del host y no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Small-ONNX (este) | 1.5B | 8.192 tokens | Autocompletado FIM para MongoDB, ONNX CPU/DirectML | Apache 2.0 | Hugging Face, etiquetas de vista previa |
| Qwen2.5-Coder-1.5B | 1.5B | No disponible en la informacion proporcionada | Modelo base de codigo general | Apache 2.0 | Hugging Face |
| esilva/KapiCoder-Stream-Mongo | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Version safetensors/bf16 del mismo modelo | Apache 2.0 | Hugging Face |

El modelo base Qwen2.5-Coder-1.5B es la referencia directa; este paquete anade el ajuste FIM para MongoDB y la conversion ONNX para `onnxruntime-genai`. No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: vista previa publica no cualificada; la model card advierte que la version comercial no implica cualificacion de hardware ni de calidad.
- Dependencia del contrato de editor: los editores sin soporte de `editor-context-v2` rechazan estos paquetes; para ellos debe usarse la etiqueta `v0.1.0-preview`.
- Riesgo de alucinacion y errores de campo: el modelo solo sugiere texto y nunca ejecuta nada; deben validarse los nombres de campo antes de ejecutar cualquier sugerencia.
- Diferencias por cuantizacion: los builds cuantizados y convertidos pueden diferir de los pesos bf16; conviene medir sobre prompts propios antes de confiar en una variante concreta.
- Diferencias a nivel de token crecientes en prompts largos, segun la evaluacion interna.
- Integracion EOS en GenAI 0.15.2: EOS puede finalizar la generacion sin anadir un token; el IDE debe consumir un token solo cuando `GetSequence(0)` crece tras `GenerateNextToken`, ya que comprobar solo `IsDone()` puede descartar un token valido.
- Seleccion de GPU en DirectML: en equipos con GPU integrada y discreta, `device_id` no cambio el adaptador en las pruebas; es necesario configurar la preferencia grafica del proceso en "Alto rendimiento".
- Latencia de DirectML no medida para esta version.
- Idiomas limitados a ingles y portugues.
- Evaluacion interna sobre datos sinteticos, sin benchmarks publicos estandar.
- Aviso de modificacion: derivado de Qwen2.5-Coder-1.5B, sin endoso del equipo Qwen ni de Alibaba Cloud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Small-ONNX
- Modelo base safetensors: https://huggingface.co/esilva/KapiCoder-Stream-Mongo
- Etiqueta `v0.3.0-preview` (solo CPU): https://huggingface.co/esilva/KapiCoder-Stream-Mongo-ONNX/tree/v0.3.0-preview
- Etiqueta `v0.2.0-preview` (v4, con DirectML): https://huggingface.co/esilva/KapiCoder-Stream-Mongo-ONNX/tree/v0.2.0-preview
- Etiqueta `v0.1.0-preview` (v3, `editor-context-v1`): https://huggingface.co/esilva/KapiCoder-Stream-Mongo-ONNX/tree/v0.1.0-preview
- Paper de Qwen2.5-Coder: https://arxiv.org/abs/2409.12186
