# dansolombrino/theta-200M-w4a16-autoround

## Resumen

Theta-200M-w4a16-autoround es una version cuantizada a INT4 del modelo fundacional Theta-200M de Weight Space Labs, un autoencoder que aprende un espacio latente diferenciable de 128 dimensiones sobre pesos de redes neuronales. Desarrollada por el usuario dansolombrino, esta variante aplica cuantizacion W4A16 con AutoRound (grupo simetrico de 128) sobre el 93,12% de los parametros del modelo base, reduciendo el peso en disco de 0,86 GB (FP32) a 0,13 GB, una compresion de 6,47x. El modelo conserva la compatibilidad directa con el pipeline original `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta`.

La relevancia de esta ficha radica en que Theta no es un modelo de lenguaje: es un modelo que codifica pesos de otras redes neuronales en un latente compacto, los decodifica de vuelta a redes funcionales y permite refinamiento y optimizacion en ese espacio latente. Esta version cuantizada mantiene esa funcionalidad con un footprint de VRAM de 5,10 GiB en refinamiento de 10 pasos, lo que la hace viable en GPUs de consumo.

Con 216.198.784 parametros totales, arquitectura encoder-decoder de 8+8 capas con `d_model=1024`, y licencia MIT, el modelo esta pensado para investigadores que trabajan en weight-space learning, reconstruccion de pesos y meta-aprendizaje sobre redes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder Transformer encoder-decoder (8 capas encoder + 8 capas decoder), `d_model=1024` |
| Parametros totales | 216.198.784 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16 (AutoRound, grupo simetrico 128, pesos INT32 empaquetados + escalas BF16); tambien disponible en bf16, fp8, int8-w8a8 y nvfp4 como releases hermanos |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, `compressed-tensors` pack-quantized, PyTorch |

## Arquitectura y entrenamiento

El modelo base Theta-200M es un autoencoder Transformer con 8 capas de encoder y 8 de decoder, dimension de modelo 1024, que mapea pesos de redes neuronales a un latente diferenciable de 128 dimensiones y los reconstruye de vuelta a redes funcionales. Incluye modulos de condicionamiento (AdaLN), proyecciones de senal LAPE y de descripcion, y un sampler gaussiano latente. Esta version cuantizada aplica AutoRound SignSGD INT4 W4A16 sobre 64 lineales core de los bloques encoder/decoder (201.326.592 parametros, 93,12% del total), mientras preserva en precision completa o media 21 lineales no core: `input_layer`, `output_layer`, `position_embedding.mix`, cabezas `adaln.linear` y `final_adaln.linear`, modulos `signal_modules.*` y `sampler.fc_mean`/`sampler.fc_std`.

La calibracion se realizo con ventanas de weight-space sin fuga de datos, sobre 7 modelos open-weight (32 ventanas): variantes ViT tiny/base, DeiT tiny, ViT-MAE y CLIP ViT. Se aplico una comprobacion `check_no_eval_leakage(...)` contra una lista de exclusion que incluye los zoos de evaluacion de Weight Space Labs y checkpoints de torchvision, garantizando que ninguna red de evaluacion entro en calibracion. Los kernels fusionados W4A8 (`theta-kernels` v5) proporcionan aceleracion especifica por arquitectura de GPU, con soporte desde Turing (SM75) hasta Blackwell (SM100/120).

## Capacidades

- Codificacion de pesos de redes PyTorch a un latente diferenciable de 128 dimensiones.
- Decodificacion de latentes a redes neuronales funcionales.
- Refinamiento latente en 10 pasos (Adam, `lr=0.05`) para recuperar precision tras la reconstruccion.
- Optimizacion de redes en espacio latente (latent opt) con aceleracion de hasta 7,09x frente a FP32 en Ada Lovelace.
- Reconstruccion de arquitecturas diversas: ResNet-18, ViT-S y otras redes con BatchNorm o LayerNorm.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` sin modificaciones en el codigo original.
- Soporte de kernels W4A8 fusionados en Turing, Ampere, Ada Lovelace, Hopper y Blackwell.
- No soporta tool calling, agentes, vision ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en weight-space learning: permite estudiar como se organiza el espacio latente de pesos de redes con un modelo 6,47x mas pequeno en disco, facilitando experimentos reproducibles en un solo equipo.
- Meta-aprendizaje y optimizacion en espacio latente: el modelo permite optimizar redes directamente en el latente de 128 dimensiones con un coste de 4,94 ms por paso en RTX 4090, adecuado para bucles de optimizacion de cientos de iteraciones.
- Compresion y almacenamiento de checkpoints: codificar pesos de modelos en latentes de 128 dimensiones reduce drasticamente el almacenamiento para pipelines de versionado o comparticion de pesos.
- Reconstruccion de redes tras corrupcion o poda: el refinamiento de 10 pasos recupera parte de la precision perdida (por ejemplo, ResNet-18 en CIFAR-10 pasa de 73,7% a 78,9% Top-1), util para reparar checkpoints danados.
- Despliegue en GPUs de consumo: con 5,10 GiB de VRAM pico en refinamiento, cabe en RTX 2080 Ti, RTX 3090, RTX 4090 y RTX 5090, permitiendo investigacion sin acceso a A100/H100.
- Generacion de embeddings de modelos para analisis de similitud: el latente de 128 dimensiones sirve para comparar arquitecturas o checkpoints mediante similitud coseno, util en estudios de evolucion de modelos.
- Calibracion y evaluacion de tecnicas de cuantizacion: sirve como caso de referencia para comparar AutoRound W4A16 frente a fp8, int8-w8a8 y nvfp4 sobre la misma arquitectura base.

## Benchmarks y rendimiento

Resultados de reconstruccion de 7 redes con refinamiento latente de 10 pasos y preservacion de embeddings (coseno 128-d frente a FP32):

| Red | Metrica | Original | FP32 (paso 0 a 10) | Cuantizado (paso 0 a 10) | Delta refinado vs FP32 | R² pesos (paso 10) | Cos 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no visto) | Top-1 | 85,5% | 78,5% a 80,1% | 73,7% a 78,9% | -1,2% | 0,7928 | 0,53527 |
| ResNet-18, CIFAR-100 (no visto) | Top-1 | 74,0% | 58,9% a 62,2% | 53,1% a 60,5% | -1,7% | 0,8038 | 0,56737 |
| ViT-S, CIFAR-10 (no visto) | Top-1 | 85,1% | 39,6% a 58,7% | 41,5% a 50,5% | -8,2% | 0,78 | no disponible |

Rendimiento de kernels (theta-kernels v5) por arquitectura de GPU:

| GPU | Aceleracion decode vs FP16/BF16 | Aceleracion refine | VRAM pico |
|---|---|---|---|
| Turing (SM75) | hasta 1,78x | hasta 1,55x | 3,81 GiB |
| Ampere (SM80/86) | hasta 1,87x | hasta 1,74x | 4,70 GiB |
| Ada Lovelace (SM89) | 4,94 ms/paso, 6,35x vs BF16, 7,09x vs FP32 | no disponible | 2,78 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 5,10 GiB pico en refinamiento de 10 pasos; 2,78 GiB en Ada Lovelace con kernels fusionados.
- GPUs recomendadas: RTX 2080 Ti o T4 (Turing), RTX 3090 / A100 (Ampere), RTX 4090 / L40S (Ada Lovelace), H100 / H200 (Hopper), RTX 5090 / B200 (Blackwell).
- Cabe en GPU de consumo: si, en RTX 2080 Ti, RTX 3090, RTX 4090 y RTX 5090.
- Opciones de despliegue: PyTorch con `theta-kernels` v5 para kernels W4A8 fusionados; tambien soporta desempaquetado drop-in a BF16 para ejecucion sin kernels especializados.
- Latencia: 4,94 ms por paso de optimizacion latente en RTX 4090; aceleracion de hasta 1,87x en decode y 1,74x en refine en Ampere frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Licencia | Enfoque |
|---|---|---|---|---|---|
| theta-200M-w4a16-autoround | 216,2 M | INT4 W4A16 | 0,13 GB | MIT | Weight-space autoencoder cuantizado |
| theta-200M-bf16 | 216,2 M | BF16 | no disponible | MIT | Weight-space autoencoder en BF16 |
| theta-200M-fp8 | 216,2 M | FP8 | no disponible | MIT | Weight-space autoencoder en FP8 |
| theta-200M-int8-w8a8 | 216,2 M | INT8 W8A8 | no disponible | MIT | Weight-space autoencoder en INT8 |
| theta-200M-nvfp4 | 216,2 M | NVFP4 | no disponible | MIT | Weight-space autoencoder en FP4 (Blackwell) |

No se dispone de modelos comparables de otros desarrolladores en la informacion proporcionada; las alternativas son los releases hermanos del mismo autor sobre la misma base.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni vision; su uso esta restringido a weight-space learning.
- La cuantizacion introduce perdida de precision: la similitud coseno del embedding 128-d frente a FP32 es de 0,54-0,57 en ResNets, lo que indica degradacion notable en la geometria latente.
- La reconstruccion de ViT-S en CIFAR-10 pierde 8,2% Top-1 frente a FP32 tras refinamiento, considerablemente peor que en ResNet-18 (1,2-1,7%).
- El refinamiento latente de 10 pasos es necesario para recuperar precision; sin el, la caida es mayor (por ejemplo, ResNet-18 CIFAR-10 parte de 73,7% frente a 78,5% de FP32).
- Los kernels W4A8 fusionados requieren `theta-kernels` v5 y GPU compatibles; en ausencia de ellos se depende del desempaquetado BF16, con menor rendimiento.
- La calibracion se hizo sobre ViT y CLIP; el comportamiento en arquitecturas muy distintas (por ejemplo, modelos de lenguaje o SSM) no esta caracterizado.
- Licencia MIT permite uso comercial, pero el modelo base y los kernels deben verificarse por separado.
- No hay datos publicados sobre sesgos, alucinacion o comportamiento multilingue porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Codigo y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release hermano BF16: https://huggingface.co/dansolombrino/theta-200M-bf16
- Release hermano FP8: https://huggingface.co/dansolombrino/theta-200M-fp8
- Release hermano INT8 W8A8: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Release hermano NVFP4: https://huggingface.co/dansolombrino/theta-200M-nvfp4
