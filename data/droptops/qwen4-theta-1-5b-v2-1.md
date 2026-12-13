# Droptops/Qwen4-Theta-1.5B-v2.1

## Resumen

Qwen4-Theta-1.5B-v2.1 es un autoencoder variacional de espacio de pesos (weight-space VAE) desarrollado por Droptops, no un modelo de lenguaje generativo pese a su nombre. Su funcion es comprimir, reconstruir, refinar y generar embeddings de checkpoints de redes neuronales de arquitecturas heterogeneas (ResNet-18, ViT, GPT-2) y de adaptadores de bajo rango (LoRA). Se distribuye con licencia Apache-2.0 y esta implementado sobre la libreria transformers.

El modelo tiene 1.524 millones de parametros totales, de los cuales 462,5 millones estan activos por token (un 30,34%), al emplear una arquitectura de mezcla de expertos dispersa (MoE). Combina mezcladores de secuencia hibridos basados en Gated DeltaNet bidireccional y atencion de bloque dispersa, con un cuello de botella latente gaussiano de 128 dimensiones por token. El checkpoint se entreno durante 6.000 pasos acumulados en dos NVIDIA H100 NVL de 96 GB.

Su relevancia actual radica en que aborda un problema poco explorado: el analisis y la manipulacion de pesos de redes neuronales como si fueran datos, lo que permite tareas de huella de tareas (task fingerprinting), recuperacion de linaje de trayectorias de entrenamiento y regresion de epocas sin datos, con resultados que en algunos benchmarks superan a las referencias oficiales theta-200M y theta-1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional de espacio de pesos con MoE dispersa, Gated DeltaNet bidireccional y atencion de bloque dispersa |
| Parametros totales | 1.524.201.440 (1,52B) |
| Parametros activos | 462,52M (30,34%) |
| Longitud de contexto | no disponible (ventana de tokenizacion de pesos de window_size=2048) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 3,05 GB) |

## Arquitectura y entrenamiento

La arquitectura se compone de 12 capas de codificador y 12 de decodificador con una relacion hibrida 3:1. Los mezcladores de secuencia alternan Gated DeltaNet bidireccional (con kernels Triton personalizados y una inversa WY de Schur por bloques 2x2) y atencion de bloque dispersa bidireccional con RoPE parcial. La capa feed-forward es una MoE dispersa estilo Qwen4 con 36 expertos enrutados, top-6 activos mas un experto compartido, usando `torch._grouped_mm` de CUTLASS sin sincronizacion. La topologia residual emplea Hyper-Connections (hc_count=4) y condicionamiento AdaLN en bfloat16 en el decodificador. La tokenizacion de pesos es sin perdida mediante ThetaTokenizer (tokensize=256), con embeddings posicionales de capa LAPE de 512 dimensiones y ventana de 2048.

El entrenamiento v2.1 acumula 6.000 pasos en 2x NVIDIA H100 NVL 96 GB con DDP, alcanzando 18.651 tok/s y 35,04 GB de VRAM pico por GPU, con pesos maestros en FP32 optimizados con Muon y AdamW. Los datos son exclusivamente trayectorias del split de entrenamiento (model_00..07) de los cuatro zoos de evaluacion de Weight Space Labs (gpt2-lm1b, resnet18-cifar10, resnet18-cifar100, vit-cifar10), con sobremuestreo 2x de gpt2-lm1b, aumento de pesos y co-entrenamiento procedural infinito de LoRA de 512 a 4096 dimensiones. Las trayectorias retenidas (model_08..09) y los seis LoRA de evaluacion de Mistral-7B se excluyeron al 100% del entrenamiento. La convergencia muestra 10 de 10 checkpoints consecutivos con nueva mejor marca en validacion sin sobreajuste.

## Capacidades

- Compresion y reconstruccion de checkpoints de redes neuronales en espacio de pesos con error de reconstruccion medido en R².
- Refinamiento latente diferenciable a traves del decodificador congelado (refinamiento iterativo ref10 y ref20).
- Generacion de embeddings de checkpoints para tareas de similitud y recuperacion.
- Huella de tareas de backbone (task fingerprinting) sobre 40 modelos con AUC LOTO de 0,9714 y precision 1-NN del 90,0%.
- Recuperacion de linaje de trayectorias de entrenamiento (trajectory lineage retrieval) con R@1 del 26,67% global y del 66,67% en vit-cifar10.
- Regresion de epocas sin datos (zero-data epoch regression) con Spearman de 0,9671 y R² de 0,9560 en resnet18-cifar10.
- Deteccion de cambios de familia de arquitectura ResNet18 a ViT-S con AUC de 1,0000.
- Soporte de checkpoints de ResNet-18, ViT, GPT-2 y adaptadores LoRA de 512 a 4096 dimensiones.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo de extraccion de caracteristicas (feature-extraction).

## Casos de uso

- Analisis forense de modelos: dado un checkpoint de origen desconocido, el modelo genera un embedding que permite identificar la arquitectura y la tarea de origen mediante comparacion de similitud, util para auditar modelos de terceros.
- Deteccion de linaje de entrenamiento: permite rastrear de que trayectoria de entrenamiento proviene un checkpoint concreto, lo que sirve para verificar procedencia y cumplimiento de licencias en pipelines de MLOps.
- Estimacion de epocas de entrenamiento sin acceso a datos: la regresion de epocas permite inferir en que punto del entrenamiento esta un checkpoint a partir solo de sus pesos, util para reanudar entrenamientos o auditar modelos publicados.
- Compresion de checkpoints para almacenamiento: el autoencoder comprime pesos de modelos en un latente de 128 dimensiones por token, lo que reduce el almacenamiento de repositorios de checkpoints historicos.
- Refinamiento de pesos: el refinamiento latente iterativo (ref10, ref20) mejora la reconstruccion de checkpoints, aplicable a la restauracion de pesos degradados o cuantizados.
- Deteccion de cambios de familia arquitectonica: con AUC de 1,0000 en la deteccion ResNet18 a ViT-S, se puede usar para clasificar automaticamente checkpoints en repositorios grandes.
- Co-entrenamiento con LoRA: el soporte procedural de LoRA de 512 a 4096 dimensiones permite analizar adaptadores de bajo rango de modelos como Mistral-7B (aunque estos se excluyeron del entrenamiento, el modelo esta disenado para procesarlos).
- Investigacion en geometria de espacio de pesos: la alineacion de similitud global (rho de +0,7976 frente a theta-200M) permite estudiar relaciones entre checkpoints a gran escala.

## Benchmarks y rendimiento

Reconstruccion en 16 modelos retenidos de 4 zoos (ventanas strided-8, H100 NVL), R² bruto:

| Zoo (n=4 cada uno) | v1 2k raw R² | v2.1 6k raw R² | v1 2k ref20 R² | v2.1 6k ref20 R² | H100 ms/win |
|---|---:|---:|---:|---:|---:|
| gpt2-lm1b | +0,0210 | +0,0537 (+156%) | +0,0539 | +0,0836 (+55%) | 60,35 (42,6 estable) |
| resnet18-cifar10 | +0,4799 | +0,4768 | +0,4903 | +0,4953 | 42,62 |
| resnet18-cifar100 | +0,3746 | +0,3788 | +0,3874 | +0,3952 | 42,65 |
| vit-cifar10 | +0,4577 | +0,4613 | +0,4677 | +0,4689 | 42,63 |
| Media global 16 modelos | +0,3333 | +0,3427 | +0,3499 | +0,3608 | 47,06 (1,90x vs v1) |

Comparativa head-to-head en 11 modelos retenidos sobre NVIDIA DGX Spark GB10:

| Modelo | Parametros activos | raw R² | ref10 R² | ref20 R² | GB10 ms/win | VRAM pico |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-Theta 1.5B (Spark 160 pasos) | 462,5M | -0,0234 | +0,1240 | +0,1959 | 369,81 ms | 56,92 GB |
| Qwen4-Theta 1.5B (H100 v1 2k) | 462,5M | +0,4487 | +0,4551 | +0,4596 | 366,34 ms | 52,64 GB |
| Qwen4-Theta 1.5B (H100 v2.1 6k) | 462,5M | +0,4496 | +0,4615 | +0,4653 | 325,50 ms (311,6 estable) | 45,65 GB |
| theta-200M oficial | 200M | +0,8538 | +0,8628 | +0,8711 | 42,88 ms | 6,02 GB |
| theta-1B oficial | 1.000M | +0,8702 | +0,8916 | +0,9058 | 133,66 ms | 18,60 GB |

Alineacion de geometria global (64 checkpoints): correlacion de similitud por pares frente a theta-200M de rho = +0,7976 (resnet18-cifar10: +0,8364; resnet18-cifar100: +0,7932); frente a theta-1B de rho = +0,6181 (superior al +0,5260 de theta-200M frente a theta-1B). AUC de deteccion cruzada ResNet18 a ViT-S de 1,0000 (frente a 0,9613 en v1).

Suite de utilidad en espacio de pesos (64 checkpoints, GB10):

| Benchmark | Qwen4-Theta 1.5B v2.1 | theta-200M | theta-1B | Stats analiticos 18D |
|---|---:|---:|---:|---:|
| Backbone task fingerprinting (40 modelos, AUC LOTO / 1-NN) | 0,9714 / 90,0% | 0,9766 / 95,0% | — | 0,9271 / 87,5% |
| Trajectory lineage retrieval (60 consultas, R@1 / MRR) | 26,67% / 0,3501 | 25,00% / 0,3191 | 16,67% / 0,2405 | 8,33% / 0,1653 |
| Trajectory lineage retrieval (vit-cifar10, R@1 / MRR) | 66,67% / 0,7207 | 62,50% / 0,6729 | 41,67% / 0,4622 | 20,83% / 0,2971 |
| Zero-data epoch regression (resnet18-cifar10, Spearman / R²) | 0,9671 / 0,9560 | 0,9928 / 0,9831 | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 el checkpoint ocupa 3,05 GB, pero la evaluacion reporta 45,65 GB de VRAM pico en GB10 y 52,64 GB en H100 para la version v1, debido a los estados intermedios y kernels de atencion y MoE.
- GPU recomendadas: NVIDIA H100 NVL 96 GB (entrenamiento y evaluacion de referencia) y NVIDIA DGX Spark GB10 (evaluacion). No se documentan pruebas en A100, RTX 4090 ni otras consumer GPU.
- Cabe en consumer GPU: no disponible; los picos de VRAM reportados (45-57 GB) superan la memoria de las GPU de consumo habituales.
- Opciones de despliegue: transformers (libreria declarada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 311,6 ms por ventana en estado estable en GB10 (325,50 ms con arranque) y 47,06 ms por ventana en H100 NVL; 18.651 tok/s durante el entrenamiento en 2x H100 NVL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R² bruto (11 modelos) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-Theta 1.5B v2.1 | 1,52B totales / 462,5M activos | no disponible | +0,4496 | Apache-2.0 | Hugging Face |
| theta-200M oficial | 200M | no disponible | +0,8538 | no disponible | referencia oficial de Weight Space Labs |
| theta-1B oficial | 1.000M | no disponible | +0,8702 | no disponible | referencia oficial de Weight Space Labs |
| Qwen4-Theta 1.5B v1 2k | 1,52B totales / 462,5M activos | no disponible | +0,4487 | Apache-2.0 | version anterior del mismo autor |

Las referencias oficiales theta-200M y theta-1B superan a Qwen4-Theta en R² de reconstruccion bruto, pero Qwen4-Theta v2.1 las supera en recuperacion de linaje de trayectorias (R@1 de 26,67% frente a 25,00% y 16,67%) y en deteccion de cambio de familia arquitectonica (AUC de 1,0000). En huella de tareas, theta-200M mantiene una ligera ventaja (AUC de 0,9766 frente a 0,9714).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso, pese a la denominacion "Qwen4" en el nombre.
- Solo soporta ingles como idioma declarado y su uso esta limitado a extraccion de caracteristicas sobre pesos de redes neuronales.
- El R² de reconstruccion bruto es bajo en gpt2-lm1b (+0,0537), lo que indica dificultades con modelos de lenguaje de gran tamano; el rendimiento es mucho mejor en ResNet-18 y ViT (en torno a +0,46-0,48).
- Las referencias oficiales theta-200M y theta-1B obtienen R² de reconstruccion notablemente superiores (+0,85-0,87), por lo que este modelo no es la mejor opcion para reconstruccion pura.
- Los LoRA de Mistral-7B se excluyeron del entrenamiento, por lo que su comportamiento en adaptadores de modelos de lenguaje no esta validado con datos retenidos de ese tipo.
- El modelo se entreno solo con trayectorias de cuatro zoos (gpt2-lm1b, resnet18-cifar10, resnet18-cifar100, vit-cifar10); su generalizacion a otras arquitecturas o dominios no esta documentada.
- Riesgo de sobreajuste a las familias de arquitectura de entrenamiento: la deteccion cruzada funciona entre ResNet18 y ViT-S, pero no se reportan pruebas con familias mas alla de las cuatro usadas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo depende de codigo y kernels personalizados (Triton, CUTLASS) cuyo mantenimiento y soporte no estan garantizados.
- El repositorio tiene solo 62 descargas y 1 like, lo que indica una validacion comunitaria muy limitada.
- El pico de VRAM reportado (45-57 GB) impide su despliegue en GPU de consumo sin cuantizacion, y no se documentan tipos de cuantizacion disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Droptops/Qwen4-Theta-1.5B-v2.1
- Codigo y paper tecnico: https://github.com/Droptops/qt314
- Agente de codigo relacionado QT-Fusion v3: https://github.com/Droptops/qt-fusion
- Agent card de QT-Fusion: https://github.com/Droptops/qt-fusion/blob/main/AGENT_CARD.md
