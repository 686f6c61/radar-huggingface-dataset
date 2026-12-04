# larsbackup/TIDE_wan_pretrain

## Resumen

TIDE_wan_pretrain es un conjunto de pesos derivados de Wan2.1-T2V-1.3B, el modelo de generacion de video texto-a-video de Alibaba, publicados por el autor larsbackup como parte del proyecto TIDE. No se trata de un modelo nuevo entrenado desde cero, sino de once instantaneas de preentrenamiento continuado sobre videos de conduccion en primera persona (front-view driving videos), junto con cuatro versiones adaptadas de las mismas. El objetivo es especializar el transformer de difusion 3D de Wan en la generacion de video de escenarios de conduccion.

El repositorio contiene exclusivamente pesos: state dicts en float32 del `WanTransformer3DModel` de diffusers, con 825 tensores y 1.419 mil millones de parametros. El codigo que entrena y utiliza estos pesos reside en el paquete Python `tide`, que no forma parte de este repositorio. El proyecto se completa con otros repositorios hermanos que contienen cabezas de planificacion (planner heads) y modelos de contexto textual.

La relevancia de esta publicacion es limitada para el publico general: se trata de material de investigacion intermedio, sin model card de uso estandar, sin licencia declarada y sin benchmarks publicados. Su interes principal radica en que documenta de forma muy detallada la receta de entrenamiento (learning rate, batch, ventanas de video, VAE, prompt vacio) y permite reproducir o ramificar el entrenamiento, algo poco habitual en publicaciones de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion 3D (WanTransformer3DModel de diffusers, base Wan2.1-T2V-1.3B) |
| Parametros totales | 1.419 mil millones (825 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de video de 8.193.706 ventanas en el manifiesto de entrenamiento; resolucion 480 x 832) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF, int8 ni bf16) |
| Idiomas soportados | no disponible (el modelo se entrena y usa con el embedding UMT5 del prompt vacio) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32), con `state.json`, `manifest.json` y `transformer_config.json` |

## Arquitectura y entrenamiento

La arquitectura es la del transformer de difusion 3D de Wan2.1-T2V-1.3B, sin modificaciones en la configuracion del transformer base (el `transformer_config.json` incluido es el del modelo original). El entrenamiento consiste en preentrenamiento continuado sobre ventanas de video de conduccion en primera persona, codificadas fotograma a fotograma con el VAE de Wan a 480 x 832 y con prompt de texto vacio. La receta compartida por todas las instantaneas es: batch global de 128 ventanas, AdamW con betas 0.9/0.999 y sin weight decay, recorte de gradiente 1.0, warmup de 300 pasos, flow shift 3.0 y un manifiesto de 8.193.706 ventanas de entrenamiento.

Las instantaneas principales cubren de 1.000 a 64.000 pasos (de 128.000 a 8.192.000 ventanas vistas) con learning rate constante de 3e-5; una instantanea se ramifica al 80% de su longitud y decae a cero con raiz cuadrada. Las cuatro versiones adaptadas (`S0a`, `S1a`, `S3a`, `wana`) se entrenan 3.000 pasos adicionales con learning rate 2e-5, batch global 128, resolucion 480 x 832 y un manifiesto de datos mixtos no incluido, con hiperparametros registrados `sigma_probs` 0.3/0.2/0.5 y `bank_prob` 0.5. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion.

## Capacidades

- Generacion de video de difusion condicionada por texto, heredada de Wan2.1-T2V-1.3B, aunque en este repositorio el uso documentado es con prompt vacio.
- Especializacion en video de conduccion en primera persona: las instantaneas estan preentrenadas sobre ventanas de escenas de conduccion.
- Base para cabezas de planificacion: los pesos alimentan los planner heads del repositorio `larsboschrng/TIDE_planner_heads`.
- Reanudacion y ramificacion de entrenamiento: los estados de optimizador de los 51 checkpoints se publican aparte para continuar runs.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Investigacion en generacion de video de conduccion: usar las instantaneas como punto de partida para estudiar como evoluciona la generacion de escenas de trafico a lo largo del preentrenamiento continuado.
- Reproduccion de experimentos: cargar los pesos con los loaders estrictos de `tide` y verificar el manifiesto sha256 para replicar exactamente los resultados publicados.
- Ramificacion de entrenamiento: partir de una instantanea intermedia (por ejemplo `steps_032000`) y continuar el entrenamiento con un dataset propio, usando los estados de optimizador publicados en los repositorios `_optim_states_part1/2/3`.
- Desarrollo de planificadores sobre features de video: entrenar cabezas de planificacion que consuman las features de los modelos adaptados `S0a`, `S1a`, `S3a` o `wana`.
- Estudio de recetas de learning rate: comparar las instantaneas de learning rate constante con las de decaimiento por raiz cuadrada para analizar estabilidad del entrenamiento.
- Generacion de video sintetico para aumento de datos: emplear el modelo adaptado como generador de clips de escenarios de conduccion para aumentar datasets de percepcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos se publican en float32, lo que supone aproximadamente 5,3 GiB por instantanea solo en pesos; la inferencia completa de difusion 3D requiere ademas el VAE y el text encoder, por lo que se recomienda al menos 24 GB de VRAM en precision completa.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia a 480 x 832; RTX 4090 (24 GB) es el minimo practico para consumer.
- Cabe en consumer GPU: si, en RTX 4090 y superiores, con posible conversion a bf16 o fp16 para reducir memoria (no documentada oficialmente).
- Opciones de despliegue: el paquete `tide` con diffusers 0.35.2, transformers 4.51.3 y torch 2.9.1 (CUDA 13.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIDE_wan_pretrain | 1.419 B | no disponible | Difusion de video 3D | no disponible | Pesos en HF |
| Wan2.1-T2V-1.3B | 1.3 B | no disponible | Difusion de video 3D | Apache 2.0 (modelo base) | HF y diffusers |
| CogVideoX-2B | 2 B | no disponible | Difusion de video 3D | no disponible | HF |
| LTX-Video | no disponible | no disponible | Difusion de video | no disponible | HF |

La comparacion con Wan2.1-T2V-1.3B es directa: TIDE_wan_pretrain es una especializacion del mismo transformer, por lo que comparte arquitectura y tamano, pero pierde la condicionalidad por texto en el uso documentado y no declara licencia. Frente a CogVideoX-2B y LTX-Video, la diferencia principal es el dominio (conduccion frente a video general) y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el modelo base Wan2.1 tiene licencia Apache 2.0, pero esta derivacion no la especifica.
- Sin benchmarks ni evaluacion publicada: no hay evidencia cuantitativa de calidad de generacion.
- Uso restringido en la practica: el modelo se entrena y usa con prompt vacio, por lo que no funciona como generador texto-a-video convencional sin reentrenamiento.
- Dependencia del paquete `tide` y de repositorios hermanos no incluidos: los pesos solos no son suficientes para reproducir el pipeline completo.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar escenas de trafico fisicamente inconsistentes.
- Sesgos del dataset de conduccion: el manifiesto de datos no se publica, por lo que se desconocen la geografia, las condiciones meteorologicas y la composicion demografica de las escenas.
- Repositorio de gran tamano (62,4 GB) con once instantaneas y cuatro adaptaciones; conviene descargar solo la carpeta necesaria con `--include`.
- Fechas de creacion y actualizacion poco habituales (2026) en los metadatos de Hugging Face; verificar integridad con `manifest.json`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larsbackup/TIDE_wan_pretrain
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Cabezas de planificacion: https://huggingface.co/larsboschrng/TIDE_planner_heads
- Modelos de contexto textual: https://huggingface.co/larsboschrng/CUE_text_context_models
- Instantaneas adicionales: https://huggingface.co/larsbackup/TIDE_wan_snapshots_extra
- Estados de optimizador (parte 1): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part1
- Estados de optimizador (parte 2): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part2
- Estados de optimizador (parte 3): https://huggingface.co/larsbackup/TIDE_wan_optim_states_part3
