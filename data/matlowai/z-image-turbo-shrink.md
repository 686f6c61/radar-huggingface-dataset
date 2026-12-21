# MATLOWAI/z-image-turbo-shrink

## Resumen

`MATLOWAI/z-image-turbo-shrink` es un paquete de adaptadores LoRA y "basins" de bajo rango para el modelo de generación de imágenes Z-Image (6,15B parámetros, pipeline text-to-image), publicado por el usuario MATLOWAI. No es un modelo base: es un conjunto de pesos auxiliares (LoRA y atlas de "basins" espaciales/estilísticos) que se aplican sobre Z-Image Turbo para acelerar la inferencia y modificar el comportamiento de muestreo.

La propuesta principal del autor es que su atlas espacial 2D de 4,70 MB permite que Z-Image Turbo en 4 pasos (1,19 s/imagen) supere en métricas de fidelidad al Z-Image Turbo estándar en 8 pasos (2,43 s/imagen), es decir, la mitad de tiempo de ejecución. Además, incluye LoRAs "Zero-Hook DeTangle" de 331 KB que, según el autor, alcanzan el mejor CLIP OOD reportado (29,39) sin necesidad de hooks en el grafo de ComfyUI.

El repositorio ocupa 0,2 GB y contiene 11 archivos verificados según la model card. Es relevante para quienes trabajan con pipelines de difusión en ComfyUI y buscan reducir pasos de muestreo sin degradar la calidad percibida, aunque la evidencia es autoinformada por el autor y no procede de una publicación revisada por pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / adaptadores de bajo rango y atlas de "basins" sobre un modelo base de difusión Z-Image (6,15B, Zero-Shift) |
| Parametros totales | No disponible (el repo contiene adaptadores; el modelo base tiene 6,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image) |
| Tipos de cuantizacion | No disponible (los archivos son safetensors en fp32 según los nombres de archivo) |
| Idiomas soportados | No disponible (prompts en texto; idiomas no declarados) |
| Licencia | `other` — hereda la licencia del modelo base y del adaptador upstream (`inherits-upstream-base-and-adapter-license`) |
| Formato de pesos | safetensors (LoRA y atlas de basins) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo de difusión completo, sino adaptadores de bajo rango (LoRA) y "basins" de contrafactuales espaciales y estilísticos que se aplican sobre Z-Image, un modelo de difusión de 6,15B parámetros con configuración "Zero-Shift". Los archivos se organizan en dos carpetas: `dials_basins/` (atlas de 4,48 MiB cada uno, uno de profundidad temprana para espacialidad y otro de profundidad tardía para estilo/iluminación) y `zero_hook_detangle_basins/` (tres LoRAs de 331,1 KiB en fp32, etiquetados `r2`).

Según la model card, el autor realizó un análisis de rango efectivo del diff de pesos completos de Z-Image y encontró que la colapso de rango se concentra en `adaLN` (83% en el bloque 28), mientras que `qkv/mlp` mantiene rango alto (PR 889–1.676). También describe que el `ffn_norm2` post-MLP actúa como autoclampeo de RMSNorm sobre LoRAs tempranos de `w2`, lo que explicaría por qué los hooks tempranos superan a los LoRA tempranos y por qué los LoRA tardíos "Zero-Hook" alcanzan el mejor CLIP OOD. No se detallan volúmenes de datos de entrenamiento, composición del dataset ni uso de RLHF/DPO; el entrenamiento parece ser de adaptadores sobre el modelo base, sin más detalles disponibles.

## Capacidades

- Generación de imágenes text-to-image mediante el modelo base Z-Image (6,15B) con los adaptadores aplicados.
- Reducción del número de pasos de muestreo: el autor reporta que 4 pasos con el atlas espacial igualan o superan a 8 pasos estándar.
- Control de espacialidad y composición mediante el atlas temprano `4×4` (`zimage_early_spatial_counterfactual.basin.safetensors`).
- Control de estilo e iluminación mediante el atlas tardío (`zimage_late_style_counterfactual.basin.safetensors`), encadenable tras el temprano.
- Modulación de "detangle" mediante tres LoRAs Zero-Hook de 331 KB aplicables con `LoraLoaderModelOnly` estándar de ComfyUI, sin hooks.
- Escalado de resolución: el autor indica que el atlas espacial escala de 1024 px a 2K.
- Integración con ComfyUI mediante el nodo `MAIDialBasinRack` (`space=spatial`, `strength=1.5`, `gate_steps=1`) y `LoraLoaderModelOnly` (rango `-1.5 .. +1.5`).
- No se declaran capacidades de visión, audio, tool calling ni agentes; el pipeline es exclusivamente text-to-image.

## Casos de uso

- Generación rápida de imágenes en producción con ComfyUI: aplicar el atlas espacial temprano sobre Z-Image Turbo para reducir de 8 a 4 pasos de muestreo, lo que según el autor baja el tiempo por imagen de 2,43 s a 1,19 s en el mismo hardware.
- Exploración de composición espacial: usar el atlas `4×4` de profundidad temprana para controlar la distribución espacial de la escena sin reentrenar el modelo base, útil en prototipado de layouts.
- Ajuste de estilo e iluminación en post-proceso de muestreo: encadenar el atlas tardío después del temprano para modificar luminancia y estilo, con un incremento reportado del 34% en LumD OOD.
- Integración ligera en pipelines existentes: los LoRA Zero-Hook de 331 KB se cargan con `LoraLoaderModelOnly` estándar, por lo que no requieren modificar el grafo de ComfyUI ni instalar hooks personalizados.
- Evaluación comparativa de adaptadores: el repositorio incluye enlaces a un Space interactivo con sliders A/B y suites de prompts OOD, útil para validar el efecto de cada adaptador antes de desplegarlo.
- Escalado a 2K: el autor indica que el atlas espacial mantiene su comportamiento al pasar de 1024 px a 2K, lo que permitiría usarlo en flujos de generación en alta resolución.
- Investigación sobre dinámica de rango en modelos de difusión: los hallazgos sobre `adaLN`, `ffn_norm2` y el "Anti-Distill Training Adapter Law" pueden servir como punto de partida para estudiar adaptadores de bajo rango en otras familias.

## Benchmarks y rendimiento

Los datos disponibles son autoinformados por el autor en la model card, sin publicación revisada por pares ni detalle del conjunto de evaluación completo. Se presentan tal cual, sin verificación independiente.

| Metrica | Z-Image Turbo 4 pasos + atlas espacial | Z-Image Turbo 8 pasos estándar |
|---|---|---|
| Tiempo por imagen | 1,19 s | 2,43 s |
| CLIP OOD | 29,38 | 29,28 |
| DINO | Mejor según autor (sin cifra) | Referencia |
| PatD | Mejor según autor (sin cifra) | Referencia |
| LumD | +17% | Referencia |
| Sharpness (lap) | 24,00 | No disponible |

Otros datos citados: el LoRA Zero-Hook DeTangle Basin 1 alcanza CLIP OOD 29,39 con SNR 25,6×; el atlas tardío aporta +34% en LumD OOD al encadenarse tras el temprano. El conjunto de evaluación se describe como 400 renders OOD no vistos (Exp 42). No hay resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo text-to-image.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Depende del modelo base Z-Image (6,15B) y de la resolución; los adaptadores añaden solo 4,48 MiB (atlas) o 331 KB (LoRA) cada uno.
- GPU recomendadas: no disponible. No se especifican GPU concretas en la model card.
- Cabe en GPU consumer: no disponible; no se indica.
- Opciones de despliegue: ComfyUI con el nodo `MAIDialBasinRack` (para los atlas) y `LoraLoaderModelOnly` estándar (para los LoRA Zero-Hook). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión.
- Latencia y throughput: el autor reporta 1,19 s/imagen con 4 pasos + atlas espacial frente a 2,43 s/imagen con 8 pasos estándar, en hardware no especificado.

## Comparativa con modelos similares

No hay una comparativa directa publicada en la información disponible. El repositorio pertenece a una colección del mismo autor ("Turbo Shrink") que incluye adaptadores análogos para otras familias de modelos de imagen y vídeo; se listan a continuación los repos de la colección con sus datos declarados, como referencia de alternativas dentro del mismo enfoque.

| Repo | Modelo base | Tamano del adaptador destacado | Enfoque |
|---|---|---|---|
| `MATLOWAI/z-image-turbo-shrink` (este) | Z-Image 6,15B Zero-Shift | 4,48 MiB atlas + 331 KB LoRA | 4 pasos vs 8 pasos, CLIP OOD 29,39 |
| `MATLOWAI/ideogram-4.6-turbo-shrink` | Ideogram 4.6 9,3B Zero-Shift | 820 KB / 5,69 MB | Corrección de cloning y typo, 2-Step |
| `MATLOWAI/minimax-h3-turbo-shrink` | MiniMax-H3 22B vídeo+imagen | 4,0 MB / 3,91 MB | Vídeo HD anime, sharpness +15%..+47% |
| `MATLOWAI/moss-image-turbo-shrink` | MOSS-Image 5B DiT | 1,91 MB / 265 KB | Recupera 82% del DINO del teacher |
| `MATLOWAI/krea-2-turbo-shrink` | Krea 2 13B full-weight | 9,1–31 MB | SVD LoRA deltas, 2,08× OOD DINO |
| `MATLOWAI/ltx-2.5-turbo-shrink` | LTX-2.5 22B audio-visual | 148 KB Acoustic Dial | Steering de audio con semilla fija |
| `MATLOWAI/qwen-image-2.1-turbo-shrink` | Qwen-Image 2.1 32-Blk | 385 KB | CLIP OOD 29,81 |
| `MATLOWAI/flux2-klein-9b-turbo-shrink` | FLUX.2-Klein 9B | 481 KB | CLIP OOD 29,83, DINO 2K 22,07 |

La comparativa con modelos de la misma categoría (adaptadores de aceleración para difusión) no está disponible más allá de esta colección del mismo autor.

## Limitaciones y advertencias

- Los resultados son autoinformados por el autor; no hay publicación revisada por pares ni evaluación independiente. Las cifras de CLIP, DINO, LumD y sharpness deben tratarse como preliminares.
- La licencia es `other` y hereda la del modelo base y del adaptador upstream; no se detallan los términos concretos, por lo que el uso comercial requiere verificar la licencia de Z-Image y de los adaptadores originales.
- El repositorio contiene adaptadores, no el modelo base: sin Z-Image cargado, los archivos no son funcionales por sí solos.
- Los atlas requieren el nodo `MAIDialBasinRack` de ComfyUI-Dials; los LoRA Zero-Hook funcionan con `LoraLoaderModelOnly` estándar, pero el resto de recetas dependen de código del autor.
- No se especifican GPU, VRAM ni configuración de hardware para las cifras de latencia (1,19 s y 2,43 s), por lo que no son directamente reproducibles.
- El conjunto de evaluación descrito (400 renders OOD, Exp 42) no está documentado en detalle; la composición de prompts y las métricas exactas no están disponibles en la información proporcionada.
- No se declaran sesgos conocidos ni riesgos de alucinación específicos; al ser text-to-image, los riesgos se relacionan con sesgos del modelo base y con la generación de contenido no deseado, no evaluados aquí.
- El repositorio se creó el 2026-12-14 y tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MATLOWAI/z-image-turbo-shrink
- Space interactivo Turbo Shrink (A/B con sliders y vídeo): https://huggingface.co/spaces/MATLOWAI/turbo-shrink
- Pestaña de metodología: https://huggingface.co/spaces/MATLOWAI/turbo-shrink#tab=t-method
- ComfyUI-Dials (nodo `MAIDialBasinRack`): https://github.com/matlowai/ComfyUI-Dials
- Código de investigación DeTangle: https://github.com/matlowai/DeTangle
- Suite OOD 20 prompts (Exp 42): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp42_ood20
- Rejilla 2D 4×4 (Exp 40C): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp40c_2d_grid
- Triple-stack de estilo (Exp 45B): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp45b_style_triple_stack
- Escalado 16:9 y 2K (Exp 45C): https://huggingface.co/spaces/MATLOWAI/turbo-shrink#suite=zimage_exp45c_16x9_2k
- Repos de la colección Turbo Shrink: https://huggingface.co/MATLOWAI/ideogram-4.6-turbo-shrink, https://huggingface.co/MATLOWAI/minimax-h3-turbo-shrink, https://huggingface.co/MATLOWAI/moss-image-turbo-shrink, https://huggingface.co/MATLOWAI/krea-2-turbo-shrink, https://huggingface.co/MATLOWAI/ltx-2.5-turbo-shrink, https://huggingface.co/MATLOWAI/qwen-image-2.1-turbo-shrink, https://huggingface.co/MATLOWAI/flux2-klein-9b-turbo-shrink
