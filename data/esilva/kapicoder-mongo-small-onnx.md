# esilva/KapiCoder-Mongo-Small-ONNX

## Resumen

KapiCoder-Mongo-Small-ONNX es la distribución en formato ONNX del modelo KapiCoder-Mongo-Small, un ajuste fino de Qwen2.5-Coder-1.5B especializado en autocompletado de código MongoDB mediante la técnica fill-in-the-middle (FIM). Lo desarrolla el usuario esilva y está pensado para integrarse en el editor Kapibara Studio, con un contrato de contexto de editor propio (`editor-context-v2`) que define la ventana recomendada de 8.192 tokens y una salida de 128 tokens.

El modelo tiene 1.500 millones de parámetros y se distribuye como paquetes autocontenidos para `onnxruntime-genai`, con dos variantes: una build de CPU cuantizada a INT8 (`cpu-int8/`) y una build DirectML en FP16 (`dml-fp16/`). El estado declarado por el autor es PREVIEW / experimental y no cualificado para producción, y la build DirectML solo se validó en una AMD Radeon RX 7800 XT (16 GB) bajo Windows 11.

La relevancia de esta ficha radica en que ejemplifica el patrón actual de modelos pequeños y especializados para autocompletado en IDE, con un contrato de contexto explícito y métricas de paridad frente a los pesos bf16 originales. No es un modelo de propósito general: está afinado para sugerir código y campos de MongoDB, y el propio autor advierte de que solo sugiere texto y nunca ejecuta nada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, `model.type=qwen2` en onnxruntime-genai) |
| Parametros totales | 1.5B (heredados de Qwen2.5-Coder-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (`search.max_length` en `genai_config.json`; ventana recomendada 8.192, salida 128) |
| Tipos de cuantizacion | INT8 (build `cpu-int8`), FP16 (build `dml-fp16`); pesos bf16 en el repo base |
| Idiomas soportados | en, pt |
| Licencia | Apache-2.0 (con aviso de modificación; ver `NOTICE.md`) |
| Formato de pesos | ONNX (`model.onnx`, con `model.onnx.data` cuando los pesos son externos) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B (revisión `df3ce67c0e24480f20468b6ef2894622d69eb73b`), un transformer decoder-only de la familia Qwen2. Esilva lo ajustó para autocompletado fill-in-the-middle sobre MongoDB y después lo convirtió a ONNX con `onnxruntime-genai` 0.15.2, generando builds de CPU (INT8) y DirectML (FP16). El autor indica que el entrenamiento empleó datos sintéticos, aunque no se detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica destacable no está en la arquitectura, sino en el contrato de contexto `editor-context-v2` y en el empaquetado: cada carpeta incluye `model.onnx`, `genai_config.json`, tokenizador, `kapibarastudio-model.json` (esquema `kapilab-kapi-model-v1`), `kapicoder_manifest.json` con SHA-256 de cada fichero y `export_manifest.json` con las opciones de exportación. La paridad con los pesos bf16 se midió sobre 420 casos de la suite cursor-in-call (300 prompts cortos y 120 largos de hasta 8k tokens), en modo greedy y 64 tokens, con pruebas pareadas de McNemar sin diferencias estadísticamente significativas en las métricas reportadas.

## Capacidades

- Autocompletado de código fill-in-the-middle (FIM) para el editor Kapibara Studio.
- Sugerencia de campos y fragmentos en contextos de MongoDB, con grounding sobre los campos disponibles.
- Generación de texto condicionada por un contrato de contexto de editor (`editor-context-v2`), con ventana de 8.192 tokens y salida de 128 tokens.
- Cumplimiento de una regla interna de cierre de salida ("inner-closer output rule") declarada en los metadatos.
- Soporte multilingüe limitado a inglés y portugués.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- El modelo solo sugiere texto; no ejecuta código ni consultas.

## Casos de uso

- Autocompletado en el IDE Kapibara Studio: el modelo consume el contrato `editor-context-v2` y devuelve sugerencias de hasta 128 tokens, encajando directamente en el flujo del editor sin adaptadores adicionales.
- Relleno de huecos en consultas MongoDB: dado un contexto con el cursor en medio de una llamada, el modelo completa el campo o fragmento restante con grounding sobre los nombres de campo disponibles.
- Asistencia de escritura de código en local sobre CPU: la build `cpu-int8` permite desplegar el autocompletado en equipos sin GPU dedicada mediante el proveedor `cpu` de onnxruntime-genai.
- Aceleración en GPU de consumo bajo Windows: la build `dml-fp16` está pensada para equipos con GPU discreta AMD o compatible con DirectML, validada en una RX 7800 XT de 16 GB.
- Integración en pipelines de edición con contexto largo: los 8.192 tokens de ventana permiten incluir varios ficheros o un bloque de código extenso como contexto de la sugerencia.
- Evaluación de paridad en migraciones de formato: los manifiestos con SHA-256 y el `export_manifest.json` facilitan auditar que la build ONNX corresponde a los pesos bf16 de origen antes de desplegarla.

## Benchmarks y rendimiento

Paridad con los pesos bf16 medida sobre 420 casos de la suite cursor-in-call con el prompt `editor-context-v2` (300 cortos, 120 largos de hasta 8k tokens), greedy, 64 tokens:

| Build | Tokens greedy idénticos a bf16 | Sufijo consistente bf16 / ONNX | Campo fundamentado bf16 / ONNX |
|---|---:|---|---|
| `cpu-int8/` | 83,1% | 94,5% / 94,5% | 93,0% / 93,0% |
| `dml-fp16/` | 86,0% | 94,5% / 94,5% | 93,0% / 93,0% |

Evaluación interna sobre datos sintéticos; el autor indica que ninguna diferencia en estas métricas resultó estadísticamente significativa (McNemar pareado) y que las diferencias a nivel de token crecen en prompts largos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La latencia de DirectML no se midió en esta release.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. La build `dml-fp16` se validó en una GPU con 16 GB; la build `cpu-int8` no requiere GPU.
- GPU recomendadas: AMD Radeon RX 7800 XT (16 GB) es la única validada para DirectML; no se documentan pruebas con A100, H100 ni RTX 4090.
- GPU de consumo: sí cabe en GPU de consumo con al menos 16 GB para la build FP16; la build INT8 está pensada para CPU.
- Despliegue: `onnxruntime-genai` 0.15.2 con proveedor `cpu` o `dml`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos paquetes.
- Latencia y throughput: no medidos para esta release; el autor señala que la latencia depende del host.
- Nota DirectML: en equipos con GPU integrada y discreta, `device_id` no cambió el adaptador en las pruebas; hay que fijar el proceso host en "Alto rendimiento" en las preferencias gráficas de Windows.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Small-ONNX | 1.5B | 8.192 | ONNX (INT8, FP16) | Apache-2.0 | Preview, no cualificado |
| Qwen2.5-Coder-1.5B | 1.5B | no disponible en esta ficha | safetensors, GGUF y otros | Apache-2.0 | Estable, propósito general |
| KapiCoder-Mongo-Small (repo base) | 1.5B | 8.192 (contrato `editor-context-v2`) | safetensors (bf16) | Apache-2.0 | Preview |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Estado PREVIEW / experimental y no cualificado para producción según el propio autor.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-Coder hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: el modelo puede sugerir nombres de campo o fragmentos inexistentes; el autor recomienda validar los nombres de campo antes de ejecutar cualquier sugerencia.
- Idiomas limitados a inglés y portugués; no se declara soporte de castellano.
- Restricción de integración: los editores sin `editor-context-v2` rechazan estos paquetes; para ellos hay que usar la etiqueta `v0.1.0-preview`.
- Requisito de integración EOS en GenAI 0.15.2: comprobar solo `IsDone()` tras generar puede descartar un token válido; hay que consumir el token cuando `GetSequence(0)` crece.
- Las builds cuantizadas y convertidas pueden diferir de los pesos bf16; hay que medir sobre los prompts propios antes de confiar en una build.
- La build DirectML no se validó fuera de Windows 11 ni de una RX 7800 XT; la selección de adaptador puede recaer en la GPU integrada si no se ajusta la preferencia gráfica del proceso.
- Licencia Apache-2.0 con aviso de modificación: no es un producto de Alibaba Cloud ni del equipo Qwen, y no está respaldado por ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Small-ONNX
- Repositorio base (safetensors): https://huggingface.co/esilva/KapiCoder-Mongo-Small
- Build solo CPU (tag `v0.3.0-preview`): https://huggingface.co/esilva/KapiCoder-Mongo-Small-ONNX/tree/v0.3.0-preview
- Build v4 con DirectML (tag `v0.2.0-preview`): https://huggingface.co/esilva/KapiCoder-Mongo-Small-ONNX/tree/v0.2.0-preview
- Build v3 `editor-context-v1` (tag `v0.1.0-preview`): https://huggingface.co/esilva/KapiCoder-Mongo-Small-ONNX/tree/v0.1.0-preview
- Paper de Qwen2.5-Coder (Hui et al.): https://arxiv.org/abs/2409.12186
