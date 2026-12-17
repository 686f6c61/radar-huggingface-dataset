# MubitLabs/Mubit-Qwen3.8-27B-SuperHarness-Nullspace

## Resumen

Mubit-Qwen3.8-27B-SuperHarness-Nullspace es un adaptador LoRA de rango 32 (304 MB, 256 sitios objetivo) publicado por MubitLabs para el modelo base Qwen/Qwen3.8-27B. Se trata de un adaptador PEFT destilado a partir de tres especialistas en agentes de programación (pi, OpenCode y Hermes Agent) mediante una técnica propia denominada Multi-Harness On-Policy Distillation (mh-opd), que proyecta los tres adaptadores originales en un subespacio nulo de baja dimensión calibrado (k=8, gamma=0.05) en lugar de concatenarlos en un único adaptador de rango 96.

El objetivo del modelo es doble: por un lado, transferir capacidades de agente de programación (tool calling, edición de código, ejecución en terminal) al modelo base; por otro, hacerlo con un coste de almacenamiento tres veces menor que la concatenación equivalente y con menor deriva KL fuera de dominio. Según la model card, el adaptador mantiene cero puntos de deriva en MMLU (80,5 %) y GSM8K-MC (54,0 %) respecto al modelo base congelado, y reduce la KL directa un 17 % y la inversa un 27 % frente al adaptador de rango 96 de harness-hub.

La relevancia actual reside en que propone una alternativa práctica al escalado de rango en adaptadores LoRA multi-dominio, un problema habitual cuando se quieren combinar varios especialistas sobre un mismo modelo base sin multiplicar el coste de memoria ni degradar el comportamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; rango 32, 256 sitios objetivo |
| Parametros totales | No disponible (adaptador de 304,0 MB en safetensors; el modelo base Qwen/Qwen3.8-27B tiene 27B segun su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de evaluacion y `--max-model-len` recomendado) |
| Tipos de cuantizacion | No disponible en la model card; el adaptador se distribuye en safetensors y se puede fusionar con el base en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,3 GB de repo) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.8-27B, un modelo multimodal image-text-to-text, y se distribuye como un LoRA de rango 32 con 256 sitios objetivo. La innovación principal es el método mh-opd: en lugar de concatenar tres LoRA de rango 32 en uno de rango 96 (3x más pesos y `--max-lora-rank 128` en vLLM), se inicializa un subespacio nulo de baja dimensión mediante QR-SVD con retención media de energía del 70,0 % y se destila en él a los tres profesores. Los profesores son tres especialistas de rango 32 (`mubit_pi_v2`, `mubit_opencode_v2`, `mubit_hermes_v2`), cada uno entrenado con Online Self-OPD y CISPO/GDPO con `max_k2_kl <= 0.22` y cero rollbacks.

La destilación corresponde a la etapa 3 (Multi-Harness On-Policy Distillation) y consistió en 40 pasos sobre 125 rollouts multi-harness verificados (14 de Hermes, 13 de OpenCode, 13 de pi; 28 con thinking desactivado y 12 con thinking activado). Los datasets citados en la model card son `harness-hub/scale800-harbor`, `harness-hub/termgrade-train-harbor` y `harness-hub/UltraTerminal`. No se detalla el número de tokens de entrenamiento del modelo base ni la composición completa de su dataset.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.8-27B, con modo thinking activable o desactivable mediante `enable_thinking`.
- Capacidades de agente de programación destiladas de pi, OpenCode y Hermes Agent: edición de código, resolución de tareas de repositorio y ejecución en terminal.
- Soporte de tool calling y function calling, con parser `qwen3_xml` para tool calls y `qwen3` para razonamiento en vLLM.
- Razonamiento multi-paso y flujos de agente con presupuesto de pasos (la evaluación usa 100 pasos por tarea).
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Compatible con despliegue mediante vLLM con `--enable-lora --max-lora-rank 32`, o fusionado en un checkpoint standalone con PEFT.

## Casos de uso

- Resolución automática de incidencias en repositorios (SWE-bench Pro): el adaptador está específicamente destilado para tareas de agente sobre código y alcanza 43,2 % en SWE-bench Pro con el harness pi y 47,8 % con OpenCode en modo sin thinking, por lo que encaja en pipelines de triaje y parcheo de bugs.
- Agentes de terminal para tareas de administración y scripting: con 131.072 tokens de contexto y tool calling, puede encadenar comandos y leer salidas largas en sesiones de shell automatizadas.
- Asistente de programación integrado en IDE o CLI: al ser un LoRA de 304 MB sobre Qwen3.8-27B, se puede servir junto al modelo base en vLLM y exponer como endpoint compatible con OpenAI para autocompletado y refactorización.
- Automatización de CI/CD con agentes de código: el soporte de tool calling y el parser `qwen3_xml` permiten invocar herramientas de build, tests y control de versiones dentro de un pipeline.
- Despliegue multi-tenant con adaptadores: al ocupar solo rango 32, se pueden cargar varios LoRA simultáneamente en una misma instancia de vLLM sin agotar el presupuesto de `--max-lora-rank`.
- Evaluación comparativa de harnesses de agente: el adaptador sirve como referencia reproducible para medir el efecto de cambiar entre pi, OpenCode y Hermes sobre un mismo modelo base.
- Investigación en destilación on-policy: el método mh-opd y las métricas de KL publicadas lo convierten en un caso de estudio para combinar especialistas sin concatenar rangos.

## Benchmarks y rendimiento

Resultados de la model card con thinking desactivado, una tentativa por tarea, presupuesto de 100 pasos, contexto de 131.072, temperatura 0,8, 8.192 tokens de salida máxima, `trust_remote_code=False`, sobre Runpod 2x B200, comparados con `harness-hub/Qwen3.8-27B-super-adapter` (r=96):

| Celda (thinking=OFF) | Evaluadas | hf-super (r=96) | Mubit SuperHarness (r=32) | Diferencia (puntos) | Nuevas / perdidas | p (sign-test) | Timeouts (Mubit / HF) |
|---|---:|---:|---:|---|---|---:|---|
| SWE-bench Pro / pi | 44 | 22,7 % (10/44) | 43,2 % (19/44) | +20,4 +/- 17,3 | 13 / 4 | 0,0490 | 1 / 0 |
| SWE-bench Pro / OpenCode | 46 | 34,8 % (16/46) | 47,8 % (22/46) | +13,0 +/- 16,6 | 11 / 5 | 0,2101 | 3 / 1 |
| SWE-bench Pro / Hermes | 44 | 45,5 % (20/44) | 31,8 % (14/44) | -13,6 +/- 16,2 | 4 / 10 | 0,1796 | 24 / 0 |
| Terminal-Bench 2.1 / pi | 87 | 47,1 % (41/87) | 31,0 % (27/87) | -16,1 +/- 11,0 | 6 / 20 | 0,0094 | 29 / 15 |
| Terminal-Bench 2.1 / OpenCode | 86 | 53,5 % (46/86) | 40,7 % (35/86) | -12,8 +/- 10,6 | 6 / 17 | 0,0347 | 24 / 14 |
| Terminal-Bench 2.1 / Hermes | 86 | 53,5 % (46/86) | 41,9 % (36/86) | -11,6 +/- 12,2 | 10 / 20 | 0,0987 | 23 / 12 |

Auditoría de deriva cero frente a Qwen3.8-27B congelado (MMLU n=200, GSM8K-MC n=100, 64 anclas fuera de dominio):

| Brazo | Rango | MMLU (delta) | GSM8K-MC (delta) | KL directa media (nats) | P95 KL directa (nats) | KL inversa media (nats) |
|---|---:|---:|---:|---:|---:|---:|
| Base congelado W0 | - | 80,5 % | 54,0 % | 0,000000 | 0,000000 | 0,000000 |
| harness-hub/Qwen3.8-27B-super-adapter | 96 | 80,5 % (0,0) | 54,0 % (0,0) | 0,001168 | 0,003311 | 0,001189 |
| Mubit SuperHarness (MH-OPD) | 32 | 80,5 % (0,0) | 54,0 % (0,0) | 0,000971 (-17 %) | 0,002178 (-34 %) | 0,000866 (-27 %) |

## Requisitos de hardware

- VRAM para el adaptador: 304 MB en safetensors; el coste dominante es el modelo base Qwen3.8-27B.
- VRAM para el modelo base: no disponible de forma explícita en la información; con 27B en bfloat16 se necesitan aproximadamente 54 GB solo para pesos, más caché KV para 131.072 tokens.
- GPU recomendadas: la evaluación se ejecutó en 2x B200; para servir el modelo completo con contexto largo se requieren GPU de centro de datos (B200, H100, A100 80 GB). No hay datos de ejecución en GPU de consumo.
- GPU de consumo: no hay información que confirme que el modelo base quepa en RTX 4090 u otras GPU de consumo; el adaptador por sí solo sí cabe, pero requiere el base cargado.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32`, `--language-model-only`, `--enable-prefix-caching`, `--mamba-cache-mode align`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3`, `--max-model-len 131072`; también fusión con PEFT (`merge_and_unload`) para generar un checkpoint standalone. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo reporta recuentos de timeouts por celda (por ejemplo, 29 frente a 15 en Terminal-Bench 2.1 con pi).

## Comparativa con modelos similares

| Modelo | Parametros / rango | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen3.8-27B-SuperHarness-Nullspace | LoRA r=32, 304 MB sobre Qwen3.8-27B | 131.072 | SWE-bench Pro pi 43,2 %, OpenCode 47,8 %; Terminal-Bench 2.1 31,0-41,9 % | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| harness-hub/Qwen3.8-27B-super-adapter | LoRA r=96 | 131.072 (misma configuración de evaluación) | SWE-bench Pro pi 22,7 %, OpenCode 34,8 %, Hermes 45,5 %; Terminal-Bench 2.1 47,1-53,5 % | no disponible | Hugging Face (referenciado en la model card) |
| Qwen/Qwen3.8-27B (base congelado) | 27B | 131.072 (configuración de evaluación) | MMLU 80,5 %, GSM8K-MC 54,0 % | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El adaptador pierde frente al de rango 96 en Terminal-Bench 2.1 con thinking desactivado (diferencias de -11,6 a -16,1 puntos, con p de 0,0094 en pi y 0,0347 en OpenCode) y en SWE-bench Pro con Hermes (-13,6 puntos, p=0,1796). La causa reportada son más timeouts (de +10 a +24).
- En SWE-bench Pro con OpenCode la mejora de +13,0 puntos no alcanza significación estadística con el test de signos (p=0,2101).
- Las evaluaciones se hicieron con una sola tentativa por tarea y thinking desactivado; no hay datos publicados con thinking activado.
- El adaptador depende del modelo base Qwen/Qwen3.8-27B; no es un modelo autónomo y su licencia apache-2.0 no cubre necesariamente los términos del base.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del adaptador.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (16 de diciembre de 2026): no hay validación comunitaria independiente.
- El enlace al writeup técnico aparece como marcador sin resolver (`<BLOG_URL>`) en la model card.
- Riesgo de sobreajuste a los tres harness evaluados (pi, OpenCode, Hermes): el comportamiento con otros harness o formatos de tool calling no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen3.8-27B-SuperHarness-Nullspace
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador de comparación: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- pi: https://github.com/earendil-works/pi
- OpenCode: https://opencode.ai
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Dataset scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset UltraTerminal: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Writeup técnico: no disponible (marcador sin resolver en la model card)
