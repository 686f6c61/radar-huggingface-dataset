# esilva/KapiCoder-Mongo-Nano-ONNX

## Resumen

KapiCoder-Mist-Mongo-ONNX es la conversion a formato ONNX del modelo KapiCoder-Mist-Mongo (version v4b, tag `v0.3.1-preview`), un modelo de lenguaje especializado en autocompletado de codigo MongoDB con soporte de fill-in-the-middle (FIM), desarrollado por el usuario esilva para el editor Kapibara Studio. Deriva de Qwen2.5-Coder-0.5B, sobre el que se ha realizado un fine-tuning especifico para sugerencias de codigo MongoDB dentro de un contrato de contexto de editor (`editor-context-v2`).

El modelo se distribuye en tres variantes ONNX autocontenidas para `onnxruntime-genai`: `cpu-int4`, `cpu-int8` y `dml-fp16` (DirectML para GPU en Windows). Su proposito es ofrecer autocompletado ligero y de baja latencia en el propio editor, con una ventana recomendada de 4.096 tokens y 64 tokens de salida. Es un candidato experimental en estado de preview publico, no cualificado para produccion, y su uso esta pensado para integrarse en el editor Kapibara Studio, que consume los metadatos `kapibarastudio-model.json` y `kapicoder_manifest.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`model.type=qwen2` en onnxruntime-genai), derivado de Qwen2.5-Coder-0.5B |
| Parametros totales | 0.5B (heredados del modelo base Qwen2.5-Coder-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (`search.max_length` en `genai_config.json`); ventana recomendada de 4.096 tokens y 64 tokens de salida segun el contrato `editor-context-v2` |
| Tipos de cuantizacion | INT4 (`cpu-int4`), INT8 (`cpu-int8`), FP16 (`dml-fp16`); pesos bf16 en el repositorio safetensors base |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache License 2.0 |
| Formato de pesos | ONNX (`model.onnx` y `model.onnx.data` cuando los pesos son externos), mas `genai_config.json`, tokenizer y manifiestos JSON |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, con 0.5B de parametros, base Qwen2.5-Coder-0.5B (revision `8123ea2e9354afb7ffcc6c8641d1b2f5ecf18301`). Sobre esos pesos se realizo un fine-tuning para autocompletado fill-in-the-middle de codigo MongoDB, segun indica el aviso de modificacion del autor. Los pesos finales en bf16 residen en el repositorio `esilva/KapiCoder-Mist-Mongo`; este repositorio contiene unicamente las conversiones a ONNX.

La conversion se realizo con `onnxruntime-genai` 0.15.2 a partir de los pesos safetensors del repositorio principal. Cada variante es una carpeta autocontenida con `model.onnx`, `genai_config.json`, ficheros del tokenizer, `kapibarastudio-model.json` (esquema `kapilab-kapi-model-v1`), `kapicoder_manifest.json` (SHA-256 de cada fichero) y `export_manifest.json`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card menciona datos sinteticos en la evaluacion interna y un fichero `REPLAY_ATTRIBUTION.md` en el repositorio principal para la atribucion de datos.

## Capacidades

- Autocompletado de codigo MongoDB con formato fill-in-the-middle (FIM), orientado a sugerencias dentro de un editor.
- Generacion de texto en ingles y portugues.
- Funcionamiento bajo el contrato de contexto `editor-context-v2`, que define la ventana recomendada (4.096 tokens), la salida (64 tokens) y la regla de cierre interno de salida.
- Integracion con la aplicacion Kapibara Studio mediante metadatos `kapibarastudio-model.json` y `kapicoder_manifest.json`.
- Ejecucion en CPU (variantes INT4 e INT8) y en GPU via DirectML en Windows (variante FP16).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en el editor Kapibara Studio: el modelo consume el contexto del editor segun el contrato `editor-context-v2` y sugiere texto de codigo MongoDB en ventanas de hasta 4.096 tokens con salidas de 64 tokens, lo que encaja con la latencia esperada de un autocompletado en linea.
- Asistencia de escritura de consultas MongoDB en IDE: con soporte FIM, el modelo puede completar consultas, pipelines de agregacion o filtros a partir del prefijo y sufijo del cursor.
- Despliegue en equipos sin GPU: las variantes `cpu-int4` y `cpu-int8` permiten ejecutar el modelo con `onnxruntime-genai` en CPU, adecuado para portatiles o entornos de desarrollo sin acelerador dedicado.
- Aceleracion en GPU de consumo en Windows: la variante `dml-fp16` usa DirectML y fue validada en una AMD Radeon RX 7800 XT (16 GB) bajo Windows 11, lo que permite integrarla en estaciones de trabajo con GPU discreta.
- Generacion de datos sinteticos de codigo MongoDB: el modelo puede emplearse para producir ejemplos de consultas y completar datasets de entrenamiento o evaluacion en dominios de bases de datos documentales.
- Evaluacion de paridad de cuantizacion: los manifiestos y la suite de 420 casos cursor-in-call permiten comparar el comportamiento de las variantes INT4, INT8 y FP16 frente a los pesos bf16 en pipelines de validacion internos.
- Integracion en herramientas de autocompletado propias: al ser un paquete ONNX autocontenido con `genai_config.json`, puede embeberse en aplicaciones que usen `onnxruntime-genai` sin depender del ecosistema Python de transformers.

## Benchmarks y rendimiento

Paridad medida frente a los pesos bf16 en 420 casos de la suite cursor-in-call con el prompt `editor-context-v2` (300 cortos y 120 largos de hasta 8k tokens), decodificacion greedy y 64 tokens:

| Carpeta | Build | Tokens greedy identicos a bf16 | Sufijo consistente bf16 / ONNX | Campo fundamentado bf16 / ONNX |
|---|---|---:|---|---|
| `cpu-int4/` | INT4, CPU (`cpu` provider) | 63.3% | 94.5% / 94.3% | 86.9% / 86.7% |
| `cpu-int8/` | INT8, CPU | 88.6% | 94.5% / 94.8% | 86.9% / 87.3% |
| `dml-fp16/` | FP16, DirectML (`dml` provider) | 90.5% | 94.5% / 94.5% | 86.9% / 86.9% |

Segun el autor, ninguna de las diferencias en estas metricas fue estadisticamente significativa (McNemar emparejado), y las diferencias a nivel de token crecen en prompts largos. La evaluacion es interna y sobre datos sinteticos. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0.5B de parametros, la variante FP16 ocupa del orden de 1 GB de pesos y las variantes INT8/INT4 bastante menos, aunque el autor no publica cifras.
- GPU recomendadas: la variante `dml-fp16` fue validada unicamente en una AMD Radeon RX 7800 XT (16 GB) bajo Windows 11; no se documentan pruebas en NVIDIA ni en otras GPU.
- GPU de consumo: si, el modelo cabe en GPU de consumo; la validacion se limita a la RX 7800 XT mencionada.
- Opciones de despliegue: `onnxruntime-genai` 0.15.2 con proveedor `cpu` (variantes INT4 e INT8) o proveedor `dml` (variante FP16). No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se midieron para esta release; el autor indica que la latencia depende del host y que la latencia de DirectML no se midio.
- Nota de DirectML: en equipos con GPU integrada y discreta, `device_id` no cambio el adaptador en las pruebas del autor; es la preferencia grafica del proceso anfitrion en Windows la que determina el adaptador, por lo que hay que fijarla en "Alto rendimiento".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mist-Mongo-ONNX | 0.5B | 8.192 (recomendado 4.096) | Autocompletado MongoDB FIM, ONNX | Apache-2.0 | Hugging Face, preview experimental |
| Qwen2.5-Coder-0.5B | 0.5B | No disponible en la informacion | Codigo general, base del modelo | Apache-2.0 | Hugging Face, ampliamente disponible |
| KapiCoder-Mist-Mongo (safetensors) | 0.5B | No disponible en la informacion | Autocompletado MongoDB FIM, bf16 | Apache-2.0 | Hugging Face, preview experimental |

La comparativa se limita al modelo base y al repositorio safetensors del que deriva; no se dispone de datos de otros modelos especializados en autocompletado MongoDB en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: preview publico no cualificado; el autor advierte que la version comercial no implica cualificacion de hardware ni de calidad.
- Las builds cuantizadas y convertidas pueden diferir de los pesos bf16; hay que medir sobre prompts propios antes de confiar en una variante.
- La variante INT4 muestra solo un 63.3% de tokens greedy identicos a bf16, con diferencias que crecen en prompts largos.
- Requisito de integracion EOS en GenAI 0.15.2: EOS puede finalizar la generacion sin anadir token; el IDE solo debe consumir un token cuando `GetSequence(0)` crece tras `GenerateNextToken`, no basta con comprobar `IsDone()`.
- Los editores sin soporte de `editor-context-v2` rechazan estos paquetes; para ellos hay que usar la tag `v0.1.0-preview`.
- El modelo solo sugiere texto y nunca ejecuta nada; hay que validar los nombres de campo antes de ejecutar una sugerencia.
- Riesgo de alucinacion en nombres de campos, operadores o sintaxis MongoDB no presentes en el contexto; no se documentan sesgos especificos.
- Soporte linguistico limitado a ingles y portugues; no se documenta comportamiento en castellano.
- En DirectML, la seleccion de GPU depende de la preferencia grafica del proceso en Windows y puede ejecutarse en la GPU integrada si no se configura.
- La licencia Apache-2.0 permite uso comercial, pero el aviso de modificacion indica que el modelo deriva de Qwen2.5-Coder-0.5B y no esta respaldado por Alibaba Cloud ni por el equipo Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esilva/KapiCoder-Mist-Mongo-ONNX
- Repositorio base (safetensors): https://huggingface.co/esilva/KapiCoder-Mist-Mongo
- Tag v0.3.0-preview (solo CPU): https://huggingface.co/esilva/KapiCoder-Mist-Mongo-ONNX/tree/v0.3.0-preview
- Tag v0.2.0-preview (v4 con DirectML): https://huggingface.co/esilva/KapiCoder-Mist-Mongo-ONNX/tree/v0.2.0-preview
- Tag v0.1.0-preview (v3, `editor-context-v1`): https://huggingface.co/esilva/KapiCoder-Mist-Mongo-ONNX/tree/v0.1.0-preview
- Paper de Qwen2.5-Coder: arXiv:2409.12186 (Hui et al.)
- Modelo base Qwen2.5-Coder-0.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B (revision `8123ea2e9354afb7ffcc6c8641d1b2f5ecf18301`)
