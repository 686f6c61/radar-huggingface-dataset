# bulletshimeji/Hy4.1-flash-DERISKED-oQ3.5h-mtp

## Resumen

Hy4.1-flash-DERISKED-oQ3.5h-mtp es una cuantizacion mixta en formato MLX del modelo Blackfrost-Research/Hy4.1-flash-DERISKED, a su vez una version modificada de tencent/Hy4.1-flash. Lo publica el usuario bulletshimeji en Hugging Face y esta disenado especificamente para ejecutarse en un Mac con Apple Silicon de 96 GB de memoria unificada, usando descarga a SSD de las tablas Engram y decodificacion especulativa con el drafter DFly2.1 en BF16 dentro del runtime oMLX.

El modelo es un MoE multimodal (image-text-to-text) con arquitectura hy_v4_flash, que combina atencion MLA con atencion dispersa 1:3 y ventana deslizante de 512 tokens, ademas de tablas Engram de n-gramas. La cuantizacion oQ3.5h aplica trellis oQh v2 de 3 a 4 bits a las 41 capas de expertos enrutados, mantiene atencion y MLP compartido en Q8/Q6/Q5 afin, y conserva en BF16 las tablas Engram, el tower de vision y el drafter especulativo.

Su relevancia radica en que demuestra una receta de cuantizacion hibrida capaz de reducir un checkpoint de cientos de gigabytes a unos 76 GiB residentes en memoria, manteniendo intactas las partes sensibles a la precision. Es un ejemplo de ingenieria de cuantizacion para modelos MoE multiterabyte en hardware de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion MLA, atencion dispersa 1:3 y ventana deslizante de 512 tokens; tablas Engram de n-gramas; drafter especulativo DFly2.1 |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita (la ventana deslizante mencionada es de 512 tokens; el coste de KV cache es de ~50,25 KB/token) |
| Tipos de cuantizacion | oQ3.5h (trellis oQh v2: 62 x t4, 18 x t3p5, 2 x t3 en expertos enrutados); MLX affine Q8/Q6/Q5 con group_size=64 en atencion, MLP compartido, embeddings y LM head; BF16 en Engram, vision, drafter DFly2.1, routers y normas |
| Idiomas soportados | No disponible |
| Licencia | Tencent Hy License (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX); shards separados para las 4 tablas Engram (`engram-layer{1,11,21,31}.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy4.1-flash, un MoE multimodal con 41 capas de expertos enrutados cuya arquitectura, segun los tags y la model card, combina atencion MLA, atencion dispersa 1:3 con ventana deslizante de 512 tokens, tablas Engram de n-gramas (63,5B en BF16, repartidas en 4 tablas) y un drafter especulativo DFly2.1 para decodificacion MTP (multi-token prediction). Incluye un tower de vision para tareas image-text-to-text. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

Blackfrost-Research/Hy4.1-flash-DERISKED modifica unicamente 50 tensores residual-writer en las capas 25 a 41 (principalmente `self_attn.o_proj` y `mlp.shared_experts.down_proj` / `mlp.routed_expert_up_proj`), dejando intactos los 20.992 expertos enrutados, las tablas Engram, el tower de vision y DFly2.1. La cuantizacion de bulletshimeji parte de una base hibrida `Hy4.1-flash-oQ3.5h-mtp` calibrada con imatrix multilingue `oqe_code_multilingual` (128 muestras x 512 tokens, 616 entradas capturadas, 0 expertos con conteo cero), reemplaza esos 50 tensores modificados aplicando el mismo esquema affine Q8/Q6/Q5 (group_size=64) y deja sin tocar los 1.918 tensores restantes. El resultado pesa 194,03 GiB en disco, con 118,02 GiB en tablas Engram BF16 descargadas a SSD y 76,01 GiB de pesos residentes.

## Capacidades

- Generacion de texto conversacional multirrol en formato image-text-to-text.
- Razonamiento multimodal: entrada de imagen junto con texto.
- Generacion y comprension de codigo (el calibrado imatrix incluye `oqe_code_multilingual`).
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el drafter DFly2.1 y el modo MTP estan orientados a acelerar generacion autoregresiva.
- Capacidades multilingues: no disponibles; la calibracion imatrix es multilingue en codigo pero el listado de idiomas no se publica.
- Decodificacion especulativa mediante el drafter DFly2.1 en BF16 (requiere "Lightning MTP" en oMLX).
- Comportamiento de rechazo reducido (heredado de la version DERISKED).
- No se documentan capacidades de audio.

## Casos de uso

- Inferencia local de un MoE multimodal en Mac Studio de 96 GB: el checkpoint esta dimensionado para correr en un M5 Ultra con memoria unificada, manteniendo ~76 GiB residentes tras el offload de las tablas Engram a SSD.
- Prototipado offline de modelos image-text-to-text en entornos sin acceso a GPU de datacenter: permite trabajar con un modelo MoE grande usando Apple Silicon como plataforma de desarrollo.
- Investigacion de seguridad ofensiva y defensiva (red/blue team) en entornos controlados: el author indica que la version DERISKED esta pensada para ingenieria de seguridad y experimentacion local.
- Evaluacion de tecnicas de cuantizacion mixta: la model card documenta pieza a pieza que tensores se cuantizan a que precision, lo que sirve como caso de estudio replicable para calibrar MoE a 3-4 bits.
- Desarrollo de aplicaciones con interfaz conversacional en macOS: el pipeline image-text-to-text y el runtime oMLX permiten integraciones de chat local con entrada de imagen.
- Benchmarking de decodificacion especulativa: el drafter DFly2.1 y las cifras de throughput publicadas (68 tok/s en single-stream, ~1.860 tok/s en batch 2 en pp1024) sirven de referencia para medir mejoras de MTP.
- Pruebas de generacion de codigo multilingue en local: el imatrix incluye calibracion especifica de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si publica mediciones de rendimiento de inferencia en un Apple M5 Ultra (96 GB) con oMLX, offload SSD de Engram y Lightning MTP (DFly2.1) activados (bench-1fa5b5f91e9e, 128 tokens generados, cache fria):

| Prueba | Tokens de prompt | Velocidad de prefill | Velocidad de generacion | TTFT | Latencia E2E |
|---|---|---|---|---|---|
| Single-stream (pp1024) | 1.024 | 872,8 tok/s | 68,0 tok/s | 1.173,2 ms | 3.078 ms |
| Single-stream (pp4096) | 4.096 | 938,2 tok/s | 55,6 tok/s | 4.365,9 ms | 6.671 ms |
| Batch 2 (pp1024) | 1.024 | no disponible en el extracto | 1.859,8 tok/s* | no disponible | no disponible |

## Requisitos de hardware

- VRAM / memoria unificada: ~76,09 GB residentes medidos al cargar en oMLX (~79,81 GB estimados por oMLX; ~76,90 GB liberados al descargar). Los 208,3 GB del repo incluyen 118,02 GiB de tablas Engram BF16 que se descargan a SSD.
- Mac recomendado: Apple M5 Ultra con 96 GB de memoria unificada. Es necesaria ampliar el limite de memoria "wired" de macOS porque por defecto el sistema limita el GPU-wired al ~75% de la RAM (~72 GiB), por debajo de los ~76,1 GB residentes. Comando indicado en la model card: `sudo sysctl iogpu.wired_limit_mb=86016`.
- GPU NVIDIA/AMD: no disponible; el checkpoint esta en formato MLX y depende de oMLX, no de llama.cpp, vLLM o TGI.
- Ejecucion en consumer GPU: no aplicable directamente al ser MLX; en Apple Silicon se requiere el hardware indicado.
- Opciones de despliegue: exclusivamente oMLX (https://github.com/jundot/omlx), con una build que soporte oQh v2 trellis y Lightning MTP para activar el drafter DFly2.1. Se requiere activar Engram SSD Offload y Lightning MTP en oMLX.
- Latencia y throughput: ver tabla de benchmarks (68,0 tok/s single-stream en pp1024; 55,6 tok/s en pp4096; ~1.860 tok/s en batch 2 en pp1024).

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada (rendimiento, parametros y benchmarks de alternativas como los checkpoints stock de tencent/Hy4.1-flash o versiones no cuantizadas). No disponible.

## Limitaciones y advertencias

- Comportamiento de rechazo reducido: hereda la version DERISKED, pensada para investigacion y seguridad; no es un modelo censurado y requiere evaluacion cuidadosa antes de uso en produccion con usuarios finales.
- Riesgo de alucinacion: no se han publicado evaluaciones de exactitud o fiabilidad; como todo modelo generativo de 3-4 bits en MoE, puede degradar la coherencia respecto al modelo BF16 original.
- Sensibilidad a la precision: la cuantizacion trellis a 3-4 bits en expertos enrutados puede introducir divergencias respecto al modelo original; la model card documenta que los 50 tensores modificados en capas 25-41 se cuantizan a Q8/Q6/Q5, pero el impacto cualitativo no esta evaluado.
- Dependencia fuerte del runtime: solo es operativo en oMLX con soporte de oQh v2 trellis y Lightning MTP; no se puede cargar directamente en llama.cpp, vLLM, Ollama ni TGI.
- Requisitos de memoria y SSD: la memoria unificada del Mac debe ampliarse a ~84 GiB de limite wired; las tablas Engram requieren 118 GiB de SSD con lectura dispersa por token, lo que puede afectar latencia en discos lentos.
- Licencia: Tencent Hy License; revisar las condiciones para uso comercial y redistribucion antes de utilizarlo en productos.
- Idiomas no documentados: el listado de idiomas soportados no se publica.
- No verificado por el propio autor del repo el recuento de parametros; no inferir tamano a partir del numero mostrado en Hugging Face.
- Datos de benchmarks limitados a una sola configuracion de hardware (M5 Ultra); no hay comparativas reproducibles en otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bulletshimeji/Hy4.1-flash-DERISKED-oQ3.5h-mtp
- Modelo base (DERISKED): https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Modelo original de Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Licencia Tencent Hy: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Runtime oMLX: https://github.com/jundot/omlx
