# mobilint/EfficientViT_B3

## Resumen

EfficientViT_B3 es una versión cuantizada y empaquetada del modelo de clasificación de imágenes EfficientViT-B3 de la librería `timm` (`timm/efficientvit_b3.r224_in1k`), publicada por Mobilint dentro de su ecosistema de modelos para su acelerador NPU ARIES-RB. El modelo original es una red de visión eficiente de la familia EfficientViT, diseñada para obtener una buena relación precisión/coste computacional en clasificación de imágenes a resolución 224x224 sobre ImageNet-1k.

La relevancia de esta ficha concreta es que no se distribuye en PyTorch, sino como un artefacto MXQv7 (formato propietario de Mobilint) dentro de la carpeta `aries-rb/`, pensado para ejecutarse en el hardware de la compañía. El repositorio ocupa 0,2 GB y el artefacto MXQ tiene un tamaño de 83.052.159 bytes.

El dato de rendimiento publicado por el autor es una precisión top-1 de 0,82194 sobre las 50.000 muestras de validación de ImageNet, con una retención del 98,48 % respecto al modelo base, obtenida con la release check 1.5.1 y el toolchain `2ce0bc8a4676`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (red de visión eficiente basada en atención lineal y convoluciones; variante B3 de `timm`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (artefacto MXQv7; no se detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo base está en formato `timm`/PyTorch |

## Arquitectura y entrenamiento

EfficientViT es una familia de redes de visión que sustituye la atención cuadrática estándar de los ViT por mecanismos de atención lineal combinados con bloques convolucionales, lo que reduce el coste computacional y de memoria manteniendo la capacidad de modelar dependencias globales. La variante B3 corresponde al modelo `timm/efficientvit_b3.r224_in1k`, entrenado sobre ImageNet-1k a resolución 224x224.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset (más allá de ImageNet-1k), ni sobre si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables en un modelo de clasificación de imágenes). La innovación destacable de esta publicación es el proceso de compilación y cuantización a MXQv7 para el acelerador ARIES-RB, con modos de ejecución soportados `single`, `multi`, `global4` y `global8`, y una verificación de retención de precisión del 98,48 % respecto al modelo base.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet (top-1 de 0,82194 en validación).
- Inferencia optimizada para el acelerador NPU ARIES-RB de Mobilint mediante el formato MXQv7.
- Modos de ejecución configurables: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No tiene capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Clasificación de imágenes en producción sobre hardware ARIES-RB: el modelo está compilado específicamente para el acelerador NPU de Mobilint, por lo que es adecuado para despliegues de clasificación de imágenes de bajo consumo en dispositivos con ese hardware.
- Etiquetado automático de datasets visuales: con una precisión top-1 del 82,2 % sobre ImageNet, puede usarse para preetiquetar imágenes en pipelines de curación de datos, reduciendo el trabajo manual antes de una revisión humana.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes entrantes en 1.000 categorías para descartar o enrutar contenido en sistemas de gestión de medios.
- Clasificación en el borde (edge) para aplicaciones de visión: al ser un modelo EfficientViT de coste computacional reducido y estar cuantizado, encaja en escenarios de inferencia en dispositivo con presupuesto de potencia limitado.
- Indexación y búsqueda visual: generación de etiquetas de clase para organizar grandes catálogos de imágenes en sistemas de búsqueda o gestión documental.
- Validación de pipelines de compilación: el artefacto incluye metadatos de release check (run_id, toolchain hash, SHA-256), por lo que sirve como caso de referencia para verificar que un flujo de compilación a MXQv7 reproduce la precisión esperada.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,82194 | ImageNet (val) | 50.000 |
| Retencion top-1 respecto al base | 98,48 % | ImageNet (val) | 50.000 |

Datos obtenidos con release check 1.5.1, run `20261205T102853Z-0967ebe0`, toolchain `2ce0bc8a4676`. No se han publicado resultados adicionales de benchmarks (top-5, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ ocupa 83.052.159 bytes (unos 79 MiB), pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no aplica; el modelo está compilado para el acelerador NPU ARIES-RB de Mobilint, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible. El formato MXQv7 es propietario y no se indica que pueda ejecutarse en GPU estándar.
- Opciones de despliegue: runtime de Mobilint con soporte de MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de clasificación de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/EfficientViT_B3 (MXQv7) | no disponible | 224x224 | 0,82194 (medido en release check) | Apache 2.0 | Hugging Face, formato MXQv7 |
| timm/efficientvit_b3.r224_in1k (base) | no disponible | 224x224 | no disponible en la información | Apache 2.0 | Hugging Face / timm, PyTorch |
| Otras variantes EfficientViT (B0-B2) | no disponible | 224x224 | no disponible | Apache 2.0 | Hugging Face / timm |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otras familias (por ejemplo, MobileNetV3 o ViT-B/16) en parámetros, precisión o licencia.

## Limitaciones y advertencias

- El artefacto está atado al hardware ARIES-RB de Mobilint; no es un checkpoint portable a GPU o CPU genéricas.
- El formato MXQv7 es propietario y no se documenta el esquema de cuantización, lo que dificulta auditar la pérdida de precisión más allá del dato agregado de retención (98,48 %).
- Precisión top-1 del 82,2 %: insuficiente para aplicaciones críticas que requieran clasificación fiable sin supervisión humana.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre ImageNet-1k hereda los sesgos de etiquetas y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en clases ambiguas o fuera de distribución.
- Limitación de dominio: solo cubre las 1.000 clases de ImageNet; cualquier categoría fuera de ese conjunto no se reconoce.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del runtime y del hardware de Mobilint para despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/EfficientViT_B3
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Carpeta del artefacto en el repositorio de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/EfficientViT_B3
