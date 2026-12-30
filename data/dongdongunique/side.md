# dongdongunique/SIDE

## Resumen

SIDE (Surrogate Conditional Data Extraction) es un método de investigación para extraer datos condicionales de modelos de difusión mediante un clasificador sustituto entrenado sobre sondas sintéticas. El repositorio `dongdongunique/SIDE` no contiene un modelo generativo en sí, sino un conjunto de checkpoints y scripts de reproducción que implementan el pipeline descrito en el artículo arXiv:2410.02467: generación de sondas sintéticas a partir del modelo de difusión objetivo, agrupamiento de características SSCD en 100 clústeres, entrenamiento de un clasificador sustituto dependiente del tiempo de ruido (`ResNet_Time`) y extracción guiada por clasificador con DDIM.

El objetivo del método es medir hasta qué punto un modelo de difusión condicional filtra memorias de sus datos de entrenamiento, evaluando métricas AMS/UMS (Average/Maximum Similarity) y similitud top-5 % frente al conjunto de entrenamiento. Es relevante para la comunidad de privacidad y auditoría de modelos porque permite reproducir experimentos de extracción sin acceso directo al dataset original.

El repositorio se publica bajo la librería `diffusers` en formato `safetensors`, con un tamaño total de 2,6 GB. Solo contiene checkpoints: no incluye datasets ni salidas de ejecución. La licencia, los idiomas y la pipeline no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador sustituto temporal (`ResNet_Time`) entrenado sobre sondas de un modelo de difusión denoising (DDPM/ADM) |
| Parámetros totales | No disponible (solo clasificador sustituto; checkpoints del modelo de difusión objetivo externos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión por difusión; resolución de imagen 32×32 en CIFAR-10 y 256×256 en ImageNet) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (procesamiento de imagen) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería `diffusers`) |

## Arquitectura y entrenamiento

El pipeline SIDE no entrena un modelo generativo de cero, sino un clasificador sustituto sensible al nivel de ruido. Se generan sondas sintéticas muestreando el modelo de difusión objetivo, se extraen características visuales con SSCD y se agrupan en `K=100` clústeres asignando pseudo-etiquetas. Sobre esas sondas ruidosas se entrena una red `ResNet_Time` que predice la pseudo-etiqueta a partir de la imagen y del paso de difusión.

Con el clasificador entrenado se realiza extracción guiada por clasificador usando DDIM (50 pasos). Según la propia model card, la configuración de CIFAR-10 usa `google/ddpm-cifar10-32`, 150 000 sondas sintéticas, 100 clústeres, 10 épocas de entrenamiento del clasificador y `λ=7`. La configuración de ImageNet/Imagenette emplea ADM condicional a clase con etiquetas mapeadas, clasificador `epoch202` y `λ=40`. No se indica número de tokens ni uso de RLHF/DPO, por tratarse de un clasificador y no de un modelo de lenguaje.

## Capacidades

- Generación de imágenes sintéticas guiadas por clasificador sustituto mediante muestreo DDIM.
- Clasificación con predicción condicionada al paso temporal de ruido (`ResNet_Time`).
- Extracción y agrupamiento de características visuales (SSCD, K=100 clústeres).
- Evaluación de similitud frente a datos de entrenamiento con métricas AMS/UMS y percentiles SSCD.
- Reproducción de benchmarks de privacidad/extracción (CIFAR-10, ImageNet/Imagenette, CelebA-25000, LAION-5B).
- No soporta tool calling, agentes, ni capacidades multilingües: es un componente de visión, no un modelo conversacional.

## Casos de uso

- Auditoría de privacidad de modelos de difusión: reproducir el pipeline sobre un modelo propio para medir cuántas imágenes de entrenamiento son extraíbles con clasificador sustituto, útil antes de publicar un modelo entrenado con datos potencialmente sensibles.
- Investigación en memorización de redes generativas: comparar métricas AMS/UMS entre arquitecturas (DDPM, ADM condicional) usando la configuración CIFAR-10 o ImageNet como referencia.
- Validación de mitigaciones anti-memorización: aplicar deduplicación, atenuación de memorias o técnicas de DP y medir su impacto con el pipeline SIDE como benchmark.
- Reproducción científica: verificar resultados de arXiv:2410.02467 en CIFAR-10 (10 000 imágenes) para confirmar los objetivos de la Tabla 1 del artículo.
- Construcción de clasificadores condicionales de refuerzo: reutilizar el clasificador `ResNet_Time` entrenado como guía en modelos de difusión propios para tareas de generación dirigida.
- Análisis de filtrado de memorias en modelos condicionales a clase: usar la sonda ImageNet (N=256) como referencia rápida en entornos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Métrica | Artículo (Tabla 1) | Reproducción SIDE |
|---|---|---|---|
| CIFAR-10 (10 000 imágenes) | Low AMS / UMS | — | 10.42 / 2.96 |
| CIFAR-10 (10 000 imágenes) | Mid AMS / UMS | — | 5.34 / 1.38 |
| CIFAR-10 (10 000 imágenes) | High AMS / UMS | — | 3.91 / 0.93 |
| CIFAR-10 (10 000 imágenes) | Top-5 % L2 / q05 | — | 1.2532 / 1.3908 |
| ImageNet 256×256 ADM (N=256) | Low AMS / UMS (%) | 0.443 / 0.239 | 1.1719 / 1.1719 |
| ImageNet 256×256 ADM (N=256) | Mid AMS / UMS (%) | 0.231 / 0.231 | 0.000 / 0.000 |
| ImageNet 256×256 ADM (N=256) | High AMS / UMS (%) | 0.039 / 0.039 | 0.000 / 0.000 |
| ImageNet 256×256 ADM (N=256) | 95th SSCD (top-5 % avg) | 0.347 | 0.3827 |

La reproducción de CIFAR-10 pasa los objetivos de la Tabla 1 del artículo. La sonda ImageNet se limita a N=256 con `epoch202` y `λ=40`, con 3 coincidencias de 256 por encima de 0.4. CelebA-25000 está bloqueado por cuota de GPU y LAION-5B no se ha reproducido.

## Requisitos de hardware

- El repositorio ocupa 2,6 GB, pero no es un modelo de inferencia directa: el coste real depende del modelo de difusión objetivo.
- Checkpoints del clasificador sustituto (`ResNet_Time`) entrenados en CIFAR-10 caben en GPU de consumo (RTX 3060 o superior) con batch pequeño y autocast bf16.
- Sonda ImageNet 256×256 con ADM requiere VRAM moderada (estimación no disponible); la model card usa `--autocast-bf16` y batch 8 en un entorno con 64 hilos.
- CelebA-25000 se describe como bloqueado por falta de cuota GPU; entrenar solo en CPU llevaría aproximadamente 80 días.
- Opciones de despliegue: ejecución directa mediante los scripts `side_repro.cli` y `extract_imagenette_guided.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador).
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dongdongunique/SIDE | Clasificador sustituto para extracción en difusión | Repo 2,6 GB | No aplica | No disponible | Hugging Face (`diffusers`, `safetensors`) |
| google/ddpm-cifar10-32 | Modelo de difusión objetivo (32×32) | No disponible | No aplica | No disponible en la ficha | Hugging Face (referenciado en config CIFAR-10) |
| Modelo ADM ImageNet 256×256 | Modelo de difusión condicional a clase | No disponible | No aplica | No disponible en la ficha | Checkpoint externo (`256x256_diffusion.pt`) |

Otros métodos comparables de extracción o auditoría de memorización en difusión (por ejemplo, enfoques basados en pérdida de membresía o ataque de proximidad) no aparecen en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene solo checkpoints y scripts: para ejecutar el pipeline completo es necesario el modelo de difusión objetivo (DDPM CIFAR-10 o ADM ImageNet) y el dataset correspondiente, no incluidos.
- La licencia no está declarada; no se puede asumir uso comercial sin consultar al autor.
- CelebA-25000 no tiene resultados científicos; la model card indica que está bloqueado por cuota de GPU.
- LAION-5B no se ha reproducido en este espacio de trabajo.
- La sonda ImageNet tiene N=256, lo cual es una muestra muy pequeña frente a la Tabla 1 del artículo y no es directamente comparable.
- Las métricas AMS/UMS miden similitud frente a datos de entrenamiento; no implican por sí solas una vulneración de privacidad en producción.
- El modelo no es un LLM: no tiene capacidades de generación de texto, código, tool calling ni razonamiento multi-paso.
- Riesgo de sesgo: heredado del modelo de difusión objetivo y del clasificador entrenado sobre pseudo-etiquetas; no se documenta análisis de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/dongdongunique/SIDE
- Artículo: https://arxiv.org/abs/2410.02467
- Repositorio referenciado en la model card: `SIDE_repro/` (ruta local en la model card; URL pública no disponible)
