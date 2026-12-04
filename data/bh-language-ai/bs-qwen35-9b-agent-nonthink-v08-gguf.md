# BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf

## Resumen

LUMI-9B v08 es un modelo de lenguaje de 8.950 millones de parametros derivado de Qwen/Qwen3.5-9B, ajustado por BH-Language-AI para bosnio, croata y serbio (bs/hr/sr) manteniendo capacidades en ingles. Se distribuye como conversion GGUF en bf16 del checkpoint fusionado (18,8 GB), generada con `convert_hf_to_gguf.py` de llama.cpp bajo la arquitectura `LLM_ARCH_QWEN35`. La variante "nonthink" indica que el ajuste se ha realizado sin modo de razonamiento explicito, priorizando respuestas directas y llamadas a herramientas.

El modelo esta especializado en comportamiento agentico: tool calling mediante un dialecto XML propio, instrucciones de sistema con definicion de herramientas y conversacion multi-turno. Su interes practico esta en cubrir lenguas del espacio bosnio-croata-serbio, donde la mayoria de modelos abiertos de 9B rinden por debajo del ingles, con una licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

La relevancia actual viene de su perfil de rendimiento: supera a su modelo base en el benchmark propio de bosnio (79,1 % frente a 74,4 %) y en el banco de herramientas (98,6 % frente a 97,2 %), aunque retrocede en IFEval y en GSM8K estricto respecto a la version v06. Es, por tanto, un modelo de proposito especifico para agentes en lenguas del sur de Eslavia, no un sustituto generalista de su base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, `LLM_ARCH_QWEN35` en llama.cpp) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 publicado; cuantizacion local con `llama-quantize` (p. ej. Q8_0) |
| Idiomas soportados | bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (bf16, ~17,9 GB); checkpoint original en safetensors (18,8 GB bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only denso de 8,95B parametros, y se ha ajustado mediante fine-tuning sobre el checkpoint `shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking`. El resultado es un adaptador fusionado (merged) que se convierte posteriormente a GGUF. La variante "nonthink" elimina el modo de razonamiento extendido, de modo que el modelo responde de forma directa; esto reduce la latencia y simplifica el parseo de salidas en pipelines agenticos.

El ajuste se orienta a tres ejes: competencia en bosnio/croata/serbio, seguimiento de instrucciones y tool calling. Para lo ultimo, el autor ha entrenado al modelo en un dialecto XML concreto, `<tool_call>{"name": "ALAT", "arguments": {...}}</tool_call>`, donde las herramientas se declaran en el prompt de sistema. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto conversacional multi-turno en bosnio, croata, serbio e ingles.
- Tool calling / function calling mediante dialecto XML propio, con herramientas declaradas en el system prompt.
- Comportamiento agentico de un solo paso y multi-paso, orientado a tareas con herramientas externas.
- Seguimiento de instrucciones (IFEval p-strict 0,730 en la version publicada).
- Razonamiento matematico basico y aritmetica (GSM8K estricto 0,845), con limitaciones documentadas en operaciones monetarias.
- Capacidad multilingue limitada a las cuatro lenguas declaradas; no se documenta soporte de vision, audio ni otros modos.
- No dispone de modo de razonamiento explicito (variante nonthink); no se emplean etiquetas think en la generacion.

## Casos de uso

- Atencion al cliente en bosnio, croata y serbio: el modelo gestiona conversaciones multi-turno en las tres lenguas con un rendimiento en su benchmark interno de bosnio del 79,1 %, superior al base, lo que lo hace adecuado para asistentes de primer nivel en mercados regionales.
- Agentes con herramientas en produccion: el 98,6 % en el banco de herramientas de 72 casos permite integrarlo en flujos donde el modelo debe invocar APIs (consultas de estado, reservas, busquedas) mediante el formato XML entrenado.
- Automatizacion de back-office con calculo de impuestos: el autor documenta el caso de calculo de IVA (PDV) sobre importes en marcos bosnios (KM); es usable si se anade una capa determinista para la aritmetica monetaria, tal como advierte la model card.
- Asistente de documentacion tecnica bilingue: la combinacion de 96,7 % en el golden set de ingles y buen rendimiento en bosnio permite redactar y traducir documentacion entre ingles y lenguas del espacio BCS.
- Clasificacion y extraccion de informacion en corpus regionales: con contexto conversacional y seguimiento de instrucciones, sirve para estructurar textos legales o administrativos en bs/hr/sr hacia JSON.
- Despliegue local en estaciones de trabajo: al publicarse en GGUF bf16 y ser cuantizable a Q8_0, puede ejecutarse con llama.cpp u Ollama en hardware de gama alta sin GPU dedicada de datacenter.
- Evaluacion de agentes de computer-use: el ecosistema del autor publica el benchmark `cua` (ScreenSpot-Pro 85,71 %), util para validar pipelines de agentes de interfaz grafica junto a este modelo.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | v08 | v06 | Qwen3.5-9B base |
|---|---|---|---|
| BS golden (43) | 79,1 % | 72,1 % | 74,4 % |
| BS-Eval v1 (400) | 72,75 % | 72,0 % | 72,5 % |
| EN golden (30) | 96,7 % | 93,3 % | 96,7 % |
| Tool bench (72) | 98,6 % | 100,0 % | 97,2 % |
| GSM8K strict | 0,845 | 0,925 | 0,790 |
| IFEval p-strict | 0,730 | 0,795 | 0,830 |

El autor declara que cada cifra publicada va acompanada de un comando, un fichero o la etiqueta "card-reported", y que las no reproducibles figuran como retiradas en `cua/CLAIMS.md`.

## Requisitos de hardware

- VRAM estimada: ~18 GB para el fichero bf16 completo; ~9-10 GB para una cuantizacion Q8_0; ~5-6 GB para Q4_K_M (estimacion por tamano de pesos, no reportada por el autor).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs de 12-16 GB para cuantizaciones Q8_0/Q4.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 y en GPUs de 12 GB o mas con cuantizacion.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (via Modelfile), y servidores compatibles con endpoints (tag `endpoints_compatible`). No se menciona soporte verificado de vLLM o TGI para esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota del autor: la compilacion del cuantizador fallo en el entorno LUMI por cmake 4.4; funciona con cmake 3.x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| LUMI-9B v08 (este) | 8,95B | no disponible | Apache-2.0 | bs/hr/sr + agentes | GGUF y safetensors en HF |
| Qwen3.5-9B base | 8,95B | no disponible | Apache-2.0 | generalista multilingue | HF |
| bs-qwen35-9b-agent-nonthink-v06 | 8,95B | no disponible | Apache-2.0 | bs/hr/sr + agentes (version previa) | HF |
| shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking | 8,95B | no disponible | no disponible | bosnio, cuantizado Q8 | HF |

Frente a v06, v08 mejora en bosnio golden (79,1 % frente a 72,1 %) pero empeora en GSM8K (0,845 frente a 0,925) e IFEval (0,730 frente a 0,795), y baja en tool bench (98,6 % frente a 100 %). Frente al base, gana en bosnio y herramientas pero pierde en IFEval (0,730 frente a 0,830).

## Limitaciones y advertencias

- Razonamiento matematico e instrucciones mas debiles que v06 y que el modelo base: GSM8K e IFEval por debajo en ambas comparaciones.
- Aritmetica monetaria no fiable: el autor recomienda una capa determinista para calculos con importes (PDV, conversiones).
- Cobertura linguistica limitada a bs, hr, sr e en; no hay evidencia de rendimiento en otras lenguas.
- Riesgo de alucinacion inherente a modelos de 9B sin modo de razonamiento explicito; el formato "nonthink" reduce la auto-verificacion.
- Dependencia de un dialecto XML propietario para tool calling (`<tool_call>...</tool_call>`): requiere adaptar el parser del orquestador y declarar herramientas en el system prompt.
- Benchmarks propios (BS golden, BS-Eval, tool bench) no son estandares de la comunidad; las cifras son card-reported.
- No se documenta la longitud de contexto efectiva, lo que impide planificar cargas con documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero persisten las condiciones heredadas del modelo base Qwen3.5-9B.
- El repositorio pesa 27,4 GB y solo publica bf16; las cuantizaciones deben generarse localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-gguf
- Checkpoint fusionado: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08-merged
- Version sin GGUF: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
- Version anterior v06: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v06
- Modelo de partida: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark `cua` (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio `cua`: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas `gama-mandate` 1.0.58: https://doi.org/10.5281/zenodo.24732646
