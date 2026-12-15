# mobilint/hgnetv2_b1_ssld_stage2_ft_in1k

## Resumen

`hgnetv2_b1_ssld_stage2_ft_in1k` es una conversión a formato MXQ (orientado a aceleradores Aries-RB de Mobilint) del checkpoint `hgnetv2_b1.ssld_stage2_ft_in1k` de la librería `timm` (PyTorch Image Models, Hugging Face). Se trata de un clasificador de imágenes basado en la arquitectura HGNetV2 (versión B1), preentrenada con el esquema SSLD (Self-Supervised Learning Distillation) sobre ImageNet-22k y ajustada finamente sobre ImageNet-1k.

El modelo no es un modelo generativo ni un LLM: es una red neuronal convolucional para clasificación de imágenes en 1.000 clases (ImageNet-1k). Su relevancia radica en que Mobilint publica el artefacto ya compilado para su hardware Aries-RB, con métricas de verificación de release y soporte para varios modos de ejecución (`single`, `multi`, `global4`, `global8`).

El checkpoint ocupa 7.519.750 bytes (aproximadamente 7,5 MB) y reporta una precisión top-1 de 0,7871 sobre las 50.000 muestras de validación de ImageNet, con una retención del 98,5 % respecto al modelo de referencia. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGNetV2 (variante B1), red convolucional para clasificación de imágenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7 precompilado; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de clase en inglés estándar de ImageNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el checkpoint original de timm está en formato PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura HGNetV2 en su variante B1, una familia de redes convolucionales diseñadas para ofrecer una buena relación entre precisión y coste computacional, empleada habitualmente como backbone en tareas de visión por computador. El sufijo `ssld_stage2_ft_in1k` indica que el entrenamiento siguió el esquema SSLD (Self-Supervised Learning Distillation) en dos etapas sobre ImageNet-22k, seguido de un ajuste fino (fine-tuning) sobre ImageNet-1k.

Según la model card, los datos de entrenamiento son ImageNet-1k e ImageNet-22k, sin que se registrase en el onboarding una evaluación de términos de uso del dataset. El artefacto publicado por Mobilint es una compilación MXQv7 verificada en la release check 1.5.1 (run `20261205T111608Z-a8aeb286`, toolchain `2ce0bc8a4676`), con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. No se detallan innovaciones técnicas adicionales (por ejemplo, decodificación especulativa o atención lineal) porque no aplican a un clasificador convolucional.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone convolucional (uso típico de HGNetV2 en pipelines de detección, segmentación o clasificación transferida).
- Inferencia optimizada para el acelerador Aries-RB de Mobilint mediante el formato MXQv7.
- Ejecución en varios modos de paralelismo/escala: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de visión generativo ni de audio; es exclusivamente un clasificador discriminativo.

## Casos de uso

- Clasificación automática de imágenes en producción sobre hardware Aries-RB: el artefacto MXQv7 está precompilado y verificado, por lo que puede desplegarse directamente en el acelerador de Mobilint sin recompilación, obteniendo etiquetas ImageNet-1k con una top-1 de 0,7871.
- Filtrado y moderación de contenido visual: clasificar imágenes entrantes en categorías ImageNet para descartar o enrutar contenido antes de etapas posteriores del pipeline.
- Etiquetado automático de datasets: usar el modelo para preetiquetar grandes volúmenes de imágenes con las 1.000 clases de ImageNet y reducir el coste de anotación manual.
- Backbone para transferencia de aprendizaje: emplear las características de HGNetV2-B1 como base para entrenar clasificadores o detectores específicos de dominio con menos datos.
- Sistemas de búsqueda y organización de imágenes: generar etiquetas de clase para indexar catálogos visuales y habilitar búsquedas por categoría.
- Validación de pipelines de visión en entornos embebidos: servir como modelo de referencia ligero (7,5 MB) para comprobar la corrección de la cadena de compilación y ejecución en Aries-RB antes de desplegar modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| ImageNet (val, 50.000 muestras) | Top-1 accuracy | 0,7871 |
| ImageNet (val, 50.000 muestras) | Retención top-1 respecto al modelo de referencia | 98,50 % |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-a8aeb286`) del artefacto MXQv7. No se han publicado resultados adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQv7 ocupa 7.519.750 bytes (aproximadamente 7,5 MB), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: el artefacto está compilado para el acelerador Aries-RB de Mobilint; no se especifican GPU convencionales compatibles con el formato MXQv7.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint original de timm (formato PyTorch) podría ejecutarse en GPU convencionales, pero no se documentan requisitos en la información proporcionada.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con modos `single`, `multi`, `global4` y `global8`; para el checkpoint original de timm, las herramientas estándar de `timm`/PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hgnetv2_b1_ssld_stage2_ft_in1k (este) | no disponible | no aplica | Top-1 ImageNet 0,7871 (MXQ) | Apache-2.0 | Hugging Face (mobilint) |
| timm/hgnetv2_b1.ssld_stage2_ft_in1k | no disponible | no aplica | no disponible en la información | Apache-2.0 | Hugging Face (timm) |
| Otras variantes HGNetV2 (B0, B2, etc.) | no disponible | no aplica | no disponible en la información | Apache-2.0 (timm) | Hugging Face (timm) |

La información proporcionada no incluye resultados de benchmarks de los modelos alternativos, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes en las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- Riesgo de sesgo heredado de ImageNet-1k e ImageNet-22k: las etiquetas y la distribución de clases reflejan los sesgos de esos datasets.
- No se registró en el onboarding una evaluación de los términos de uso de los datasets de entrenamiento (imagenet-1k, imagenet-22k), lo que conviene revisar antes de un uso comercial.
- La licencia Apache-2.0 se declara para el checkpoint y para el código de timm; la publicación no otorga derechos adicionales sobre los datos de entrenamiento.
- El artefacto MXQv7 está compilado específicamente para Aries-RB; no es portable a otras plataformas sin recompilación.
- No se documentan métricas de calibración, robustez ni comportamiento ante imágenes fuera de dominio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hgnetv2_b1_ssld_stage2_ft_in1k
- Checkpoint original en timm: https://huggingface.co/timm/hgnetv2_b1.ssld_stage2_ft_in1k
- Repositorio PyTorch Image Models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hgnetv2_b1_ssld_stage2_ft_in1k
