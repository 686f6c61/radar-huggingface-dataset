# Droptops/Qwen4-Theta-1.5B-v2.1

## Resumen

Qwen4-Theta-1.5B-v2.1 es un autoencoder variacional de espacio de pesos (weight-space VAE) con arquitectura de mezcla de expertos dispersa (MoE), desarrollado por Droptops. No es un modelo de lenguaje generativo al uso: su funcion es comprimir, reconstruir, refinar y generar embeddings de checkpoints de redes neuronales de arquitecturas heterogeneas (ResNet-18, ViT, GPT-2) y de adaptadores de bajo rango (LoRA). El modelo tokeniza los pesos de otro modelo, los proyecta a un cuello de botella latente gaussiano de 128 dimensiones por token y los reconstruye mediante un decodificador congelado.

Con 1.524,2 millones de parametros totales y 462,5 millones activos por token (30,34%), emplea una pila hibrida de 12 capas de encoder y 12 de decoder con mezcladores de secuencia bidireccionales: Gated DeltaNet y atencion block-sparse. Su relevancia actual radica en que aborda un problema emergente en el ecosistema open source: la gestion, indexacion y compresion de bibliotecas masivas de checkpoints y adaptadores LoRA, un terreno donde los metodos analiticos clasicos empiezan a no escalar.

Se distribuye en formato bfloat16 safetensors (3,05 GB) bajo licencia Apache-2.0, con pesos verificados sin delta de R² respecto a los maestros en FP32. Es un checkpoint de investigacion intermedio, entrenado con un presupuesto de computo modesto (6000 pasos acumulados en 2 GPU H100 NVL), no un modelo preentrenado a escala web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional de espacio de pesos con MoE dispersa; encoder/decoder hibridos con Gated DeltaNet bidireccional y atencion block-sparse |
| Parametros totales | 1.524.201.440 (1,52B) |
| Parametros activos | 462,52M por token (30,34%) |
| Longitud de contexto | no disponible (ventana de tokenizacion de pesos: window_size=2048) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (la model card declara solo ingles; el modelo opera sobre pesos, no sobre texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 3,05 GB) |

## Arquitectura y entrenamiento

El modelo se compone de 12 capas de encoder y 12 de decoder con una relacion hibrida 3:1. Los mezcladores de secuencia combinan una Gated DeltaNet bidireccional (con kernels Triton propios con tiling DV y inversion WY por bloques Schur 2x2) y una atencion block-sparse bidireccional con RoPE parcial. La capa feed-forward es un MoE disperso estilo Qwen4 con 36 expertos enrutados, top-6 activos mas un experto compartido, implementado con `torch._grouped_mm` de CUTLASS sin sincronizacion. La topologia residual usa Hyper-Connections (hc_count=4) y el decoder incorpora condicionamiento AdaLN en BF16.

La tokenizacion de pesos es sin perdidas mediante `ThetaTokenizer` (tokensize=256) con embeddings posicionales de capa LAPE de 512 dimensiones y ventana de 2048. El cuello de botella latente es gaussiano variacional de 128 dimensiones por token, lo que permite refinamiento latente diferenciable a traves del decoder congelado. El entrenamiento se realizo en 2 GPU NVIDIA H100 NVL de 96 GB con DDP (18.651 tok/s, 35,04 GB de VRAM pico por GPU), pesos maestros en FP32 y optimizadores Muon + AdamW. Los datos fueron exclusivamente trayectorias del split de entrenamiento (model_00..07) de cuatro zoos de evaluacion de Weight Space Labs (`gpt2-lm1b`, `resnet18-cifar10`, `resnet18-cifar100`, `vit-cifar10`), con upsampling 2x de `gpt2-lm1b`, aumento de pesos y coentrenamiento procedural de LoRA de 512 a 4096 dimensiones. Las trayectorias retenidas (model_08..09) y los 6 LoRA de evaluacion de Mistral-7B se excluyeron al 100% del entrenamiento.

## Capacidades

- Compresion y reconstruccion de checkpoints de redes neuronales de arquitecturas heterogeneas (ResNet-18, ViT, GPT-2).
- Codificacion y decodificacion de adaptadores LoRA de dimensiones variables (512 a 4096).
- Generacion de embeddings de espacio de pesos para comparacion y agrupamiento de checkpoints.
- Deteccion de familia arquitectonica cruzada (ResNet18 a ViT-S) con AUC de 1,0000.
- Refinamiento latente diferenciable a traves del decoder congelado.
- Alineacion de geometria global de espacio de pesos (correlacion de similitud por pares frente a modelos theta de referencia).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales; su pipeline es feature-extraction.

## Casos de uso

- Indexacion y busqueda en bibliotecas de LoRA: el modelo genera embeddings de espacio de pesos que permiten agrupar y recuperar adaptadores similares sin ejecutar inferencia sobre los modelos base, util para catalogos con miles de LoRA.
- Deteccion de procedencia y familia arquitectonica: dado un checkpoint desconocido, el modelo clasifica su familia (ResNet, ViT, GPT-2) con AUC de 1,0000 en la evaluacion cruzada ResNet18 a ViT-S, aplicable a pipelines de curacion de repositorios.
- Compresion de checkpoints para almacenamiento: la representacion latente de 128 dimensiones por token permite almacenar una version comprimida del checkpoint y reconstruirlo con R² de hasta 0,4653 (ref20) en modelos de vision.
- Auditoria de similitud entre modelos: la correlacion de similitud por pares (ρ = +0,7976 frente a theta-200M) permite detectar checkpoints derivados o fine-tuneados de un modelo original en flujos de compliance de licencias.
- Investigacion en geometria de espacio de pesos: el modelo sirve como banco de pruebas para estudiar la estructura latente de redes neuronales y comparar metodos de codificacion.
- Refinamiento de adaptadores de bajo rango: el cuello de botella latente diferenciable permite optimizar representaciones de LoRA en el espacio latente antes de decodificarlas, util en experimentos de merging o interpolacion de adaptadores.

## Benchmarks y rendimiento

Reconstruccion en 16 modelos retenidos de 4 zoos (ventanas strided-8, H100 NVL):

| Zoo (n=4 cada uno) | v1 2k raw R² | v2.1 6k raw R² | v1 2k ref20 R² | v2.1 6k ref20 R² | H100 ms/ventana |
|---|---:|---:|---:|---:|---:|
| gpt2-lm1b | +0,0210 | +0,0537 (+156%) | +0,0539 | +0,0836 (+55%) | 60,35 (42,6 estable) |
| resnet18-cifar10 | +0,4799 | +0,4768 | +0,4903 | +0,4953 | 42,62 |
| resnet18-cifar100 | +0,3746 | +0,3788 | +0,3874 | +0,3952 | 42,65 |
| vit-cifar10 | +0,4577 | +0,4613 | +0,4677 | +0,4689 | 42,63 |
| Media 16 modelos | +0,3333 | +0,3427 | +0,3499 | +0,3608 | 47,06 (1,90x vs v1) |

Comparativa head-to-head en 11 modelos retenidos sobre NVIDIA DGX Spark GB10:

| Modelo | Parametros activos | raw R² | ref20 R² | ms/ventana GB10 | VRAM pico |
|---|---:|---:|---:|---:|---:|
| Qwen4-Theta 1.5B (Spark 160 pasos) | 462,5M | -0,0234 | +0,1959 | 369,81 ms | 56,92 GB |
| Qwen4-Theta 1.5B (H100 v1 2k) | 462,5M | +0,4487 | +0,4596 | 366,34 ms | 52,64 GB |
| Qwen4-Theta 1.5B (H100 v2.1 6k) | 462,5M | +0,4496 | +0,4653 | 325,50 ms (311,6 estable) | 45,65 GB |
| theta-200M oficial (referencia preentrenada) | 200M | +0,8538 | +0,8711 | 42,88 ms | 6,02 GB |
| theta-1B oficial (referencia preentrenada) | 1000M | +0,8702 | +0,9058 | 133,66 ms | 18,60 GB |

Geometria global de espacio de pesos (64 checkpoints): correlacion de similitud por pares frente a theta-200M de ρ = +0,7976; frente a theta-1B de ρ = +0,6181 (superior al +0,5260 de theta-200M frente a theta-1B). AUC de deteccion cruzada ResNet18 a ViT-S de 1,0000.

## Requisitos de hardware

- VRAM estimada para inferencia: 45,65 GB de VRAM pico medida en DGX Spark GB10 y 35,04 GB por GPU durante entrenamiento en H100 NVL; los pesos en bfloat16 ocupan 3,05 GB, pero el pico de ejecucion supera ampliamente esa cifra por las activaciones y buffers de ventana.
- GPU recomendadas: NVIDIA H100 NVL (96 GB) para evaluacion a maxima velocidad (42,6 ms/ventana estable); NVIDIA DGX Spark GB10 funciona pero con 311,6 ms/ventana estable.
- No cabe en GPU de consumo (RTX 4090, 24 GB) segun las mediciones publicadas; se requiere al menos 46 GB de VRAM para el pico observado.
- Opciones de despliegue: libreria transformers con safetensors; los kernels Triton personalizados (Gated DeltaNet, atencion block-sparse) requieren el codebase qt314 del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42,6 ms por ventana en H100 NVL (estable) y 311,6 ms en GB10; throughput de entrenamiento de 18.651 tok/s con 2 GPU H100 NVL en DDP.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | R² ref20 (vision) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Qwen4-Theta-1.5B-v2.1 | 1,52B | 462,5M | ventana de 2048 tokens de pesos | 0,4653 | Apache-2.0 | Hugging Face |
| theta-200M oficial | 200M | no aplica (denso) | no disponible | 0,8711 | no disponible | referencia de Weight Space Labs |
| theta-1B oficial | 1000M | no aplica (denso) | no disponible | 0,9058 | no disponible | referencia de Weight Space Labs |

Los modelos theta-200M y theta-1B son las referencias preentrenadas a mayor escala de Weight Space Labs; superan a Qwen4-Theta en calidad de reconstruccion (R² de 0,87 a 0,91 frente a 0,47) pero no son autoencoders dispersos ni estan disponibles publicamente en Hugging Face segun la informacion consultada. Qwen4-Theta ofrece la ventaja de ser un checkpoint abierto con licencia permisiva y capacidades de refinamiento latente diferenciable que los theta densos no documentan.

## Limitaciones y advertencias

- Escala de preentrenamiento: entrenado durante 6000 pasos sobre 4 zoos publicos de evaluacion con un presupuesto de unos 63 USD, no sobre un corpus a escala web; el R² de reconstruccion (0,465 ref20 en vision, 0,084 en GPT-2) esta lejos de la paridad con theta-200M y theta-1B.
- Indexacion de bibliotecas LoRA: el coentrenamiento procedural mejoro los modos de segundo orden `encode_delta` (delta_gram de -0,275 a +0,350; delta_energy de -0,525 a +0,318 frente a ΔW), pero la similitud analitica de Grassmann O(r²d) sigue siendo muy superior (ρ = +0,9179 frente a conos de comportamiento) para indexacion de produccion.
- Ranking residual intra-ViT: el aumento de pesos con inversion de signo mejoro el R² y el AUC ResNet18 a ViT (1,0000), pero comprimio el ordenamiento residual intra-ViT (swap_spearman_rho = -0,0626 frente a +0,7991 de v1 2k); si la aplicacion requiere ranking residual estricto dentro de ViT, debe usarse v1 o fine-tunear sin ese aumento.
- El modelo no genera texto ni soporta tool calling, agentes o capacidades multimodales; cualquier uso debe enmarcarse en feature-extraction sobre pesos.
- Idioma declarado solo ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion no aplica en el sentido habitual, pero la reconstruccion de checkpoints es aproximada y puede introducir artefactos en los pesos decodificados.
- Dependencia del codebase qt314 para los kernels personalizados; no hay soporte documentado en frameworks de despliegue estandar.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es un checkpoint de investigacion sin garantias de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Droptops/Qwen4-Theta-1.5B-v2.1
- Codigo y paper tecnico: https://github.com/Droptops/qt314
