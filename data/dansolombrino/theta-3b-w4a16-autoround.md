# dansolombrino/theta-3B-w4a16-autoround

## Resumen
Theta-3B-w4a16-autoround es una versión cuantizada a INT4 (esquema W4A16 con AutoRound) del modelo fundacional `weightspacelabs/theta-3B`, publicado por el usuario dansolombrino. No se trata de un modelo de lenguaje: Theta es un modelo de espacio de pesos (weight-space learning) que codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite optimizarlos directamente en ese espacio latente. El modelo base tiene 3.267.324.544 parámetros con `d_model=3072` y una arquitectura encoder-decoder de 14+14 capas Transformer.

La relevancia de esta release es práctica: reduce el checkpoint de 13,07 GB en FP32 a 1,83 GB (ratio de compresión 7,15x) manteniendo una fidelidad numérica alta frente al original (coseno de decodificación 0,99936 y coseno de gradiente 0,99771). Es compatible de forma directa con la API `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta`, por lo que puede sustituir al modelo en BF16 sin cambios de código.

La cuantización afecta al 97,05% de los parámetros (112 lineales de los bloques encoder/decoder), dejando 27 módulos de condicionamiento, E/S, AdaLN y sampler en precisión completa para preservar la geometría latente. Está pensado para entornos con VRAM limitada que necesiten hacer refinamiento latente con autograd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (14 capas encoder + 14 capas decoder), modelo de espacio de pesos con espacio latente de 128 dimensiones |
| Parametros totales | 3.267.324.544 (`d_model=3072`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de `window_size=2048`, no sobre texto) |
| Tipos de cuantizacion | INT4 W4A16 simetrico, group-128, AutoRound (SignSGD); pesos empaquetados INT32 + escalas BF16 via `compressed-tensors` |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors` pack-quantized), libreria PyTorch |

## Arquitectura y entrenamiento
El modelo base Theta es un encoder-decoder Transformer que aprende una representación latente compacta y diferenciable de los pesos de redes neuronales. La variante aquí descrita no reentrena el modelo, sino que aplica cuantización post-entrenamiento con el método Intel AutoRound en modo bloque a bloque, con tamaño de grupo 128 y esquema W4A16 (pesos INT4, activaciones BF16). Se cuantizan 112 módulos lineales de los bloques encoder/decoder, que representan el 97,05% de los parámetros.

Los 27 módulos restantes se mantienen sin cuantizar: `input_layer`, `output_layer` y `position_embedding.mix` de encoder y decoder, todas las cabezas de modulación `adaln.linear` y `final_adaln.linear`, los módulos de proyección de señal LAPE/descripción (`signal_modules.*`) y el sampler gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). La calibración se realizó sobre 7 modelos de pesos abiertos (ViT tiny/base, DeiT tiny, ViT-MAE, CLIP ViT base/patch16 y patch32, timm ViT tiny) generando 32 ventanas de espacio de pesos, con verificación explícita de no filtración (`check_no_eval_leakage`) contra el conjunto de evaluación held-out (zoos de ResNet18 CIFAR-10/100, ViT CIFAR-10, GPT-2 LM1B, ViT small, ResNet18/50 de torchvision y smallcnn-cifar10).

## Capacidades
- Codificación de los pesos de una red PyTorch en el espacio latente diferenciable de 128 dimensiones de Theta.
- Decodificación del latente de vuelta a redes neuronales funcionales.
- Refinamiento latente de 10 pasos sobre el latente codificado.
- Optimización de redes en espacio latente con gradientes (autograd completo soportado).
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` sin modificar el código de `wsl-theta`.
- Soporte de kernels fusionados propios a través de `theta-kernels`.
- No es un modelo generativo de texto: no hace tool calling, ni razonamiento multi-paso en lenguaje natural, ni procesamiento multilingüe.

## Casos de uso
- Compresión de checkpoints en pipelines de investigación: sustituir el checkpoint BF16 de Theta por esta versión INT4 reduce el almacenamiento de 13,07 GB a 1,83 GB con pérdida de fidelidad mínima (coseno de decodificación 0,99936), útil en entornos con cuotas de disco o artefactos de CI.
- Refinamiento latente en GPU de consumo: con un pico de VRAM de 11,67 GiB en RTX 4090 y 8,89 GiB en RTX 3090 Ti, permite ejecutar el refinamiento de 10 pasos en tarjetas de gama alta de consumo en lugar de requerir A100/H100.
- Investigación en weight-space learning: experimentar con optimización de redes en espacio latente (latent opt a 114 ms/ventana en RTX 4090) sin necesidad de infraestructura de centro de datos.
- Servicio de codificación/decodificación de pesos como componente de un pipeline mayor: integrar Theta cuantizado como etapa de un sistema de reconstrucción de modelos, aprovechando la compatibilidad drop-in con la API de `wsl-theta`.
- Evaluación comparativa de esquemas de cuantización: sirve como referencia junto a las releases hermanas (bf16, fp8, int8-w8a8, nvfp4) para medir el impacto de cada esquema en fidelidad y latencia.
- Despliegue en nodos con GPU Ampere/Ada/Hopper/Blackwell: el modelo soporta unpack a velocidad BF16 y autograd completo en SM80/86, SM89, SM90 y SM100/120, lo que facilita su uso en clústeres heterogéneos.

## Benchmarks y rendimiento

Fidelidad numérica frente a la referencia FP32 oficial (RTX 4090, `window_size=2048`):

| Modo | Encode cosine | Decode cosine | Refine 10 pasos cosine | Gradiente cosine | Decode max abs err |
|---|---:|---:|---:|---:|---:|
| `w4a16-autoround` | 0,99749 | 0,99936 | 0,99936 | 0,99771 | 0,2947 |

Latencia y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) | Decode (ms/win) | Refine 10 pasos (ms/win) | Latent opt (ms/win) | Speedup vs BF16 (enc/ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 188,95 | 192,19 | 4146,8 | 411,67 | 0,25x / 0,29x | 14,62 |
| bf16 | 47,48 | 48,49 | 1209,1 | 114,39 | 1,00x / 1,00x | 11,67 |
| bf16+compile | 43,55 | 45,11 | 1064,1 | 104,27 | 1,09x / 1,14x | 10,36 |
| w4a16-autoround | 47,11 | 48,49 | 1208,2 | 114,23 | 1,01x / 1,00x | 11,67 |

Latencia y VRAM en RTX 3090 Ti (`batch_size=1`, `window_size=2048`):

| Modo | Encode (ms/win) | Decode (ms/win) | Refine 10 pasos (ms/win) | Latent opt (ms/win) | Speedup vs BF16 (enc/ref) | VRAM pico (GiB) |
|---|---:|---:|---:|---:|---:|---:|
| fp32 | 341,68 | 346,49 | 7986,2 | 794,47 | 0,19x / 0,20x | 10,39 |
| bf16 | 65,62 | 68,23 | 1605,7 | 160,54 | 1,00x / 1,00x | 8,89 |
| bf16+compile | 66,47 | 66,07 | 1419,9 | 141,83 | 0,99x / 1,13x | 8,23 |
| w4a16-autoround | 65,07 | 68,16 | 1607,9 | 160,69 | 1,01x / 1,00x | 8,89 |

No se han publicado resultados de benchmarks de tareas de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no realiza tareas de NLP.

## Requisitos de hardware
- VRAM estimada para inferencia: pico de 11,67 GiB en RTX 4090 con `batch_size=2` y 8,89 GiB en RTX 3090 Ti con `batch_size=1` (refinamiento de 10 pasos).
- GPU recomendadas: RTX 4090, L40S, A100, H100, H200, RTX 5090, B200. Soporte verificado en Ampere (SM80/86), Ada Lovelace (SM89), Hopper (SM90) y Blackwell (SM100/120).
- Cabe en GPU de consumo: sí, en RTX 3090 Ti y RTX 4090 con el `window_size` y `batch_size` indicados.
- Opciones de despliegue: `wsl-theta` (`WeightSpacePipeline.from_pretrained`) con kernels de `theta-kernels`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: encode 47,11 ms/ventana y decode 48,49 ms/ventana en RTX 4090; 65,07 ms y 68,16 ms respectivamente en RTX 3090 Ti. Refinamiento de 10 pasos en 1208,2 ms (4090) y 1607,9 ms (3090 Ti). El rendimiento es prácticamente idéntico a BF16 (speedup 1,01x en encode), ya que el unpack a BF16 se ejecuta a velocidad BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Fidelidad decode cosine | Licencia |
|---|---|---:|---:|---:|---|
| theta-3B-w4a16-autoround | 3,27B | INT4 W4A16 | 1,83 GB | 0,99936 | MIT |
| theta-3B-bf16 (hermano) | 3,27B | BF16 | no disponible | referencia | MIT |
| theta-3B-fp8 (hermano) | 3,27B | FP8 | no disponible | no disponible | MIT |
| theta-3B-int8-w8a8 (hermano) | 3,27B | INT8 W8A8 | no disponible | no disponible | MIT |
| theta-3B-nvfp4 (hermano) | 3,27B | NVFP4 | no disponible | no disponible | MIT |

No se dispone de datos de benchmarks de los modelos hermanos en la información proporcionada, por lo que la comparación de fidelidad solo puede hacerse contra la referencia FP32 del modelo base.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling. Cualquier uso esperado como LLM es un error de categoría.
- La cuantización introduce un error de decodificación máximo absoluto de 0,2947 y reduce el coseno de codificación a 0,99749; para aplicaciones sensibles a la geometría exacta del latente conviene validar contra el checkpoint BF16.
- Los 27 módulos de condicionamiento, AdaLN y sampler se mantienen en precisión completa; intentar cuantizarlos por cuenta propia puede degradar la geometría latente.
- La calibración se hizo sobre modelos ViT/CLIP/DeiT; el comportamiento en otros tipos de arquitecturas (LLM, CNN grandes) no está validado en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento del registro; es una release reciente (10 de diciembre de 2026) sin validación comunitaria extensa.
- Requiere la librería `wsl-theta` y los kernels `theta-kernels`; no hay soporte documentado para runtimes alternativos.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base `weightspacelabs/theta-3B` por si impone condiciones adicionales.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Repositorio de código y kernels: https://github.com/dansolombrino/theta-quant
- Release bf16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Release fp8: https://huggingface.co/dansolombrino/theta-3B-fp8
- Release int8-w8a8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Release nvfp4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
