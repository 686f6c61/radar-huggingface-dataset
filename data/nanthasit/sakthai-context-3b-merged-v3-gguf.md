# Nanthasit/sakthai-context-3b-merged-v3-GGUF

## Resumen

SakThai Context 3B merged v3 (GGUF) es la version cuantizada en formato GGUF de Nanthasit/sakthai-context-3b-merged-v3, un modelo de 3.085.938.688 parametros (~3B) construido sobre Qwen2.5-3B-Instruct y especializado en tool calling y function calling. Lo desarrolla el autor individual Nanthasit (Nanthasit Burankum, Cork, Irlanda) como parte de la coleccion SakThai Model Family, y se distribuye como repositorio hermano que contiene unicamente los ficheros comprimidos GGUF, mientras que los pesos completos en safetensors, el tokenizador y los ficheros de evaluacion residen en el repositorio principal.

El modelo resuelve el problema de disponer de un asistente de ~3B parametros con soporte nativo de llamadas a herramientas y flujo de agentes que pueda ejecutarse en CPU o en GPU de baja capacidad de memoria. Su relevancia actual radica en que las dos unicas cuantizaciones publicadas (Q4_K_M, 1,93 GB, y Q8_0, 3,29 GB) permiten desplegarlo en equipos consumer y en entornos de memoria limitada mediante llama.cpp, Ollama o llama-cpp-python, con endpoints compatibles y modo conversacional.

Se trata de un modelo derivado por fusion (merge) de Nanthasit/sakthai-context-3b-tools-sft-v3 sobre la base Qwen2.5-3B-Instruct, entrenado con el dataset Nanthasit/sakthai-cycle-suite-v1. La licencia es Qwen Research License, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen2.5 (transformer), base Qwen2.5-3B-Instruct; pesos derivados por merge y cuantizados a GGUF |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de despliegue de la model card; no se documenta en metadatos un contexto maximo distinto) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (unico repositorio GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | other / qwen-research (Qwen Research License, solo uso no comercial) |
| Formato de pesos | GGUF en este repositorio; safetensors en el repositorio principal Nanthasit/sakthai-context-3b-merged-v3 |
| Tamano del repositorio | 5,2 GB |
| Libreria de inferencia | gguf / llama.cpp, Ollama, llama-cpp-python |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-26 |
| Fecha de actualizacion | 2026-12-29 |
| Descargas / likes | 563 descargas / 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Qwen2.5, dado que el repositorio principal parte de Qwen2.5-3B-Instruct. Sobre esa base se entrenó un modelo especializado en tool calling (Nanthasit/sakthai-context-3b-tools-sft-v3), que posteriormente se fusionó para dar lugar a Nanthasit/sakthai-context-3b-merged-v3, del que este repositorio es la version cuantizada en GGUF. El modelo es denso, con ~3,09B parametros totales, y no presenta parametros activos separados al no ser una arquitectura MoE.

El dataset empleado se identifica como Nanthasit/sakthai-cycle-suite-v1. Los detalles sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO o similares) y cualquier innovacion tecnica adicional no estan disponibles en la informacion proporcionada; la model card remite al repositorio principal para benchmarks, limites y detalles de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles (modo chat multi-turno).
- Tool calling y function calling, especialidad declarada del modelo mediante las etiquetas del repositorio.
- Soporte de flujos de agente y razonamiento de multiples pasos orientado a herramientas.
- Ejecucion local en CPU o GPU mediante llama.cpp, Ollama y llama-cpp-python.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para servidores compatibles con OpenAI.
- No se documentan capacidades de vision, audio, generacion de imagenes ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes locales con acceso a herramientas: el modelo puede invocar funciones (clima, calendario, calculos) en aplicaciones de escritorio o servidores sin conexion, gracias a su soporte de tool calling y a los 4096 tokens de ventana empleados en los ejemplos de despliegue.
- Automatizacion de agentes en entornos con poca memoria: con la cuantizacion Q4_K_M (1,93 GB) es viable ejecutar un bucle de agente multi-paso en portatiles o Raspberry Pi mediante llama-server u Ollama.
- Integracion en pipelines de desarrollo: mediante llama-cpp-python se puede envolver el modelo tras una API compatible con OpenAI y conectarlo a orquestadores de herramientas existentes, reutilizando el esquema de function calling.
- Enrutado de solicitudes y decisiones de bajo coste: el modelo puede actuar como router que decide que herramienta llamar ante una consulta del usuario, dejando la generacion larga a un modelo mayor.
- Asistencia conversacional en ingles para aplicaciones de productividad: la ventana de 4096 tokens es suficiente para sesiones de chat con historial corto y llamadas a funciones del entorno.
- Evaluacion comparativa de modelos fusionados: el repositorio incluye dos cuantizaciones (Q4_K_M y Q8_0) que permiten medir la degradacion de calidad por cuantizacion en tareas de tool calling dentro de la leaderboard del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los benchmarks y los ficheros de evaluacion se encuentran en el repositorio principal Nanthasit/sakthai-context-3b-merged-v3, no en este repositorio GGUF.

## Requisitos de hardware

- VRAM estimada: ~2 GB con Q4_K_M (fichero de 1,93 GB) y ~3,5 GB con Q8_0 (fichero de 3,29 GB), mas la memoria correspondiente a la cache KV para 4096 tokens.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060). Con Q4_K_M puede ejecutarse en modo hibrido o incluso solo en CPU con 4 GB de RAM.
- GPU recomendadas para mayor rendimiento: RTX 4090, A100, H100 o similares, aunque el modelo esta claramente orientado a hardware modesto; GPUs de 8-16 GB lo ejecutan con holgura.
- Opciones de despliegue documentadas: `llama serve -hf Nanthasit/sakthai-context-3b-merged-v3-GGUF:Q4_K_M -c 4096`, `llama-server -m sakthai-3b-v3-Q4_K_M.gguf -c 4096 --jinja`, `ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF:Q4_K_M` y llama-cpp-python con `n_ctx=4096` y `n_gpu_layers=-1`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| SakThai Context 3B merged v3 (GGUF) | ~3,09B | 4096 (en los ejemplos de despliegue) | Qwen Research License (no comercial) | GGUF (Q4_K_M, Q8_0); safetensors en repo principal |
| Qwen2.5-3B-Instruct | 3B | no especificado en la informacion disponible | Qwen Research License | safetensors, GGUF y multiples runtimes en el Hub |
| No disponible | - | - | - | - |

La unica alternativa claramente comparable a partir de la informacion proporcionada es Qwen2.5-3B-Instruct, sobre la que se construye este modelo. No se dispone de datos de rendimiento que permitan cuantificar la mejora en tool calling frente a la base ni frente a otros modelos de ~3B.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso exclusivamente no comercial. Cualquier uso en produccion o con fines comerciales requiere revisar los terminos del autor y de Qwen antes de desplegarlo.
- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- El contexto con el que se documentan los ejemplos es de 4096 tokens; conversaciones mas largas requieren gestion de truncado por parte de la aplicacion.
- Al ser un modelo fusionado y cuantizado de forma independiente por el autor, sin benchmarks publicados en este repositorio, existe riesgo de regresiones frente a la base o al modelo SFT; conviene evaluar la calidad antes de usarlo en tareas criticas.
- Riesgo de alucinacion tipico de modelos de ~3B en tareas de razonamiento y en la eleccion de argumentos de llamadas a funciones; los resultados de tool calling deben validarse y las herramientas deben ejecutarse con confirmacion cuando tengan efectos secundarios.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a Q8_0 y a los pesos safetensors del repositorio principal; para tareas sensibles a errores debe preferirse Q8_0 o el modelo completo.
- El repositorio no incluye los ficheros de evaluacion ni el tokenizador original: para uso con transformers debe acudirse al repositorio principal Nanthasit/sakthai-context-3b-merged-v3.
- No se documentan politicas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF
- Repositorio principal (pesos completos, safetensors, benchmarks): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo SFT de partida: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Coleccion SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- SakThai Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
