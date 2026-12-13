# dansolombrino/theta-1B-int8-w8a8

## Resumen

Theta-1B-int8-w8a8 es una versión cuantizada a INT8 con esquema W8A8 (pesos y activaciones de 8 bits) del modelo fundacional `weightspacelabs/theta-1B`, publicado por el usuario `dansolombrino`. No se trata de un modelo de lenguaje: Theta es un modelo fundacional de *redes neuronales*, es decir, un autoencoder que codifica los pesos de una red PyTorch en un espacio latente diferenciable de 128 dimensiones y los decodifica de vuelta en redes funcionales. Resuelve el problema de manipular y optimizar pesos de modelos como si fueran datos: permite reconstruir, refinar en espacio latente y editar redes sin entrenamiento supervisado.

La relevancia de esta release concreta es la eficiencia: reduce el checkpoint original de 3,77 GB en FP32 a 0,98 GB, una compresión de 3,84×, manteniendo una compatibilidad total con el pipeline original `WeightSpacePipeline.from_pretrained(...)`. Emplea SmoothQuant para migrar la dificultad de cuantización de activaciones hacia los pesos, junto con `TorchAoConfig`, y preserva en precisión completa las capas de condicionamiento, E/S, AdaLN y el muestreador latente gaussiano.

El modelo tiene 942.475.904 parámetros totales (`d_model=1536`, 16 capas de encoder y 16 de decoder Transformer), de los cuales el 96,13% están cuantizados. La licencia es MIT, lo que facilita su uso comercial e integración en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder Transformer (16 capas encoder + 16 capas decoder DiT) con espacio latente de 128 dimensiones; cuantizacion SmoothQuant + TorchAO |
| Parametros totales | 942.475.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de pesos, no de texto) |
| Tipos de cuantizacion | INT8 W8A8 (pesos per-channel, activaciones dinamicas per-token); existen releases hermanas bf16, fp8, w4a16-autoround y nvfp4 |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch (`pytorch`); requiere `theta-kernels` para aceleracion |

## Arquitectura y entrenamiento

Theta es un autoencoder sobre el espacio de pesos: un encoder Transformer de 16 capas procesa ventanas de pesos de una red objetivo y las proyecta a un latente diferenciable de 128 dimensiones; un decoder de 16 capas con bloques DiT y modulacion AdaLN reconstruye los pesos a partir de ese latente. El modelo incorpora proyecciones de senal LAPE y de descripcion, y un muestreador gaussiano (`sampler.fc_mean`, `sampler.fc_std`) que define la geometria del espacio latente. El checkpoint base `weightspacelabs/theta-1B` se distribuye en FP32 (3,77 GB).

Esta release aplica una cuantizacion post-entrenamiento leak-free: SmoothQuant migra la dificultad de las activaciones hacia los pesos, plegandose a traves de las LayerNorm del encoder, las AdaLN del decoder DiT y la proyeccion `c_attn[V]→c_proj`, y se serializa con `Int8DynamicActivationInt8WeightConfig` de TorchAO sobre las 128 lineales core de los bloques Transformer (905.969.664 parametros, 96,13%). Las 29 lineales restantes (entradas/salidas, embeddings de posicion, cabezas AdaLN, modulos de senal y muestreador) se mantienen sin cuantizar para preservar la sensibilidad al condicionamiento y la geometria exacta del latente. La calibracion se realizo sobre 7 modelos abiertos (32 ventanas de espacio de pesos) con verificacion `check_no_eval_leakage(...)` contra la lista de exclusion, garantizando cero fugas de las redes de evaluacion.

## Capacidades

- Codificacion de pesos de redes PyTorch en un latente compacto de 128 dimensiones.
- Decodificacion del latente a redes funcionales (reconstruccion de pesos).
- Refinamiento latente en 10 pasos (Adam, `lr=0.05`) para recuperar rendimiento tras la cuantizacion.
- Optimizacion de redes directamente en espacio latente, sin descenso de gradiente sobre los pesos.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` sin modificar el codigo del pipeline original.
- Aceleracion mediante `theta_kernels.accelerate_theta` con kernels INT8 fusionados.
- Soporte de CUDA graphs con `bs=8` en Ada Lovelace.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: no es un modelo linguistico.

## Casos de uso

- Reconstruccion de checkpoints comprimidos: codificar y decodificar ResNet-18 o ViT-S para almacenar pesos en 0,98 GB en lugar de 3,77 GB, con perdida de precision inferior al 0,3% tras refinamiento.
- Investigacion en weight-space learning: usar el latente de 128 dimensiones para estudiar la geometria de redes y entrenar meta-modelos sobre representaciones de pesos.
- Edicion y merging de modelos en espacio latente: interpolar o combinar latentes de distintas redes en lugar de operar directamente sobre millones de pesos, reduciendo coste computacional.
- Optimizacion de redes en produccion: refinar redes pequeñas con 10 pasos latentes en GPUs de consumo (RTX 4090, RTX 3090) gracias a los kernels INT8, con hasta 1,97× mas velocidad de decode frente a BF16.
- Despliegue en hardware limitado: ejecutar el pipeline completo con un pico de 8,77 GiB de VRAM, permitiendo caber `theta-3B` en GPUs de 11 GB (RTX 2080 Ti, T4).
- Generacion de redes sinteticas para data augmentation: muestrear latentes del sampler gaussiano y decodificarlos en redes funcionales para aumentar zoos de evaluacion.
- Benchmarking de cuantizacion: comparar INT8 W8A8 frente a bf16, fp8, w4a16 y nvfp4 sobre las mismas redes para elegir el trade-off precision/espacio adecuado.

## Benchmarks y rendimiento

Resultados de reconstruccion de 7 redes con 10 pasos de refinamiento latente y preservacion del embedding de 128 dimensiones (comparados contra baseline FP32 en el mismo harness):

| Red | Metrica | Original | FP32 (paso 0 → 10) | INT8 + kernels (paso 0 → 10) | Delta refinado vs FP32 | R² pesos (paso 10) | Cos embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5% | 82,3% → 82,7% | 79,9% → **82,5%** | -0,2% | 0,8495 | 0,98004 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0% | 57,5% → 65,2% | 59,3% → **64,9%** | -0,3% | 0,8671 | 0,96170 |
| ViT-S, CIFAR-10 (no vista) | Top-1 ↑ | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales del autor: coseno medio del embedding de 128 dimensiones frente a FP32 de 0,96845; en Ada Lovelace, Group-128 INT8 MLP con FA2 cuantizado alcanza un 64,96% de alineacion en la media de 7 redes de vision, con -0,07 pp frente a BF16 y 5,68× en optimizacion latente. Aceleraciones de `theta-kernels` v5: hasta 1,85× decode y 1,69× refine frente a FP16 en Turing; hasta 1,97× decode y 1,81× refine frente a BF16 en Ampere.

## Requisitos de hardware

- VRAM pico para refinamiento de 10 pasos: 8,77 GiB.
- GPUs recomendadas: RTX 4090, L40S (Ada), A100, RTX 3090 (Ampere), H100, H200 (Hopper), RTX 5090, B200 (Blackwell), RTX 2080 Ti y T4 (Turing).
- Cabe en GPUs de consumo: RTX 4090, RTX 3090, RTX 2080 Ti; en Turing de 11 GB se puede ejecutar incluso `theta-3B`.
- Despliegue: PyTorch con `theta-kernels` (kernels INT8 fusionados); no aplica vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo de texto.
- Latencia: en Ada Lovelace, CUDA graphs con `bs=8` a 500,9 ms por ventana; aceleraciones relativas indicadas en la seccion de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| theta-1B-int8-w8a8 (este) | 942 M | INT8 W8A8 | 0,98 GB | MIT | Refinamiento 10 pasos, cos 0,968 |
| theta-1B-bf16 | 942 M | BF16 | no disponible | MIT | Release hermana sin cuantizar |
| theta-1B-fp8 | 942 M | FP8 | no disponible | MIT | Release hermana FP8 |
| theta-1B-w4a16-autoround | 942 M | W4A16 | no disponible | MIT | Release hermana de 4 bits |
| theta-1B-nvfp4 | 942 M | NVFP4 | no disponible | MIT | Release hermana para Blackwell |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni soporta tool calling, agentes o tareas linguisticas.
- La cuantizacion INT8 introduce una perdida de precision medible: -0,2% a -0,3% en Top-1 frente al baseline FP32 tras refinamiento en las redes evaluadas.
- El refinamiento latente requiere recalibracion de BatchNorm sin etiquetas (512 imagenes para ResNets, 256 bloques LM1B); sin este paso la precision cae sustancialmente (por ejemplo, 59,3% en CIFAR-100 frente al 64,9% refinado).
- Solo se han validado arquitecturas de vision (ResNet, ViT) y GPT-2 en la calibracion; el comportamiento en otras familias de redes no esta documentado.
- Requiere `theta-kernels` para obtener las aceleraciones anunciadas; sin ellos el rendimiento puede degradarse.
- La licencia MIT permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones de `weightspacelabs/theta-1B`.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero la reconstruccion de pesos puede producir redes funcionalmente distintas a la original en arquitecturas no vistas.
- El repositorio tiene 57 descargas y 0 likes en el momento de la consulta; es una release reciente con validacion limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Codigo y kernels: https://github.com/dansolombrino/theta-quant
- Release bf16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Release fp8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Release w4a16-autoround: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Release nvfp4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
