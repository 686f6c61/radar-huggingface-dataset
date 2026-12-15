# mobilint/dm_nfnet_f0_dm_in1k

## Resumen

`dm_nfnet_f0_dm_in1k` es una exportación del clasificador de imágenes NFNet-F0 de la familia `timm` (PyTorch Image Models), publicada por Mobilint como parte de su catálogo de modelos compilados para sus aceleradores (tag `aries-rb`). El modelo original es una red convolucional de la familia Normalizer-Free Networks, entrenada sobre ImageNet-1k con el esquema de aumento de datos y regularización `dm` (Data-efficient Model, del trabajo de Ross Wightman en timm).

La relevancia de esta ficha no está en la arquitectura en sí, sino en el formato de despliegue: Mobilint distribuye los pesos en su formato propietario MXQv7 (dentro de la carpeta `aries-rb/`), junto con un informe de verificación de release que documenta una precisión top-1 de 0,8328 sobre las 50.000 imágenes de validación de ImageNet. Es, por tanto, un artefacto orientado a inferencia en hardware ARIES, no un checkpoint genérico para PyTorch.

El repositorio ocupa 0,2 GB y el fichero MXQ pesa 155.092.740 bytes. La licencia declarada es Apache-2.0, heredada del checkpoint original de timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NFNet (Normalizer-Free ResNet), convolucional, familia F0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (carpeta `aries-rb/`); checkpoint upstream en timm/PyTorch |
| Entrada | imagen (clasificacion ImageNet-1k, 1000 clases) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del fichero | 155.092.740 bytes (SHA-256 `3d2a8b87a8a92fd7980346e2df9bd71a444b9d760c202545517507e3066922bb`) |

## Arquitectura y entrenamiento

NFNet (Normalizer-Free Network) es una familia de redes convolucionales que elimina las capas de normalización por lotes (BatchNorm) y las sustituye por una combinación de escalado de pesos, inicialización ajustada por señal y una función de activación con control de ganancia (Scaled SiLU). El objetivo es mejorar la estabilidad del entrenamiento y permitir lotes grandes sin la dependencia de estadísticas de lote, lo que simplifica el despliegue y reduce la brecha entre entrenamiento e inferencia. El modelo F0 es la variante más pequeña de la familia.

El checkpoint upstream (`timm/dm_nfnet_f0.dm_in1k`) se entrenó sobre ImageNet-1k con la receta `dm` de timm, que aplica un pipeline de aumento de datos y regularización (Random Erasing, Mixup/CutMix, decaimiento de pesos, etc.) estandarizado para modelos de visión. No se documenta en la información disponible el número exacto de épocas, el tamaño de lote ni si hubo fases adicionales de destilación o ajuste. La exportación de Mobilint añade una compilación para sus aceleradores con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), que presumiblemente corresponden a distintas configuraciones de paralelismo o de reparto de cómputo entre núcleos, aunque no se detalla su semántica.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales mediante las activaciones intermedias de la red (uso como backbone, no documentado explícitamente en la model card).
- Inferencia compilada para hardware ARIES de Mobilint en cuatro modos de ejecución.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre aceleradores ARIES: el artefacto MXQv7 está compilado para el hardware de Mobilint, por lo que se puede desplegar directamente en sus tarjetas sin conversión adicional, con una precisión top-1 verificada de 0,8328.
- Etiquetado automático de catálogos de producto: el modelo asigna una de las 1000 clases de ImageNet a cada imagen, útil para triaje previo en pipelines de e-commerce antes de una revisión humana.
- Moderación y filtrado de contenido visual: como primera etapa de un clasificador en cascada, descarta o marca categorías concretas (armas, animales, vehículos) antes de pasar a modelos más costosos.
- Backbone para fine-tuning en tareas downstream: al ser un checkpoint timm con licencia Apache-2.0, se puede partir de él para ajustar un clasificador específico de dominio (defectos industriales, especies, radiografías) con un coste de entrenamiento bajo.
- Benchmarking de hardware de inferencia: el informe de release incluye precisión top-1 y retención (99,78 % respecto al modelo de referencia), lo que permite comparar el rendimiento de distintas configuraciones de compilación (`single`, `multi`, `global4`, `global8`) sobre el mismo conjunto de validación.
- Sistemas de búsqueda visual por similitud: usando las características intermedias como embedding, se puede indexar un corpus de imágenes y recuperar vecinos cercanos para recomendación visual.
- Validación de pipelines de cuantización y compilación: el artefacto sirve como caso de prueba reproducible (SHA-256 y run_id documentados) para verificar que una nueva versión del toolchain de Mobilint no degrada la precisión.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,8328 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T111608Z-c41f6b5d`, toolchain `2ce0bc8a4676` |
| Retencion top-1 | 99,777 % | ImageNet val | Respecto al modelo de referencia |
| Protocolo | `imagenet/imagenet-top1@1` | `imagenet/val/all-50000` | annotation_sha256 `f80f13d5...`, sample_list_sha256 `3d4b3ee1...` |

No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El fichero MXQ ocupa 155 MB, lo que sugiere un requisito de memoria en el orden de cientos de MB, pero no se documenta la huella real en el acelerador.
- GPU recomendadas: el artefacto está compilado específicamente para aceleradores ARIES de Mobilint (tag `aries-rb`); no se indica compatibilidad con GPU NVIDIA, AMD ni con CPU.
- Cabe en GPU de consumo: no disponible; al ser un formato propietario MXQv7, no se puede ejecutar en GPUs de consumo sin el toolchain de Mobilint.
- Opciones de despliegue: runtime de Mobilint para ARIES en los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM y no aplican).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| dm_nfnet_f0_dm_in1k (Mobilint) | no disponible | no aplica | 0,8328 | Apache-2.0 | MXQv7 |
| timm/dm_nfnet_f0.dm_in1k (upstream) | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | PyTorch/safetensors |
| Otras variantes NFNet (F1-F6) | no disponible | no aplica | no disponible | Apache-2.0 | PyTorch |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría (por ejemplo, ResNet-50 o EfficientNet-B0) más allá de la referencia al checkpoint upstream de timm, del que este artefacto es una exportación compilada.

## Limitaciones y advertencias

- Modelo de clasificación cerrado a las 1000 clases de ImageNet-1k: no generaliza a categorías fuera de ese vocabulario sin fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet-1k, con desequilibrios conocidos entre clases y sesgos de representación en personas y contextos culturales.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución (OOD); no se documenta calibración ni umbral de rechazo.
- El formato MXQv7 es propietario de Mobilint y solo se ejecuta en sus aceleradores ARIES; no es portable a otros runtimes sin el toolchain correspondiente.
- La licencia Apache-2.0 permite uso comercial, pero el checkpoint upstream de timm declara la misma licencia sin términos adicionales del dataset; no se registró una finding de términos de dataset en el onboarding, lo que conviene verificar antes de un uso comercial estricto.
- No se documentan requisitos de memoria, latencia ni throughput, por lo que la planificación de capacidad en producción requiere medición empírica.
- La información de la model card no detalla el preprocesado exacto (tamaño de entrada, normalización) necesario para reproducir la precisión reportada.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/dm_nfnet_f0_dm_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/dm_nfnet_f0.dm_in1k/tree/ca8e830961c2ebceffff7affff34acfe7a1da673
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dm_nfnet_f0_dm_in1k
