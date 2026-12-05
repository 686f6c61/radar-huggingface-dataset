# acoyfellow/cf4b-qwen3.5-4b-mlx-4bit

## Resumen

cf4b es un ajuste fino (fine-tuning) de Qwen3.5-4B orientado especificamente a la generacion de codigo para Cloudflare Workers y ficheros de configuracion `wrangler.jsonc`. Lo publica el usuario acoyfellow en Hugging Face como un modelo fusionado en formato MLX cuantizado a 4 bits, con un tamano de 2,22 GB y 4.205.751.296 parametros. Su proposito es ofrecer un asistente local que escriba TypeScript estricto y configuraciones validas de Wrangler en portatiles con Apple Silicon, sin depender de la nube.

El modelo parte de Qwen3.5-4B (via `mlx-community/Qwen3.5-4B-MLX-4bit`) y se entrena con ejemplos evaluados de forma determinista mediante herramientas reales: `wrangler deploy --dry-run`, `tsc --noEmit`, `vitest` con `@cloudflare/vitest-pool-workers` y ejecucion real del CLI `cf` contra una cuenta sandbox. No se emplea LLM-as-judge en ninguna fase de evaluacion, lo que da a los resultados un caracter reproducible y verificable.

La relevancia actual reside en su enfoque de especializacion vertical: un modelo de 4B parametros que, segun la model card, mejora en +15 puntos porcentuales la precision sobre el modelo base sin entrenar en tareas de Cloudflare, aun siendo muy inferior a los modelos frontera en tareas generales. Es un ejemplo de como un ajuste fino pequeno y bien dirigido puede superar a modelos mucho mayores en un dominio concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), pesos en formato MLX |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros, fusionado y cuantizado a 4 bits en formato MLX para su ejecucion en Apple Silicon. El entrenamiento se realizo sobre un conjunto de 1.979 ejemplos con longitud maxima de 896 tokens (version v0.2, `arm_a_r2_1000`), frente a los 773 ejemplos de la version v0.1. Los datos se centran en la generacion de TypeScript estricto para Cloudflare Workers y configuraciones `wrangler.jsonc`, con evaluacion basada exclusivamente en compiladores, validadores de esquema y ejecucion real de CLI.

La innovacion tecnica principal no esta en la arquitectura sino en la metodologia de evaluacion y en el hallazgo de que las pistas de API dirigidas de aproximadamente 80 tokens por producto preservan la ganancia de pesos del ajuste fino, mientras que un volcado estatico de system prompt de 4,4 KB degrada la precision de 30,0% a 22,5% por estar fuera de distribucion para un LoRA de 4B. No se documentan detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla del numero de filas.

## Capacidades

- Generacion de codigo TypeScript estricto para Cloudflare Workers.
- Generacion y validacion de configuraciones `wrangler.jsonc` (bindings, entornos, migraciones).
- Reparacion de codigo a partir de errores de compilador (`tsc`, `wrangler`, `vitest`).
- Tareas de HTTP handlers, almacenamiento (KV, R2, D1) y estado (Durable Objects, Queues, Cron, Workflows), con rendimiento desigual segun la familia.
- Generacion de esquemas para herramientas MCP de Cloudflare (Forge).
- Soporte de conversacion multi-turno y modo no-thinking (la evaluacion se realizo con `temp=0` y sin thinking).
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no documentado explicitamente en la informacion disponible.

## Casos de uso

- Generacion de configuraciones `wrangler.jsonc`: el modelo alcanza 81,25% (13/16) en la familia `cfg` con pistas dirigidas y una vuelta de reparacion, lo que lo hace util para crear configuraciones de bindings y entornos validas sin intervencion manual.
- Reparacion de errores de compilacion: con 87,50% (14/16) en la familia `repair`, puede integrarse en un bucle de correccion automatica que reciba la salida de `tsc` o `wrangler` y proponga parches.
- Asistente local en portatiles Apple Silicon: al ocupar 2,22 GB en MLX 4-bit, cabe en un MacBook y permite autocompletado y generacion de Workers sin conexion ni coste de API.
- Generacion de handlers HTTP basicos: con 31,25% (5/16) en la familia `http`, es adecuado como borrador inicial que el desarrollador revisa y completa.
- Prototipado de almacenamiento KV/R2/D1: con 18,75% (3/16) en `storage`, sirve para esbozar codigo de acceso a almacenamiento, aunque requiere revision humana.
- Generacion de herramientas MCP: con 76/100 en el benchmark de esquemas Forge MCP, puede asistir en la creacion de definiciones de herramientas para el ecosistema Cloudflare.
- Educacion y experimentacion: su licencia Apache 2.0 y su tamano reducido lo hacen apto para estudiar tecnicas de ajuste fino vertical y evaluacion determinista.

## Benchmarks y rendimiento

Resultados de la model card (evaluacion controlada 2x2 sobre 80 tareas congeladas de Cloudflare, `temp=0`, sin thinking):

| Modelo | 1-shot plano | + pistas API 80 tok | + 1 turno de reparacion |
|---|---:|---:|---:|
| Qwen3.5-4B sin entrenar (MLX 4-bit) | 12/80 (15,00%) | 13/80 (16,25%) | 27/80 (33,75%) |
| cf4b v0.2 (este modelo) | 24/80 (30,00%) | 25/80 (31,25%) | 36/80 (45,00%) |
| Ganancia pura de pesos | +15,00 pts | +15,00 pts | +11,25 pts |

Desglose por familia para cf4b v0.2 con pistas y reparacion (36/80 = 45,00%): `cfg` 13/16 (81,25%), `repair` 14/16 (87,50%), `http` 5/16 (31,25%), `storage` 3/16 (18,75%), `stateful` 1/16 (6,25%).

Comparativa de 14 modelos en el mismo benchmark de 80 tareas (1-shot):

| Modelo | Tamano | CF micro-bench (80) | Python canary (952) |
|---|---:|---:|---:|
| Claude Opus 5.5 (nube) | nube | 77/80 (96,25%) | — |
| Gemini 4 Neon (nube) | nube | 77/80 (96,25%) | — |
| GPT-6.1-Sol (nube) | nube | 74/80 (92,50%) | — |
| Qwen3.5-35B-A3B sin entrenar (MoE) | 19,0 GB | 33/80 (41,25%) | — |
| cf4b v0.1 | 2,22 GB | 26/80 (32,50%) | 757/952 (79,52%) |
| cf4b v0.2 | 2,22 GB | 24/80 (30,00%) | 739/952 (77,63%) |
| Qwen3-4B sin entrenar | 2,10 GB | 15/80 (18,75%) | 734/952 (77,10%) |
| Qwen3.5-4B sin entrenar | 2,85 GB | 12/80 (15,00%) | 762/952 (80,04%) |
| Phi-4-mini-instruct sin entrenar | 2,30 GB | 5/80 (6,25%) | — |

Benchmark ciego oficial `cf-build-bench` (18 tareas, bucle de agente de 6 turnos): cf4b v0.2 pasa 2/18 (11,11%), frente a 1/18 (5,56%) del Qwen3.5-4B sin entrenar y 5/18 (27,78%) del Qwen3.5-35B-A3B sin entrenar.

Benchmark de CLI `cf` real (12 tareas sandbox) y esquemas Forge MCP (100 tareas): cf4b v0.2 obtiene 1/12 (8,3%) en CLI con 75,0% de alucinacion de flags, y 76/100 (76,0%) en Forge MCP. El modelo sin entrenar obtiene 0/12 y 77/100 respectivamente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,22 GB de pesos en 4-bit; el consumo real de memoria depende de la longitud de contexto y del runtime MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) por el formato MLX; no esta pensado para GPU NVIDIA en su formato actual.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; no se documenta soporte para RTX 4090 u otras GPU discretas en formato MLX.
- Opciones de despliegue: MLX (libreria nativa), conversion a GGUF para llama.cpp u Ollama no documentada; despliegue en Cloudflare Workers mencionado en las etiquetas pero sin instrucciones en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CF micro-bench (80) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| cf4b v0.2 | 4,2B | no disponible | 24/80 (30,00%) | Apache 2.0 | Hugging Face (MLX 4-bit) |
| Qwen3.5-4B sin entrenar | 4,2B | no disponible | 12/80 (15,00%) | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B sin entrenar | 35B (3B activos) | no disponible | 33/80 (41,25%) | Apache 2.0 | Hugging Face |
| Qwen3-4B sin entrenar | 4B | no disponible | 15/80 (18,75%) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Rendimiento bajo en tareas de estado (Durable Objects, Queues, Cron, Workflows): solo 1/16 (6,25%) en la familia `stateful`.
- Rendimiento limitado en almacenamiento (KV, R2, D1): 3/16 (18,75%).
- Elevada alucinacion de flags del CLI `cf`: 75,0% en el benchmark de 12 tareas reales, con solo 1/12 aciertos.
- El benchmark ciego oficial `cf-build-bench` solo pasa 2/18 tareas (11,11%), muy por debajo de modelos frontera.
- La version v0.2 empeora ligeramente respecto a v0.1 en el micro-bench (30,00% frente a 32,50%) y en el canary de Python (77,63% frente a 79,52%), aunque mejora en la evaluacion de dos turnos.
- Sesgos conocidos: no documentados; al ser un ajuste fino de Qwen3.5-4B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: alto en APIs y flags de CLI no vistas durante el entrenamiento.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento se limita a ejemplos de hasta 896 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-4B.
- Caveat para produccion: no usar sin revision humana en configuraciones criticas ni en operaciones reales sobre cuentas Cloudflare; el modelo no ha sido entrenado para el CLI `cf`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acoyfellow/cf4b-qwen3.5-4b-mlx-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version MLX del base: https://huggingface.co/mlx-community/Qwen3.5-4B-MLX-4bit
