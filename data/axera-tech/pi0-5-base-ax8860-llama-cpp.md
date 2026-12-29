# AXERA-TECH/Pi0.5-Base-AX8860-llama.cpp

## Resumen

Pi0.5-Base-AX8860-llama.cpp es una distribucion cuantizada en formato GGUF del modelo Pi0.5-Base de Physical Intelligence (publicado en LeRobot), un modelo vision-lenguaje-accion (VLA) de 3.353.433.872 parametros disenado para control robotico de proposito general. Lo publica AXERA-TECH, fabricante del silicio NPU AX8860/AX8860P, y su objetivo es ejecutar la politica completa de Pi0.5 en una unica placa AX8860P usando llama.cpp con el backend generico de NPU `ggml-axera`, sin necesidad de compilar modelos `.axmodel` offline.

El pipeline abarca tres etapas que se ejecutan integramente en la NPU: codificacion visual con tres torres SigLIP-So400m (27 capas, 224x224, 256 parches por vista), construccion del prefijo multimodal con PaliGemma-2B (18 capas, prefijo bidireccional de T=832 con KV cache residente) y un experto de acciones Gemma-300M (18 capas, AdaRMSNorm) que genera acciones mediante 10 pasos de Euler Flow Matching con `chunk_size = 50` y `action_dim = 32`.

Su relevancia radica en que demuestra que un VLA de 3.3B puede cerrar el bucle completo a 5,16-5,66 Hz sobre hardware de borde con 5,72-6,19 GiB de CMM, manteniendo una similitud coseno de acciones de >= 0,9995 frente a la referencia en PyTorch FP32, con pesos GGUF estandar y un ejecutable ARM64 precompilado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA en tres etapas: 3x SigLIP-So400m (27 capas) + PaliGemma-2B (18 capas, prefijo bidireccional) + Gemma-300M Action Expert (18 capas, AdaRMSNorm) con Euler Flow Matching |
| Parametros totales | 3.353.433.872 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible como ventana de texto general; el prefijo multimodal se procesa con T = 832 y el experto de acciones con T = 50 (chunk_size = 50, action_dim = 32) |
| Tipos de cuantizacion | Q8_0 y BF16 (version `pi05-base-q8_0.gguf`, ejecutada como MXFP8 en NPU); mixta Q4_K en 30 tensores FFN de 10 capas del prefijo + MXFP8 en el resto (version `pi05-base-mixed.gguf`) |
| Idiomas soportados | zh, en |
| Licencia | gemma (Gemma Terms of Use, heredada de lerobot/pi05_base) |
| Formato de pesos | GGUF (estandar, compatible con llama.cpp); el modelo base original esta en Safetensors |

## Arquitectura y entrenamiento

El modelo es una politica VLA que combina percepcion visual y comprension de lenguaje para producir comandos motores. La etapa 1 codifica tres camaras con SigLIP-So400m y un proyector multimodal; la etapa 2 forma el prefijo multimodal con PaliGemma-2B, cuya salida queda en una KV cache persistente de longitud T=832; la etapa 3 es un experto de acciones de tipo Gemma-300M con AdaRMSNorm que genera una secuencia de acciones de 10 pasos mediante Euler Flow Matching, con `chunk_size = 50` pasos y 32 dimensiones de accion.

La distribucion no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos, ni sobre tecnicas de alineacion como RLHF o DPO; esos datos corresponden a la documentacion del modelo base `lerobot/pi05_base` y a la publicacion arXiv:2504.16054. La innovacion tecnica de esta ficha es de despliegue: la conversion a GGUF descompone las tres etapas en tensores cuantificables y las ejecuta en la NPU AX8860P con `ggml-axera`, manteniendo cifras de precision muy altas (coseno de acciones 0,99953 en mixta y 0,99963 en Q8_0) y sin cambios de grafo en CPU durante la inferencia (0 grafos CPU, 0 segmentos CPU, 0 bisecciones).

## Capacidades

- Generacion de acciones roboticas para control de manipuladores a partir de observaciones de tres camaras y una instruccion en lenguaje natural.
- Comprension de imagenes mediante tres codificadores SigLIP-So400m independientes, uno por vista.
- Comprension de lenguaje en chino e ingles como parte del prefijo multimodal.
- Inferencia de flujo (flow matching) de 10 pasos con horizonte de 50 acciones y vector de accion de 32 dimensiones.
- Inferencia 100 % en NPU con GGUF estandar de llama.cpp mediante el backend `ggml-axera`.
- No dispone de tool calling, function calling, modo thinking, audio ni razonamiento textual generativo: es una politica de accion, no un modelo conversacional.

## Casos de uso

- Manipulacion robotica de proposito general en laboratorio: el modelo recibe tres vistas de camara y una instruccion textual y emite un bloque de 50 acciones con `action_dim = 32`, directamente aplicable al controlador del brazo a ~5,6 Hz.
- Evaluacion en hardware de borde: sobre una placa AX8860P se ejecuta la politica completa con 5,72-6,19 GiB de CMM, lo que permite prototipar robots autonomos sin GPU ni servidor externo.
- Validacion de cuantizacion para produccion: la comparativa entre `pi05-base-mixed.gguf` (cos 0,99953, 5,66 Hz) y `pi05-base-q8_0.gguf` (cos 0,99963, 5,16 Hz) permite elegir el compromiso entre latencia y fidelidad numerica segun el requisito del controlador.
- Integracion en robótica basada en LeRobot: al conservar las interfaces del modelo base `lerobot/pi05_base`, puede alimentar pipelines existentes de captura de datos, entrenamiento y despliegue en robot real.
- Despliegue en sistemas empotrados con almacenamiento limitado: cada GGUF ocupa 3,32-3,79 GiB, cabe en eMMC o NVMe, y la cache de compilacion de la NPU se reutiliza entre ejecuciones.
- Benchmark de latencia reproducible: los scripts `run.sh` y `bench.sh` permiten medir frecuencia end-to-end y comprobar la precision frente a tensores de referencia en FP32, util para aceptacion de versiones en un equipo de robótica.
- Investigacion en politicas VLA de borde: sirve como base para reentrenar o afinar Pi0.5 y volver a convertir a GGUF con el conjunto `convert/` incluido.

## Benchmarks y rendimiento

| Metrica | `pi05-base-mixed.gguf` | `pi05-base-q8_0.gguf` |
|---|---:|---:|
| Tamano de archivo | 3,32 GiB | 3,79 GiB |
| Frecuencia end-to-end | 5,66 Hz | 5,16 Hz |
| Latencia por cierre de bucle | 176,5-177,2 ms | 193,7-194,4 ms |
| 3x SigLIP (Stage 1) | 55,7 ms | 55,6 ms |
| Prefijo T=832 (Stage 2) | 83,8 ms | 101,0 ms |
| 10x Expert T=50 (Stage 3) | 36,9 ms (3,7 ms/paso) | 37,0 ms (3,7 ms/paso) |
| Consumo CMM | ~5,72 GiB | ~6,19 GiB |
| Coseno `img_embs` | 0,99967 | 0,99967 |
| Coseno `v_0` (paso 0) | 0,99990 | 0,99995 |
| Coseno `actions` (10 pasos) | 0,99953 | 0,99963 |
| RMSE de `actions` | 0,00572 | 0,00489 |
| Max Abs de `actions` | 0,0303 | 0,0358 |

Mediciones sobre una placa AX8860P (4 nucleos NPU a 1,0 GHz, 48 GiB de CMM), con `--fast-prefix --bench 6`, en regimen estable y referencia PyTorch FP32. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Plataforma objetivo: placa de desarrollo AX8860 o AX8860P de AXERA-TECH, con 4 nucleos NPU a 1,0 GHz; el modelo no esta pensado para GPU convencional en esta distribucion.
- Memoria CMM en placa: ~5,72 GiB con `mixed` y ~6,19 GiB con `q8_0`; configuraciones de 48 GiB o 112 GiB ejecutan con holgura.
- Almacenamiento: 7,6 GB para el repositorio completo; 3,32-3,79 GiB por archivo GGUF individual, utilizable en eMMC o NVMe.
- Cableado y dependencias: solo bibliotecas del sistema (`/opt/lib`, `/soc/lib`); no requiere variables de entorno NPU adicionales.
- Despliegue: llama.cpp con `ggml-axera` y el binario ARM64 `bin/llama-pi05-cli` (commit `21fcf1cf8-pi05-v1`), mas los scripts `run.sh` y `bench.sh`. No se indican opciones vLLM, TGI ni Ollama para este modelo.
- Latencia y rendimiento: 176,5-177,2 ms por cierre en la version mixta y 193,7-194,4 ms en Q8_0, con cache de grafo NPU caliente; la primera ejecucion compila y almacena el grafo en `AXERA_CACHE_DIR` y es mas lenta que las posteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / configuración | Rendimiento publicado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Pi0.5-Base-AX8860-llama.cpp | 3,35B | Prefijo T=832; accion T=50 con 32 dims | 5,66 Hz (mixed) / 5,16 Hz (q8_0), cos acciones >= 0,9995 | gemma | GGUF en Hugging Face + binario ARM64 AX8860P |
| lerobot/pi05_base | no disponible en la informacion | no disponible | no disponible | gemma | Safetensors en Hugging Face |
| Sage-X2 AXT-8846M | 3,65B | no disponible | no disponible | proprietary | Sistema propietario |
| Qwen2-VL-7B | 7B | no disponible | no disponible | no disponible | Checkpoints de peso |

## Limitaciones y advertencias

- Es una politica robotica, no un asistente general: no genera texto ni sostiene conversaciones; su salida son acciones.
- Solo se documentan dos idiomas, chino e ingles; no hay evidencia de soporte en castellano.
- La simulacion de precision se compara unicamente con tensores de referencia en un flujo de tres camaras y una instruccion concreta; puede degradarse con entradas fuera de distribucion o con camaras o calibraciones distintas.
- La cuantizacion mixta introduce ligera perdida de fidelidad: RMSE 0,00572 y Max Abs 0,0303 frente a 0,00489 y 0,0358 en Q8_0; para control de precision se recomienda Q8_0.
- La licencia `gemma` impone restricciones del Gemma Terms of Use y las condiciones de la politica de uso prohibido; su uso comercial debe revisarse antes de poner en produccion.
- El modelo base puede alucinar instrucciones visuales o ignorar consignas ambiguas, como cualquier VLA; no hay garantia de seguridad en entorno fisico.
- La inferencia esta validada solo sobre AX8860/AX8860P con el binario precompilado; no hay resultados de rendimiento en otras NPU o GPU.
- El primer arranque compila grafos NPU y puede incumplir los tiempos de bucle listados en el README; es necesario calentar la cache `AXERA_CACHE_DIR`.

## Enlaces

- Modelo: https://huggingface.co/AXERA-TECH/Pi0.5-Base-AX8860-llama.cpp
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper: https://huggingface.co/papers/2504.16054 (arXiv:2504.16054)
- Backend: https://github.com/AXERA-TECH/llama.cpp-axera (rama `axera`, commit `21fcf1cf8`)
