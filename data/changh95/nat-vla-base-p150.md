# changh95/nat-vla-base-p150

## Resumen

`nat-vla-base-p150` es un paquete de despliegue optimizado para Tenstorrent Blackhole del modelo de vision-lenguaje-accion (VLA) NAT-VLA-450M, desarrollado por changh95 sobre el checkpoint base de ahad-j. El modelo resuelve el problema de ejecutar politicas roboticas multimodales con baja latencia sobre aceleradores de Tenstorrent en lugar de GPU convencionales, mediante un megakernel persistente de tres etapas que se reproduce desde trazas de Metal selladas.

La arquitectura combina un codificador visual SigLIP2 de 12 capas con un tronco LFM2-350M hibrido de 16 capas (10 ShortConv y 6 FullAttn) y un tokenizador causal de acciones NAT con vocabulario de 25.600 tokens. El paquete esta orientado a la malla escalable `11x10` de Tensix en un unico chip Blackhole (`p150` o QuietBox 2 `p300c`), con latencias medidas de 28,21 ms por llamada unificada (35,4 Hz en bucle cerrado) y paridad numerica practicamente exacta frente a PyTorch FP32.

Su relevancia actual radica en que demuestra inferencia VLA de ~450M de parametros sobre silicio no-GPU con una aceleracion de 28,9x respecto a CPU aislada, lo que abre la puerta a control robotico de alta frecuencia en hardware de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA hibrida: SigLIP2-768 (12 capas) + LFM2-350M hibrido (16 capas: 10 ShortConv + 6 FullAttn) + tokenizador causal de acciones NAT de 25.600 tokens |
| Parametros totales | ~450M (checkpoint base `ahad-j/nat-vla-450m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; buckets compilados de prompt de 64, 128 y 256 tokens |
| Tipos de cuantizacion | `bf16` (paridad exacta) y `bfp8` (decodificacion en 15,34 ms) |
| Idiomas soportados | no disponible |
| Licencia | `lfm1.0` (licencia `other` en Hugging Face) |
| Formato de pesos | Contenedor OCI `tt-model` con cache de modelo Tenstorrent; repo de 1,0 GB |

## Arquitectura y entrenamiento

El modelo es un VLA autorregresivo compuesto por tres modulos encadenados. Primero, un codificador visual SigLIP2 de 12 capas con dimension oculta 768 procesa dos camaras y proyecta las caracteristicas mediante un MLP projector. Segundo, un tronco LFM2-350M hibrido de 16 capas que alterna 10 capas ShortConv (convoluciones cortas) con 6 capas FullAttn (atencion completa). Tercero, un decodificador autorregresivo de 14 tokens sobre un vocabulario de acciones de 25.600 tokens que genera el chunk de acciones de 32x7 dimensiones.

En la parte de despliegue, el paquete implementa tres etapas persistentes de `ttnn.generic_op` reproducidas desde trazas de Metal selladas: `NAT_VISION` (3,05 ms), `NAT_PREFIX` (3,55 ms con bucket `b128`) y `NAT_DECODE` (21,63 ms para 14 tokens, 1,545 ms/token a 379,2 GB/s en `bf16`). El digest del codigo de kernel es `915bd15eaaf284e6`, con anillos ELF de 5 RISC de 49,8, 54,3 y 54,0 KiB, todos por debajo del limite de 128 KiB. El checkpoint base es `ahad-j/nat-vla-450m`, y existe una variante afinada para LIBERO-Spatial (`changh95/nat-vla-450m-libero-spatial`) cargable sin cambios en el kernel. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de acciones roboticas discretas: decodificacion autorregresiva de 14 tokens que producen chunks de acciones de 32x7.
- Percepcion visual multimodal con dos camaras de entrada mediante SigLIP2.
- Control en bucle cerrado en simulacion MuJoCo (LIBERO-Spatial), con 13/20 episodios exitosos (65,0%) sobre 10 tareas.
- Inferencia de baja latencia: 28,26 ms de mediana en dispositivo, equivalente a 35,4 Hz en bucle cerrado.
- Paridad numerica con PyTorch FP32: coincidencia exacta de 14 tokens en 70/70 casos en el checkpoint afinado y PCC de accion de 1,000000.
- Soporte de buckets de prompt de 64, 128 y 256 tokens compilados en el grafo.
- Modo de decodificacion `bfp8` para reducir la latencia de decodificacion a 15,34 ms.
- No se documentan capacidades de tool calling, agentes, matematicas ni multilingues en la informacion disponible.

## Casos de uso

- Control de manipulacion robotica en bucle cerrado: el modelo genera chunks de 32x7 acciones a 35,4 Hz sobre un unico chip Blackhole, adecuado para politicas de agarre y colocacion en entornos simulados como LIBERO-Spatial.
- Investigacion en VLA sobre hardware no-GPU: permite reproducir experimentos de politicas de vision-lenguaje-accion con paridad FP32 verificada (PCC 1,000000) sin depender de CUDA.
- Evaluacion comparativa de checkpoints: la variante afinada `nat-vla-450m-libero-spatial` se carga en el mismo megakernel sin cambios, lo que facilita medir el impacto de fine-tuning sobre el rendimiento.
- Prototipado de robots de bajo consumo: el paquete cabe en un chip `p150` o en un QuietBox 2 `p300c`, util para plataformas embebidas de robotica de escritorio.
- Validacion de cuantizacion en produccion: la conmutacion entre `bf16` y `bfp8` permite medir el compromiso entre latencia (21,63 ms frente a 15,34 ms de decodificacion) y precision de las acciones.
- Integracion en pipelines LeRobot: el paquete usa la libreria `lerobot` y el pipeline `robotics`, por lo que encaja en flujos de entrenamiento e inferencia del ecosistema HuggingFaceVLA.
- Benchmarking de traysectorias abiertas: el checkpoint base se ha evaluado sobre 470 frames reales de LIBERO-Spatial con PCC mediano de 0,999993, util para comparar politicas sin simulador.

## Benchmarks y rendimiento

| Benchmark | Modo | Checkpoint | Resultado | Latencia dispositivo / E2E | Paridad vs FP32 |
|---|---|---|---|---|---|
| LIBERO-Spatial (MuJoCo, 10 tareas x 2 episodios) | Bucle cerrado simulado | `changh95/nat-vla-450m-libero-spatial` | 13/20 (65,0%), IC Wilson 95% [43,29%, 81,88%] | 28,26 ms (35,4 Hz) / 45,59 ms | 70/70 (PCC 1,000000) |
| Trayectorias LIBERO-Spatial (470 frames) | Abierto, pretrain base | `ahad-j/nat-vla-450m` | 1.849/2.212 coincidencias exactas; 69/70 (98,6%) en casos no empate | 28,40 ms / 47,79 ms | PCC mediano 0,999993, MAE 0,00368 |

Desglose por etapa en un chip Blackhole (`11x10`):

| Etapa / Preset | Latencia mediana | p10 | p90 |
|---|---|---|---|
| `NAT_VISION` (SigLIP2 12L, 2 camaras) | 3,05 ms | 3,03 ms | 3,08 ms |
| `NAT_PREFIX` (LFM2 hibrido 16L, `b128`) | 3,55 ms | 3,53 ms | 3,57 ms |
| `NAT_DECODE` (14 tokens, 25,6k vocab) | 21,63 ms | 21,61 ms | 21,65 ms |
| Traza unificada `b64` / `b128` / `b256` | 27,52 / 28,20 / 30,81 ms | no disponible | no disponible |

No se han publicado resultados de benchmarks de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- Acelerador requerido: un chip Tenstorrent Blackhole (`p150` o QuietBox 2 `p300c`) con malla Tensix escalable `11x10`.
- La inferencia no se plantea sobre GPU; la comparativa de la model card es frente a CPU (28,9x de aceleracion respecto a CPU aislada de 814 ms).
- Tamano del repositorio: 1,0 GB, coherente con un modelo de ~450M de parametros en `bf16` mas artefactos de despliegue.
- Decodificacion en `bf16`: 21,63 ms para 14 tokens; en `bfp8`: 15,34 ms.
- Consumo de ancho de banda observado: 379,2 GB/s en la etapa de decodificacion.
- Despliegue mediante contenedor OCI `tt-model/nat-vla-base-p150:cb7eff2326fc`, con cache y catalogo de modelos Tenstorrent (`tt-model-cache`, `tt-model-catalog`, `tt-model-container`).
- No se documentan opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia E2E total: 45,59 ms en bucle cerrado con el checkpoint afinado; 47,79 ms en el benchmark de trayectorias abierto.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (VLA de ~450M en hardware Tenstorrent) mas alla de los dos checkpoints del propio proyecto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nat-vla-base-p150` (este paquete) | ~450M | buckets de 64/128/256 tokens | 28,21 ms unificados, 28,9x vs CPU | `lfm1.0` | Hugging Face, contenedor OCI |
| `ahad-j/nat-vla-450m` (checkpoint base) | ~450M | no disponible | PCC mediano 0,999993 en trayectorias abiertas | no disponible | Hugging Face |
| `changh95/nat-vla-450m-libero-spatial` (fine-tune) | ~450M | no disponible | 65,0% de exito en LIBERO-Spatial | no disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia total del hardware Tenstorrent Blackhole: el paquete esta compilado para una malla `11x10` concreta y no es portable a GPU sin recompilacion.
- El grid `worker_grid` y el numero de camaras (`2`) son parametros compilados, no de ejecucion; cambiar la configuracion requiere recompilar el megakernel.
- Solo se soportan los buckets de prompt 64, 128 y 256; prompts fuera de esos rangos pueden requerir recompilacion.
- La licencia `lfm1.0` (campo `other` en Hugging Face) impone condiciones que deben revisarse antes de un uso comercial; los terminos exactos no se detallan en la informacion disponible.
- Los idiomas soportados no estan documentados.
- La tasa de exito en LIBERO-Spatial es de 13/20 con un intervalo de confianza del 95% amplio ([43,29%, 81,88%]), lo que indica varianza alta con solo dos episodios por tarea.
- No hay datos publicados de MMLU, HumanEval ni GSM8K, por lo que no puede evaluarse su rendimiento en tareas de lenguaje general.
- La modelica de riesgos de alucinacion en textos no aplica directamente a una politica de acciones, pero no se documenta comportamiento fuera de distribucion ni sesgos conocidos.
- La cuantizacion `bfp8` reduce la latencia de decodificacion pero no se informa de su efecto sobre la tasa de exito en bucle cerrado.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/nat-vla-base-p150
- Checkpoint base: https://huggingface.co/ahad-j/nat-vla-450m
- Checkpoint afinado LIBERO-Spatial: https://huggingface.co/changh95/nat-vla-450m-libero-spatial
- Paper: https://arxiv.org/abs/2611.28873
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Demo LIBERO-Spatial (video): https://huggingface.co/changh95/nat-vla-base-p150/resolve/main/demo/libero_spatial/nat_vla_libero_spatial.mp4
- Demo benchmark abierto (video): https://huggingface.co/changh95/nat-vla-base-p150/resolve/main/demo/nat_vla_libero_spatial_benchmark.mp4
