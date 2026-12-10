# dansolombrino/theta-1B-fp8

## Resumen

Theta-1B-fp8 es una versión cuantizada en FP8 del modelo fundacional `weightspacelabs/theta-1B`, publicado por el usuario dansolombrino. No se trata de un modelo de lenguaje, sino de un autoencoder que opera en el espacio de pesos: codifica los pesos de una red neuronal PyTorch en un espacio latente diferenciable de 128 dimensiones y los decodifica de vuelta en redes funcionales. El modelo base fue desarrollado por Weight Space Labs y esta variante aplica cuantizacion FineGrained FP8 (bloques 128×128, formato E4M3FN) sobre el 96,13% de sus parametros, reduciendo el peso en disco de 3,77 GB (FP32) a 0,98 GB, una compresion de 3,85×.

La relevancia de esta ficha radica en que ilustra una categoria emergente de modelos: los "weight-space models" o modelos que aprenden sobre los pesos de otras redes, no sobre datos. Theta-1B permite tareas como la reconstruccion de pesos, la optimizacion en espacio latente y el refinamiento iterativo de redes neuronales sin entrenamiento tradicional. Esta version FP8 mantiene una fidelidad numerica muy alta (coseno de decodificacion de 0,99979 frente a FP32) y ofrece aceleraciones de hasta 1,66× en refinamiento de 10 pasos sobre BF16 en GPUs Ada Lovelace.

Arquitectonicamente es un transformer simetrico con `d_model=1536`, 16 capas de encoder y 16 de decoder, con un total de 942.475.904 parametros. La version FP8 preserva en precision completa las capas de acondicionamiento, entrada/salida, AdaLN y el muestreador latente gaussiano, y solo cuantiza los bloques transformer centrales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer simetrico encoder-decoder (16+16 capas), autoencoder de pesos con espacio latente de 128 dimensiones |
| Parametros totales | 942.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de `window_size=2048`) |
| Tipos de cuantizacion | FP8 E4M3FN con bloques 128×128 (FineGrainedFP8Config); tambien existen variantes bf16, int8-w8a8, w4a16-autoround y nvfp4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch), libreria `wsl-theta` |

## Arquitectura y entrenamiento

Theta-1B es un autoencoder de pesos construido sobre un transformer con `d_model=1536`, compuesto por 16 capas de encoder y 16 de decoder. El encoder proyecta ventanas de pesos de redes PyTorch (tipicamente `window_size=2048`) a un espacio latente diferenciable de 128 dimensiones; el decoder reconstruye pesos funcionales a partir de ese latente. Incluye modulos de acondicionamiento (AdaLN), proyecciones de senal LAPE y de descripcion, y un muestreador latente gaussiano (`sampler.fc_mean`, `sampler.fc_std`), todos preservados en precision completa en esta version FP8.

La cuantizacion es data-free: no requiere dataset de calibracion, solo aplica bloques 128×128 FP8 E4M3FN sobre las 128 lineales centrales del encoder/decoder (905.969.664 parametros, el 96,13% del total). Las 29 lineales restantes (entrada/salida, AdaLN, proyecciones de senal y muestreador) se mantienen sin cuantizar para preservar la geometria latente. El pipeline de calibracion aplica `check_no_eval_leakage(...)` contra una lista de exclusion de redes de evaluacion (zoos de ResNet18, ViT, GPT-2, etc.), garantizando que ninguna red de evaluacion haya entrado en el proceso. No se detalla en la informacion disponible el dataset de entrenamiento del modelo base (numero de tokens, composicion) ni si hubo RLHF/DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Codificacion de pesos: convierte los pesos de una red PyTorch en un vector latente de 128 dimensiones mediante `WeightSpacePipeline.from_pretrained(...)`.
- Decodificacion de pesos: reconstruye redes funcionales a partir de representaciones latentes, con coseno de decodificacion de 0,99979 frente a FP32.
- Refinamiento latente de 10 pasos: iteracion en el espacio latente para mejorar la calidad de reconstruccion (coseno de 0,99977).
- Optimizacion en espacio latente: permite optimizar redes directamente en el latente sin entrenamiento tradicional, con gradientes automaticos (coseno de gradiente de 0,99816-0,99830).
- Compatibilidad drop-in con `wsl-theta`: funciona con el pipeline oficial sin modificaciones.
- Aceleracion nativa FP8 en GPUs Ada Lovelace, Hopper y Blackwell mediante los kernels de `theta-kernels` (hasta 2,0× frente a BF16 en encode).
- Fallback dequantizado a BF16 en GPUs Ampere (RTX 3090, A100).
- No soporta tool calling, function calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Compresion de checkpoints de modelos: almacenar pesos de redes PyTorch en el latente de 128 dimensiones y reconstruirlos bajo demanda, reduciendo el espacio en disco 3,85× frente a FP32 (0,98 GB frente a 3,77 GB).
- Investigacion en weight-space learning: estudiar como se organizan los pesos de redes en un espacio latente diferenciable, comparando geometrias entre arquitecturas (ResNet, ViT, GPT-2) sin entrenar desde cero.
- Refinamiento de redes preentrenadas: aplicar 10 pasos de refinamiento latente para mejorar la calidad de una red decodificada, util en pipelines de destilacion o ajuste sin datos.
- Optimizacion en espacio latente: usar gradientes a traves del autoencoder para optimizar redes objetivo (por ejemplo, ajustar una ResNet18 para una tarea concreta) sin backpropagacion tradicional sobre los datos.
- Generacion de redes sinteticas: muestrear del latente gaussiano para producir pesos de redes nuevas, util en experimentos de meta-learning o inicializacion de modelos.
- Despliegue en GPUs de consumo: ejecutar encode/decode/refine en una RTX 4090 con 3,37-3,80 GiB de VRAM pico, o en RTX 3090 Ti con 8,54 GiB, permitiendo experimentacion en hardware asequible.
- Integracion en pipelines de investigacion: usar `wsl-theta` y `theta-kernels` como dependencias para tareas de analisis de pesos, interpretabilidad o auditoria de modelos.

## Benchmarks y rendimiento

Fidelidad numerica y refinamiento diferencial frente a FP32 oficial (RTX 4090, `window_size=2048`):

| Modo | Encode cosine ↑ | Decode cosine ↑ | Refine 10 pasos cosine ↑ | Gradiente autograd cosine ↑ | Decode max abs err ↓ |
|---|---:|---:|---:|---:|---:|
| `fp8+kernels` | 0,99865 | 0,99979 | 0,99977 | 0,99830 | 0,2563 |
| `fp8+kernels(fp8-bwd)` | 0,99865 | 0,99979 | 0,99977 | 0,99816 | 0,2563 |

Latencia, speedup y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Latent opt (ms/win) ↓ | Speedup vs BF16 (enc/ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 64,27 | 65,39 | 1547,6 | 152,81 | 0,23× / 0,27× | 8,39 |
| `bf16` | 14,62 | 15,46 | 413,0 | 39,22 | 1,00× / 1,00× | 4,97 |
| `bf16+compile` | 15,16 | 14,99 | 357,1 | 34,34 | 0,96× / 1,16× | 4,22 |
| `fp8+kernels` | 9,10 | 9,81 | 333,1 | 43,57 | 1,61× / 1,24× | 3,37 |
| `fp8+kernels(fp8-bwd)` | 9,14 | 9,87 | 249,0 | 36,81 | 1,60× / 1,66× | 3,80 |

Latencia, speedup y VRAM en RTX 3090 Ti (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Latent opt (ms/win) ↓ | Speedup vs BF16 (enc/ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 114,68 | 118,06 | 3818,9 | 395,85 | 0,22× / 0,23× | 14,71 |
| `bf16` | 25,32 | 27,13 | 872,2 | 94,43 | 1,00× / 1,00× | 8,53 |
| `bf16+compile` | 25,98 | 25,96 | 742,7 | 78,90 | 0,97× / 1,17× | 6,79 |
| `fp8` | 25,33 | 27,16 | 873,5 | 94,91 | 1,00× / 1,00× | 8,54 |

## Requisitos de hardware

- VRAM estimada: 3,37 GiB pico con `fp8+kernels` en RTX 4090 (refine de 10 pasos); 3,80 GiB con `fp8-bwd`; 8,54 GiB en RTX 3090 Ti (sin kernels nativos FP8).
- GPUs recomendadas: RTX 4090, L40S (Ada Lovelace, SM89) y H100/H200 (Hopper, SM90) con kernels FP8 nativos; B200/RTX 5090 (Blackwell, SM100/120) tambien soportadas.
- GPUs Ampere (RTX 3090, A100): soporte mediante fallback dequantizado a BF16, sin aceleracion FP8.
- Cabe en GPUs de consumo: RTX 4090 con ~4 GiB de VRAM; RTX 3090 Ti requiere ~8,5 GiB, tambien asumible en 24 GB.
- Opciones de despliegue: pipeline `wsl-theta` (`WeightSpacePipeline.from_pretrained(...)`) junto con `theta-kernels` para kernels fusionados; requiere `transformers>=5.0` y PyTorch.
- Latencia y throughput: encode de 9,10 ms/ventana y decode de 9,81 ms/ventana en RTX 4090 con `fp8+kernels`; refine de 10 pasos en 249,0 ms/ventana con `fp8-bwd`. Speedup de hasta 1,66× frente a BF16 en refine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `dansolombrino/theta-1B-fp8` | 942,5 M | No aplica (ventanas de pesos) | MIT | safetensors FP8 | Hugging Face |
| `dansolombrino/theta-1B-bf16` | 942,5 M | No aplica | MIT | safetensors BF16 | Hugging Face |
| `dansolombrino/theta-1B-int8-w8a8` | 942,5 M | No aplica | MIT | safetensors INT8 | Hugging Face |
| `dansolombrino/theta-1B-w4a16-autoround` | 942,5 M | No aplica | MIT | safetensors W4A16 | Hugging Face |
| `dansolombrino/theta-1B-nvfp4` | 942,5 M | No aplica | MIT | safetensors NVFP4 | Hugging Face |
| `weightspacelabs/theta-1B` (base) | 942,5 M | No aplica | MIT | safetensors FP32 (3,77 GB) | Hugging Face |

No se dispone de comparacion con modelos de otras familias (por ejemplo, autoencoders de pesos de otros laboratorios) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling, agentes ni capacidades multilingues.
- La cuantizacion FP8 solo cubre el 96,13% de parametros; las capas de acondicionamiento, AdaLN y muestreador se mantienen en precision completa, lo que limita la compresion adicional.
- El error maximo absoluto en decode es de 0,2563, lo que puede ser relevante en tareas que requieran reconstruccion exacta de pesos.
- Los kernels FP8 nativos solo funcionan en Ada Lovelace, Hopper y Blackwell; en Ampere se degrada a BF16 sin aceleracion.
- El modelo base tiene 942,5 M de parametros y opera sobre ventanas de pesos de 2048; redes con arquitecturas muy distintas a las del entrenamiento pueden reconstruirse con menor fidelidad.
- Riesgo de alucinacion no aplica en el sentido de lenguaje, pero si de reconstruccion: redes decodificadas pueden no ser funcionalmente equivalentes a las originales en tareas downstream.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad para produccion ni sobre sesgos en los pesos generados.
- No se detalla en la informacion disponible el dataset de entrenamiento del modelo base, por lo que no se puede evaluar la cobertura de arquitecturas ni posibles sesgos en la reconstruccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-1B-fp8
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Variante bf16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Variante int8-w8a8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Variante w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Variante nvfp4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
- Codigo y kernels fusionados: https://github.com/dansolombrino/theta-quant
