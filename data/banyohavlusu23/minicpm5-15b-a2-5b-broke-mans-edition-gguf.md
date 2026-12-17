# banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-GGUF

## Resumen

MiniCPM5-15B-A2.5B Broke-Man's Edition es una cuantizacion GGUF de tipo "community" del modelo base openbmb/MiniCPM5-15B-A2.5B, un transformer MoE de 15B parametros totales con 2,5B parametros activos por token. El autor, banyohavlusu23, aplica poda de expertos (expert pruning) mediante la tecnica REAP sobre las 160 rutas de expertos por capa del modelo original, reduciendo el numero de expertos a 128 (variante 6GB) o 96 (variante 5GB), y posteriormente "sana" (heal) el router y los expertos restantes para reajustar las salidas a las del modelo BF16 completo.

El objetivo es doble: por un lado, hacer viable la inferencia en equipos con 6-8 GB de RAM o VRAM (portatiles, Apple Silicon, moviles, GPUs de gama media) sin recurrir a cuantizaciones de 2 bits que degradan gravemente el razonamiento y el tool calling; por otro, mantener intactas las capacidades nativas de razonamiento (modo thinking) y llamada a herramientas del modelo base. Segun la model card, la variante de 6GB supera a un IQ2_M de 160 expertos del mismo tamano en tareas de codigo y razonamiento (24/32 frente a 19/32 en una evaluacion emparejada).

La relevancia actual radica en que ofrece una alternativa practica para desplegar un MoE de razonamiento en hardware de consumo, con licencia Apache 2.0 y compatibilidad directa con llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con poda de expertos REAP |
| Parametros totales | 9.563.197.984 (metadatos del Hub; el modelo base se denomina 15B-A2.5B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | 32K en la variante 5GB; 65K en la variante 6GB (segun model card) |
| Tipos de cuantizacion | IQ3_S para expertos, Q5_K-Q8_0 para atencion; matriz de importancia (imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 160 expertos enrutados por capa y 2,5B parametros activos por token. Esta edicion parte de ese modelo y aplica un proceso de poda de expertos guiado por REAP (Router-weighted Expert Activation Pruning) sobre cuatro dominios, eliminando los expertos menos relevantes por capa: se conservan 128 de 160 en la variante 6GB y 96 de 160 en la variante 5GB. Tras la poda, el autor reajusta ("heal") el router y los expertos supervivientes para aproximar las salidas de la capa completa de 160 expertos en BF16.

La cuantizacion resultante combina IQ3_S para los expertos con Q5_K-Q8_0 para las capas de atencion, usando una matriz de importancia (imatrix) construida con datos de codigo y etiquetas think. Segun la model card, un ablation controlado con 160 expertos sin podar y la misma imatrix (5,97 GB) obtuvo 12/20 en el conjunto de desarrollo, frente a 16/20 de la variante podada de 128 expertos (5,84 GB), lo que sugiere que la poda aporta la mejora principal. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo thinking nativo (etiquetas think) y campo `reasoning_content` en la plantilla de chat del modelo base.
- Generacion de codigo y tareas de programacion.
- Tool calling / function calling con el formato OpenAI `tools` / `tool_calls`, verificado en `llama-server` con la plantilla de chat sin modificar.
- Razonamiento multi-paso y uso en flujos agenticos.
- Capacidad multilingue limitada: la model card solo declara ingles.
- No se mencionan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistente de codigo en portatiles de 8 GB: la variante 6GB (5,84 GB) cabe en 7,23 GiB con contexto de 65K, permitiendo autocompletado, explicacion de codigo y refactorizacion local sin GPU dedicada de gama alta.
- Agente con tool calling en produccion ligera: el modelo conserva el formato OpenAI de llamadas a herramientas y el modo thinking, por lo que puede integrarse en pipelines que invocan APIs externas desde un servidor con 6-8 GB de RAM.
- Despliegue en moviles y Apple Silicon: con 2,5B parametros activos por token y cuantizacion IQ3_S, ambas variantes funcionan en builds de llama.cpp para movil y memoria unificada, habilitando asistentes offline.
- Razonamiento en entornos con RAM restringida: la variante 5GB (4,67 GB) ocupa 5,23 GiB a 32K de contexto, adecuada para contenedores o VMs con 6 GB de memoria total.
- Evaluacion comparativa de tecnicas de poda: el repositorio documenta un ablation con y sin poda y comparaciones con IQ2_M de 160 expertos, util como referencia para investigacion sobre compresion de MoE.
- Servidor local compatible con OpenAI: mediante `llama-server --jinja` se expone una API compatible con clientes que esperan `tools` y `reasoning_content`, sin adaptadores adicionales.
- Prototipado de agentes multi-paso en CPU: al activar solo 2,5B parametros por token, el modelo mantiene velocidades de generacion aceptables (96,5-96,8 tok/s medidos en RTX 4060 Laptop) y puede ejecutarse tambien en CPU.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y se refieren a evaluaciones propias sobre tareas de desarrollo y un conjunto sellado (sealed) de 12 tareas, no a benchmarks estandar como MMLU o HumanEval.

| Modelo / variante | Tamano | Expertos | Dev (20 tareas) | Sealed (12 tareas) | Total (32) |
|---|---|---|---|---|---|
| Broke-Man's 6GB IQ3_S | 5,84 GB | 128 | 16/20 | 8/12 | 24/32 |
| bartowski IQ2_M (base) | 5,81 GB | 160 | 13/20 | 6/12 | 19/32 |
| Broke-Man's 5GB IQ3_S | 4,67 GB | 96 | no disponible | 8/12 | no disponible |
| mradermacher i1-IQ2_S | 4,58 GB | no disponible | no disponible | 0/12 | no disponible |
| Ablation U160-CT (sin poda) | 5,97 GB | 160 | 12/20 | no disponible | no disponible |

Segun la model card, la comparacion 6GB frente a IQ2_M arroja una ventaja emparejada de 5-0 (resuelve 5 tareas que IQ2_M falla y ninguna al reves; test de signos unilateral p ≈ 0,03). No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: variante 6GB, 6,32 GiB a 32K de contexto y 7,23 GiB a 65K; variante 5GB, 5,23 GiB a 32K y 6,13 GiB a 65K.
- GPU recomendadas: RTX 4060 Laptop (8 GB) es la plataforma de medida del autor; cabe en GPUs de 8 GB y, la variante 5GB, en GPUs de 6 GB.
- Consumer GPU: si, en tarjetas de 6-8 GB; tambien en CPU con RAM de sistema, Apple Silicon con memoria unificada y builds moviles de llama.cpp.
- Opciones de despliegue: llama.cpp (b12977 o superior recomendado), llama-server con `--jinja`, Ollama y LM Studio (etiquetados en el repositorio).
- Latencia y throughput: `tg128` de 96,5 tok/s (6GB) y 96,8 tok/s (5GB) medidos en RTX 4060 Laptop con `-ngl 99 -fa on`; no hay datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun fuente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Broke-Man's 6GB IQ3_S | 15B-A2.5B (128 expertos) | 65K | 24/32 en suite propia | Apache 2.0 | GGUF en HF |
| bartowski IQ2_M (base MiniCPM5-15B-A2.5B) | 15B-A2.5B (160 expertos) | no disponible | 19/32 en suite propia | Apache 2.0 | GGUF en HF |
| mradermacher i1-IQ2_S | 15B-A2.5B | no disponible | 0/12 en sealed | Apache 2.0 | GGUF en HF |
| Broke-Man's 5GB IQ3_S | 15B-A2.5B (96 expertos) | 32K | 8/12 en sealed | Apache 2.0 | GGUF en HF |

La comparativa se limita a cuantizaciones del mismo modelo base; no se dispone de datos frente a otros MoE de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta documentado.
- La poda de expertos y el proceso de "heal" son aproximaciones: pueden introducir degradaciones no medidas en tareas fuera del conjunto de evaluacion del autor (20 tareas de desarrollo y 12 selladas).
- Los benchmarks son propios del autor, con conjuntos pequenos y no estandarizados; no sustituyen a MMLU, HumanEval o GSM8K.
- Riesgo de alucinacion propio de modelos de 2,5B parametros activos, especialmente en contextos largos (65K) donde la atencion cuantizada a Q5_K-Q8_0 puede perder precision.
- La variante 5GB reduce el contexto maximo a 32K y elimina 64 expertos adicionales, con impacto no cuantificado en calidad.
- Aunque la licencia es Apache 2.0, el autor no ofrece garantias sobre el modelo podado; para produccion conviene validar en el dominio concreto.
- Requiere llama.cpp b12977 o superior para el soporte completo de `--jinja` y `reasoning_content`; versiones antiguas pueden romper el tool calling.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Colecciones del autor: https://huggingface.co/banyohavlusu23/collections
- Coleccion Coder Models: https://huggingface.co/collections/banyohavlusu23/coder-models-6b1f26847b76066ab7e6f5fa
- Coleccion Agents & Tool Callers: https://huggingface.co/collections/banyohavlusu23/agents-and-tool-callers-6b1f2686d5c4f52b0256b6cc
- Coleccion Qwen4 Frontier Distills: https://huggingface.co/collections/banyohavlusu23/qwen4-35b-a3b-frontier-distills-6b1f26816175265f257bf82c
- Archivo 6GB IQ3_S: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-GGUF/blob/main/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-6GB-IQ3_S.gguf
- Archivo 5GB IQ3_S: https://huggingface.co/banyohavlusu23/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-GGUF/blob/main/MiniCPM5-15B-A2.5B-Broke-Mans-Edition-5GB-IQ3_S.gguf
