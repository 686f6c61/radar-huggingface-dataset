# dansolombrino/theta-200M-int8-w8a8

## Resumen

Theta-200M-int8-w8a8 es una versión cuantizada a INT8 (esquema W8A8) del modelo fundacional Theta-200M desarrollado por Weight Space Labs. Theta no es un modelo de lenguaje al uso: es un modelo de espacio de pesos (*weight-space learning*) que codifica los pesos de otras redes neuronales en un espacio latente diferenciable de 128 dimensiones, los decodifica de vuelta a redes funcionales y permite optimizar redes directamente en ese espacio latente. Esta release, publicada por el usuario dansolombrino, aplica cuantización INT8 con SmoothQuant y TorchAO sobre los bloques Transformer del encoder y el decoder.

El modelo base tiene 216.198.784 parámetros (d_model=1024, 8 capas de encoder y 8 de decoder) y esta release comprime el checkpoint de 0,86 GB en FP32 a 0,23 GB, una reducción de 3,73×. El 93,12% de los parámetros (201.326.592) están cuantizados; las 21 capas lineales de acondicionamiento, E/S, AdaLN y sampler se mantienen en precisión completa o media para preservar la geometría del espacio latente.

La relevancia de esta ficha es doble: por un lado, documenta un caso poco habitual de cuantización INT8 sobre un modelo que opera en espacio de pesos en lugar de sobre tokens; por otro, demuestra que es posible mantener una compatibilidad *drop-in* con el pipeline original (`WeightSpacePipeline.from_pretrained(...)`) sin modificar el código de usuario, con una pérdida de calidad medida y acotada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8+8 capas, d_model=1024) para espacio de pesos; autoencoder latente de 128 dimensiones |
| Parámetros totales | 216.198.784 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre tensores de pesos, no sobre secuencias de texto) |
| Tipos de cuantización | INT8 W8A8 (pesos per-channel, activaciones dinámicas per-token); SmoothQuant + TorchAO |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo base Theta-200M es un autoencoder Transformer con 8 capas de encoder y 8 de decoder que proyecta los pesos de una red neuronal arbitraria a un vector latente de 128 dimensiones y los reconstruye de vuelta a pesos funcionales. Incluye mecanismos de acondicionamiento AdaLN (estilo DiT) en el decoder, módulos de proyección de señales LAPE y de descripción, y un sampler gaussiano que produce media y desviación del latente. Esta release cuantiza únicamente los 64 lineales de los bloques Transformer del encoder y decoder (93,12% de los parámetros); las 21 capas de `input_layer`, `output_layer`, `position_embedding.mix`, `adaln.linear`, `final_adaln.linear`, `signal_modules.*` y `sampler.fc_*` se preservan sin cuantizar.

La cuantización emplea SmoothQuant con migración de activaciones *leak-free* plegada a través de LayerNorm del encoder, AdaLN del decoder y `c_attn[V]→c_proj`, serializada con `TorchAoConfig` (`Int8DynamicActivationInt8WeightConfig`). La calibración se realizó sobre 7 modelos de pesos abiertos (32 ventanas de espacio de pesos) de la familia ViT/CLIP/DeiT, con verificación explícita `check_no_eval_leakage(...)` contra la lista de exclusión de evaluación, de modo que ningún modelo del conjunto de test entró en calibración. No se dispone de información sobre el dataset de entrenamiento original de Theta-200M ni sobre si hubo RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Codificación de los pesos de una red PyTorch en un latente diferenciable de 128 dimensiones.
- Decodificación del latente de vuelta a pesos de red funcionales.
- Refinamiento latente en 10 pasos (Adam, lr=0,05) para recuperar calidad tras la reconstrucción.
- Optimización de redes en espacio latente (latent optimization) sin retropropagar por la red objetivo.
- Compatibilidad *drop-in* con `WeightSpacePipeline.from_pretrained(...)` sin cambios de código.
- Aceleración con kernels fusionados `theta-kernels` v5 (INT8 IMMA nativo en Turing, Ampere, Ada, Hopper y Blackwell).
- No soporta tool calling, function calling, agentes, visión ni audio: no es un modelo de lenguaje.
- Capacidades multilingües: no aplicable.

## Casos de uso

- Compresión de checkpoints en producción: reducir el almacenamiento de pesos de redes pequeñas y medianas de 0,86 GB a 0,23 GB con pérdida acotada, útil para servir zoos de modelos en disco limitado.
- Búsqueda y recuperación de modelos por similitud de pesos: usar el embedding de 128 dimensiones (coseno medio 0,97482 frente a FP32) para indexar y recuperar redes funcionalmente parecidas en un catálogo.
- Optimización de redes en espacio latente: entrenar en el latente de 128 dimensiones en lugar de sobre los pesos completos, con un coste computacional mucho menor y aceleración de 5,68× reportada en Ada Lovelace.
- Reconstrucción de pesos con refinamiento: decodificar un latente y aplicar 10 pasos de refinamiento para recuperar precisión (por ejemplo, ResNet-18 en CIFAR-10 pasa de 76,9% a 79,9% Top-1, a 0,2 pp del baseline FP32).
- Investigación en *weight-space learning*: experimentar con interpolación, aritmética y edición de redes en el espacio latente sin reentrenar desde cero.
- Despliegue en GPU de consumo: el modelo cabe en GPUs de 11 GB (por ejemplo, RTX 2080 Ti) con pico de VRAM de 4,92 GiB en refinamiento de 10 pasos, lo que permite reproducir experimentos en hardware asequible.
- Integración en pipelines de CI/CD para validar que una red cuantizada mantiene precisión dentro de umbrales antes de publicarla.

## Benchmarks y rendimiento

Resultados de reconstrucción y refinamiento (10 pasos) medidos con el pipeline sin modificar y `theta-kernels`:

| Red | Métrica | Original | FP32 (paso 0 → 10) | INT8 + kernels (paso 0 → 10) | Δ vs FP32 | R² pesos (paso 10) | Coseno embedding 128-d vs FP32 |
|---|---|---:|---:|---:|---:|---:|---:|
| ResNet-18, CIFAR-10 (no vista) | Top-1 ↑ | 85,5% | 78,5% → 80,1% | 76,9% → 79,9% | -0,2% | 0,7943 | 0,95832 |
| ResNet-18, CIFAR-100 (no vista) | Top-1 ↑ | 74,0% | 58,9% → 62,2% | 56,5% → 61,1% | -1,1% | 0,8205 | 0,968 |

Aceleración reportada por `theta-kernels` v5 frente a BF16/FP16:

| Arquitectura | Decode | Refine | Notas |
|---|---:|---:|---|
| Turing (SM75) | hasta 1,85× | hasta 1,69× | INT8 IMMA nativo + FP16 automático |
| Ampere (SM80/86) | hasta 1,97× | hasta 1,81× | Tensor Cores INT8 nativos |
| Ada Lovelace (SM89) | no disponible | 5,68× en opt. latente | Group-128 INT8 MLP + FA2 cuantizado; 64,96% aligned 7-net Vision avg, -0,07 pp vs BF16; bs=8 CUDA graphs a 500,9 ms/win |
| Hopper (SM90) | no disponible | no disponible | Tensor Cores INT8 nativos |
| Blackwell (SM100/120) | no disponible | no disponible | Tensor Cores INT8 nativos |

## Requisitos de hardware

- VRAM pico en refinamiento de 10 pasos: 4,92 GiB.
- Tamaño en disco: 0,23 GB (frente a 0,86 GB en FP32).
- GPU compatibles: Turing (RTX 2080 Ti, T4), Ampere (RTX 3090, A100), Ada (RTX 4090, L40S), Hopper (H100, H200) y Blackwell (RTX 5090, B200).
- Cabe en GPU de consumo: sí, en RTX 2080 Ti o superiores; según la model card, permite ejecutar `theta-3B` en 11 GB.
- Opciones de despliegue: `WeightSpacePipeline` de `wsl-theta` con `theta-kernels` v5; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia/throughput: 500,9 ms por ventana con `bs=8` y CUDA graphs en Ada Lovelace; el resto de arquitecturas solo reporta aceleraciones relativas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theta-200M-int8-w8a8 (esta release) | 216,2 M (93,12% INT8) | no aplica (espacio de pesos) | safetensors INT8 W8A8 | MIT | Hugging Face |
| theta-200M-bf16 | 216,2 M | no aplica | safetensors BF16 | MIT | Hugging Face (dansolombrino) |
| theta-200M-fp8 | 216,2 M | no aplica | safetensors FP8 | MIT | Hugging Face (dansolombrino) |
| theta-200M-w4a16-autoround | 216,2 M | no aplica | safetensors W4A16 | MIT | Hugging Face (dansolombrino) |
| theta-200M-nvfp4 | 216,2 M | no aplica | safetensors NVFP4 | MIT | Hugging Face (dansolombrino) |

No se dispone de benchmarks comparativos entre estas variantes en la información proporcionada, salvo las aceleraciones relativas frente a BF16/FP16 indicadas en la sección de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes. Cualquier caso de uso de NLP queda fuera de su alcance.
- La cuantización INT8 introduce pérdida medible: entre -0,2 pp y -1,1 pp de Top-1 frente al baseline FP32 tras refinamiento en las redes evaluadas; no se garantiza que la pérdida se mantenga en redes fuera de la distribución de calibración.
- La calibración se realizó sobre 7 modelos ViT/CLIP/DeiT; redes con arquitecturas muy distintas (por ejemplo, transformers de lenguaje de gran tamaño o SSM) pueden sufrir mayor degradación.
- El coseno del embedding latente frente a FP32 es 0,958–0,968, no 1,0: la geometría del espacio latente no se preserva exactamente, lo que puede afectar a tareas de búsqueda o interpolación fina.
- Las 21 capas protegidas (`adaln`, `sampler`, `signal_modules`, E/S) se mantienen en precisión completa o media, de modo que el ahorro de memoria no es lineal con el número de parámetros.
- Licencia MIT permite uso comercial, pero el modelo base `weightspacelabs/theta-200M` debe verificarse por separado; esta release declara compatibilidad con la licencia upstream.
- No se documentan sesgos, idiomas ni riesgos de alucinación porque el modelo no procesa lenguaje natural.
- La fecha de creación indicada (2026-12-10) es futura respecto a la fecha habitual de publicación; conviene verificar la vigencia del checkpoint antes de integrarlo en producción.

## Enlaces

- Hugging Face (esta release): https://huggingface.co/dansolombrino/theta-200M-int8-w8a8
- Modelo base: https://huggingface.co/weightspacelabs/theta-200M
- Repositorio de código y kernels: https://github.com/dansolombrino/theta-quant
- Release BF16: https://huggingface.co/dansolombrino/theta-200M-bf16
- Release FP8: https://huggingface.co/dansolombrino/theta-200M-fp8
- Release W4A16 AutoRound: https://huggingface.co/dansolombrino/theta-200M-w4a16-autoround
- Release NVFP4: https://huggingface.co/dansolombrino/theta-200M-nvfp4
