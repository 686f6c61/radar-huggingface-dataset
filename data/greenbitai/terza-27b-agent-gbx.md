# GreenBitAI/Terza-27B-Agent-gbx

## Resumen

Terza 27B Agent es un modelo de lenguaje de 27.000 millones de parametros con pesos ternarios, desarrollado por GreenBitAI mediante post-entrenamiento sobre Prism ML Ternary-Bonsai-2-27B (en formato MLX de 2 bits). Su proposito es el trabajo de agentes de terminal y programacion de largo horizonte, con un foco explicito en tareas que requieren razonamiento multi-paso y uso de herramientas a traves de una interfaz OpenAI-compatible.

El modelo conserva el formato, el tamano y el runtime de GreenBitAI/Ternary-Bonsai-2-27B-gbx, incluyendo la cabeza de borrador (draft head) en `mtp/` para decodificacion especulativa, por lo que funciona como reemplazo directo en gbx-lm. Ocupa 8,6 GB en disco y unos 10 GB de memoria en ejecucion con la cabeza de borrador, lo que permite desplegarlo en Apple Silicon (macOS 15.0 o superior) y en NVIDIA DGX Spark (GB10).

Su relevancia actual radica en la eficiencia: con pesos ternarios y decodificacion especulativa consigue 35,2% de pass@1 en Terminal-Bench 2.1 frente al 26,6% de su modelo base, acercandose a la mitad del rendimiento de un Qwen3.8-27B en BF16 (44,6%) con una fraccion del coste de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (etiqueta `prism_hadamard_qwen35`), derivado de Qwen3.5; vision tower incluido |
| Parametros totales | 27B (segun la denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documenta una prueba con prompt de 33.000 tokens) |
| Tipos de cuantizacion | Ternario (2 bits, formato gbx / prism_hadamard_qwen35) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX), empaquetado en repositorio de 8,8 GB |

## Arquitectura y entrenamiento

Terza 27B Agent parte de Prism ML Ternary-Bonsai-2-27B-mlx-2bit, un modelo de la familia Qwen3.5 convertido a pesos ternarios (tres valores por peso) mediante cuantizacion con transformada de Hadamard. Sobre esa base, GreenBitAI aplica un post-entrenamiento orientado a tareas de agente (terminal y programacion), manteniendo el formato gbx y la cabeza de borrador `mtp/` que habilita decodificacion especulativa.

Los detalles del dataset de post-entrenamiento, el numero de tokens empleados y si se uso RLHF o DPO no estan disponibles en la informacion proporcionada. La evaluacion reportada se realizo con thinking activado, temperatura 1.0, top-p 0.95 y top-k 20, servida con vLLM; los kernels de gbx-lm redondean de forma distinta y las puntuaciones no se han vuelto a medir en ese runtime.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking (etiquetas think), configurable con `enable_thinking` y `reasoning_effort` (low, medium, xhigh).
- Resolucion de tareas de terminal y agentes de programacion de largo horizonte (Terminal-Bench 2.1).
- Lectura de imagenes mediante el vision tower incluido (pipeline image-text-to-text).
- Soporte de tool calling y function calling a traves de API compatible con OpenAI.
- Compatibilidad con tres protocolos de agente en el mismo puerto: `/v1/chat/completions` (OpenAI), `/v1/responses` (Codex) y `/v1/messages` (Claude).
- Decodificacion especulativa mediante cabeza de borrador (`GBX_QWEN35_MTP=on`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de terminal autonomo: ejecucion de tareas multi-paso en un entorno de linea de comandos, validado en Terminal-Bench 2.1 con 35,2% de exito por intento y 52,8% con tres intentos; el modelo razona y usa herramientas hasta completar la tarea.
- Asistente de programacion en CI/CD: uso del servidor OpenAI-compatible para integraciones con herramientas tipo Codex (`/v1/responses`) o Claude (`/v1/messages`), permitiendo que el modelo proponga cambios de codigo y los compruebe mediante comandos.
- Agente de soporte de entorno local: despliegue en Apple Silicon o DGX Spark sin GPU de datacenter, con ~10 GB de memoria, util para entornos donde la confidencialidad impide enviar datos a la nube.
- Automatizacion de tareas de instalacion y diagnostico: el modelo puede interpretar salidas de comandos, errores y logs y encadenar acciones correctivas dentro de una sesion de agente.
- Analisis de capturas de pantalla o imagenes en flujos de desarrollo: gracias al vision tower, puede recibir capturas de errores o interfaces y generar comandos o parches asociados.
- Razonamiento extendido sobre tareas complejas: con `reasoning_effort=medium` o `xhigh`, puede dedicar decenas de miles de tokens a planificar antes de actuar, adecuado para depuracion de fallos dificiles.
- Prototipado de agentes con decodificacion especulativa: la cabeza de borrador en `mtp/` acelera la generacion (hasta 103-110 tokens/s en M2 Ultra) para iterar rapidamente sobre prompts y herramientas.

## Benchmarks y rendimiento

| Modelo | Terminal-Bench 2.1 pass@1 | Terminal-Bench 2.1 pass@3 |
|---|---|---|
| Bonsai 2 27B | 26,6% | 38,2% |
| Terza 27B Agent (este modelo) | 35,2% | 52,8% |
| Qwen3.8-27B (BF16) | 44,6% | 65,2% |

Metricas de velocidad en Mac Studio (M2 Ultra), decodificacion greedy con 2.048 tokens generados (tokens/s):

| Configuracion | Codigo | Matematicas | Chat | Prosa | Tras prompt de 33k tokens |
|---|---|---|---|---|---|
| Sin cabeza de borrador | 62 | 62 | 62 | 62 | 47 |
| Con `GBX_QWEN35_MTP=on` | 103 | 103 | 79 | 110 | 74 |

Evaluacion con 89 tareas de Terminal-Bench 2.1, tres ejecuciones por tarea, harness Harbor con agente Terminus-2, thinking activado y servida con vLLM.

## Requisitos de hardware

- Memoria: aproximadamente 10 GB para pesos y cabeza de borrador, mas la cache de la conversacion.
- Apple Silicon: macOS 15.0 o superior, arm64 (sin build para Intel); ejecutable `gbx_lm-darwin-arm64`. En M2 Ultra alcanza 62 tokens/s sin decodificacion especulativa y hasta 110 tokens/s con ella.
- Linux: solo NVIDIA DGX Spark (GB10), arm64 con glibc 2.39 o superior, driver con soporte CUDA 13; ejecutable `gbx_lm-linux-arm64`.
- GPU de consumo: no se documenta soporte para RTX ni otras GPUs consumer; no disponible.
- Opciones de despliegue: gbx-lm v0.8.4 o superior (binario sin dependencia de Python), servidor OpenAI-compatible en el puerto 11688; evaluado tambien con vLLM segun la model card.
- Throughput: 47-110 tokens/s segun configuracion y longitud del prompt en M2 Ultra; datos de prompt processing y memoria en DGX Spark remitidos a la model card base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Terminal-Bench 2.1 pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terza 27B Agent | 27B (ternario, 2 bits) | no disponible | 35,2% | Apache-2.0 | Hugging Face, gbx-lm |
| Ternary-Bonsai-2-27B-gbx | 27B (ternario, 2 bits) | no disponible | no disponible | no disponible | Hugging Face, gbx-lm |
| Bonsai 2 27B (base) | 27B (ternario, 2 bits) | no disponible | 26,6% | no disponible | Hugging Face (MLX) |
| Qwen3.8-27B (BF16) | 27B (BF16) | no disponible | 44,6% | no disponible | no disponible |

## Limitaciones y advertencias

- Las puntuaciones de Terminal-Bench se midieron con vLLM; los kernels de gbx-lm redondean de forma distinta y no se han re-medido, por lo que el rendimiento en el runtime recomendado puede diferir.
- Los resultados dependen del modo thinking: sin activarlo, el rendimiento en tareas de agente sera inferior al reportado.
- El modelo razona antes de responder; con `reasoning_effort=xhigh` puede consumir decenas de miles de tokens, por lo que conviene fijar `max-tokens` amplios y controlar costes de latencia.
- La compatibilidad de plataforma es muy restrictiva: solo Apple Silicon con macOS 15.0+ o NVIDIA DGX Spark; no hay soporte documentado para otras GPUs ni Linux x86.
- La cuantizacion ternaria introduce perdida de precision frente al modelo BF16 de referencia (44,6% frente a 35,2%), especialmente en tareas de razonamiento exigente.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache-2.0: uso comercial permitido con atribucion y conservacion de avisos; verificar las condiciones de los modelos base (Bonsai 2 y Qwen3.5) en caso de redistribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/Terza-27B-Agent-gbx
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-mlx-2bit
- Version previa de GreenBitAI: https://huggingface.co/GreenBitAI/Ternary-Bonsai-2-27B-gbx
- Runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm
