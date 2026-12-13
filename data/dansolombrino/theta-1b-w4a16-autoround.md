# dansolombrino/theta-1B-w4a16-autoround

## Resumen

Theta-1B-w4a16-autoround es una versión cuantizada a INT4 (esquema W4A16) del modelo fundacional `weightspacelabs/theta-1B`, desarrollado por Weight Space Labs. No es un modelo de lenguaje convencional: Theta es un modelo de espacio de pesos (weight-space learning) que codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite refinarlos u optimizarlos directamente en ese espacio latente. Esta release, publicada por el usuario `dansolombrino`, aplica cuantización AutoRound por grupos de 128 sobre el 96,13% de los parámetros (905.969.664 de 942.475.904), reduciendo el checkpoint de 3,77 GB en FP32 a 0,54 GB, una compresión de 6,98×.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible cuantizar agresivamente un modelo de reconstrucción de pesos sin destruir su capacidad de generar redes funcionales, gracias a un refinamiento latente de 10 pasos que recupera casi por completo el rendimiento del baseline FP32 (por ejemplo, ResNet-18 en CIFAR-10 pasa de 69,7% a 82,5% Top-1, frente al 82,7% del FP32). Por otro, introduce kernels fusionados propios (`theta-kernels` v5) con soporte desde Turing hasta Blackwell, lo que lo convierte en un caso práctico de despliegue de cuantización INT4 sobre hardware consumer y de datacenter.

El modelo conserva la licencia MIT del upstream y es drop-in compatible con el pipeline original (`WeightSpacePipeline.from_pretrained(...)`), de modo que puede sustituir al checkpoint BF16/FP32 sin cambios de código en la mayoría de flujos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (16 capas encoder + 16 capas decoder, `d_model=1536`) orientado a weight-space learning; incluye sampler latente gaussiano y módulos de modulación AdaLN |
| Parametros totales | 942.475.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre ventanas de pesos, no sobre tokens de texto) |
| Tipos de cuantizacion | INT4 W4A16 simétrico, group size 128, AutoRound SignSGD; pesos empaquetados en INT32 con escalas BF16 (`compressed-tensors` `pack-quantized`); 29 capas lineales no cuantizadas en FP16/BF16 |
| Idiomas soportados | No disponible (no procesa texto; el pipeline es `other`) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado INT4 + escalas BF16), compatible con `compressed-tensors`; requiere `wsl-theta` y `theta-kernels` |

## Arquitectura y entrenamiento

El modelo base Theta-1B es un transformer encoder-decoder de 16+16 capas con dimensión oculta 1536, diseñado para aprender una representación latente compacta de 128 dimensiones de los pesos de redes neuronales. El encoder comprime los pesos de una red de entrada en ese vector latente; el decoder los reconstruye en una red funcional. El modelo incorpora además un sampler latente gaussiano (`sampler.fc_mean`, `sampler.fc_std`), módulos de proyección de señales (LAPE y descripción) y cabezas de modulación AdaLN en el decoder, que se mantienen en precisión completa para preservar la geometría latente y la sensibilidad al condicionamiento.

Esta release concreta no reentrena el modelo: aplica cuantización post-entrenamiento con AutoRound (block-wise, SignSGD, simétrico, group-128) sobre las 128 capas lineales core del encoder y decoder. La calibración se realizó con 32 ventanas de espacio de pesos procedentes de 7 modelos abiertos (ViT-tiny, DeiT-tiny, ViT-MAE-base, ViT-base, CLIP ViT-B/16, CLIP ViT-B/32 y un ViT-tiny de timm), con verificación explícita `check_no_eval_leakage(...)` contra la lista de exclusión de evaluación, de modo que ninguna red del conjunto de test entró en calibración. Las 29 capas restantes (entradas/salidas, `position_embedding.mix`, AdaLN, proyecciones de señal y sampler) se mantienen sin cuantizar.

## Capacidades

- Codificación de los pesos de una red PyTorch arbitraria en un vector latente diferenciable de 128 dimensiones.
- Decodificación del vector latente de vuelta a pesos funcionales de una red neuronal.
- Refinamiento latente de 10 pasos con Adam (`lr=0.05`) que recupera buena parte del rendimiento perdido por la cuantización.
- Optimización de redes directamente en espacio latente (latent optimization), sin backprop sobre los pesos originales.
- Reconstrucción de arquitecturas convolucionales (ResNet-18) y basadas en transformer (ViT-S, ViT-tiny, CLIP).
- Preservación de la geometría del embedding latente: similitud coseno media de 0,82091 frente al baseline FP32.
- Compatibilidad drop-in con `WeightSpacePipeline.from_pretrained(...)` sin modificar el código del pipeline original.
- Soporte de kernels fusionados W4A8 (`theta-kernels` v5) en arquitecturas Turing, Ampere, Ada Lovelace, Hopper y Blackwell.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso sobre texto ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Compresión de checkpoints de modelos: codificar los pesos de una red entrenada en el latente de 128 dimensiones y almacenar solo ese vector, reduciendo el footprint en disco de forma drástica frente a guardar los pesos completos.
- Reconstrucción de redes en entornos con VRAM limitada: desplegar el modelo cuantizado (0,54 GB en disco, 11,03 GiB de pico en refinamiento de 10 pasos) en GPUs consumer como RTX 3090 o RTX 4090 para regenerar redes funcionales que de otro modo requerirían el checkpoint completo.
- Investigación en weight-space learning: usar la versión INT4 como baseline de bajo coste para estudiar cómo afecta la cuantización a la geometría latente y a la fidelidad de reconstrucción.
- Edición y merging de modelos en espacio latente: manipular el vector de 128 dimensiones (interpolación, aritmética latente) y decodificar para obtener redes nuevas, aprovechando que el pipeline es idéntico al del modelo completo.
- Ajuste fino eficiente de redes en producción: optimizar en el espacio latente con los kernels fusionados (4,94 ms/paso en RTX 4090, 6,35× más rápido que BF16) en lugar de hacer fine-tuning clásico sobre todos los pesos.
- Evaluación comparativa de esquemas de cuantización: servir como release de referencia W4A16 frente a las variantes bf16, fp8, int8-w8a8 y nvfp4 del mismo modelo base para medir el impacto de cada formato en tareas de reconstrucción.
- Docencia y prototipado: permitir a investigadores sin acceso a GPUs de gama alta experimentar con el pipeline completo de Theta en una sola GPU consumer, gracias a la reducción de memoria y a los kernels W4A8.

## Benchmarks y rendimiento

Resultados de reconstrucción de 7 redes con refinamiento latente de 10 pasos, evaluación mediante el pipeline sin modificar (`refine.ipynb` / `embed.ipynb`), comparando el modelo cuantizado con un baseline FP32 medido en el mismo harness:

| Red | Métrica | Original | FP32 Step 0 → 10 | Cuantizado Step 0 → 10 | Δ refinado vs FP32 | R² pesos (step 10) | Cos embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5% | 82,3% → 82,7% | 69,7% → 82,5% | -0,2% | 0,8438 | 0,87544 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0% | 57,5% → 65,2% | 45,2% → 63,8% | -1,4% | 0,8542 | 0,80802 |
| ViT-S, CIFAR-10 (no vista) | Top-1 ↑ | 85,1% | 63,9% → 74,9% | 53,8% → 72,5% | -2,5% | 0,8550 | 0,58227 |
| ResNet-18 (resto de la tabla) | — | — | — | — | — | — | — |

La información proporcionada corta la tabla en la cuarta fila, por lo que no se dispone del resto de redes evaluadas. Los datos disponibles muestran que el refinamiento de 10 pasos recupera entre el 97,5% y el 99,8% del rendimiento FP32 refinado en las tres redes reportadas, con una pérdida de entre 0,2 y 2,5 puntos de Top-1. La similitud coseno del embedding latente cae de forma notable en ViT-S (0,58227), lo que sugiere mayor sensibilidad de las arquitecturas transformer a la cuantización que las convolucionales.

Rendimiento de kernels (`theta-kernels` v5, W4A8 firmado):

| GPU | Aceleración decode vs FP16/BF16 | Aceleración refine | VRAM |
|---|---|---|---|
| Turing (RTX 2080 Ti / T4) | hasta 1,78× / 1,55× | — | 3,81 GiB |
| Ampere (RTX 3090 / A100) | hasta 1,87× / 1,74× | — | 4,70 GiB |
| Ada Lovelace (RTX 4090 / L40S) | — | 4,94 ms/paso, 6,35× vs BF16, 7,09× vs FP32 | 2,78 GiB |
| Hopper (H100 / H200) | kernels W4A8 + unpack BF16 | — | no disponible |
| Blackwell (RTX 5090 / B200) | kernels W4A8 + unpack BF16 | — | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,54 GB en disco; el pico medido durante el refinamiento de 10 pasos es de 11,03 GiB, aunque el consumo en decodificación pura es menor (2,78 GiB en RTX 4090 con kernels W4A8).
- GPUs recomendadas: RTX 4090 / L40S (Ada Lovelace) para el mejor rendimiento con kernels fusionados; H100 / H200 (Hopper) y B200 / RTX 5090 (Blackwell) para despliegues de datacenter; A100 / RTX 3090 (Ampere) como opción equilibrada.
- Cabe en GPU consumer: sí, en RTX 2080 Ti, RTX 3090, RTX 4090 y RTX 5090, con kernels W4A8 específicos por arquitectura.
- Opciones de despliegue: `wsl-theta` (`WeightSpacePipeline.from_pretrained`) más `theta-kernels` v5; también es posible el unpack a BF16 para usar el pipeline original sin kernels fusionados. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de generación de texto.
- Latencia y throughput: 4,94 ms/paso en optimización latente sobre RTX 4090 (6,35× frente a BF16 y 7,09× frente a FP32); aceleraciones de decodificación de hasta 1,87× en Ampere y 1,78× en Turing frente a FP16.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Tamaño en disco | Licencia | Contexto | Notas |
|---|---|---:|---:|---|---|---|
| theta-1B-w4a16-autoround (este) | 942.475.904 | INT4 W4A16 group-128 | 0,54 GB | MIT | No aplica | Compresión 6,98× vs FP32 |
| theta-1B-bf16 | 942.475.904 | BF16 | no disponible | MIT | No aplica | Referencia de precisión completa |
| theta-1B-fp8 | 942.475.904 | FP8 | no disponible | MIT | No aplica | Menor compresión que INT4 |
| theta-1B-int8-w8a8 | 942.475.904 | INT8 W8A8 | no disponible | MIT | No aplica | Cuantización de pesos y activaciones |
| theta-1B-nvfp4 | 942.475.904 | NVFP4 | no disponible | MIT | No aplica | Formato FP4 específico de NVIDIA |

No se dispone de datos de benchmarks de las variantes bf16, fp8, int8-w8a8 y nvfp4 en la información proporcionada, por lo que la comparación cuantitativa entre formatos no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas, no soporta tool calling ni agentes. Cualquier uso esperando esas capacidades es un error de categoría.
- La cuantización INT4 introduce una pérdida de fidelidad medible: entre 0,2 y 2,5 puntos de Top-1 tras refinamiento en las redes reportadas, con mayor degradación en arquitecturas transformer (ViT-S) que en convolucionales.
- La similitud coseno del embedding latente frente a FP32 es de 0,58227 en ViT-S, lo que indica que la geometría latente se altera de forma apreciable en algunos casos; no debe asumirse equivalencia con el modelo completo para tareas sensibles a la representación.
- El refinamiento de 10 pasos es necesario para recuperar rendimiento: sin él, el modelo cuantizado parte de valores notablemente inferiores (por ejemplo, 69,7% frente a 82,3% en ResNet-18/CIFAR-10).
- La calibración se hizo con 7 modelos ViT/CLIP de imagen; el comportamiento en otros dominios de pesos (LLMs, modelos de audio, difusión) no está validado en la información disponible.
- Requiere las librerías `wsl-theta` y `theta-kernels` v5, y kernels específicos por arquitectura de GPU; el rendimiento puede degradarse si se usa unpack a BF16 en lugar de los kernels fusionados.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de reconstruir redes con comportamiento distinto al original, especialmente fuera de la distribución de calibración.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base upstream y de los checkpoints que se codifiquen con él.
- El repositorio tiene solo 49 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria; conviene tratar los resultados como preliminares hasta replicarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dansolombrino/theta-1B-w4a16-autoround
- Modelo base: https://huggingface.co/weightspacelabs/theta-1B
- Código y kernels fusionados: https://github.com/dansolombrino/theta-quant
- Variante BF16: https://huggingface.co/dansolombrino/theta-1B-bf16
- Variante FP8: https://huggingface.co/dansolombrino/theta-1B-fp8
- Variante INT8 W8A8: https://huggingface.co/dansolombrino/theta-1B-int8-w8a8
- Variante NVFP4: https://huggingface.co/dansolombrino/theta-1B-nvfp4
