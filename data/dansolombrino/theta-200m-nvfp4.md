# dansolombrino/theta-200M-nvfp4

## Resumen

Theta-200M-nvfp4 es una versión cuantizada en NVFP4 del modelo fundacional Theta-200M de Weight Space Labs, un modelo de espacio de pesos (weight-space learning) diseñado para codificar los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones y decodificarlos de vuelta a redes funcionales. El autor de esta release es dansolombrino, que publica una familia de cuantizaciones del checkpoint base (bf16, fp8, int8-w8a8, w4a16-autoround y nvfp4). La arquitectura es un transformer con 8 capas de encoder y 8 de decoder, con `d_model=1024` y 216.198.784 parámetros totales.

El modelo no genera texto ni imágenes: su tarea es la reconstrucción y el refinamiento de pesos de otras redes (ResNet, ViT, GPT-2) en espacio latente. Esta release NVFP4 cuantiza el 93,12% de los parámetros (201.326.592) en formato FP4 E2M1 con escalas de bloque FP8 E4M3 y escala global FP32, reduciendo el peso del repositorio a 0,14 GB (6,05× menos que el checkpoint FP32 de 0,86 GB). Es relevante para quienes necesitan desplegar el pipeline de Theta en GPUs con poca VRAM o aprovechar los Tensor Cores FP4 de Blackwell, manteniendo compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` sin modificar código.

La release incluye kernels fusionados propios (`theta-kernels` v5) que emulan NVFP4 de forma nativa en arquitecturas Turing, Ampere, Ada y Hopper, y usan los Tensor Cores FP4 reales en Blackwell. El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas encoder + 8 decoder, `d_model=1024`), modelo de espacio de pesos con latente gaussiano de 128 dimensiones |
| Parametros totales | 216.198.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: procesa pesos, no secuencias de texto) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, bloque-16 con escalas FP8 E4M3FN y escala global FP32 por tensor); 93,12% de parámetros cuantizados; 21 capas lineales de condicionamiento/I-O/AdaLN/sampler preservadas en precisión completa o media |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`); librería PyTorch |

## Arquitectura y entrenamiento

El modelo base Theta-200M es un transformer encoder-decoder que aprende una representación latente compacta y diferenciable de los pesos de redes neuronales. El encoder proyecta los pesos de una red de entrada a un latente de 128 dimensiones; el decoder reconstruye pesos funcionales a partir de ese latente. El pipeline incluye un sampler gaussiano (`sampler.fc_mean`, `sampler.fc_std`), módulos de modulación AdaLN y proyecciones de señal LAPE y de descripción. El modelo permite además refinamiento latente de 10 pasos con Adam (`lr=0.05`) y optimización de redes directamente en el espacio latente.

Esta release aplica AutoRound calibrado sobre `compressed-tensors` en formato NVFP4 a las 64 capas lineales de los bloques transformer del encoder y decoder. Se preservan sin cuantizar las 21 capas lineales no centrales (`input_layer`, `output_layer`, `position_embedding.mix`, todas las `adaln.linear` y `final_adaln.linear`, proyecciones `signal_modules.*` y el sampler), para mantener la sensibilidad al condicionamiento y la geometría exacta del latente. La calibración se realizó sobre 7 modelos de pesos abiertos (32 ventanas de espacio de pesos) de familias ViT y CLIP, con verificación explícita `check_no_eval_leakage(...)` contra una lista de exclusión de redes de evaluación, de modo que ningún modelo del conjunto de test entró en la calibración. Los kernels fusionados `theta-kernels` v5 emulan NVFP4 en GPUs sin soporte nativo y aprovechan los Tensor Cores FP4 en Blackwell.

## Capacidades

- Codificación de los pesos de una red neuronal (ResNet, ViT, GPT-2, CNN pequeñas) en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a pesos funcionales de una red.
- Refinamiento latente de 10 pasos con Adam para recuperar precisión tras la reconstrucción.
- Optimización de redes en espacio latente en lugar de en espacio de pesos.
- Cálculo de embeddings de modelo de 128 dimensiones (media agrupada sobre tokens válidos) para comparación y búsqueda entre redes.
- Compatibilidad directa con el pipeline `wsl-theta` sin modificar código (`WeightSpacePipeline.from_pretrained(...)`).
- Ejecución nativa o emulada de NVFP4 según arquitectura de GPU (Turing, Ampere, Ada, Hopper y Blackwell).
- No soporta generación de texto, visión, audio, tool calling ni razonamiento multi-paso: su dominio es exclusivamente el espacio de pesos.

## Casos de uso

- Compresión de checkpoints para almacenamiento y distribución: el pipeline codifica los pesos de una red en un latente de 128 dimensiones y los guarda con una huella en disco 6,05× menor que FP32, útil para servir catálogos grandes de modelos con poco almacenamiento.
- Reconstrucción de redes en GPUs de gama consumer: con 5,10 GiB de VRAM pico en el refinamiento de 10 pasos, cabe en una RTX 4090 o RTX 3090 y permite decodificar y refinar redes sin necesidad de un A100.
- Búsqueda y comparación de modelos por similitud: los embeddings de 128 dimensiones permiten indexar redes y recuperar las más parecidas, por ejemplo para detectar duplicados o agrupar checkpoints por familia.
- Optimización de arquitecturas en espacio latente: en lugar de entrenar pesos directamente, se optimiza el vector latente con menos dimensiones, lo que reduce el coste de búsqueda y permite explorar variantes de una red con menos cómputo.
- Ajuste fino ligero de redes preentrenadas: el refinamiento de 10 pasos recupera parte de la precisión perdida por la reconstrucción (por ejemplo, ResNet-18 en CIFAR-10 pasa de 77,6% a 80,0% de Top-1) sin reentrenar desde cero.
- Investigación en representaciones de pesos: el modelo sirve como banco de pruebas para estudiar cómo se organiza la información de los pesos en un espacio latente de baja dimensión y cómo afecta la cuantización a esa geometría.
- Despliegue en Blackwell con Tensor Cores FP4: en RTX 5090 o B200 se ejecuta con FP4 nativo, lo que reduce latencia y huella frente a la emulación en arquitecturas anteriores.

## Benchmarks y rendimiento

Resultados de reconstrucción de 7 redes con refinamiento latente de 10 pasos, comparados contra una línea base FP32 en el mismo harness:

| Red | Métrica | Original | FP32 (paso 0 → 10) | Cuantizado (paso 0 → 10) | Δ refinado vs FP32 | R² de pesos (paso 10) | Cos. embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5% | 78,5% → 80,1% | 77,6% → 80,0% | -0,1% | 0,7987 | 0,62303 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0% | 58,9% → 62,2% | 57,0% → 60,8% | -1,4% | 0,8249 | 0,67954 |
| ViT-S, CIFAR-10 (no vista) | Top-1 ↑ | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos adicionales de la model card: coseno medio del embedding de 128 dimensiones frente a FP32 de 0,79925; en Ada Lovelace (RTX 4090/L40S) el desempeño medio en 7 redes de visión alineadas es del 63,75% y la NLL de GPT-2 es 6,46; con `bs=8` y CUDA graphs ocupa 14,80 GiB a 502,1 ms por ventana. VRAM pico del refinamiento de 10 pasos: 5,10 GiB.

## Requisitos de hardware

- VRAM estimada: 5,10 GiB pico para el refinamiento latente de 10 pasos; 3,86 GiB en Turing para decodificación con `theta-kernels` v5; 4,81 GiB en Ampere para decodificación y refinamiento; 1,34 GiB para optimización latente.
- GPUs recomendadas por arquitectura: Turing (RTX 2080 Ti, T4, SM75), Ampere (RTX 3090, A100, SM80/86), Ada Lovelace (RTX 4090, L40S, SM89), Hopper (H100, H200, SM90) y Blackwell (RTX 5090, B200, SM100/120).
- Cabe en GPU consumer: sí, en RTX 2080 Ti, RTX 3090, RTX 4090 y RTX 5090; en Blackwell se usan Tensor Cores FP4 nativos.
- Opciones de despliegue: PyTorch con `wsl-theta` y `theta-kernels` v5 (kernels fusionados propios); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no genera texto.
- Rendimiento relativo: hasta 1,75× decodificación y 1,43× refinamiento frente a FP16 en Turing; hasta 1,86× decodificación y 1,72× refinamiento frente a BF16 en Ampere; en Ada, el unpack NVFP4→FP8 en una pasada reduce el error 3×.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-200M-nvfp4 (esta release) | 216,2 M | no aplica | NVFP4 (bloque-16, escalas FP8) | MIT | Hugging Face |
| theta-200M-bf16 | 216,2 M | no aplica | BF16 | MIT | Hugging Face |
| theta-200M-fp8 | 216,2 M | no aplica | FP8 | MIT | Hugging Face |
| theta-200M-int8-w8a8 | 216,2 M | no aplica | INT8 (W8A8) | MIT | Hugging Face |
| theta-200M-w4a16-autoround | 216,2 M | no aplica | W4A16 AutoRound | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, salvo el tamaño de pesos (0,14 GB en NVFP4 frente a 0,86 GB en FP32) y las métricas de reconstrucción recogidas en la sección anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo opera sobre pesos de redes, no sobre texto, por lo que los sesgos de dominio dependen de las redes codificadas.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la reconstrucción introduce error: la similitud de coseno media del embedding frente a FP32 es 0,79925 y el R² de pesos reconstruidos ronda 0,80–0,82, lo que implica pérdida medible en la geometría latente.
- Limitación de dominio: solo procesa pesos de redes neuronales; no admite entradas de texto, imagen ni audio.
- Cobertura de evaluación parcial: la tabla de benchmarks de la model card está truncada y la fila de ViT-S CIFAR-10 no incluye valores; conviene validar en el caso de uso concreto antes de producción.
- Restricciones de licencia: MIT, permite uso comercial, pero debe respetarse la licencia del checkpoint base `weightspacelabs/theta-200M` y de los modelos cuyos pesos se codifiquen.
- Dependencia de kernels propios: el rendimiento NVFP4 depende de `theta-kernels` v5; sin ellos, la emulación puede degradar la latencia.
- Calibración limitada a 7 modelos ViT/CLIP: la generalización a otras familias de pesos (LLM grandes, SSM) no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-200M-nvfp4
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Release bf16: https://huggingface.co/dansolombrino/theta-200M-bf16
- Release fp8: https://huggingface.co/dansolombrino/theta-200M-fp8
- Release int8-w8a8: https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Release w4a16-autoround: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
