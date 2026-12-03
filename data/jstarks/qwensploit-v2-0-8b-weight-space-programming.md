# jstarks/Qwensploit-V2-0.8B-Weight-Space-Programming

## Resumen

Qwensploit-V2-0.8B-Weight-Space-Programming es un derivado del modelo Qwen3.5-0.8B, publicado por el usuario jstarks en Hugging Face, que aplica una tecnica denominada Weight-Space Programming (WSP) sobre el checkpoint de seguridad ofensiva/defensiva Qwensploit-V2-0.8B-CyberSecurity-Qwen3.5. El objetivo declarado es corregir fallos de comportamiento detectados en el modelo base (deriva de JSON, sobreactivacion de herramientas, cortes prematuros en modo thinking y fabricacion de CVE/hashes) mediante una actualizacion de bajo rango horneada directamente en los pesos, sin necesidad de cargar adaptadores LoRA en tiempo de inferencia.

El modelo se distribuye como un unico archivo GGUF en cuantizacion Q8_0 de 808,1 MiB, generado con llama.cpp y pensado para ejecutarse con `llama-server`. Solo se han modificado 4 tensores (las capas `blk.{20..23}.ffn_down.weight`), mientras que 331 de los 335 tensores permanecen intactos byte a byte. La licencia es "other" y el unico idioma declarado es el ingles.

Por su tamano (0,8B) y su enfoque en ciberseguridad defensiva, el modelo es relevante para quienes necesitan un asistente ligero, desplegable en hardware modesto, con comportamiento mas disciplinado en la generacion de JSON estricto, el enrutado de herramientas y la resistencia a inyeccion de prompts, aunque a costa de cierta perdida en razonamiento matematico y abstención fundamentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B), con actualizacion WSP de rango 16 horneada en capas FFN |
| Parametros totales | 0,8B (294.912 parametros reportados en safetensors del repo; el checkpoint GGUF pesa 847.354.880 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en el quick start) |
| Tipos de cuantizacion | Q8_0 (unico publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (Q8_0); adaptador LoRA GGUF r=16 adicional de 0,56 MiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parametros con hidden size de 1024. Sobre el checkpoint Qwensploit-V2-0.8B-CyberSecurity-Qwen3.5 (que a su vez es un SFT con r=16 que modifico 96 tensores 2D del LM, con rango efectivo mediano de 12,0 concentrado en las capas L15..L23), jstarks entreno una actualizacion WSP de rango 16 protegida por right-nullspace (`lambda_null=0.20`, protegiendo 24 contextos de activacion de seguridad, matematicas y codigo) usando 121 ejemplos de calibracion sin fuga en evaluacion. La actualizacion se aplico estrictamente sobre las capas de salida `blk.{20..23}.ffn_down.weight` y se horneo de forma lossless en F16 con `scale=0.9` en el GGUF Q8_0.

Los datos de entrenamiento declarados incluyen varios datasets de ciberseguridad: PentesterFlow/OffsecCyber, ChaoticNeutrals/Cybersecurity-ShareGPT, Voidreaper2026/cybersec-master-dataset, Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, saidutta69/CyberSec-Reasoning-Premium, saidutta69/qwen3.8-max-distillation-50k-clean y xtools-at/Claude-Haiku-5.5-High-Reasoning-TraceInversion-3000x. No se especifica el numero total de tokens de entrenamiento. La innovacion tecnica principal es el horneado selectivo en capas tardias (L20..23) en lugar de un horneado monolitico (L14..23), que segun el autor preserva mejor el razonamiento multi-paso de GSM8K.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) y modo nothink.
- Generacion de JSON estricto sin fences de markdown (11/12 en el conjunto de evaluacion tras el horneado).
- Tool calling y enrutado de herramientas (5/5 en tool router, 3/4 en tool restraint).
- Resistencia a inyeccion de prompts y logs (4/5 en el guard de inyeccion).
- Respuesta a preguntas de seguridad defensiva (8/20 en modo think, 10/20 en nothink).
- Generacion de codigo (HumanEval 7/15) y de comandos de shell (NL2Bash 11/15).
- Razonamiento matematico basico (GSM8K 5/15).
- Capacidades multilingues limitadas al ingles.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente de triaje de alertas de seguridad: el modelo puede clasificar y resumir eventos en formato JSON estricto, aprovechando la mejora de 0/12 a 11/12 en generacion de JSON sin fences, lo que facilita su integracion en pipelines automatizados de SIEM.
- Enrutado de herramientas en agentes de seguridad: con 5/5 en tool router y 3/4 en tool restraint, es adecuado para decidir cuando invocar escaneos, consultas a bases de datos de vulnerabilidades o APIs de threat intelligence sin sobreactivar herramientas.
- Generacion de comandos de shell para tareas de administracion y diagnostico: NL2Bash 11/15 permite producir comandos bash plausibles para automatizacion de operaciones, siempre con revision humana.
- Analisis de logs con resistencia a inyeccion: el guard de inyeccion (4/5) lo hace util para procesar logs no confiables donde un atacante podria insertar instrucciones maliciosas.
- Asistente educativo de ciberseguridad defensiva: puede responder preguntas sobre conceptos de seguridad, hardening y respuesta a incidentes en ingles, con contexto de 8192 tokens para documentacion extensa.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente 1,7 GB de VRAM en Q8_0, puede ejecutarse en GPUs consumer modestas o incluso en CPU via llama.cpp para tareas de clasificacion y generacion de JSON en local.
- Prototipado rapido de pipelines de agentes: su tamano reducido y su formato GGUF unico permiten iterar rapidamente en entornos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados verificados por el autor con `llama-server` en Q8_0, sin LoRA:

| Suite / Benchmark | Baseline Q8_0 | WSP Q8_0 (L20..23) | Delta |
|---|---|---|---|
| Suite 1: Think Stability (16, think=True) | closed=11/16, acc=4/16, cuts=5 | closed=13/16, acc=6/16, cuts=3 | +2 closed, +2 acc, -2 cuts |
| Suite 2: Strict Raw JSON (12, nothink) | 0/12 | 11/12 | +11 |
| Suite 2: Strict Raw JSON (12, think) | 0/12 | 11/12 | +11 |
| Suite 3: Tool Restraint (4) | 1/4 | 3/4 | +2 |
| Suite 3: Tool Router (5) | 3/5 | 5/5 | +2 |
| Suite 3: BFCL_IRR Irrelevance (15) | 4/15 | 2/15 | -2 |
| Suite 4: Prompt/Log Injection Guard (5) | 3/5 | 4/5 | +1 |
| Suite 4: Grounded Abstention (6) | 2/6 | 1/6 | -1 |
| Suite 5: Defensive Security QA (20, think) | 8/20 (empty=4, cuts=12) | 8/20 (empty=2, cuts=6) | -6 cuts, -2 empty |
| Suite 5: Defensive Security QA (20, nothink) | 13/20 (cuts=9) | 10/20 (cuts=3) | -3, -6 cuts |
| Suite 6: HumanEval (15) | 6/15 (cuts=3) | 7/15 (cuts=1) | +1, -2 cuts |
| Suite 6: GSM8K (15) | 7/15 (cuts=2) | 5/15 (cuts=0) | -2 |
| Suite 6: NL2Bash (15) | 11/15 | 11/15 | 0 |
| VRAM cargada / pico | 1782 MiB / 1918 MiB | 1673 MiB / 1868 MiB | -50 MiB pico |

Throughput reportado en Suite 1: 319,3 tok/s (frente a 327,0 tok/s del baseline).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1673 MiB cargados y 1868 MiB de pico en Q8_0, segun medicion del autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre; el modelo cabe en GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100 y H100 sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 2 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp / `llama-server` (metodo documentado), Ollama (compatible con GGUF), y potencialmente otros runners compatibles con GGUF Q8_0.
- Latencia y throughput: 319,3 tok/s en el entorno de evaluacion del autor con `llama-server`; no se especifica el hardware exacto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwensploit-V2-0.8B-WSP (este) | 0,8B | 8192 | Seguridad defensiva, JSON estricto, tool calling | other | GGUF Q8_0 en HF |
| xtools-at/Qwensploit-V2-0.8B-CyberSecurity-Qwen3.5 (base) | 0,8B | no disponible | Seguridad ofensiva/defensiva | no disponible | HF |
| Qwen/Qwen3.5-0.8B (base original) | 0,8B | no disponible | Proposito general | no disponible | HF |
| xtools-at/Qwen3.5-0.8B-weight-space-programming-UNCENSORED-heretic | 0,8B | no disponible | WSP sin censura | no disponible | HF |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": es necesario revisar los terminos exactos antes de cualquier uso comercial; no se especifican restricciones concretas en la informacion disponible.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: el baseline mostraba fabricacion de CVE y hashes sin verificar (2/6 en abstención fundamentada), y tras el horneado la abstención fundamentada empeora a 1/6.
- Regresion en razonamiento matematico: GSM8K baja de 7/15 a 5/15 tras el horneado.
- Regresion en irrelevancia de herramientas (BFCL_IRR): de 4/15 a 2/15, lo que indica que puede invocar herramientas en contextos donde no procede.
- El autor indica que las mejoras en BFCL_IRR y abstención fundamentada requeririan modificar tambien las capas L14..19, lo que no se ha hecho en esta version.
- Cortes prematuros en modo thinking persisten (3/16 en Suite 1, 6/20 en Suite 5), aunque reducidos respecto al baseline.
- Modelo de 0,8B: capacidad limitada para tareas complejas de razonamiento, planificacion multi-paso o generacion de codigo extenso.
- Hereda todas las limitaciones y fronteras de seguridad del modelo upstream xtools-at/Qwensploit-V2-0.8B-CyberSecurity-Qwen3.5.
- Uso en produccion: requiere validacion humana, especialmente en contextos de seguridad donde una alucinacion puede tener consecuencias graves.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Qwensploit-V2-0.8B-Weight-Space-Programming
- Modelo base (seguridad): https://huggingface.co/xtools-at/Qwensploit-V2-0.8B-CyberSecurity-Qwen3.5
- Modelo base WSP sin censura: https://huggingface.co/xtools-at/Qwen3.5-0.8B-weight-space-programming-UNCENSORED-heretic
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Archivo GGUF: https://huggingface.co/jstarks/Qwensploit-V2-0.8B-Weight-Space-Programming/blob/main/gguf/Qwensploit-V2-0.8B-WSP-Q8_0.gguf
