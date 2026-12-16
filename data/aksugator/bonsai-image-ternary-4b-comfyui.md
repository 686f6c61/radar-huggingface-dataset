# aksugator/bonsai-image-ternary-4B-comfyui

## Resumen

Bonsai Image Ternary 4B ComfyUI es una reconstrucción en un único archivo safetensors en bf16 del modelo de difusión texto-a-imagen Bonsai Image Ternary 4B de Prism ML, publicado por el usuario aksugator. El modelo original es un transformer de difusión de 4.000 millones de parámetros cuyos pesos lineales están cuantizados a ternario (1,58 bits, códigos INT2 con escala por grupo de 128) mediante el formato gemlite. Esta versión descomprime esos pesos a bf16 y los reordena al formato nativo de checkpoints de difusión de ComfyUI, de modo que puede ejecutarse en ComfyUI estándar con los nodos integrados UNETLoader, CLIPLoader y VAELoader, sin kernels gemlite ni hqq ni nodos personalizados.

La relevancia de esta build es práctica: permite usar el modelo en versiones de ComfyUI con soporte de FLUX.2 (probado en ComfyUI 0.49.0 sobre Windows con ROCm y una RX 7800 XT de 16 GB) sin depender de un runtime CUDA específico. El coste es el espacio en disco y en VRAM: el transformer bf16 ocupa 7,75 GB frente a los 1,54 GB de la versión ternaria original. La dequantización es exacta: los 169 tensores comparados con los pesos bf16 desempaquetados de referencia son bit-idénticos, con error relativo máximo de 0,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (text-to-image), pesos lineales originalmente ternarios (1,58 bits) descomprimidos a bf16 |
| Parametros totales | 4.000 millones (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | bf16 en esta build; el modelo base usa ternario INT2 (1,58 bits) con gemlite, escala por grupo de 128 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (single-file: `bonsai_4b.safetensors` 7,75 GB; VAE `bonsai_vae.safetensors` 168 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para generación de imágenes a partir de texto, con un diseño de bloques dobles y simples similar al de FLUX.2: los bloques dobles llevan QKV fusionado y los bloques simples llevan QKV y MLP fusionados en `linear1`, con QK-norm y modulación adaLN final. En el modelo base, las 100 capas lineales ternarias se empaquetan con gemlite en códigos INT2 (`{0,1,2}` que se mapean a `{-1,0,+1}`) con una escala por grupo de 128; el resto de tensores (normas, embedders, modulaciones y proyección de salida) se mantienen en bf16. Esta build descomprime esas 100 capas a bf16 y reordena los 170 tensores de origen en 153 tensores con el layout de checkpoint de difusión de ComfyUI, añadiendo cuatro tensores de sesgo a cero (`img_in.bias`, `txt_in.bias`, `final_layer.linear.bias`, `final_layer.adaLN_modulation.1.bias`) que son no-ops porque el modelo original no tiene sesgos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La inferencia utiliza muestreo FlowMatch-Euler con 4 pasos, guidance 1.0 y shift 3.0, y un VAE Flux2 en bf16; el codificador de texto es Qwen3-4B (`qwen_3_4b.safetensors`, ~8 GB), que no se redistribuye en este repositorio.

## Capacidades

- Generación de imágenes texto-a-imagen a 1024×1024 con 4 pasos de muestreo (FlowMatch-Euler, cfg 1.0, shift 3.0).
- Prompt en inglés, con soporte de prompts descriptivos detallados (el ejemplo usa un prompt de fotografía de bonsái en un templo).
- Integración nativa en ComfyUI mediante nodos estándar: UNETLoader, CLIPLoader (tipo flux2), VAELoader, ModelSamplingFlux, KSampler, VAEDecode y EmptyFlux2LatentImage.
- Workflow listo para cargar (`bonsai_4b_workflow.json`) y workflow embebido en el PNG de ejemplo, que se puede arrastrar al lienzo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo thinking; es un modelo puramente de difusión texto-a-imagen.

## Casos de uso

- Generación de ilustraciones y renders en ComfyUI: cargar el workflow incluido y generar imágenes 1024×1024 en 4 pasos, aprovechando que no requiere nodos personalizados ni kernels CUDA específicos.
- Prototipado rápido en GPUs de consumo con ROCm: la build está probada en una RX 7800 XT de 16 GB con ComfyUI 0.49.0, lo que permite usar el modelo en entornos AMD sin adaptar el runtime.
- Pipelines de generación de assets para videojuegos o diseño: el formato single-file y el workflow embebido en PNG facilitan la reproducibilidad de renders concretos fijando semilla.
- Evaluación de modelos ternarios sin infraestructura CUDA: al estar descomprimido a bf16, se puede inspeccionar y ejecutar con herramientas estándar de PyTorch y ComfyUI, sin gemlite ni hqq.
- Integración en flujos de trabajo existentes de FLUX.2: el checkpoint usa el mismo layout que un checkpoint single-file de FLUX.2 Klein (QKV fusionado, QK-norm, adaLN), por lo que encaja en grafos ya construidos para esa familia.
- Generación reproducible de imágenes de referencia: el workflow fija la semilla 1067091742748762 y documenta todos los parámetros (pasos, shift, resolución), útil para comparar resultados entre versiones del modelo o del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada es cualitativa y de fidelidad de pesos: 169 de 169 tensores bit-idénticos frente a los pesos bf16 desempaquetados de referencia (error relativo máximo 0,0), y una prueba de render a 1024×1024 con 4 pasos y semilla 1067091742748762 que reproduce la imagen de ejemplo.

## Requisitos de hardware

- VRAM estimada: ~8–9 GB para el transformer bf16 a 1024², más el codificador de texto Qwen3-4B (~8 GB) durante la codificación del prompt. ComfyUI puede gestionar la memoria con VRAM dinámica y `--fast-disk` streaming.
- GPU recomendadas: no se especifican modelos concretos; la build está probada en una AMD RX 7800 XT de 16 GB con ROCm. Por tamaño, encaja en GPUs de 16 GB o más; en GPUs de 12 GB requeriría streaming de disco o descarga parcial.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB como la RX 7800 XT; en 12 GB es ajustado y depende del streaming de ComfyUI.
- Opciones de despliegue: ComfyUI estándar (versión con soporte de FLUX.2, probada en 0.49.0) con UNETLoader, CLIPLoader y VAELoader. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de difusión.
- Latencia y throughput: no disponibles. El muestreo es de solo 4 pasos, lo que reduce el coste de inferencia frente a modelos de 20–50 pasos, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aksugator/bonsai-image-ternary-4B-comfyui | 4B | bf16 single-file (7,75 GB) | 1024×1024, 4 pasos | Apache-2.0 | Hugging Face, ComfyUI estándar |
| prism-ml/bonsai-image-ternary-4B-gemlite-2bit | 4B | ternario INT2 gemlite (1,54 GB) | 1024×1024, 4 pasos | Apache-2.0 | Hugging Face, requiere kernels gemlite CUDA |
| prism-ml/bonsai-image-ternary-4B-unpacked | 4B | bf16 desempaquetado | 1024×1024, 4 pasos | Apache-2.0 | Hugging Face, layout de difusión original |
| FLUX.2 Klein (single-file) | No disponible | bf16 single-file | No disponible | No disponible | Referencia de layout citada por el autor |

La diferencia principal entre las tres variantes de Bonsai es el formato y el runtime: la ternaria ocupa 1,54 GB pero exige kernels gemlite CUDA; la desempaquetada es bf16 con el layout original de difusión; esta build es bf16 con el layout de ComfyUI y funciona con nodos integrados. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Solo soporta inglés como idioma de prompt.
- No se han publicado benchmarks de calidad de imagen; la única evidencia es la imagen de ejemplo y la verificación de pesos.
- La build bf16 ocupa 7,75 GB de transformer más ~8 GB de codificador de texto, muy por encima de los 1,54 GB de la versión ternaria; en GPUs de menos de 16 GB puede requerir streaming de disco.
- Requiere una versión de ComfyUI con soporte de FLUX.2 (probada en 0.49.0) y el codificador `qwen_3_4b.safetensors`, que no se incluye en el repositorio.
- El modelo añade cuatro tensores de sesgo a cero que el original no tiene; son no-ops, pero conviene tenerlo en cuenta si se comparan checkpoints tensor a tensor.
- Riesgo de sesgos y alucinaciones visuales propio de los modelos de difusión texto-a-imagen; no se documentan análisis de sesgo.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de atribución (`NOTICE.md`) y la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una build de terceros, no oficial de Prism ML.

## Enlaces

- Repositorio de esta build: https://huggingface.co/aksugator/bonsai-image-ternary-4B-comfyui
- Modelo base ternario gemlite: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-gemlite-2bit
- Modelo base desempaquetado bf16: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked
- API de descargas del repositorio: https://huggingface.co/api/models/aksugator/bonsai-image-ternary-4B-comfyui
