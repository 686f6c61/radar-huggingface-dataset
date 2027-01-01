# changh95/vla-jepa-base-p150

## Resumen
vla-jepa-base-p150 es un paquete de despliegue, no un modelo entrenado desde cero: empaqueta un megakernel persistente y un contenedor OCI para ejecutar el modelo de robotica VLA-JEPA (base) sobre silicio Tenstorrent Blackhole, en concreto las tarjetas p150 y QuietBox 2 p300c. Lo publica el usuario changh95 dentro del port tt-lerobot, y los pesos proceden del checkpoint base lerobot/VLA-JEPA-Pretrain, con checkpoints de demostracion para SimplerEnv y LIBERO.

El pipeline es de tres etapas persistentes compiladas en tt-metal/ttnn: torre de vision Qwen3-VL-2B de 24 capas (Stage VISION), LM Qwen3-VL-2B de 28 capas que produce la condicion [32, 2048] (Stage PREFIX) y un DiT-B de 16 capas que ejecuta N pasos Euler en tiempo de ejecucion (Stage EXPERT). La propuesta de valor es la latencia: entre 11,06 ms y 14,16 ms de replay en un unico chip Blackhole para configuraciones de 2 camaras, lo que permite control cerrado a 68-88 Hz sin recapturar la traza de Metal.

Es relevante porque traslada un modelo vision-language-action de la investigacion a un acelerador no GPU con un contrato de despliegue reproducible (digest de kernel 473984a637acb8ae, imagen OCI concreta y servidor HTTP), algo poco frecuente en el ecosistema de robotica open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 3 etapas: Qwen3-VL-2B Vision Tower (24 capas) + Qwen3-VL-2B LM (28 capas) + DiT-B de 16 capas con difusion (pasos Euler) |
| Parametros totales | no disponible (el repo ocupa 5,2 GB; no se desglosa el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; buckets de prompt compilados de 160, 224, 256, 288 y 320 tokens |
| Tipos de cuantizacion | bfloat8_b (bfp8) en 8 bancos; PCC frente a FP32 de 0,9994-0,9996 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (pesos referenciados en lerobot/VLA-JEPA-Pretrain) |

## Arquitectura y entrenamiento
La arquitectura combina un backbone vision-language Qwen3-VL-2B con un modulo de accion basado en difusion (DiT-B, 16 capas). En la implementacion para Blackhole, la torre de vision de 24 capas incluye 3 modulos DeepStack y merger final, con gather unicast Row-Hub y relay_row sobre 8 bancos bfp8; tarda 4,04 ms. La etapa PREFIX ejecuta las 28 capas del LM hasta la pre-final-norm y entrega una condicion de forma [32, 2048] en 6,55 ms a 228,7 GB/s, con SwiGLU half-sync y calculo de la ultima fila de la capa 27 unicamente. La etapa EXPERT ejecuta el DiT-B en 8x6 nucleos con un ctrl_buf de 64 B en DRAM, a 2,82 ms con N=4 y 175,8 GB/s, permitiendo cambiar N entre 1 y 16 sin recapturar la traza.

Las tres etapas usan ttnn.generic_op persistentes reproducidas desde una unica traza de Metal por bucket de prompt; los anillos ELF de 5 RISC ocupan 68,3, 61,9 y 80,6 KiB, por debajo del limite de 128 KiB. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Robtica de manipulacion extremo a extremo: genera acciones a partir de 1 o 2 camaras y un prompt de tarea (pipeline robotics).
- Percepcion visual en dos camaras con torre de vision Qwen3-VL-2B y fusiones DeepStack.
- Generacion de acciones por difusion con numero de pasos Euler configurable en ejecucion (1 a 16).
- Control en bucle cerrado en simuladores: rollouts verificados en SimplerEnv Bridge WidowX (SAPIEN 2.2) y LIBERO-Spatial (MuJoCo).
- Serving HTTP con endpoints /health y /info y paquete en contenedor OCI para despliegue reproduccible.
- Compatibilidad con checkpoints de demostracion distintos (SimplerEnv, LIBERO) cambiando la variable HF_MODEL.
- Soporte de multiples buckets de prompt y configuraciones de camaras sin recompilar trazas (recompilacion necesaria solo si cambian worker_grid, num_cameras o prompt_buckets).
- No hay en la informacion disponible indicios de tool calling, modo de razonamiento explicito, audio ni capacidades multilingues declaradas.

## Casos de uso
- Control de brazo WidowX en simulacion con bucle cerrado a 88 Hz: con 11,38 ms de latencia en dispositivo y 18,60 ms por HTTP, el modelo puede sostener politicas reactivas de recogida y colocacion de objetos validas en SimplerEnv.
- Evaluacion de tareas de LIBERO-Spatial en MuJoCo: el checkpoint LIBERO alcanza 20/20 con 13,32 ms de dispositivo y 15,02 ms extremo a extremo, adecuado para suites de regresion de politicas en cada cambio de checkpoint.
- Benchmark de hardware alternativo al ecosistema GPU: sirve para medir latencias reales de un VLA sobre un chip Blackhole de 11x10 nucleos, con informes de paridad numerica frente a FP32 (PCC 0,9995).
- Despliegue integrado en una celula robotica de laboratorio: el contenedor OCI arranca con docker run sobre /dev/tenstorrent/0 y expone un servidor HTTP que un controlador externo puede consultar en local a traves del puerto 20000.
- Prototipado de inferencia con presupuesto de latencia acotado: los presets c2_b224_n1 (11,06 ms) y c2_b224_n4 (13,09 ms) permiten ajustar el compromiso entre precision de la difusion (N=1 frente a N=4) y tiempo por paso.
- Auditoria de despliegues de modelos de robotica: el digest de kenerl (473984a637acb8ae), la imagen con sha256 fijo y los manifiestos de kernel permiten verificar que el binario ejecutado corresponde al publicado.
- Investigacion sobre compilacion de megakernels: los autores o terceros pueden reutilizar la division en tres etapas persistentes y el esquema ctrl_buf para portar otros modelos VLA a tt-metal.

## Benchmarks y rendimiento
Resultados de los demos de bucle cerrado publicados por el autor:

| Benchmark | Checkpoint | Tasa de exito | Latencia dispositivo | Latencia extremo a extremo | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| SimplerEnv Bridge WidowX (4 tareas) | lerobot/VLA-JEPA-SimplerEnv | 11/20 (55,0 %) | 11,38 ms (88 Hz) | 18,60 ms HTTP | 0,999514 |
| LIBERO-Spatial (10 tareas x 2 episodios) | lerobot/VLA-JEPA-LIBERO | 20/20 (100,0 %) | 13,32 ms (68 Hz) | 15,02 ms | 0,9994-0,9996 |

Desglose de SimplerEnv por tarea: spoon_on_towel 3/5, carrot_on_plate 3/5, stack_cube 2/5, put_eggplant_in_basket 3/5. Intervalo de confianza de Wilson al 95 % para LIBERO-Spatial: [83,9 %, 100,0 %].

Replay por preset en 1 chip Blackhole (2 camaras, dispatch tensix):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| c2_b224_n1 | 11,06 ms | 11,02 ms | 11,08 ms |
| c2_b256_n1 | 11,44 ms | 11,40 ms | 11,45 ms |
| c2_b224_n4 (por defecto) | 13,09 ms | 13,05 ms | 13,11 ms |
| c2_b256_n4 | 13,45 ms | 13,41 ms | 13,48 ms |
| c2_b288_n4 | 13,75 ms | 13,71 ms | 13,77 ms |
| c2_b320_n4 | 14,16 ms | 14,13 ms | 14,19 ms |
| c2_b224_n10 | 17,09 ms | 17,08 ms | 17,11 ms |
| c2_b320_n10 | 18,16 ms | 18,13 ms | 18,20 ms |

Prueba de humo en silicio real: arranque en frio mas 4 trazas de Metal en 23,36 s; 13,82 ms de dispositivo (16,64 ms de servidor) con N=4 y 11,74 ms de dispositivo (14,49 ms de servidor) con N=1.

## Requisitos de hardware
- Acelerador objetivo: 1 chip Tenstorrent Blackhole con rejilla 11x10 (tarjeta p150 o QuietBox 2 p300c). Tambien existe modo 12x10 con dispatch por ethernet.
- No necesita GPU NVIDIA ni VRAM convencional: la memoria de trabajo se gestiona con hugepages de 1 GiB (montaje /dev/hugepages-1G) y el cache de tt-metal.
- Tamano del artefacto: repositorio de 5,2 GB; los pesos se descargan aparte desde el Hub al cache local.
- Despliegue: contenedor OCI tt-model/vla-jepa-base-p150:845ad55cdf1d lanzado con docker run sobre /dev/tenstorrent/0, o via tt-model serve changh95/vla-jepa-base-p150. Alternativa: servidor Python/FastAPI del repositorio tt-lerobot.
- Emparejamiento de recursos: la etapa VISION usa 8 bancos bfp8 y la EXPERT una particion de 8x6 nucleos; la rejilla completa 11x10 queda ocupada por el megakernel.
- Latencia y rendimiento: de 11,06 ms a 18,16 ms de replay segun preset, es decir, entre 88 Hz y aproximadamente 55 Hz de frecuencia de control cerrada; overhead de servidor HTTP de unos 1,7 a 7,2 ms segun configuracion.
- No se han documentado requisitos de memoria DDR/HBM en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vla-jepa-base-p150 (este) | no disponible (repo de 5,2 GB) | buckets de prompt 160-320 tokens | 55 % en SimplerEnv Bridge, 100 % en LIBERO-Spatial; 11-14 ms por paso en Blackhole | Apache 2.0 | Hub de Hugging Face y imagen OCI |
| lerobot/VLA-JEPA-Pretrain | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en esta ficha | Hugging Face, pesos base referenciados por este paquete |
| lerobot/VLA-JEPA-SimplerEnv | no disponible | no disponible | 11/20 en SimplerEnv Bridge usado desde este paquete | no disponible en esta ficha | Hugging Face |
| lerobot/VLA-JEPA-LIBERO | no disponible | no disponible | 20/20 en LIBERO-Spatial usado desde este paquete | no disponible en esta ficha | Hugging Face |

La informacion proporcionada no incluye otros modelos VLA comparables con especificaciones detalladas, por lo que la comparativa se limita a la propia familia VLA-JEPA; el resto de datos figura como no disponible.

## Limitaciones y advertencias
- Es un paquete de ejecucion especifico de hardware: sin un chip Blackhole (p150 o p300c) no hay forma de ejecutar el megakernel; no se documenta ruta alternativa en GPU.
- El contenedor requiere acceso a /dev/tenstorrent/0, ipc host y hugepages de 1 GiB, lo que restringe su uso en entornos con contenedores aislados o en la nube.
- Los parametros compilados (worker_grid, num_cameras, prompt_buckets) no se pueden cambiar en caliente; solo num_steps es ajustable en ejecucion. Cambiar el resto exige recompilar trazas.
- Los prompts se truncan o encajan en buckets de 160 a 320 tokens: no hay evidencia de soporte para instrucciones largas ni para contextos extensos.
- La tasa de exito en SimplerEnv Bridge es del 55 % (11/20) y la tarea stack_cube cae a 2/5, por lo que no es adecuado como politica de produccion sin validacion adicional en la tarea concreta.
- La validacion publicada es exclusivamente en simulacion (SAPIEN 2.2 y MuJoCo); no hay resultados en robot real en la informacion disponible.
- Los resultados de paridad numerica (PCC 0,9994-0,9996) son frente a una referencia FP32 concreta; no se documenta el efecto de la cuantizacion bfp8 en el exito de la tarea.
- La model card no detalla sesgos, composicion del dataset de entrenamiento ni riesgos de alucinacion en la salida de acciones; el comportamiento en entradas fuera de distribucion es desconocido.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion; conviene verificar la licencia de los pesos base lerobot/VLA-JEPA-Pretrain y de los checkpoints de demostracion, que no se detalla en la informacion disponible.
- El numero de descargas y likes del repositorio es 0, lo que indica una adopcion todavia muy baja y poca validacion por terceros.
- No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/changh95/vla-jepa-base-p150
- Pesos base: https://huggingface.co/lerobot/VLA-JEPA-Pretrain
- Checkpoint SimplerEnv: https://huggingface.co/lerobot/VLA-JEPA-SimplerEnv
- Checkpoint LIBERO: https://huggingface.co/lerobot/VLA-JEPA-LIBERO
- Paper: https://arxiv.org/abs/2602.10098
- Port de codigo: https://github.com/changh95/tt-lerobot
- Demo SimplerEnv (README): demo/simplerenv/README.md (relativo al repositorio)
- Demo SimplerEnv (manifiesto): demo/simplerenv/manifest.json (relativo al repositorio)
- Demo LIBERO (README): demo/README.md (relativo al repositorio)
- Demo LIBERO (manifiesto): demo/manifest.json (relativo al repositorio)
- Video SimplerEnv: https://huggingface.co/changh95/vla-jepa-base-p150/resolve/main/demo/simplerenv/vla_jepa_simplerenv_bridge.mp4
- Video LIBERO-Spatial: https://huggingface.co/changh95/vla-jepa-base-p150/resolve/main/demo/vla_jepa_libero_spatial.mp4
- Resultado de la prueba de humo: smoke_result.json (relativo al repositorio)
- Manifiesto de kernel: tt_kernel_manifest.json (relativo al repositorio)
