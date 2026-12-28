# AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp es una distribucion cuantizada del modelo Qwen4-35B-A3B de Qwen empaquetada en GGUF para ejecutarse con llama.cpp y la extension ggml-axera sobre los aceleradores NPU AX8860 y AX8860P de AXERA. No es un modelo nuevo en sentido estricto: es un artefacto de despliegue optimizado que conserva las capacidades del modelo base (MoE de 256 expertos con 8 activos, entrada de texto e imagen y hasta 256K tokens de contexto) y anade kernels especificos para NPU, cuantizacion NVFP4/MXFP8 y decodificacion especulativa nativa.

La relevancia del repositorio reside en su ingenieria de inferencia: incluye DFlash2, un esquema de decodificacion especulativa sin perdida (5 capas draft en NPU predicen 7 tokens y un kernel Verify8 de 40 capas valida 8 posiciones en paralelo), concurrencia de 1 a 8 usuarios con pooling de KV y cache de prefijos multi-turno LCP. Los resultados publicados por el autor se miden en tokens por segundo, no en benchmarks academicos.

El repositorio tiene 15.747 descargas y 3 likes, ocupa 72,5 GB y se publico el 4 de diciembre de 2026. Su licencia no aparece declarada en los metadatos del Hub, lo que condiciona su evaluacion para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), base Qwen4-35B-A3B; inferencia via llama.cpp + ggml-axera |
| Parametros totales | 56.376.731.520 segun metadatos del Hub (etiqueta del autor: 35B-A3B) |
| Parametros activos | 3B (8 de 256 expertos activos, segun la model card) |
| Longitud de contexto | Hasta 256K (262.144); presets de 32K, 128K y 256K |
| Tipos de cuantizacion | NVFP4, MXFP8 (capas densas sin degradacion), Q4E indicado en variables de entorno, GGUF |
| Idiomas soportados | Chino y ingles (lista `language` de la model card); no hay declaracion sobre otros idiomas |
| Licencia | No disponible |
| Formato de pesos | GGUF (single-file, con carga directa a CMM); pipeline `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 256 expertos con 8 activos (3B activos sobre 35B nominales), segun la etiqueta del autor. El paquete añade por encima una pila de inferencia propia de AXERA: carga de un unico GGUF directamente en memoria CMM mediante particiones alineadas con paginas de 512 lineas, preload de memorias multi-pagina (`pre_gdn_4096`, `pre_qsa_dense_2048`, `pre_moe_tp4_ocm`), kernel de decodificacion sin copia `dec_head_nvfp4_argmax` y cuantizacion NVFP4/MXFP8 con las capas densas a precision MXFP8 sin degradacion.

La innovacion principal es DFlash2, la decodificacion especulativa. Se apoya en el borrador RadixArk/Qwen4-35B-A3B-Dflash2 con `block_size=8` y `n_max=7`: cinco capas draft en NPU proponen 7 tokens y un kernel Verify8 de 40 capas valida 8 posiciones en una sola pasada. La model card indica que el resultado es sin perdida y que existe un control adaptativo que revierte a decodificacion nativa cuando la tasa de aceptacion es baja o la entropia es alta, sin consumo extra de memoria. Opcionalmente el modelo puede activar modo de razonamiento configurable (off, low, high, xhigh) y se puede desactivar la especulacion con `MTP=0`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Cabe recordar que el repositorio de AXERA es una distribucion cuantizada, no un entrenamiento nuevo.

## Capacidades

- Generacion de texto conversacional en chino y en ingles.
- Razonamiento matematico y derivaciones simbolicas: la model card reporta un caso de desarrollo de la serie de Maclaurin hasta el termino x^7 con 1.311 tokens generados.
- Generacion de codigo: SVG animado autocontenido como prueba representativa y generacion de codigo largo en contextos de 128K y 255K.
- Comprension de imagen y texto: `pipeline_tag` es `image-text-to-text` y la CLI admite `sh run.sh -i bus.jpg ...`; no se especifican detalles del codificador visual.
- Tool calling y function calling: los presets `agent-think-low` y `single-128k-think` estan pensados para agentes y clientes MCP; la model card menciona un test con matriz de 40 herramientas en cuatro niveles de razonamiento.
- Razonamiento de multiples pasos: modo de razonamiento con niveles `off`, `low`, `high` y `xhigh` mediante variables `REASONING` y `REASONING_EFFORT`.
- Servidor compatible con la API de OpenAI: endpoint `/v1/chat/completions` con parametros estandar.
- Concurrencia multiusuario (1 a 8 vias) con pool de KV compartido y cache de prefijos multi-turno (LCP) para cambio rapido entre sesiones.

## Casos de uso

- Servicio de chat en produccion sobre equipos de borde: `run.sh -s` expone un endpoint compatible con OpenAI en el propio dispositivo AX8860; con el preset `default` (32K de contexto y DFlash2) se obtienen 168,3 t/s en codigo y 96,7 t/s en chino segun las mediciones del autor, suficiente para atender usuarios individuales sin GPU.
- Agent de programacion con clientes MCP: el preset `agent-think-low` combina 128K de contexto, razonamiento `low` y DFlash2, y en la matriz de 40 herramientas reporta entre 185,5 y 198,8 t/s con 4 de 4 pruebas superadas; encaja en flujos de asistente de codigo con multiples herramientas.
- Analisis de documentos largos: con 128K de prefill a 3.499 t/s (8K) o 3.308 t/s (32K) y 2.654 t/s en 128K, el coste de ingerir un informe extenso es de decenas de segundos; la recuperacion en ventanas de 39K a 200K se declara completa al 100% en la prueba de aguja en pajar.
- Atencion al cliente multi-turno: la cache LCP permite volver a una sesion de 46K tokens en 146 ms y continuar un dialogo de 4,2K tokens con un TTFT de 157 ms, con 24/24 pruebas superadas en un estres de 24 rondas sin fugas de CMM.
- Despliegue multiusuario en un solo dispositivo: con `-np 4` el throughput agregado es de 342 a 446,2 t/s (88,7 a 119,3 t/s por usuario) y con `-np 8` llega a 429,1 t/s en codigo; sirve para equipos pequenos que requieren inferencia concurrente sin clúster.
- Entrada multimodal ligera: el modelo recibe imagen y texto por CLI (`sh run.sh -i bus.jpg "..."`), adecuado para descripcion de imagenes o preguntas sobre capturas en entornos donde no se dispone de GPU.
- Generacion de codigo de gran tamano en contexto extendido: con 128K o 255K de ventana reporta 112,5 y 85,5 t/s al generar 1K tokens de codigo, util para tareas de edicion de repositorios completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de throughput propias en el dispositivo AX8860 con `--reasoning off` y `temp=0.0`:

| Escenario | Sin especulacion | Con DFlash2 | Mejora / nota |
|---|---:|---:|---|
| Matematicas (Maclaurin, 1.311 tokens) | 67,2 t/s | 222,4 t/s | 3,31x, aceptacion 89,2% |
| Codigo (SVG animado, 1.024 tokens) | 66,8 t/s | 168,3 t/s | 2,52x |
| Chino tecnico | 68,4 t/s | 96,7 t/s | 1,41x, aceptacion 29,2% |
| Ingles tecnico (alta entropia) | 68,7 t/s | 71,3 t/s | 1,04x, control adaptativo activado |
| Agent MCP, 40 herramientas, niveles off/low/high/xhigh | no disponible | 185,5–198,8 t/s | 4/4 superadas |
| Generacion de codigo 1K con 128K / 255K de contexto | no disponible | 112,5 / 85,5 t/s | servicio a 256K |

Prefill y decodificacion base (sin especulacion, `-b 4096 -ub 4096`):

| Contexto | Prefill | Decode |
|---|---:|---:|
| 4K | 4.384 t/s | 66,1–70,1 t/s |
| 8K | 3.499 t/s | no disponible |
| 32K | 3.308 t/s | no disponible |
| 128K | 2.654 t/s (46,6 s) | 61,0 t/s |

Otros datos de la model card: 4 vias concurrentes con 342–446,2 t/s agregados, 8 vias con 234,4–446,4 t/s, 256K de KV ocupando 5,2 GB de CMM, arranque en frio de 14,9 a 20 s con `PLE_CMM=0` (pico de memoria del sistema de 1,72 GiB) y 61,6 MiB por punto de control de cache LCP.

## Requisitos de hardware

- Plataforma objetivo: NPU AX8860 o AX8860P de AXERA con SDK V0.9.0 o superior; el modelo no esta pensado para CUDA.
- Memoria: el repositorio pesa 72,5 GB en disco. El preset `single-128k` declara 20,3 GiB de CMM para la tabla de embeddings n-gram PLE (se puede desactivar con `GGML_AXERA_Q4E_PLE_CMM=0` y pasar a cache de disco). El preset `multi-8-256k` declara 28 GB de CMM para el pool KV unificado. El pico de memoria del sistema en arranque en frio es de aproximadamente 1,72 GiB.
- No cabe en GPU de consumo: la ruta de ejecucion es ggml-axera sobre NPU; la informacion no documenta una via CUDA o ROCm para estos pesos.
- Despliegue: `llama.cpp` con backend ggml-axera, scripts `run.sh`, `bench.sh`, `llama-completion` y gestion mediante `ax-model-manager` a partir de v0.8.5 (v0.8.6 anade cambio de `PLE_CMM` desde interfaz web).
- Latencia: arranque en frio de 14,9 a 20 s con `PLE_CMM=0` y de alrededor de 42 s con `PLE_CMM=auto` (carga secuencial de 20,3 GiB); TTFT de 157 ms en continuacion de 4,2K tokens con cache LCP; cambio de sesion de 46K en 146 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp | 56,4B en metadatos del Hub, 3B activos (MoE) | Hasta 256K | Solo throughput en AX8860 (hasta 222,4 t/s en matematicas con DFlash2) | No disponible | GGUF en Hugging Face, requiere NPU AX8860 |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B segun el nombre | No disponible en esta ficha | No disponible | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (borrador usado por DFlash2) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la documentacion disponible; no se dispone de datos de terceros equivalentes para una comparacion numerica.

## Limitaciones y advertencias

- Licencia no declarada en los metadatos del Hub: no se puede confirmar la legalidad del uso comercial ni la redaccion de restricciones del modelo base Qwen4-35B-A3B, por lo que conviene verificar la licencia del repositorio de Qwen antes de desplegar.
- Dependencia hardware: los pesos estan orientados a NPU AX8860/AX8860P con SDK V0.9.0 o superior; no hay ruta documentada para GPU o CPU convencional.
- Idiomas: solo se declaran chino e ingles; el comportamiento en castellano u otros idiomas no esta evaluado y no hay benchmarks de calidad que lo respalden.
- Riesgo de alucinacion: el autor no publica evaluaciones de fidelidad, calibracion ni tasas de alucinacion; las mediciones son de velocidad, no de precision.
- Beneficio de especulacion dependiente del dominio: en ingles de alta entropia la mejora baja a 1,04x con una aceptacion del 18,6%, por lo que el rendimiento real varia notablemente segun la tarea.
- Carga de memoria: la tabla PLE de 20,3 GiB en CMM puede resultar excesiva en dispositivos compartidos; en el preset de 8 vias y 256K se declaran 28 GB de CMM.
- Etiquetas think: el modo de razonamiento se controla por variables de entorno (`REASONING`, `REASONING_EFFORT`); con `--reasoning off` el modelo no emite ese bloque, pero activarlo cambia la salida y el coste de tokens.
- Repositorio joven y poco contrastado: 3 likes y 15.747 descargas en tres semanas desde su publicacion; conviene reproducir los benchmarks con `bench.sh` en el hardware propio antes de tomar decisiones.
- No se documentan detalles del componente de vision ni el numero de tokens de imagen; las confirmaciones sobre imagen-texto se basan en la etiqueta de pipeline y en la CLI del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador de especulacion: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Gestor de despliegue: https://github.com/AXERA-TECH/ax-model-manager
- README en ingles: README_EN.md dentro del repositorio de la model card
- Paperes, blogs y demos adicionales: no disponibles en la informacion proporcionada
