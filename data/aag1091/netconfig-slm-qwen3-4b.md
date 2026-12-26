# aag1091/netconfig-slm-qwen3-4b

## Resumen

NetConfig SLM Qwen3-4B es un ajuste fino completo de Qwen3-4B-Base (4.022.468.096 parametros) especializado en automatizacion de redes: genera borradores de comandos Cisco IOS XE a partir de instrucciones en ingles para conmutacion, trunks y SVIs, enrutamiento estatico, OSPF de area unica, eBGP basico y gestion de interfaces. Lo publica el autor de Hugging Face `aag1091` (Avinash Gosavi) bajo licencia Apache-2.0, con pesos en safetensors y builds GGUF en un repositorio de 10,6 GB.

El modelo surge de un proyecto mayor, NetConfig, y su uso declarado es la generacion de borradores verificables: el propio autor lo etiqueta como investigacion sin conexion ("offline research only") y recomienda revisar cada borrador antes de considerar cualquier cambio en produccion. Es relevante ahora porque ejemplifica la tendencia de fine-tuning de modelos Qwen3 pequenos sobre dominios verticales muy acotados con datos sinteticos y evaluacion mediante simulacion (Batfish) en lugar de benchmarks genericos.

Incluye, ademas del modelo principal v0, adaptadores LoRA experimentales (v12, rank-16, y v13) y una aplicacion web con duelo humano contra IA, puzzle diario y servidor MCP, lo que lo convierte en un caso de estudio de ingenieria de datos sinteticos y evaluacion de fiabilidad en automatizacion de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3); parametros exactos de la arquitectura no detallados en la informacion disponible |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso; no se indica MoE) |
| Longitud de contexto | No disponible en los metadatos; el ejemplo de inferencia usa `n_ctx=1536` |
| Tipos de cuantizacion | GGUF Q4_K_M (build distribuido citado en el ejemplo); safetensors en precision completa en el repo |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (tanto el modelo base como el fine-tune) |
| Formato de pesos | Safetensors y GGUF (mas adaptadores LoRA en ZIP para v12 y v13) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso de 4.022.468.096 parametros, y el autor indica que se ajustaron todos los parametros (fine-tuning completo) sobre 4.496 ejemplos del dataset `aag1091/netconfig-slm-dataset`. La tarea: convertir peticiones en ingles (por ejemplo, "Create VLAN 100 named USERS on SW1") en comandos Cisco IOS XE para los dominios citados de conmutacion, trunks/SVIs, rutas estaticas, OSPF de area unica, eBGP basico y gestion de interfaces.

El adaptador experimental v13 se entreno con 104.020 ejemplos sinteticos, y el v12 con una pasada sobre 4.766 ejemplos sinteticos. El v12 es un LoRA de rank 16 que se carga sobre los pesos v0 fijados y que se usa para decisiones de un solo token por etiqueta (el archivo `decision.json` define las once etiquetas de decision). No se mencionan en la informacion disponible innovaciones como decodificacion especulativa ni atencion lineal; la evaluacion de los adaptadores se hace con decodificacion greedy y un runner que puntua una decision cada vez.

## Capacidades

- Generacion de texto en ingles orientada a comandos de configuracion de red Cisco IOS XE.
- Generacion de borradores para VLANs, trunks, SVIs, rutas estaticas, OSPF de area unica, eBGP basico y gestion de interfaces.
- Formato conversacional con plantilla de chat de tipo Qwen (`<|im_start|>user` / `<|im_start|>assistant` / `<|im_end|>`).
- Inferencia offline local via `llama-cpp-python` con GGUF Q4_K_M y decodificacion determinista (`temperature=0`).
- Adaptadores de decision: v12 usa un runner que puntua una etiqueta de decision por token; v13 extiende el numero de ejemplos de entrenamiento.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling nativo, agentes multi-paso ni modo de razonamiento de Qwen3.
- Capacidad multilingue: no disponible; etiqueta de idioma `en` unicamente.

## Casos de uso

- **Generacion de borradores de configuracion de switching**: el modelo traduce peticiones como "Create VLAN 100 named USERS on SW1" en comandos IOS XE, con el ejemplo de `llama-cpp-python` del repositorio como referencia de integracion local; util para acelerar el trabajo de ingenieros antes de revisar manualmente.
- **Aprovisionamiento de trunks y SVIs en laboratorios de pruebas**: como prefijo de configuraciones que despues se validan con un parser y con simulacion Batfish (el autor reporta 249/252 exitos en simulacion sobre 252 peticiones retenidas) antes de tocar equipos reales.
- **Asistencia en configuraciones de enrutamiento simple**: rutas estaticas, OSPF de area unica y eBGP basico, donde el modelo produce un borrador y el ingeniero corrige; el alcance acotado reduce el riesgo frente a modelos genericos.
- **Evaluacion de agentes y puzzles de red**: el sitio del autor ofrece duelo humano contra IA, puzzle diario y una prueba de agente; permite comparar decisiones de un agente LLM con resoluciones humanas en tareas de red.
- **Integracion en herramientas locales via MCP**: el autor publica instrucciones para instalar un servidor MCP (`/mcp/#setup`) que expone el modelo a editores o asistentes, para asistencia de configuracion sin salida a internet.
- **Investigacion sobre datos sinteticos y evaluacion de fiabilidad**: el repositorio documenta el dataset sintetico, adaptadores, checksums y resultados contra una caida de modelo de 5M parametros ("Mini 5M v12"); sirve de referencia metodologica para proyectos de SLM de dominio.
- **Desarrollo de pipelines de validacion**: las pruebas del autor usan parser de CLI, simulacion Batfish y un runner de decision por token; el modelo encaja como generador de candidatos dentro de un pipeline que valida y descarta.

## Benchmarks y rendimiento

Evaluacion v0 sobre 252 peticiones retenidas con decodificacion greedy (segun el autor):

| Comprobacion | Superadas | Tasa |
|---|---:|---:|
| Parseo de CLI | 252/252 | 100 % |
| Simulacion Batfish | 249/252 | 98,8 % |
| Coincidencia de intencion (automatica) | 219/252 | 86,9 % |
| Coincidencia de intencion (tras revision) | 233/252 | 92,5 % |
| Parada limpia | 239/252 | 94,8 % |

Comparativa de Mini Tasks v2 publicada por el autor:

| Sistema | Borradores exactos /512 | Pares correctos /256 | Ediciones no deseadas /96 |
|---|---:|---:|---:|
| Qwen3-4B v13 | 444 | 207 | 18 |
| Qwen3-4B v12 | 408 | 177 | 20 |
| Fallback escrito a mano | 504 | 248 | 8 |
| Mini 5M v12 | 508 | 252 | 0 |

Estudio archivado de cuatro modelos (GGUF concreto): el sistema puntuo 86/108 en global y 25/36 en verificacion de recuperacion, frente a 28/36 de Qwen2.5-1.5B Instruct. El autor advierte que estas puntuaciones no evaluan adaptadores mas nuevos. No se han publicado resultados en benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM en safetensors a precision completa: no disponible de forma explicita; para 4,02 mil millones de parametros el repositorio ocupa 10,6 GB, valor coherente con varios GB de VRAM en inferencia (incluyendo overhead de contexto).
- Build GGUF Q4_K_M: apto para GPU de consumo de 8 GB o superiores, con `n_ctx=1536` segun el ejemplo del autor; no se indica una cifra de VRAM oficial.
- GPU recomendadas: no disponibles en la informacion; el ejemplo usa CPU/GPU local con `llama-cpp-python`.
- Opciones de despliegue: llama.cpp via `llama-cpp-python`, GGUF Q4_K_M; el Hub marca `endpoints_compatible`; no se documentan despliegues con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NetConfig SLM Qwen3-4B | 4,02 B | No disponible (ejemplo con `n_ctx=1536`) | 86/108 global y 25/36 en verificacion de recuperacion (estudio archivado); 444/512 borradores exactos en v13 | Apache-2.0 | Hugging Face (`aag1091/netconfig-slm-qwen3-4b`), GGUF y safetensors |
| Qwen2.5-1.5B Instruct | 1,5 B | No disponible en la informacion | 28/36 en verificacion de recuperacion en el mismo estudio | No disponible en la informacion | Citado como alternativa en el estudio del autor |
| Mini 5M v12 (sistema del autor) | 5 M | No disponible | 508/512 borradores exactos, 252/256 pares correctos, 0/96 ediciones no deseadas | No disponible | Sistema propio del proyecto NetConfig |
| Fallback escrito a mano | No aplica | No aplica | 504/512 borradores exactos, 248/256 pares correctos, 8/96 ediciones no deseadas | No aplica | Referencia de control del proyecto |

No se dispone de comparativas con otros modelos de generacion de configuracion de red fuera del estudio del autor.

## Limitaciones y advertencias

- **Uso solo offline**: el autor lo declara como investigacion sin conexion y advierte que el sistema completo usa parser y compilador; no debe considerarse un generador seguro de configuraciones para aplicar directamente.
- **Ediciones en puertos protegidos**: el adaptador v12 propuso 20 ediciones a puertos protegidos y la version v13 propuso 18; el sistema completo evita el problema mediante validacion externa.
- **Precision imperfecta**: en v0, la coincidencia de intencion automatizada fue del 86,9 % (92,5 % tras revision) y se identificaron 14 errores del comprobador automatico en la re-parseo independiente; los resultados cubren solo simulacion.
- **Truncamiento y errores concretos**: las listas de puertos largas pueden truncarse y los nombres de host pueden ser incorrectos.
- **Idioma**: solo ingles; no se documenta soporte multilingue.
- **Riesgo de alucinacion**: no se cuantifica en la informacion disponible; el alcance de dominios es acotado (switching, trunks/SVIs, estatico, OSPF de area unica, eBGP basico, interfaces).
- **Licencia**: Apache-2.0 en base y fine-tune, sin restricciones comerciales adicionales indicadas; aun asi, la advertencia de uso offline es operativa, no de licencia.
- **Adaptadores experimentales**: v13 y v12 son experimentales y sus puntuaciones no representan a los modelos v0 ni a nuevas revisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b
- Dataset de entrenamiento: https://huggingface.co/datasets/aag1091/netconfig-slm-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Reporte completo de entrenamiento y evaluacion v0: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/blob/4dd77f44f3d4f392c72b3647275a0991b22065a9/README.md
- Adaptador v13: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/resolve/f03c4c27381901852cc8d153cfe9098c42bb733c/qwen-skills-v13.zip
- Uso y puntuaciones v13: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/blob/main/USAGE-v13.md
- Checksums v13: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/blob/main/SHA256SUMS-v13.txt
- Adaptador v12: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/resolve/main/qwen-skills-v12.zip
- SHA-256 v12: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/resolve/main/mini-v12-sha256.txt
- Evaluacion v12: https://huggingface.co/aag1091/netconfig-slm-qwen3-4b/resolve/main/mini-v12-evaluation.json
- Instrucciones y codigo v12: https://github.com/aag1091-alt/netconfig-slm/blob/main/mini-tasks/skills-v12/CLOUD.md
- Proyecto NetConfig: https://www.avinashgosavi.com/netconfig/
- Sobre el autor: https://www.avinashgosavi.com/about/
- Estudio de cuatro modelos: https://www.avinashgosavi.com/post/netconfig-recovery-verification/ y https://slm.aag1091.com/incident-comparison/NetConfig-results.html
- Human vs AI: https://slm.aag1091.com/duel/
- Puzzle diario: https://slm.aag1091.com/daily/
- Prueba de agente: https://slm.aag1091.com/challenge/#agent
- Instalacion MCP: https://slm.aag1091.com/mcp/#setup
- Resultados de investigacion: https://slm.aag1091.com/benchmarks/
- Issues del proyecto: https://github.com/aag1091-alt/netconfig-openenv/issues/1
