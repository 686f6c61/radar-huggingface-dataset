# Andylinux/MOSS-Image-Kohaku-FP8

## Resumen

MOSS-Image-Kohaku-FP8 es una conversión cuantizada en FP8 de los pesos del modelo de difusión MOSS-Image, publicada por el usuario Andylinux como parte del ecosistema de su plugin ComfyUI-MOSS-LowVRAM-Optimized. Se trata de un modelo de generación de imágenes texto-a-imagen derivado de los checkpoints Base y SFT de OpenMOSS-Team, convertidos a formato de pesos FP8 por filas (E4M3 con escala FP32 por fila de salida) para reducir el uso de memoria durante la inferencia.

El repositorio incluye dos checkpoints independientes, uno Base y otro SFT, de aproximadamente 5,17 GB cada uno, sumando unos 9,64 GiB en total. No es un modelo nuevo ni un ajuste fino: es una conversión de pesos orientada a despliegue en hardware de consumo, con soporte de aritmética de activaciones en FP8 o 16 bits dentro del node pack de ComfyUI. El text encoder, el tokenizer y el VAE son activos separados que no se incluyen en este repositorio.

La relevancia de esta ficha es doble: por un lado documenta una vía práctica de ejecutar un modelo de difusión de tipo transformer (DiT) en GPUs de gama media mediante cuantización FP8; por otro, advierte de las dependencias específicas del ecosistema (ComfyUI, node pack propietario, requisitos SM89+) que condicionan su uso real en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para texto-a-imagen |
| Parámetros totales | no disponible (pesos FP8 de ~5,17 GB por checkpoint) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 E4M3 por filas con escala FP32 por fila; tensores no cuantizados en BF16 salvo `rope.bands` en FP32 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP8 row weights) |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base y OpenMOSS-Team/MOSS-Image-SFT |
| Tamaño del repositorio | 10,3 GB (10.349.759.704 bytes) |
| Pipeline | text-to-image |
| Fecha de creación | 2026-10-25 |
| Última actualización | 2026-10-31 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un diffusion transformer (DiT), según se deduce del hecho de que los archivos se colocan en `ComfyUI/models/diffusion_models/` y de la nomenclatura del propio repositorio ("DiT files"). El modelo original procede de OpenMOSS-Team, con dos variantes: una Base y una SFT (supervisada con ajuste fino). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO.

La innovación técnica de esta publicación no está en el entrenamiento sino en la conversión: los pesos se exportan como códigos FP8 E4M3 con una escala FP32 por cada fila de salida, lo que permite dos modos de cómputo (activaciones FP8 o 16 bits) reutilizando el mismo archivo de pesos. La conversión se realizó con la herramienta `tools/export_fp8.py` del node pack y con el IO/cuantización de KohakuMoss. Los tensores que no se cuantizan se mantienen en BF16, excepto `rope.bands`, que se conserva en FP32. El manifiesto de conversión (`conversion_manifest.json`) y `SHA256SUMS` preservan hashes, revisiones y la receta exacta.

## Capacidades

- Generación de imágenes a partir de prompts de texto (text-to-image) en inglés y chino.
- Dos variantes de comportamiento: Base (generación genérica) y SFT (ajustada para seguir instrucciones con mayor fidelidad).
- Ejecución en ComfyUI mediante el node pack MOSS LowVRAM Optimized, con selección de checkpoint, almacenamiento Kohaku FP8 row y modo de aritmética (FP8 o 16 bits).
- Aritmética de activaciones dual: el mismo archivo sirve para FP8 y para 16 bits, sin necesidad de duplicar pesos.
- Integración con pipelines de ComfyUI mediante grafos JSON importables (por ejemplo `00_moss_lowvram.json`).
- Soporte de rutas de modelos adicionales vía `extra_model_paths.yaml` y subcarpetas.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito, dado que es un modelo generativo de imágenes.

## Casos de uso

- Generación de ilustraciones en estaciones de trabajo con GPU de consumo: el formato FP8 row reduce el peso por checkpoint a ~5,17 GB, lo que permite cargar el DiT junto con text encoder y VAE en GPUs de 12-16 GB con el node pack LowVRAM.
- Prototipado rápido de conceptos visuales en ComfyUI: importando el grafo `00_moss_lowvram.json` se obtiene un pipeline funcional en pocos minutos, útil para diseñadores que iteran prompts en inglés o chino.
- Producción de imágenes a 1024×1024 en 16 pasos: según la model card, la generación SFT W5 a esa resolución y número de pasos se validó en una RTX 5060 Ti (SM120), lo que la hace apta para flujos de trabajo de escritorio.
- Evaluación comparativa de variantes Base frente a SFT: al compartir formato y modo de activación, se pueden alternar ambos checkpoints en el mismo grafo para medir diferencias de fidelidad al prompt sin cambiar la infraestructura.
- Despliegue en entornos con GPUs Blackwell o Ada (SM89+): el node pack selecciona kernels Triton y Sage compatibles con la arquitectura, lo que permite aprovechar FP8 nativo en tarjetas recientes.
- Integración en pipelines de generación por lotes dentro de ComfyUI: el soporte de subcarpetas y rutas extra facilita organizar DiT, text encoders y VAEs en un servidor compartido para varios usuarios.
- Investigación sobre cuantización de DiT: los manifiestos y sumas SHA256 permiten reproducir la conversión y auditar el impacto numérico de FP8 frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una validación funcional: generación completa a 1024×1024 con 16 pasos usando el checkpoint SFT W5 en una RTX 5060 Ti (SM120), con SDPA por defecto, Sage QK8/PV FP8 y Kitchen INT8, además de una aceptación previa en SM89. No se proporcionan métricas de FID, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el peso del DiT es de ~5,17 GB por checkpoint, a lo que hay que sumar text encoder, VAE, activaciones y buffers de runtime.
- GPU recomendadas: RTX 5060 Ti (SM120) validada oficialmente; se menciona aceptación previa en SM89 (Ada Lovelace, p. ej. RTX 4090). Se requiere SM89 o superior para ambos modos de activación en el node pack.
- Cabe en GPU de consumo: sí, según la validación en RTX 5060 Ti; el enfoque LowVRAM del node pack está diseñado para ese escenario.
- Opciones de despliegue: ComfyUI con el node pack MOSS LowVRAM Optimized 0.1.7 (instalación vía Manager o `Install-MOSS.cmd`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de difusión y no un LLM.
- Latencia y throughput: no disponibles. La model card advierte que los tiempos de las tres rutas de ejecución (SDPA, Sage, Kitchen) no son comparables entre sí porque las condiciones de caché difieren.
- Combinaciones no probadas físicamente en esta release: SM75 y Python 3.14 (el código de preparación existe, pero no se validó).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-Kohaku-FP8 (esta ficha) | DiT texto-a-imagen, FP8 | no disponible (~5,17 GB por checkpoint) | no disponible | Apache-2.0 | Hugging Face, requiere node pack ComfyUI |
| OpenMOSS-Team/MOSS-Image-Base | DiT texto-a-imagen, BF16 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-Image-SFT | DiT texto-a-imagen, BF16 ajustado | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Comfy-Org/MOSS-Image | DiT texto-a-imagen, BF16 | no disponible | no disponible | no disponible en la información | Hugging Face |

La comparación relevante es frente a los pesos originales en BF16: esta versión FP8 reduce el tamaño por checkpoint y habilita aritmética FP8, a cambio de una pérdida de precisión numérica y de una dependencia estricta del node pack y de hardware SM89+.

## Limitaciones y advertencias

- La cuantización FP8 introduce cambios numéricos respecto a los pesos originales; el modo de 16 bits reutiliza los pesos cuantizados, no recupera los pesos densos originales.
- Ambos modos de activación requieren SM89 o superior en el node pack; GPUs más antiguas quedan fuera del soporte validado.
- SM75 y Python 3.14 no se probaron físicamente en la release 0.1.7, aunque exista código de preparación.
- El repositorio no incluye text encoder, tokenizer ni VAE; un grafo completo requiere descargarlos por separado, lo que puede provocar errores de configuración en usuarios noveles.
- Dependencia de un node pack de terceros (Andy-linux) y de la librería KohakuMoss, con su propia licencia y condición de nombrado; el código y los pesos tienen licencias independientes.
- Idiomas limitados a inglés y chino; no se documenta soporte multilingüe adicional.
- Riesgo de alucinación visual y de sesgos heredados del dataset de entrenamiento original de OpenMOSS, no evaluados en esta conversión.
- No hay métricas de calidad publicadas para esta versión cuantizada; la validación se limita a que la generación se completa correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- La licencia Apache-2.0 se hereda de los pesos upstream; conviene revisar `LICENSE` y `NOTICE` del node pack para el cumplimiento de atribuciones en uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Andylinux/MOSS-Image-Kohaku-FP8
- Modelo base Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base SFT: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Fuente Base en Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image/tree/24147db865fcdc207270f844777587223fed8d6e
- Node pack ComfyUI-MOSS-LowVRAM-Optimized: https://github.com/Andy-linux/ComfyUI-MOSS-LowVRAM-Optimized
- Release 0.1.7: https://github.com/Andy-linux/ComfyUI-MOSS-LowVRAM-Optimized/releases/tag/v0.1.7
- Grafo de ejemplo: https://github.com/Andy-linux/ComfyUI-MOSS-LowVRAM-Optimized/releases/download/v0.1.7/00_moss_lowvram.json
- Documentación de soporte de entorno: https://github.com/Andy-linux/ComfyUI-MOSS-LowVRAM-Optimized/blob/main/docs/ENVIRONMENT_SUPPORT.md
- KohakuMossTrainer: https://github.com/KohakuBlueleaf/KohakuMossTrainer
