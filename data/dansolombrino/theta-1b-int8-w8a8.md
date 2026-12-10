# dansolombrino/theta-1B-int8-w8a8

## Resumen

Theta-1B-int8-w8a8 es una version cuantizada en INT8 (esquema W8A8) del modelo fundacional `weightspacelabs/theta-1B`, publicado por el usuario dansolombrino. Theta no es un modelo de lenguaje: es un autoencoder de pesos neuronales que proyecta los parametros de una red PyTorch en un espacio latente diferenciable de 128 dimensiones, los reconstruye como redes funcionales y permite refinar u optimizar esas redes directamente en el espacio latente. Resuelve el problema del almacenamiento, transporte y edicion de checkpoints completos mediante una representacion compacta y manipulable.

La cuantizacion emplea SmoothQuant con migracion de activaciones sin fugas de calibracion, serializada con `TorchAoConfig` (`Int8DynamicActivationInt8WeightConfig`), y afecta a 128 lineales de los bloques Transformer del encoder y decoder, que suponen el 96,13% de los 942 millones de parametros. El checkpoint resultante ocupa 0,98 GB frente a los 3,77 GB del original en FP32, una compresion de 3,84x, y es compatible de forma directa con `WeightSpacePipeline.from_pretrained(...)` de la libreria `wsl-theta` sin modificar.

Es relevante porque demuestra que la cuantizacion agresiva de un modelo de pesos (no de texto) puede preservar la geometria latente y la diferenciabilidad con cosenos de decodificacion de 0,99982 y gradientes de 0,99820 al usar los kernels fusionados del repositorio `theta-quant`. Con esos kernels alcanza hasta 1,39x de aceleracion en encode y 1,49x en refinamiento de 10 pasos frente a BF16 en una RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder de pesos (encoder + decoder Transformer, 16 capas cada uno, `d_model=1536`) con modulacion AdaLN y sampler latente gaussiano |
| Parametros totales | 942.475.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de pesos de `window_size=2048`, no sobre tokens de texto) |
| Tipos de cuantizacion | INT8 W8A8 (pesos per-channel, activaciones dinamicas per-token); variantes hermanas bf16, fp8, w4a16-autoround y nvfp4 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors, serializado via TorchAO (`Int8DynamicActivationInt8WeightConfig`) |

## Arquitectura y entrenamiento

Theta-1B es un autoencoder de pesos con un encoder de 16 capas y un decoder de 16 capas, `d_model=1536`, que procesa ventanas de pesos de tamano 2048 y las comprime en un latente diferenciable de 128 dimensiones. El decoder incorpora modulacion AdaLN tipo DiT y un sampler gaussiano que produce `fc_mean` y `fc_std` para el muestreo latente. El modelo base fue entrenado por Weight Space Labs; la model card no detalla el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos no estan disponibles.

La innovacion de esta release es la metodologia de cuantizacion. Se aplica SmoothQuant con migracion de activaciones plegada sobre las LayerNorm del encoder, el AdaLN del decoder y la ruta `c_attn[V]→c_proj`, y se protegen 29 modulos lineales no nucleo (capas de entrada y salida, `position_embedding.mix`, cabezas `adaln.linear` y `final_adaln.linear`, proyecciones `signal_modules.*` y el sampler) para preservar la sensibilidad del condicionamiento y la geometria exacta del latente. La calibracion se realizo sobre 7 modelos de pesos abiertos (32 ventanas) con una comprobacion `check_no_eval_leakage(...)` que garantiza que ninguna red del conjunto de evaluacion (zoos de ResNet18, ViT y GPT-2, entre otros) entro en calibracion.

## Capacidades

- Codificacion de pesos PyTorch en un latente compacto de 128 dimensiones y decodificacion de vuelta a redes funcionales.
- Refinamiento latente de 10 pasos con coseno de 0,99905 frente a la referencia FP32 (0,99980 con kernels fusionados).
- Optimizacion de redes en espacio latente (latent optimization) con gradientes de coseno 0,99820.
- Diferenciabilidad completa: soporta autograd a traves del encoder y decoder cuantizados.
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` sin cambios de codigo.
- Aceleracion por kernels fusionados (`theta-kernels`) con `torch._int_mm` en Ampere, Ada Lovelace, Hopper y Blackwell.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: su dominio es exclusivamente el espacio de pesos.

## Casos de uso

- Almacenamiento y distribucion de checkpoints: reducir de 3,77 GB a 0,98 GB el peso en disco de un pipeline de reconstruccion de redes, util para servir catalogos grandes de modelos con un 3,84x menos de almacenamiento.
- Investigacion en weight-space learning: entrenar o ajustar modelos en el espacio latente de 128 dimensiones en lugar de en el espacio de parametros, con un coste de memoria y computo mucho menor.
- Edicion y merging de redes: codificar dos checkpoints, interpolar o combinar sus latentes y decodificar una red funcional resultante, gracias a la diferenciabilidad y al refinamiento de 10 pasos.
- Compresion de checkpoints en produccion: integrar el encoder/decoder en un pipeline de CI/CD que comprima artefactos de modelos antes de publicarlos en un registro interno.
- Fine-tuning en espacio latente: optimizar el latente con el modo de latent optimization (39,75 ms/ventana en RTX 4090 con kernels) en lugar de retropropagar por toda la red.
- Servicio de inferencia en GPU de consumo: desplegar el pipeline completo con un pico de 3,87 GiB de VRAM en una RTX 4090 o RTX 3090 Ti, lo que permite ejecutarlo en estaciones de trabajo con una sola GPU.
- Evaluacion de robustez de pesos: reconstruir redes cuantizadas y medir la deriva de comportamiento (coseno de decodificacion) como metrica de calidad de la compresion.

## Benchmarks y rendimiento

Fidelidad numerica frente a FP32 oficial (RTX 4090, `window_size=2048`):

| Modo | Encode coseno | Decode coseno | Refine 10 pasos coseno | Gradiente autograd coseno | Error maximo abs decode |
|---|---:|---:|---:|---:|---:|
| int8-w8a8 | 0,99972 | 0,99981 | 0,99905 | 0,50102 | 0,2110 |
| int8-w8a8+kernels | 0,99972 | 0,99982 | 0,99980 | 0,99841 | 0,2110 |
| int8-w8a8+kernels (int8-bwd) | 0,99972 | 0,99982 | 0,99980 | 0,99820 | 0,2110 |

Latencia y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/ventana) | Decode (ms/ventana) | Refine 10 pasos (ms/ventana) | Latent opt (ms/ventana) | Speedup vs BF16 (enc/ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 64,27 | 65,39 | 1547,6 | 152,81 | 0,23x / 0,27x | 8,39 |
| bf16 | 14,62 | 15,46 | 413,0 | 39,22 | 1,00x / 1,00x | 4,97 |
| bf16+compile | 15,16 | 14,99 | 357,1 | 34,34 | 0,96x / 1,16x | 4,22 |
| int8-w8a8 | 62,23 | 62,81 | 673,5 | 106,53 | 0,24x / 0,61x | 1,30 |
| int8-w8a8+kernels | 10,51 | 10,69 | 349,1 | 45,49 | 1,39x / 1,18x | 3,38 |
| int8-w8a8+kernels (int8-bwd) | 10,51 | 10,74 | 277,3 | 39,75 | 1,39x / 1,49x | 3,87 |

La model card incluye ademas una tabla equivalente para RTX 3090 Ti que aparece truncada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1,30 GiB en modo int8-w8a8 sin kernels, 3,38 GiB con kernels y 3,87 GiB con kernels y backward INT8 (pico en refinamiento de 10 pasos).
- GPU compatibles con tensor cores INT8: Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPU de consumo: si, una RTX 4090 o RTX 3090 Ti es suficiente para el pipeline completo con kernels.
- Despliegue: libreria `wsl-theta` con `WeightSpacePipeline.from_pretrained(...)` y kernels de `theta-kernels`; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de generacion de texto.
- Rendimiento: hasta 1,39x de aceleracion en encode y 1,49x en refinamiento frente a BF16 en RTX 4090 con kernels; sin kernels, el modo int8 es mas lento que BF16 (0,24x en encode).
- Aceleracion por arquitectura segun la model card: hasta 1,46x vs BF16 en Ampere y hasta 1,95x vs BF16 en Ada Lovelace.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Esquema | Licencia | Enfoque |
|---|---|---|---|---|---|
| theta-1B-int8-w8a8 | 942.475.904 | 0,98 GB | INT8 W8A8 | MIT | Autoencoder de pesos cuantizado |
| theta-1B-bf16 | 942.475.904 | no disponible | BF16 | MIT | Autoencoder de pesos en precision reducida |
| theta-1B-fp8 | 942.475.904 | no disponible | FP8 | MIT | Autoencoder de pesos en FP8 |
| theta-1B-w4a16-autoround | 942.475.904 | no disponible | W4A16 | MIT | Autoencoder de pesos con cuantizacion de 4 bits |
| theta-1B-nvfp4 | 942.475.904 | no disponible | NVFP4 | MIT | Autoencoder de pesos en FP4 (Blackwell) |

No se dispone de datos de benchmarks de los modelos hermanos en la informacion proporcionada, por lo que la comparativa se limita a parametros, esquema y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling, agentes ni capacidades multimodales.
- El modo int8-w8a8 sin los kernels de `theta-kernels` es mas lento que BF16 (0,24x en encode), por lo que su uso en produccion exige los kernels fusionados.
- El gradiente autograd sin kernels cae a un coseno de 0,50102, lo que degrada seriamente el entrenamiento en espacio latente; es imprescindible usar el modo con kernels (0,99841).
- El error maximo absoluto de decodificacion es de 0,2110, no despreciable para aplicaciones que exijan reconstruccion exacta de pesos.
- La cuantizacion solo cubre el 96,13% de los parametros; los 29 modulos protegidos se mantienen en precision completa o media, lo que limita la compresion adicional.
- La model card no documenta sesgos, idiomas ni comportamiento fuera del dominio de pesos neuronales; no hay datos de evaluacion en tareas de texto.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `weightspacelabs/theta-1B` y de los checkpoints usados en calibracion.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si de deriva numerica en la reconstruccion de redes fuera de la distribucion de calibracion (ViT y ResNet pequenos).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Codigo y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release bf16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Release fp8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Release w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Release nvfp4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
