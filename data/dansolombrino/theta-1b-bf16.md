# dansolombrino/theta-1B-bf16

## Resumen

Theta-1B-bf16 es la versión en formato BFloat16 del modelo fundacional Theta-1B de Weight Space Labs, un modelo de espacio de pesos (weight space learning) que aprende a codificar los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones y a decodificarlos de vuelta en redes funcionales. No es un modelo de lenguaje: es un autoencoder sobre pesos de modelos PyTorch, pensado para tareas de reconstrucción, refinamiento y optimización de redes en el espacio latente en lugar del espacio de parámetros.

El modelo tiene 942.475.904 parámetros (d_model=1536, 16 capas de encoder y 16 de decoder) y esta publicado por el usuario dansolombrino como una conversión de precisión del checkpoint original en FP32 (3,77 GB). La versión bf16 ocupa 1,88 GB, lo que supone una compresión de 2,00x respecto al FP32, y mantiene una compatibilidad prácticamente total: coseno de decodificación de 0,99990 y coseno de gradiente de 0,99981 frente a la referencia FP32.

Su relevancia radica en que permite manipular y optimizar redes neuronales directamente en un espacio latente compacto y diferenciable, con un pico de VRAM de 4,97 GiB en el refinamiento de 10 pasos sobre una RTX 4090, lo que lo hace viable en GPUs de consumo. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder transformer sobre espacio de pesos (16 capas encoder + 16 capas decoder, d_model=1536) |
| Parametros totales | 942.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de 2048, no sobre tokens de texto) |
| Tipos de cuantizacion | BFloat16 (16 bits); existen releases hermanos en fp8, int8-w8a8, w4a16-autoround y nvfp4 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (libreria pytorch) |

## Arquitectura y entrenamiento

Theta-1B es un autoencoder transformer que proyecta los pesos de una red PyTorch arbitraria (agrupados en ventanas de 2048 pesos) a un espacio latente gaussiano de 128 dimensiones mediante un encoder de 16 capas, y los reconstruye con un decoder simetrico de 16 capas que incorpora modulacion AdaLN. El modelo incluye modulos de proyeccion de senal LAPE y de descripcion, un muestreador latente gaussiano (fc_mean, fc_std) y cabezas de modulacion final, que se mantienen en precision completa para preservar la geometria del espacio latente.

La conversion a BF16 afecta a 128 lineales de los bloques transformer del encoder y decoder (905.969.664 parametros, el 96,13% del total), mientras que los 29 lineales restantes de condicionamiento, E/S, AdaLN y muestreo se conservan sin cuantizar. Se trata de un downcast puro sin calibracion (data-free), por lo que no requiere dataset y aplica verificacion de no fuga contra la lista de evaluacion retenida (eval-zoo-resnet18-cifar10/cifar100, eval-zoo-vit-cifar10, eval-zoo-gpt2-lm1b, WinKawaks/vit-small-patch16-224, torchvision resnet18/resnet50, smallcnn-cifar10). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el dataset del modelo base.

## Capacidades

- Codificacion de pesos de redes PyTorch en un espacio latente diferenciable de 128 dimensiones (funcion `encode`).
- Decodificacion de latentes en redes funcionales con pesos cargables via `state_dict` (funcion `decode`).
- Refinamiento latente de 10 pasos sin datos (data-free weight matching) para mejorar la reconstruccion.
- Optimizacion de redes directamente en el espacio latente (latent optimization), con gradientes que fluyen a traves del decoder.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` de la libreria `wsl-theta` sin modificar el codigo.
- Soporte de ejecucion con `torch.compile` para acelerar el refinamiento (hasta 1,16x-1,17x de speedup frente a bf16 sin compilar).
- Kernels fusionados propios publicados en el repositorio `theta-kernels`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reconstruccion y compresion de checkpoints: codificar una red entrenada (por ejemplo, ResNet18) a un latente de 128 dimensiones y decodificarla para almacenar o transmitir modelos con una huella de disco reducida y una fidelidad de coseno superior a 0,9998.
- Refinamiento post-cuantizacion de pesos: aplicar los 10 pasos de refinamiento latente para corregir la deriva introducida por cuantizaciones agresivas, usando el coseno de gradiente como metrica de control.
- Busqueda y exploracion en espacio de pesos: navegar e interpolar latentes de modelos entrenados para generar variantes de red sin reentrenar, util en experimentacion sobre inicializaciones y ensembles.
- Meta-aprendizaje y optimizacion de hiperparametros de red: optimizar directamente en el espacio latente (39,22 ms por ventana en RTX 4090) en lugar de en el espacio de parametros, reduciendo el coste por iteracion.
- Investigacion en weight space learning: servir como banco de pruebas reproducible para estudiar la geometria del espacio de pesos con un modelo fundacional preentrenado y licencia permisiva.
- Pipelines de evaluacion de modelos: codificar y decodificar zoos de modelos de referencia (eval-zoo) para comparar fidelidad de reconstruccion entre arquitecturas (ResNet, ViT, GPT-2) con un unico pipeline.
- Despliegue en GPUs de consumo: ejecutar codificacion, decodificacion y refinamiento en una RTX 4090 con un pico de 4,97 GiB de VRAM, adecuado para laboratorios con hardware limitado.

## Benchmarks y rendimiento

Fidelidad numerica frente a la referencia oficial FP32 (RTX 4090, ventanas de pesos de 2048):

| Modo | Coseno encode | Coseno decode | Coseno refine 10 pasos | Coseno gradiente autograd | Error maximo absoluto decode |
|---|---:|---:|---:|---:|---:|
| bf16 | 0,99985 | 0,99990 | 0,99989 | 0,99981 | 0,1172 |
| bf16+compile | 0,99994 | 0,99994 | 0,99989 | 0,99981 | 0,0847 |

Latencia y VRAM en RTX 4090 (batch_size=2, window_size=2048):

| Modo | Encode (ms/ventana) | Decode (ms/ventana) | Refine 10 pasos (ms/ventana) | Opt. latente (ms/ventana) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|
| fp32 | 64,27 | 65,39 | 1547,6 | 152,81 | 8,39 |
| bf16 | 14,62 | 15,46 | 413,0 | 39,22 | 4,97 |
| bf16+compile | 15,16 | 14,99 | 357,1 | 34,34 | 4,22 |

Latencia y VRAM en RTX 3090 Ti (batch_size=2, window_size=2048):

| Modo | Encode (ms/ventana) | Decode (ms/ventana) | Refine 10 pasos (ms/ventana) | Opt. latente (ms/ventana) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|
| fp32 | 114,68 | 118,06 | 3818,9 | 395,85 | 14,71 |
| bf16 | 25,32 | 27,13 | 872,2 | 94,43 | 8,53 |
| bf16+compile | 25,98 | 25,96 | 742,7 | 78,90 | 6,79 |

## Requisitos de hardware

- VRAM estimada: 4,97 GiB en bf16 y 4,22 GiB con `torch.compile` en RTX 4090; 8,53 GiB y 6,79 GiB respectivamente en RTX 3090 Ti (batch_size=2, window_size=2048).
- GPUs recomendadas: cualquier GPU con soporte nativo de BF16 Tensor Cores, es decir, Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con margen amplio; los 4,97 GiB de pico dejan espacio para el resto del pipeline.
- Opciones de despliegue: libreria `wsl-theta` (`pip install wsl-theta`) con `WeightSpacePipeline.from_pretrained`, PyTorch nativo y kernels fusionados de `theta-kernels`; no esta pensado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 14,62 ms por ventana en encode y 15,46 ms en decode en RTX 4090; el refinamiento de 10 pasos requiere 413,0 ms por ventana (357,1 ms con compile). En RTX 3090 Ti las cifras son aproximadamente 1,7x-2,1x mas lentas.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Tamano en disco | VRAM pico (RTX 4090) | Licencia |
|---|---|---:|---:|---:|---|
| theta-1B-bf16 (este) | 942,5 M | BF16 | 1,88 GB | 4,97 GiB | MIT |
| theta-1B (FP32, base) | 942,5 M | FP32 | 3,77 GB | 8,39 GiB | MIT |
| theta-1B-fp8 | No disponible | FP8 | No disponible | No disponible | MIT |
| theta-1B-int8-w8a8 | No disponible | INT8 W8A8 | No disponible | No disponible | MIT |
| theta-1B-w4a16-autoround | No disponible | W4A16 | No disponible | No disponible | MIT |
| theta-1B-nvfp4 | No disponible | NVFP4 | No disponible | No disponible | MIT |

No se dispone de informacion sobre modelos comparables de otros autores en la categoria de weight space learning dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona sobre lenguaje natural y no soporta tool calling ni agentes.
- El alcance de la cuantizacion cubre solo el 96,13% de los parametros; los 29 lineales de condicionamiento, E/S, AdaLN y muestreo se mantienen en precision completa, por lo que la compresion adicional mas alla de bf16 es limitada.
- El error maximo absoluto de decodificacion es de 0,1172 en bf16 (0,0847 con compile), lo que puede ser relevante en redes muy sensibles a perturbaciones de pesos.
- La fidelidad se ha medido sobre zoos de evaluacion concretos (ResNet18, ViT, GPT-2); el comportamiento en arquitecturas fuera de ese conjunto no esta documentado.
- Requiere GPU con soporte nativo de BF16 Tensor Cores para obtener el rendimiento publicado; en hardware sin BF16 el rendimiento puede degradarse.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card no documenta el dataset ni el proceso de entrenamiento del modelo base.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion o limitaciones idiomaticas porque el modelo no procesa lenguaje.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar la licencia del modelo base `weightspacelabs/theta-1B` y de las redes cuyos pesos se codifiquen.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-1B-bf16
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Release fp8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Release int8-w8a8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Release w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Release nvfp4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
- Codigo y kernels fusionados: https://github.com/dansolombrino/theta-quant
