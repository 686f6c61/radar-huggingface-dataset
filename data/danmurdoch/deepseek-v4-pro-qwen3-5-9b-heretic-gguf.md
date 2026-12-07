# DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-Heretic-GGUF es una cuantizacion GGUF experimental del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, un modelo multimodal de 9.197 millones de parametros (aproximadamente 9,2 mil millones) que combina nomenclatura de las familias DeepSeek y Qwen 3.5. Lo publica el usuario DanMurdoch en Hugging Face y su rasgo diferencial es que ha sido sometido a un proceso de "abliteration" mediante la herramienta Heretic con Arbitrary-Rank Ablation (ARA), que reduce sustancialmente el comportamiento de rechazo del modelo base.

El modelo conserva la arquitectura del original: 33 capas, una longitud de contexto de 262.144 tokens, soporte de vision mediante un encoder multimodal separado (mmproj) y Multi-Token Prediction (MTP) para decodificacion especulativa. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, con cuantizaciones que van desde BF16 (~18 GB) hasta Q4_K_M (~5,5 GB), lo que permite ejecutarlo en hardware de consumo.

Su relevancia actual radica en dos factores: por un lado, ofrece una ventana de contexto extremadamente larga (256K) en un tamano de 9B manejable localmente; por otro, la variante "heretic" esta pensada para experimentacion sin las restricciones de rechazo habituales, algo que interesa a investigadores que estudian alineamiento, robustez y comportamiento de modelos. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.5) con MTP y encoder de vision |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M; encoder de vision en F16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Capas | 33 |
| MTP / nextn | Si (nextn_predict_layers = 1) |
| Tamano del repo | 43,1 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 33 capas con identificadores internos de la familia Qwen 3.5 (`qwen35.block_count`, `qwen35.context_length`), lo que sugiere que el modelo base se construyo sobre la arquitectura de Qwen 3.5 y se le aplico algun tipo de destilacion o mezcla con senales de DeepSeek. Incorpora Multi-Token Prediction (MTP) con una capa de prediccion adicional (`nextn_predict_layers = 1`), lo que habilita decodificacion especulativa en llama.cpp y acelera la generacion. Dispone de un encoder de vision independiente distribuido como archivo `mmproj`, lo que confirma su naturaleza multimodal (image-text-to-text).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; la model card no los detalla. La innovacion tecnica principal de esta version es el proceso de abliteration: se aplico Heretic con Arbitrary-Rank Ablation (ARA) sobre las capas 10 a 23, con pesos de preservacion de comportamiento bueno de 0,1595, de direccion de comportamiento malo de 0,0016 y de sobrecorreccion relativa de 0,9949, con un vecindario de 2. El resultado reportado es una tasa de rechazo de 6 sobre 100 y una divergencia KL de 0,0421 respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto muy largas (hasta 262.144 tokens).
- Razonamiento explicito y modo de pensamiento (etiquetas think) heredado de la familia Qwen 3.5.
- Comprension de imagenes y texto combinados (image-text-to-text) mediante el encoder de vision mmproj.
- Generacion y razonamiento sobre codigo y matematicas, segun las capacidades del modelo base.
- Decodificacion especulativa mediante MTP, que acelera la inferencia en llama.cpp.
- Comportamiento de rechazo reducido: el modelo responde a peticiones que modelos convencionales rechazarian (tasa de rechazo reportada de 6/100).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin trocear la informacion.
- Investigacion sobre alineamiento y seguridad: la variante heretic permite estudiar como cambia el comportamiento del modelo al eliminar el rechazo, util para trabajos academicos sobre robustez y jailbreak.
- Asistentes conversacionales locales: al caber en GPU de consumo (Q4_K_M ~5,5 GB), se puede desplegar un chatbot privado con llama-server sin depender de la nube.
- Procesamiento de imagenes y texto: el encoder mmproj permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados combinados con instrucciones textuales.
- Generacion de codigo en entornos controlados: el modelo base esta orientado a codigo y razonamiento; con llama.cpp se puede integrar en editores o pipelines locales, aunque la ausencia de tool calling confirmado limita la automatizacion completa.
- Experimentacion con decodificacion especulativa: el soporte MTP permite a investigadores medir ganancias de throughput y evaluar estrategias de draft-model en llama.cpp.
- Prototipado de agentes con contexto largo: para tareas de recuperacion y sintesis sobre corpus extensos en local, sin restricciones de cuota de API.

## Benchmarks y rendimiento

| Modelo | Strict Avg | Prompt Strict | Inst Strict | Prompt Loose | Inst Loose |
|---|---|---|---|---|---|
| deepseek-v4-pro-qwen3.5-9b-heretic | 89,58% | 87,43% | 91,73% | 89,46% | 93,05% |

Los datos corresponden a la tarea IFEval (0-shot) reportados en la model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~18 GB; Q8_0 ~9,2 GB; Q6_K ~7,1 GB; Q4_K_M ~5,5 GB. El encoder de vision anade ~876 MB (F16) o ~596 MB (Q8_0).
- GPU recomendadas: A100 o H100 para BF16 y contextos maximos; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K; GPU de 8 GB o superior para Q4_K_M.
- Cabe en GPU de consumo: si, especialmente con Q4_K_M y Q6_K en tarjetas de 8-12 GB; el contexto completo de 262K requiere mucha memoria KV adicional.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama (importando el GGUF), y cualquier frontend compatible con llama.cpp. vLLM y TGI no soportan GGUF de forma nativa para este modelo.
- Latencia y throughput: no disponibles de forma medida; el soporte MTP con `--spec-type draft-mtp --spec-draft-n-max 4` esta pensado para mejorar el throughput en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-Heretic | ~9,2B | 262.144 | Apache-2.0 | GGUF | Multimodal, abliterated, MTP |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | ~9,2B | 262.144 | Apache-2.0 | safetensors/BF16 | Modelo base sin abliteration |
| Qwen 3.5 9B (referencia de familia) | ~9B | no disponible | Apache-2.0 | varios | Arquitectura de origen, sin datos de rechazo reducido |
| DeepSeek V4 Pro (familia) | no disponible | no disponible | no disponible | no disponible | Referencia nominal; sin specs confirmadas |

La comparativa con alternativas de la misma categoria es limitada porque no se dispone de datos publicados de rendimiento de los modelos comparables en la informacion proporcionada. La diferencia principal frente al modelo base es la reduccion de rechazo (6/100) y la disponibilidad en GGUF cuantizado.

## Limitaciones y advertencias

- La abliteration reduce el rechazo, pero puede degradar la coherencia y la calidad en tareas sensibles; la divergencia KL de 0,0421 indica un cambio medible respecto al original.
- Riesgo de alucinacion: como todo LLM, puede producir respuestas incorrectas con alta confianza; la model card lo advierte explicitamente.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia: Apache-2.0 heredada del modelo base, pero la herramienta Heretic es AGPL-3.0; revisar implicaciones si se redistribuye o modifica el pipeline.
- Uso comercial: permitido por Apache-2.0, pero el comportamiento sin filtros puede generar contenido inapropiado; la responsabilidad legal recae en el usuario.
- Contexto de 262K: aunque soportado, el uso practico completo requiere memoria KV considerable y puede degradar la calidad en los extremos de la ventana.
- Tool calling y agentes: no confirmados en la informacion disponible; verificar antes de usarlo en produccion.
- Modelo experimental: la model card lo califica como experimental y destinado a experimentacion y uso local.

## Enlaces

- Hugging Face: https://huggingface.co/DanMurdoch/deepseek-v4-pro-qwen3.5-9b-heretic-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Heretic: https://github.com/p-e-w/heretic
- Heretic project: https://heretic-project.org/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de decodificacion especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- LM Evaluation Harness (IFEval): https://github.com/EleutherAI/lm-evaluation-harness/blob/main/lm_eval/tasks/ifeval/README.md
- Bartowski (calibracion): https://huggingface.co/bartowski
- Paper de referencia citado en tags (arxiv:2311.07911): https://arxiv.org/abs/2311.07911
