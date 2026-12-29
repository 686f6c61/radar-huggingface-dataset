# changh95/nat-vla-base-p150

## Resumen

nat-vla-base-p150 es un paquete de despliegue en formato megakernel persistente para el modelo NAT-VLA-450M, un modelo de vision-lenguaje-accion (VLA) orientado a robotica. Lo publica el usuario changh95 en Hugging Face y esta pensado especificamente para hardware de Tenstorrent Blackhole (chips p150 y QuietBox 2 p300c), con una malla Tensix escalable de 11x10. El modelo base, ahad-j/nat-vla-450m, combina un codificador de vision SigLIP2 de 12 capas con un transformer hibrido LFM2-350M de 16 capas (10 ShortConv y 6 FullAttn) y un tokenizador causal de acciones NAT de 25.600 tokens.

El problema que resuelve es la ejecucion de inferencia VLA con latencia muy baja fuera de GPUs convencionales: el paquete reejecuta tres etapas persistentes de `ttnn.generic_op` desde trazas Metal selladas, logrando 28,21 ms por llamada unificada en `b128`, lo que supone 28,9x frente a una CPU aislada y 74,3x frente a CPU FP32 en vivo. Es relevante ahora porque muestra una via viable para desplegar modelos VLA en aceleradores especializados de bajo consumo en lugar de GPUs de centro de datos.

El checkpoint es un base pretrain multi-robot pensado para fine-tuning antes de un despliegue en lazo cerrado; la propia tarjeta del modelo advierte que la evaluacion realizada es en lazo abierto y que una sonda cero-shot en LIBERO confirmo 0/2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: SigLIP2 (12 capas, vision) + LFM2-350M (16 capas, 10 ShortConv + 6 FullAttn) + tokenizador causal de acciones NAT de 25.600 tokens |
| Parametros totales | 450M (segun el modelo base ahad-j/nat-vla-450m) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (buckets de prompt compilados de 64, 128 y 256 tokens) |
| Tipos de cuantizacion | bf16 (paridad exacta) y bfp8 para el decodificador |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | no disponible en la informacion proporcionada (libreria lerobot, repo de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo base NAT-VLA-450M sigue un esquema VLA en tres bloques. El bloque de vision es un SigLIP2-768 de 12 capas con un proyector MLP que procesa dos camaras. El bloque de lenguaje es un LFM2-350M hibrido de 16 capas, compuesto por 10 capas ShortConv (convolucionales de estado) y 6 capas de atencion completa. La salida es un decodificador autoregresivo sobre un tokenizador causal de acciones NAT de 25.600 tokens, que genera chunks de acciones en 14 tokens.

El paquete nat-vla-base-p150 no reentrena el modelo: lo porta a Tenstorrent Blackhole mediante tres etapas persistentes ejecutadas sobre `ttnn.generic_op` y reproducidas desde trazas Metal selladas (`NAT_VISION`, `NAT_PREFIX` y `NAT_DECODE`), con codigo fuente de kernel con digest `915bd15eaaf284e6` y anillos ELF de 5 RISC (49,8 / 54,3 / 54,0 KiB, por debajo de 128 KiB). El decodificador puede ejecutarse en bf16 (21,63 ms para 14 tokens, 1,545 ms/token a 379,2 GB/s) o en bfp8 (15,34 ms). Los detalles de datos de entrenamiento del checkpoint base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion autoregresiva de acciones roboticas discretas: 14 tokens por paso sobre un vocabulario de 25.600 tokens de accion.
- Percepcion visual con dos camaras simultaneas mediante el codificador SigLIP2-768 de 12 capas.
- Condicionamiento por prompt de texto (buckets de 64, 128 y 256 tokens).
- Ejecucion hibrida con capas ShortConv y de atencion completa para capturar dependencias de contexto.
- Inferencia de baja latencia en chip Tenstorrent Blackhole con malla Tensix de 11x10.
- Servidor HTTP FastAPI incluido en el repositorio de port (endpoints `/health`, `/info` y `/predict`).
- No hay indicacion de soporte para tool calling, agentes, capacidades multilingues ni vision generativa de imagenes.

## Casos de uso

- Control de manipulacion robotica en bucle abierto y praxis de validacion: el modelo genera chunks de 14 tokens correspondientes a 32x7 acciones, lo que permite comparar trayectorias predichas frente a referencia en entornos como LIBERO-Spatial antes de pasar a control real.
- Prototipado de politicas VLA de bajo coste en hardware Tenstorrent: un chip Blackhole p150 con malla 11x10 ejecuta una llamada completa en 28,21 ms, lo que hace viable iterar sobre condiciones de camara y prompts sin GPU de centro de datos.
- Fine-tuning multi-robot: al ser un checkpoint base pretrain, se puede adaptar a brazos concretos y tareas especificas antes de llevarlo a un sistema en lazo cerrado.
- Despliegue en robotica de borda con limitaciones de consumo: la inferencia cabe en una tarjeta Tenstorrent p150 o en una QuietBox 2 p300c con dos camaras, lo que facilita estaciones de trabajo compactas.
- Servicio HTTP interno de prediccion de acciones: el servidor FastAPI con `/predict` permite integrar el modelo en un pipeline de control externo que envia imagenes y prompt y recibe acciones en milisegundos.
- Banco de pruebas de paridad numerica CPU-GPU-acelerador: el paquete documenta comparaciones exactas (1.849/2.212 coincidencias exactas y PCC mediano 0,999993) que sirven como referencia de validacion para portes propios.
- Investigacion en tokenizacion de acciones: el tokenizador NAT de 25.600 tokens y el esquema de decodificacion de 14 tokens sirven de base para experimentos sobre discretizacion de acciones roboticas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Latencia `NAT_VISION` (12L SigLIP2, 2 cams) | 3,05 ms (p10 3,03 / p90 3,08) | Aislado |
| Latencia `NAT_PREFIX` (16L LFM2, b128) | 3,55 ms (p10 3,53 / p90 3,57) | 10 ShortConv + 6 FullAttn |
| Latencia `NAT_DECODE` (14 tokens, 25,6k vocab) | 21,63 ms (p10 21,61 / p90 21,65) | 1,545 ms/tok a 379,2 GB/s en bf16 |
| Decodificacion en bfp8 | 15,34 ms | Menor precision |
| Traza unificada b64 / b128 / b256 | 27,52 / 28,20 / 30,81 ms | 28,9x frente a CPU (814 ms) |
| Evaluacion LIBERO-Spatial en lazo abierto | 470 fotogramas de Blackhole, 158 keyframes | Comparado frente a PyTorch FP32 |
| Paridad de tokens NAT | 1.849/2.212 exactos; 69/70 = 98,6% en no-empates | Frente a FP32 |
| Paridad de acciones decodificadas (32x7) | PCC mediano 0,999993; media 0,999694; MAE 0,00368 | Frente a PyTorch FP32 |
| Sonda cero-shot en lazo cerrado LIBERO | 0/2 a 28,4 ms/llamada | No usar sin fine-tuning |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son de latencia y paridad del port, no de calidad de tarea.

## Requisitos de hardware

- VRAM/hardware objetivo: chip Tenstorrent Blackhole p150 o QuietBox 2 p300c, con malla Tensix escalable de 11x10; el paquete no esta preparado para GPUs convencionales.
- Memoria/ancho de banda del acelerador: 379,2 GB/s medidos durante la decodificacion en bf16.
- Tamano de pesos: el repositorio en Hugging Face ocupa 0,0 GB, por lo que los pesos se descargan del checkpoint base ahad-j/nat-vla-450m.
- Configuracion compilada: `worker_grid = 11x10`, `num_cameras = 2`, `prompt_buckets = (64, 128, 256)`.
- Opciones de despliegue: servidor FastAPI del port changh95/tt-lerobot (`code/server/app.py --weights ahad-j/nat-vla-450m --port 20000`), con entorno `scripts/tt_env.sh 1chip 0`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,21 ms por llamada en `b128`, 27,52 ms en `b64` y 30,81 ms en `b256`; no se publica throughput agregado en peticiones por segundo.
- No cabe en GPUs de consumo como RTX 4090 sin un port diferente: la informacion disponible solo describe la ejecucion en Tenstorrent Blackhole.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. El paquete es un port especifico de ahad-j/nat-vla-450m a Tenstorrent Blackhole y no se ofrecen cifras de alternativas VLA del mismo tamano.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nat-vla-base-p150 | 450M (base ahad-j/nat-vla-450m) | buckets de 64/128/256 tokens | 28,21 ms/llamada (b128) en Blackhole | lfm1.0 | Tenstorrent Blackhole |
| ahad-j/nat-vla-450m | 450M | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo base es un checkpoint pretrain multi-robot: la tarjeta avisa explicitamente de que debe fine-tunearse antes de un despliegue en lazo cerrado. Una sonda cero-shot en LIBERO dio 0/2 a 28,4 ms por llamada.
- La evaluacion presentada es un benchmark de trayectorias en lazo abierto (no simulacion en lazo cerrado), por lo que no muestra el rendimiento real del control.
- El paquete esta acoplado al hardware Tenstorrent Blackhole (`p150` y `p300c`) y a trazas Metal selladas; no se documenta portabilidad a CUDA ni a otros aceleradores.
- La licencia es lfm1.0 (etiquetada como "other" en el repositorio), por lo que hay que revisar las condiciones de uso comercial antes de incorporarlo a un producto.
- No se dispone de informacion sobre sesgos, idiomas soportados, datos de entrenamiento ni alucinacion, dado que los pesos provienen del checkpoint base y no se publican esas caracteristicas.
- Los modos `bfp8` reducen la precision del decodificador (15,34 ms frente a 21,63 ms); solo `bf16` garantiza la paridad exacta documentada.
- El repositorio en Hugging Face muestra un tamano de 0,0 GB y 0 descargas: la distribucion depende del checkpoint base y del port en GitHub.
- No se han publicado cifras de throughput ni de latencia en despliegues multi-usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/nat-vla-base-p150
- Modelo base: https://huggingface.co/ahad-j/nat-vla-450m
- Paper: https://arxiv.org/abs/2611.28873
- Port en GitHub: https://github.com/changh95/tt-lerobot
- Demo LIBERO-Spatial: https://huggingface.co/changh95/nat-vla-base-p150/resolve/main/demo/nat_vla_libero_spatial_benchmark.mp4
- Poster de la demo: https://huggingface.co/changh95/nat-vla-base-p150/resolve/main/demo/nat_vla_libero_spatial_poster.png
