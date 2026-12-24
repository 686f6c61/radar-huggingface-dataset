# gulucaptain/sv

## Resumen

`gulucaptain/sv` es un repositorio de artefactos de investigación publicado por el usuario `gulucaptain` bajo licencia Apache 2.0. No es un modelo único, sino un conjunto de pesos, checkpoints y datos experimentales centrados en un pipeline de SVG a fotografía: un decodificador que convierte un "draft" semántico en imagen, un codificador basado en `baidu/Unlimited-SVG` y varios experimentos de LoRA para agrupación semántica y control de vídeo con SVG.

El decodificador se construye sobre `black-forest-labs/FLUX.2-klein-base-4B` (un modelo de difusión de 4.000 millones de parámetros) y almacena únicamente pesos LoRA y módulos añadidos, no un checkpoint completo. El codificador parte de `baidu/Unlimited-SVG` y su variante `merged_c5` incluye el LoRA fusionado y carga como modelo completo. El repositorio ocupa 122,9 GB e incluye archivos en formato `.pt` (PyTorch) y archivos de datos comprimidos con `tar.zst`.

El interés del material es acotado: se trata de artefactos de investigación con descargas y valoraciones nulas en el momento de la consulta, sin model card descriptiva de capacidades de inferencia ni resultados de evaluación. Resulta útil como referencia para quien reproduzca experimentos de decodificación SVG a foto, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (decodificador de difusion basado en FLUX.2-klein-base-4B con LoRA; codificador basado en Unlimited-SVG) |
| Parametros totales | 4B en el modelo base del decodificador (FLUX.2-klein-base-4B); parametros propios de los LoRA no disponibles |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (archivos/carpetas de checkpoints PyTorch, con `safetensors` en las etiquetas del repo); datos en `tar.zst` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo generativo de lenguaje, sino componentes de un pipeline de generación de imagen condicionada por SVG. El decodificador principal, `decoder/sem_aug/ckpt_001000.pt`, convierte un "semantic draft" en fotografía y se entrenó con aumento de forma ("shape augmentation"); el autor conserva los pasos 2000 y 3000 para comparación. Existen también un decodificador previo (`decoder/sem_ft/ckpt_000750.pt`), un decodificador entrenado con prefijos y un decodificador de manchas de color ("colour-blob"), ambos descartados según la model card, además de variantes SVG a foto a resolución 512 y mixta 512/1024 (`decoder/B512`, `decoder/HR1024`).

Los checkpoints del decodificador almacenan pesos LoRA y módulos añadidos sobre `black-forest-labs/FLUX.2-klein-base-4B`. El codificador se apoya en `baidu/Unlimited-SVG`; la variante `encoder/merged_c5` lleva el LoRA c5 fusionado y carga como modelo completo, mientras que en `encoder/lora/*` se conservan los últimos LoRA de las ejecuciones del codificador (c1 a c5, d2a y d2b). Completan el conjunto dos pilotos de LoRA de agrupación semántica (`semgroup_lora/v0`, `v1`) y un LoRA de un experimento de vídeo controlado por SVG (`vace_svg_lora`). No se aportan cifras de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación y reconstrucción de imágenes a partir de borradores semánticos o SVG (decodificadores entrenados sobre FLUX.2-klein-base-4B).
- Codificación de SVG ilimitado en representaciones latentes (encoder basado en `baidu/Unlimited-SVG`).
- Decodificación SVG a fotografía a resoluciones de 512 y mixta 512/1024.
- Agrupación semántica de elementos de SVG (experimentos `semgroup_lora`).
- Generación de vídeo controlada por SVG (experimento `vace_svg_lora`).
- No se documentan capacidades de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de SVG a fotografía: cargar `decoder/sem_aug/ckpt_001000.pt` junto con el modelo base FLUX.2-klein-base-4B y comparar los pasos 1000, 2000 y 3000 para analizar la evolución del entrenamiento.
- Investigación en aumento de forma: reentrenar o evaluar el decodificador `sem_aug` frente a `sem_ft` para medir el efecto del "shape augmentation" en la fidelidad de la reconstrucción.
- Codificación de SVG complejos: usar `encoder/merged_c5` como modelo completo para obtener latentes de SVG ilimitados en pipelines de investigación propios.
- Estudio de agrupación semántica: comparar `semgroup_lora/v0` y `v1` con los resultados intermedios de `data/semgroup` para evaluar técnicas de agrupación por segmentos.
- Experimentos de vídeo condicionado por SVG: aplicar `vace_svg_lora` sobre un modelo de vídeo base (no especificado en la model card) para analizar control estructural temporal.
- Análisis de segmentaciones mediante `data/tokprobe`: usar los SVG de evaluación, las segmentaciones predichas y los archivos de "reading probe" para tareas de validación de tokenización y segmentación.
- Auditoría de artefactos: verificar la integridad de pesos y archivos con `SHA256SUMS` y `data/SHA256SUMS` antes de reproducir cualquier resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los checkpoints del decodificador son LoRA sobre un modelo base de 4B, por lo que su huella real depende del modelo base y de la precisión usada, que no se documentan.
- GPU recomendadas: no disponible. No se indican requisitos ni configuraciones de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan. Los pesos en `.pt` de PyTorch y la estructura de LoRA sobre FLUX.2-klein-base-4B sugieren usar la librería de difusión correspondiente, pero la model card no lo especifica. No hay menciones a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 122,9 GB; hay que prever espacio adicional para descomprimir los archivos `data/*.tar.zst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gulucaptain/sv` | 4B (modelo base del decodificador) + LoRA | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face, 0 descargas |
| `black-forest-labs/FLUX.2-klein-base-4B` | 4B | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base de difusion |
| `baidu/Unlimited-SVG` | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base del codificador |

La comparativa con alternativas directas de "SVG a fotografía" no está disponible porque el repositorio no referencia comparaciones ni benchmarks propios.

## Limitaciones y advertencias

- No es un modelo listo para producción: es un conjunto de artefactos de investigación con pesos `.pt`, LoRA intermedios y experimentos descartados mezclados en el mismo repositorio.
- Riesgo de alucinación visual: los decodificadores generan imágenes a partir de borradores semánticos; no hay evaluación publicada de fidelidad estructural.
- Licencia: los pesos están bajo Apache 2.0, pero los datos derivados de COCO, ADE20K, Pexels, Unsplash y SA-1B mantienen sus propias condiciones. El autor indica que los datos son "for research" y que las fotos originales de Unsplash y SA-1B quedan excluidas de los archivos actuales.
- Sin información sobre sesgos, idiomas o dominio de aplicación.
- La model card no documenta pasos de inferencia, prompts ni configuración de muestreo; reproducir los resultados requiere inspeccionar los propios checkpoints.
- El tamaño del repositorio (122,9 GB) y los archivos `tar.zst` pueden hacer impractical su uso en entornos con almacenamiento limitado.
- No hay garantía de mantenimiento: 0 descargas y 0 "likes" en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gulucaptain/sv
- Modelo base del decodificador: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Modelo base del codificador: https://huggingface.co/baidu/Unlimited-SVG
