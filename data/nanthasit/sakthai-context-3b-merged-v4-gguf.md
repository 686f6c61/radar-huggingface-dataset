# Nanthasit/sakthai-context-3b-merged-v4-GGUF

## Resumen

SakThai Context 3B merged v4 (GGUF) es la version cuantizada en formato GGUF del modelo `Nanthasit/sakthai-context-3b-merged-v4`, un modelo de 3.085.938.688 parametros derivado de Qwen2.5-3B-Instruct y especializado en tool calling y function calling para flujos de agentes. Lo publica el desarrollador independiente Nanthasit (SakThai Model Family) y esta pensado para ejecutarse en local con llama.cpp, Ollama o llama-cpp-python, sin necesidad de GPU de datacenter.

El modelo se construye mediante un merge de `Nanthasit/sakthai-context-3b-tools-sft-v4`, un checkpoint afinado con SFT sobre Qwen2.5-3B-Instruct usando el dataset `Nanthasit/sakthai-cycle-suite-v1`. El repositorio GGUF contiene unicamente los pesos comprimidos; los pesos completos en safetensors, el tokenizer y los ficheros de evaluacion residen en el repositorio principal.

Su relevancia actual estriba en la combinacion de tamano reducido (3B), soporte nativo de tool calling y despliegue economico en CPU o GPU consumer mediante cuantizaciones Q4_K_M (1,93 GB) y Q8_0 (3,29 GB). El principal caveat es la licencia: Qwen Research License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de uso documentados (ventana nativa de Qwen2.5-3B-Instruct no indicada en la informacion disponible) |
| Tipos de cuantizacion | Q4_K_M (1,93 GB) y Q8_0 (3,29 GB) |
| Idiomas soportados | en |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | GGUF (pesos completos en safetensors en el repositorio base) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 3,09 mil millones de parametros, obtenido a partir de Qwen2.5-3B-Instruct y afinado mediate SFT en `Nanthasit/sakthai-context-3b-tools-sft-v4`. Posteriormente se realizo un merge que da lugar al checkpoint `sakthai-context-3b-merged-v4`, del que este repositorio ofrece las cuantizaciones GGUF generadas con llama.cpp.

El dataset de entrenamiento declarado es `Nanthasit/sakthai-cycle-suite-v1`, orientado a tool calling y function calling. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, formato chat con `--jinja` en llama.cpp).
- Tool calling y function calling, con plantillas compatibles con `create_chat_completion` en llama-cpp-python.
- Soporte para flujos de agentes y razonamiento multi-paso, segun las etiquetas del repositorio (agent, multi-step).
- Capacidad multilingue limitada al ingles (idioma declarado: en).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Agentes locales de automatizacion: el modelo puede ejecutar function calling en un bucle de acciones (por ejemplo, consultar una API del tiempo o una base de datos) gracias a su soporte de tool calling, con 4096 tokens de contexto y despliegue via Ollama.
- Asistentes de escritorio offline: al caber en 1,93 GB (Q4_K_M), puede empaquetarse con Ollama en portatiles sin GPU y responder a solicitudes de herramientas locales.
- Prototipado rapido de pipelines de agentes: su integracion con llama-cpp-python permite invocar `create_chat_completion` directamente desde Python para validar diseños de herramientas antes de escalar a modelos mayores.
- Servidores de desarrollo en CPU: `llama serve -hf ... -c 4096` levanta un endpoint compatible con OpenAI en maquinas sin aceleracion dedicada, util para entornos de pruebas.
- Automatizacion de tareas de escritorio con function calling: el modelo puede invocar funciones que manipulen ficheros o ejecuten comandos en scripts controlados por el desarrollador.
- Educacion y experimentacion con modelos pequenos: el tamano de 3B y las dos cuantizaciones permiten estudiar el comportamiento de tool calling en hardware modesto en entornos de investigacion (uso no comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del repositorio principal para datos de evaluacion, pero esos resultados no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB adicionales al tamano del fichero; Q4_K_M (1,93 GB) cabe en GPU con 4 GB de VRAM, Q8_0 (3,29 GB) requiere en torno a 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB (por ejemplo, RTX 3050, RTX 4060, GTX 1660) para Q4_K_M; para Q8_0, se recomienda al menos 6 GB (RTX 3060 en adelante). No se documentan requisitos para A100 o H100, innecesarios para este tamano.
- CPU: el autor indica explicitamente que Q4_K_M es la opcion para maquinas con poca memoria o solo CPU.
- Opciones de despliegue: llama.cpp (`llama serve -hf ...:Q4_K_M -c 4096`), llama-server (con `--jinja`), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF:Q4_K_M`) y llama-cpp-python (`Llama.from_pretrained`, `n_ctx=4096`, `n_gpu_layers=-1`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B merged v4 GGUF | 3,09B | 4096 (segun ejemplos de uso) | Tool calling / agentes | Qwen Research (no comercial) | Hugging Face, GGUF |
| Qwen2.5-3B-Instruct | 3,09B (aprox.) | no disponible en la informacion | Chat general | Qwen Research | Hugging Face |
| Qwen2.5-3B-Instruct-GGUF (oficial) | 3,09B (aprox.) | no disponible en la informacion | Chat general, cuantizado | Qwen Research | Hugging Face |

No se dispone de datos de terceros adicionales en la informacion proporcionada para comparar rendimiento numerico.

## Limitaciones y advertencias

- Licencia Qwen Research: uso no comercial unicamente; no apta para produccion comercial sin permiso de Qwen.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen2.5-3B-Instruct hereda los sesgos de su dataset de preentrenamiento y SFT.
- Riesgo de alucinacion: tipico de un modelo de 3B; no se documentan tasas especificas.
- Contexto limitado: los ejemplos de uso fijan `-c 4096`; no se confirma una ventana mayor.
- Idioma: solo ingles declarado; el nombre del repositorio (SakThai) sugiere posibles usos en tailandes, pero no hay soporte documentado.
- Robustez de tool calling: el afinado se hizo con un dataset propio no publicado en detalle; no hay evaluacion independiente del exito en la invocacion de herramientas.
- Uso en produccion: al tratarse de un merge experimental sin benchmarks publicados y con licencia research, no se recomienda para despliegues comerciales sin validacion adicional.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4-GGUF
- Repositorio base (pesos safetensors): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v4
- Checkpoint SFT previo: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v4
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Solicitud de licencia / coleccion: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
