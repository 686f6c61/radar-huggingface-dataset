# ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF

## Resumen

AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF es una cuantizacion en formato GGUF del modelo instructivo de 9.031.693.312 parametros AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16, publicada por el usuario ggufvault. El modelo original desciende de BILGEM-AI/Bilge-9B-base y emplea la arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 40.960 tokens. Esta version incluye una unica cuantizacion estatica K-quant Q4_K_M de 5,97 GB.

El repositorio resuelve el problema del despliegue local: convierte los pesos BF16 originales en un unico archivo GGUF listo para llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI, con la plantilla de chat ChatML embebida en el propio archivo. La cuantizacion Q4_K_M ronda los 4,85 bits por peso y declara un requisito minimo de unos 7,3 GB de RAM o VRAM, lo que permite ejecutar un modelo de 9.000 millones de parametros en GPU de consumo.

Su relevancia es acotada: se trata de un modelo con soporte linguistico declarado unicamente en turco (`tr`), licencia `other` no detallada y zero descargas en el momento de la consulta. Es util para experimentacion en turco y para validar el flujo K-quant de llama.cpp, no como sustituto generalista de modelos mas grandes y multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, familia Qwen3) |
| Parametros totales | 9.031.693.312 (9,03B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q4_K_M estatico K-quant via llama.cpp; el README menciona la familia Q8_0 / Q6_K / Q5_K_M / Q4_K_M, pero solo Q4_K_M esta publicado como archivo |
| Idiomas soportados | turco (`tr`) |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | GGUF (unico archivo de 5,97 GB); plantilla de chat ChatML embebida en `tokenizer.chat_template` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer decoder-only de atencion causal con 9,03B parametros densos, sin mezcla de expertos. El contexto maximo documentado es de 40.960 tokens. No se dispone de informacion sobre capas, dimension del estado oculto, cabezas de atencion, tipo de atencion (por ejemplo, grouped-query attention) ni vocabulario.

No hay datos publicados en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del corpus, la fase que convierte a Bilge-9B-base en instructiva (RLHF, DPO, SFT), ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El modelo base del que procede es BILGEM-AI/Bilge-9B-base. La version aqui documentada es una conversion estatica a Q4_K_M realizada con llama.cpp, con la plantilla ChatML copiada del modelo BF16 original (473 caracteres, tokens de parada `<|im_start|>` e `<|im_end|>`) y un test de humo de inferencia verificado con los parametros `-ngl 0 -fa auto -c 4096 --jinja`.

## Capacidades

- Generacion de texto conversacional en turco mediante formato ChatML (`system`, `user`, `assistant`).
- Instrucciones y respuesta conversacional, segun su denominacion Instruct.
- Soporte de tool calling / function calling con bloques `<tools>` y `<tool_call>` en el prompt, segun la plantilla documentada.
- Capacidad de razonamiento en varios pasos y encadenamiento de herramientas derivada del soporte de tool calling.
- Capacidades multilingues limitadas al turco segun el campo `language: tr` de la model card.
- No se documentan capacidades de vision, audio, generacion de codigo especifica ni modo de razonamiento explicito.

## Casos de uso

- **Asistente conversacional en turco sobre infraestructura local:** el modelo puede gestionar conversaciones multi-turno hasta 40.960 tokens de contexto en llama.cpp u Ollama, sin depender de APIs externas, algo adecuado para entornos con requisitos de soberania de datos.
- **Automatizacion de agentes con function calling:** la plantilla documenta bloques `<tools>` y `<tool_call>`, por lo que puede integrarse en pipelines de agentes que invoquen APIs mediante JSON de argumentos.
- **Prototipado de asistentes en entornos con RAM limitada:** con 5,97 GB de archivo y ~7,3 GB de requisito, cabe en equipos con 8-16 GB de RAM y en GPU de consumo cuantizadas a Q4_K_M, lo que lo hace adecuado para desarrollo local.
- **Evaluacion de cuantizaciones K-quant:** sirve como caso de prueba para medir la degradacion de calidad entre los pesos BF16 del modelo base y el Q4_K_M publicado, comparando con el benchmark referenciado (69,55 instruct / 59,29 base).
- **Despliegue en LM Studio, Jan u Open WebUI:** al ser un GGUF con plantilla embebida y tokens de parada ChatML, se carga directamente como servidor compatible con OpenAI en llama-server (`--port 8080 --jinja`).
- **Generacion de contenido en turco con contexto largo:** documentos de hasta 40K tokens (informes, hilos de conversacion extensos) pueden procesarse en una sola pasada para extraccion o reformulacion.
- **Despliegue en contenedores/Kubernetes con offline inference:** el unico archivo GGUF simplifica el empaquetado y versionado respecto a un modelo de pesos shardeados en safetensors.

## Benchmarks y rendimiento

El README incluye una imagen de benchmarks del modelo base con los valores Instruct 69,55 y Base 59,29, sin indicar la metrica ni el conjunto de evaluacion. Los resultados detallados no estan disponibles.

| Modelo | Instruct | Base | Metrica |
|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-BF16 | 69,55 | 59,29 | no disponible (figura de benchmark del modelo base) |
| AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF Q4_K_M | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada:** Q4_K_M de 5,97 GB requiere ~7,3 GB de memoria (declarado en la tabla del README), por lo que cabe en GPU de 8 GB y superiores (RTX 3060 8GB, RTX 4060 Ti 8GB, RTX 3070), y en CPU con 8-16 GB de RAM.
- **GPU recomendadas:** RTX 4090, A100, H100 para mayor throughput, o GPUs consumer de 8 GB en adelante para inferencia funcional.
- **Opciones de despliegue:** llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI. Se verifico un smoke test con `-ngl 0 -fa auto -c 4096 --jinja`.
- **Contexto y memoria:** con `-c 32768` (según ejemplo del README) el KV cache crece proporcionalmente; con `-c 4096` el requisito base (~7,3 GB) es realista en 8 GB.
- **Latencia y throughput:** no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF | 9,03B | 40.960 | 69,55 Instruct / 59,29 Base (metrica no especificada) | other | Hugging Face, GGUF |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | no disponible | no disponible | Hugging Face |
| AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16 | 9,03B | 40.960 | 69,55 Instruct / 59,29 Base | other | Hugging Face, BF16 |
| Otros modelos comparables en turco (p.ej. Qwen3 8B/14B base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idioma:** el campo `language` declara solo `tr`; no se garantiza calidad en castellano, ingles ni otros idiomas.
- **Licencia ambigua:** licencia `other` sin texto de terminos en la model card; no queda claro el uso comercial ni las obligaciones de atribucion.
- **Riesgo de alucinacion:** no hay evaluacion de factualidad publicada; las metricas (69,55) no identifican metrica ni dataset, lo que impide validar robustez.
- **Cuantizacion unica:** solo Q4_K_M en formato estatico; no hay variantes Q8_0, Q6_K o Q5_K_M pese a la mencion en la cabecera del README.
- **Repositorio sin traccion:** zero descargas y zero likes al momento de la consulta, por lo que no hay evidencia de uso comunitario ni de estabilidad.
- **Contexto largo no verificado:** aunque el contexto maximo es 40.960, el smoke test del autor se hizo con `-c 4096`; el comportamiento en 40K no esta documentado.
- **Dependencia de tool calling:** el formato de function calling esta documentado en la plantilla pero no se han publicado evaluaciones de fiabilidad en encadenamiento de herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF
- Modelo base: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16
- Modelo upstream: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Archivo Q4_K_M: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF/blob/main/AlicanKiraz0-Bilge-9B-Instruct-BF16-Q4_K_M.gguf
- Descarga directa: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF/resolve/main/AlicanKiraz0-Bilge-9B-Instruct-BF16-Q4_K_M.gguf
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmark del modelo base: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16/resolve/main/benchmark.png
