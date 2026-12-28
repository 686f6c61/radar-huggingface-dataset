# changh95/pi0-base-p150

## Resumen

pi0-base-p150 es un paquete de megakernel persistente para el modelo de vision-lenguaje-accion (VLA) Pi-0 de Physical Intelligence, portado a hardware Tenstorrent Blackhole (chips p150 y QuietBox 2 p300c con grid Tensix escalable de 11×10). Lo desarrolla el usuario changh95 dentro del proyecto tt-lerobot, y toma los pesos de lerobot/pi0_base, el checkpoint base de Pi-0 publicado por Hugging Face LeRobot.

El paquete implementa tres etapas persistentes de ttnn.generic_op que se reproducen desde una unica traza Metal por bucket de prompt: vision (SigLIP-SO400M de 27 capas mas proyector multimodal), prefijo (PaliGemma-2B de 18 capas en prefill bidireccional que escribe 18 caches KV en bfp8 en L1 permanente) y el experto Pi-0 (denoiser Gemma-300M de 18 capas con flow-matching). El objetivo es ejecutar inferencia VLA de forma determinista y de baja latencia sobre aceleradores Tenstorrent, sin GPU, con latencias de 24-29 ms por paso de accion.

Es relevante porque demuestra inferencia VLA en produccion sobre silicio no-NVIDIA con paridad numerica frente a FP32 (PCC superior a 0,9995) y tasas de exito verificadas en simulacion cerrada (40% en ALOHA bimanual, 85% en LIBERO-Spatial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA compuesta: SigLIP-SO400M (27 capas, vision) + PaliGemma-2B (18 capas, prefill bidireccional) + Gemma-300M (18 capas, denoiser flow-matching) |
| Parametros totales | no disponible (el modelo base Pi-0 ronda los 3.300 M, pero la ficha no lo declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (buckets de prompt compilados de 32, 64, 128 y 224 tokens) |
| Tipos de cuantizacion | bfp8 para caches KV y etapas de atencion; precision de pesos no detallada |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | gemma |
| Formato de pesos | no disponible (pesos referenciados en lerobot/pi0_base; el repo de este paquete ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Pi-0: un backbone VLM (PaliGemma-2B, con vision SigLIP-SO400M) que procesa imagenes de camara y prompt de tarea, seguido de un modulo de accion basado en flow-matching con un transformer Gemma-300M que genera acciones continuas mediante integracion de Euler. En este port, las tres etapas se fusionan en un megakernel persistente con traza Metal unica por bucket de prompt, atencion FlashAttn por lotes de dos filas, operacion ROW_MOP con trid de profundidad 4 y caches KV en bfp8 residentes en L1. El numero de pasos de Euler (1 a 16, por defecto 10) se controla en tiempo de ejecucion mediante un buffer de control DRAM de 64 B, sin recaptura de traza.

No se detallan en la informacion disponible los datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El paquete es un port de inferencia sobre los pesos de lerobot/pi0_base y sus finetunes (BrunoM42/pi0_aloha_transfer_cube y lerobot/pi0_libero_finetuned_v044), no un reentrenamiento.

## Capacidades

- Generacion de acciones roboticas continuas a partir de observaciones visuales y un prompt de tarea (politica VLA).
- Control bimanual (ALOHA, ViperX TransferCube) y manipulacion de un brazo en LIBERO-Spatial.
- Entrada multimodal: 1 a 4 camaras RGB de 224×224 configuradas en compilacion.
- Inferencia determinista con paridad numerica frente a FP32 (PCC 0,9995-0,999774).
- Numero de pasos de denoising ajustable en tiempo de ejecucion (1 a 16 pasos Euler).
- Servidor HTTP FastAPI con endpoints /health, /info y /predict para integracion en bucles de control.
- No se documentan capacidades de texto general, tool calling, agentes ni multilingues; el modelo esta especializado en robotica.

## Casos de uso

- Control de robot bimanual en simulacion: ejecutar politicas Pi-0 en MuJoCo sobre ALOHA con latencia de 24,38 ms (41 Hz) por paso, adecuado para bucles de control en tiempo real.
- Evaluacion de manipulacion en LIBERO-Spatial: correr los 10 tasks de benchmark con 28,84 ms de mediana por llamada y 85% de exito, util para comparar politicas antes de pasar a hardware real.
- Prototipado de robots sobre Tenstorrent: usar el megakernel persistente para desplegar VLA sin GPU NVIDIA, aprovechando el grid Tensix 11×10 y la traza Metal unica.
- Servicio de inferencia robotica via HTTP: exponer /predict en un FastAPI local para que un planificador o un simulador remoto consulte acciones con un contrato estable.
- Investigacion de portabilidad de VLA: emplear el paquete como referencia para portar otros checkpoints Pi-0 (finetunes de LeRobot) a tt-metal cambiando solo la ruta de pesos.
- Validacion numerica de kernels: usar la metrica PCC frente a FP32 (superior a 0,9995) para verificar regresiones en kernels ttnn.generic_op antes de desplegar en robot fisico.
- Benchmarking de latencia por preset: medir medianas y percentiles p10/p90 (27,03-28,88 ms segun bucket de prompt y pasos) para dimensionar el presupuesto de control.

## Benchmarks y rendimiento

| Benchmark | Modo | Checkpoint | Exito | Latencia en dispositivo | PCC vs FP32 |
|---|---|---|---|---|---|
| ALOHA Sim (TransferCube bimanual) | Simulacion en bucle cerrado | BrunoM42/pi0_aloha_transfer_cube | 8/20 (40,0%) | 24,38 ms (41,0 Hz) | 0,999774 |
| LIBERO-Spatial (10 tasks × 2 episodios) | Simulacion en bucle cerrado | lerobot/pi0_libero_finetuned_v044 | 17/20 (85,0%), IC Wilson 95% [64,0%, 94,8%] | 28,84 ms de mediana en 337 llamadas | 0,9995+ |

Latencia por preset (1 chip Blackhole, 2 camaras, grid tensix 11×10):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| c2_l32_s32 | 27,03 ms | 26,99 ms | 27,07 ms |
| c2_l64_s32 | 27,04 ms | 26,98 ms | 27,12 ms |
| c2_l128_s32 | 27,36 ms | 27,31 ms | 27,45 ms |
| c2_l224_s32 | 27,93 ms | 27,85 ms | 27,99 ms |
| c2_l32_s64 | 27,83 ms | 27,74 ms | 27,94 ms |
| c2_l64_s64 | 27,91 ms | 27,82 ms | 27,96 ms |
| c2_l128_s64 | 28,32 ms | 28,19 ms | 28,45 ms |
| c2_l224_s64 | 28,88 ms | 28,79 ms | 29,04 ms |

Desglose por etapa: vision 5,74 ms, prefijo 12,01 ms, experto Pi-0 9,22-10,06 ms con N=10 pasos y ancho de banda sostenido de 330-360 GB/s.

## Requisitos de hardware

- Acelerador: 1 chip Tenstorrent Blackhole (p150 o QuietBox 2 p300c), con grid Tensix 11×10 (configurable a 12×10 en modo eth).
- No se ejecuta en GPU consumer: el paquete depende de tt-metal y ttnn, no de CUDA.
- VRAM: no disponible; la memoria relevante es L1/DRAM del chip Blackhole, con caches KV en bfp8 en L1 permanente.
- Despliegue: scripts/tt_env.sh 1chip 0 del repositorio tt-lerobot y servidor FastAPI (code/server/app.py) en el puerto 20000.
- Latencia: mediana de 27-29 ms por paso de accion segun preset y pasos de Euler (41 Hz en ALOHA, 28,84 ms en LIBERO).
- Throughput: no disponible mas alla del dato de frecuencia implicita de 41 Hz en el bucle ALOHA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0-base-p150 (este paquete) | no disponible (base Pi-0 ~3.300 M) | buckets de 32-224 tokens | ALOHA 40%, LIBERO-Spatial 85%; 24-29 ms en Blackhole | gemma | Hugging Face, repo 0,0 GB, 0 descargas |
| lerobot/pi0_base | ~3.300 M | no disponible | checkpoint base sin resultados publicados en esta ficha | gemma | Hugging Face LeRobot |
| BrunoM42/pi0_aloha_transfer_cube | no disponible | no disponible | 8/20 en ALOHA en este port | no disponible | Hugging Face |
| lerobot/pi0_libero_finetuned_v044 | no disponible | no disponible | 17/20 en LIBERO-Spatial en este port | no disponible | Hugging Face |

No se dispone de comparativas con otros modelos VLA (por ejemplo OpenVLA o pi0.5) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia gemma: existen restricciones y obligaciones de uso comercial que deben revisarse antes de desplegar en producto.
- El paquete no incluye pesos en el repositorio (tamano 0,0 GB); la inferencia depende de descargar checkpoints desde Hugging Face Hub.
- Dependencia fuerte de hardware Tenstorrent Blackhole y de las versiones de tt-metal/ttnn; no es portable a GPU sin otro port.
- La configuracion de camaras, buckets de prompt y grid Tensix es en tiempo de compilacion; cambiarla exige recompilar el megakernel.
- Los resultados de exito provienen de simulacion (MuJoCo y LIBERO) con muestras pequenas (20 episodios), con intervalos de confianza amplios (IC Wilson 95% [64,0%, 94,8%] en LIBERO).
- No hay datos de idiomas, sesgos ni comportamiento fuera de distribucion; es un modelo de robotica y no debe usarse como modelo de lenguaje general.
- El repo tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de adopcion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/pi0-base-p150
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Paper: https://arxiv.org/abs/2410.24164
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Checkpoint ALOHA: https://huggingface.co/BrunoM42/pi0_aloha_transfer_cube
- Checkpoint LIBERO: https://huggingface.co/lerobot/pi0_libero_finetuned_v044
- Demo ALOHA: https://huggingface.co/changh95/pi0-base-p150/resolve/main/demo/aloha_sim/pi0_alohatransfercube_v0_showcase.mp4
- Demo LIBERO: https://huggingface.co/changh95/pi0-base-p150/resolve/main/demo/pi0_libero_spatial.mp4
