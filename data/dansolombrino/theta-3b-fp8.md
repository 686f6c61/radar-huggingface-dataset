# dansolombrino/theta-3B-fp8

## Resumen

Theta-3B-fp8 es una versión cuantizada en FP8 del modelo fundacional Theta-3B de Weight Space Labs, publicada por el usuario dansolombrino. No se trata de un modelo de lenguaje al uso, sino de un autoencoder de pesos (weight-space autoencoder) que codifica los parámetros de una red neuronal PyTorch en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite refinar u optimizar redes directamente en ese espacio latente. El modelo base tiene 3.267.324.544 parámetros con una arquitectura de 14 capas de encoder y 14 de decoder con dimensión interna de 3072.

La relevancia de esta release concreta radica en la compresión: frente al checkpoint original en FP32 de 13,07 GB, esta versión ocupa 3,36 GB (3,13 GiB), una reducción de 3,88 veces, manteniendo una fidelidad numérica muy alta (coseno de decodificación de 0,99966 frente al FP32 de referencia). Se cuantizan 112 capas lineales core de los bloques Transformer (el 97,05% de los parámetros), dejando 27 módulos de condicionamiento, E/S, AdaLN y sampler en precisión completa o media.

Es relevante ahora porque permite ejecutar el pipeline completo de Theta (encode, decode, refinamiento latente de 10 pasos y optimización en espacio latente) en GPUs de consumo con requisitos de VRAM moderados, entre 7,54 y 8,90 GiB según el modo de ejecución, y con kernels fusionados que aprovechan los Tensor Cores FP8 en arquitecturas Ada Lovelace, Hopper y Blackwell. Es compatible de forma directa con `WeightSpacePipeline.from_pretrained(...)` de la librería `wsl-theta` sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder Transformer (14 capas encoder + 14 capas decoder, d_model=3072) para espacio de pesos |
| Parametros totales | 3.267.324.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre ventanas de pesos de 2048, no sobre texto) |
| Tipos de cuantizacion | FP8 E4M3FN con bloques finos 128×128 en 112 lineales core; 27 modulos protegidos en FP32/BF16 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |
| Parametros cuantizados | 3.170.893.824 (97,05%) |
| Tamano del repositorio | 5,1 GB |
| Tamano de pesos publicado | 3,36 GB (3,13 GiB) |
| Compresion vs FP32 | 3,88× |
| Modelo base | weightspacelabs/theta-3B (13,07 GB FP32) |
| Pico de VRAM (refinamiento 10 pasos) | 8,90 GiB |
| Coseno decode/gradiente vs FP32 | 0,99966 / 0,99920 |

## Arquitectura y entrenamiento

Theta-3B es un modelo fundacional de redes neuronales construido como un autoencoder Transformer simétrico: 14 capas de encoder y 14 de decoder con `d_model=3072`. El encoder transforma ventanas de pesos (por defecto `window_size=2048`) en un latente diferenciable de 128 dimensiones; el decoder reconstruye pesos funcionales a partir de ese latente. El modelo incorpora mecanismos de condicionamiento específicos: proyecciones `input_layer`, `output_layer` y `position_embedding.mix` en encoder y decoder, cabezas de modulación AdaLN en el decoder, módulos de proyección de señal LAPE y de descripción, y un sampler gaussiano latente (`sampler.fc_mean`, `sampler.fc_std`). Estos 27 módulos se preservan sin cuantizar precisamente para mantener la geometría exacta del latente y la sensibilidad al condicionamiento.

La cuantización aplicada en esta release es data-free con `FineGrainedFP8Config` de Hugging Face: pesos en FP8 E4M3FN con granularidad de bloque 128×128 y activaciones FP8 dinámicas en las capas core. No requiere dataset de calibración, y el pipeline impone una comprobación `check_no_eval_leakage(...)` contra una lista de exclusión de evaluación que incluye zoos de ResNet18 (CIFAR-10/100), ViT (CIFAR-10), GPT-2 (LM1B), `WinKawaks/vit-small-patch16-224`, `torchvision:resnet18`, `torchvision:resnet50` y `smallcnn-cifar10`, garantizando cero filtración de datos de evaluación en la calibración. La información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) no está disponible en la documentación proporcionada.

## Capacidades

- Codificación de pesos de redes PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a redes neuronales funcionales con alta fidelidad numérica.
- Refinamiento latente de 10 pasos sobre el latente codificado.
- Optimización de redes en espacio latente mediante gradientes (autograd a través del decoder).
- Compatibilidad directa con `WeightSpacePipeline.from_pretrained(...)` de `wsl-theta` sin modificaciones.
- Ejecución nativa en Tensor Cores FP8 en GPUs Ada Lovelace, Hopper y Blackwell mediante `theta-kernels`.
- Fallback a BF16 dequantizado en GPUs Ampere (SM80/86) sin pérdida de compatibilidad.
- No soporta tool calling, function calling, agentes, capacidades multilingües ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Compresión de checkpoints de modelos: codificar los pesos de una red en el latente de 128 dimensiones y almacenar solo el latente, reduciendo el espacio en disco frente al checkpoint original; el decoder reconstruye la red funcional cuando se necesita.
- Edición de modelos en espacio latente: dado un checkpoint entrenado, codificarlo, aplicar pasos de refinamiento latente y decodificar para obtener una variante ajustada sin reentrenar la red completa desde cero.
- Optimización de arquitecturas en producción: usar el pipeline de optimización latente (`latent opt`) para buscar variantes de pesos con menor coste computacional que el entrenamiento tradicional, aprovechando los 56,07 ms/ventana en RTX 4090 con `fp8-bwd`.
- Investigación en weight-space learning: experimentar con interpolación, proyección y manipulación de redes en el espacio latente de 128 dimensiones, con fidelidad de coseno superior a 0,999 frente al FP32 de referencia.
- Despliegue en estaciones de trabajo con GPU de consumo: ejecutar el pipeline completo de encode/decode/refine en una RTX 4090 con un pico de 7,54-8,90 GiB de VRAM, o en una RTX 3090 Ti con 8,89 GiB en modo BF16.
- Servicio de reconstrucción de pesos bajo demanda: montar un endpoint que reciba un latente y devuelva una red decodificada, con latencias de 23,83 ms/ventana en encode y 24,90 ms/ventana en decode en RTX 4090 con kernels FP8.
- Integración en pipelines de investigación de meta-aprendizaje: usar el modelo como componente de un sistema mayor que genere o adapte pesos de redes pequeñas (ResNet, ViT, GPT-2) sin entrenamiento explícito.

## Benchmarks y rendimiento

Fidelidad numérica y refinamiento diferenciable frente a FP32 oficial, medido en NVIDIA GeForce RTX 4090 con `window_size=2048`:

| Modo | Coseno encode ↑ | Coseno decode ↑ | Coseno refine 10 pasos ↑ | Coseno gradiente autograd ↑ | Error max abs decode ↓ |
|---|---:|---:|---:|---:|---:|
| `fp8+kernels` | 0,99937 | 0,99966 | 0,99962 | 0,99935 | 0,3361 |
| `fp8+kernels(fp8-bwd)` | 0,99937 | 0,99966 | 0,99962 | 0,99920 | 0,3361 |

Latencia, speedup y VRAM en RTX 4090 (`batch_size=2`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Speedup vs BF16 (enc/ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 188,95 | 192,19 | 4146,8 | 411,67 | 0,25× / 0,29× | 14,62 |
| `bf16` | 47,48 | 48,49 | 1209,1 | 114,39 | 1,00× / 1,00× | 11,67 |
| `bf16+compile` | 43,55 | 45,11 | 1064,1 | 104,27 | 1,09× / 1,14× | 10,36 |
| `fp8+kernels` | 23,83 | 24,90 | 1002,3 | 113,03 | 1,99× / 1,21× | 7,54 |
| `fp8+kernels(fp8-bwd)` | 23,90 | 24,91 | 594,5 | 56,07 | 1,99× / 2,03× | 8,90 |

Latencia, speedup y VRAM en RTX 3090 Ti (`batch_size=1`, `window_size=2048`):

| Modo | Encode (ms/win) ↓ | Decode (ms/win) ↓ | Refine 10 pasos (ms/win) ↓ | Opt. latente (ms/win) ↓ | Speedup vs BF16 (enc/ref) ↑ | VRAM pico (GiB) ↓ |
|---|---:|---:|---:|---:|---:|---:|
| `fp32` | 341,68 | 346,49 | 7986,2 | 794,47 | 0,19× / 0,20× | 10,39 |
| `bf16` | 65,62 | 68,23 | 1605,7 | 160,54 | 1,00× / 1,00× | 8,89 |
| `bf16+compile` | 66,47 | 66,07 | 1419,9 | 141,83 | 0,99× / 1,13× | 8,23 |
| `fp8` | 65,51 | 68,12 | 1606,0 | 160,41 | 1,00× / 1,00× | 8,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,54 GiB (`fp8+kernels` en RTX 4090) y 8,90 GiB (`fp8+kernels(fp8-bwd)` en RTX 4090) para el pipeline completo de 10 pasos de refinamiento.
- VRAM en RTX 3090 Ti: 8,89 GiB en modo BF16 y FP8 sin kernels nativos (misma cifra por el fallback a dequantización).
- GPUs recomendadas por arquitectura:
  - Ampere (RTX 3090, A100, SM80/86): fallback BF16 dequantizado, funcional pero sin aceleración FP8.
  - Ada Lovelace (RTX 4090, L40S, SM89): Tensor Cores FP8 nativos vía `theta-kernels`, hasta 2,0× frente a BF16 en encode.
  - Hopper (H100, H200, SM90): Tensor Cores FP8 nativos vía `theta-kernels`.
  - Blackwell (RTX 5090, B200, SM100/120): Tensor Cores FP8 nativos vía `theta-kernels`.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 Ti con los modos documentados; el pico de VRAM se mantiene por debajo de 9 GiB.
- Opciones de despliegue: `wsl-theta` (librería oficial del pipeline), `transformers>=5.0`, kernels fusionados `theta-kernels` desde el repositorio `dansolombrino/theta-quant`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 23,83 ms/ventana en encode y 24,90 ms/ventana en decode en RTX 4090 con `fp8+kernels`; 594,5 ms/ventana en refinamiento de 10 pasos con `fp8-bwd`; speedup de 1,99× en encode y 2,03× en refinamiento frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano en disco | Licencia | Notas |
|---|---|---:|---:|---|---|
| `dansolombrino/theta-3B-fp8` (este) | 3,27 B (97,05% cuantizado) | FP8 E4M3 bloque 128×128 | 3,36 GB | MIT | Kernels FP8 nativos en Ada/Hopper/Blackwell; fallback BF16 en Ampere |
| `dansolombrino/theta-3B-bf16` | 3,27 B | BF16 | No disponible | MIT | Release hermana del mismo autor |
| `dansolombrino/theta-3B-int8-w8a8` | 3,27 B | INT8 W8A8 | No disponible | MIT | Release hermana del mismo autor |
| `dansolombrino/theta-3B-w4a16-autoround` | 3,27 B | W4A16 (AutoRound) | No disponible | MIT | Release hermana del mismo autor |
| `dansolombrino/theta-3B-nvfp4` | 3,27 B | NVFP4 | No disponible | MIT | Release hermana del mismo autor |
| `weightspacelabs/theta-3B` (base) | 3,27 B | FP32 | 13,07 GB | MIT | Checkpoint de referencia |

No se dispone de información sobre otros modelos de weight-space learning comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, no soporta tool calling, ni agentes, ni capacidades multilingües; cualquier uso en esos dominios es inadecuado.
- La cuantización FP8 introduce un error máximo absoluto de 0,3361 en decodificación frente al FP32 de referencia; aunque el coseno es superior a 0,999, aplicaciones que requieran precisión bit a bit deben usar el checkpoint FP32 original.
- El speedup FP8 solo se materializa en GPUs Ada Lovelace, Hopper y Blackwell con `theta-kernels`; en Ampere el modelo cae a dequantización BF16 y pierde la ventaja de rendimiento.
- Los 27 módulos de condicionamiento, E/S, AdaLN y sampler se mantienen sin cuantizar; modificarlos o recuantizarlos puede alterar la geometría del latente y romper la compatibilidad con `WeightSpacePipeline`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en 2026-12-10; se trata de una release muy reciente y sin validación comunitaria amplia.
- La licencia MIT permite uso comercial, pero se hereda del modelo base `weightspacelabs/theta-3B`; conviene verificar los términos del upstream antes de desplegar en producción.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido habitual, al no ser un modelo generativo de texto; el riesgo principal es la degradación numérica en la reconstrucción de pesos.
- No se dispone de información sobre el proceso de entrenamiento del modelo base (datos, número de tokens, RLHF/DPO), lo que limita la evaluación de su robustez fuera de los benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/dansolombrino/theta-3B-fp8
- Modelo base: https://huggingface.co/weightspacelabs/theta-3B
- Release hermana BF16: https://huggingface.co/dansolombrino/theta-3B-bf16
- Release hermana INT8 W8A8: https://huggingface.co/dansolombrino/theta-3B-int8-w8a8
- Release hermana W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-3B-w4a16-autoround
- Release hermana NVFP4: https://huggingface.co/dansolombrino/theta-3B-nvfp4
- Codigo y kernels fusionados: https://github.com/dansolombrino/theta-quant
