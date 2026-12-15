# mobilint/mobilenetv2_140_ra_in1k

## Resumen

`mobilenetv2_140_ra_in1k` es una conversión del conocido clasificador de imágenes MobileNetV2 (variante de ancho 1.4, entrenada con receta RandAugment sobre ImageNet-1k) publicado por el usuario `mobilint` en Hugging Face. No es un modelo de lenguaje ni un modelo multimodal generativo: es una red convolucional de clasificación de imágenes en formato ONNX/MXQ, pensada para ejecutarse en el acelerador Aries-RB de Mobilint.

El modelo original proviene del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta publicación lo empaqueta en el formato propietario MXQv7 con soporte para los modos de ejecución `single`, `multi`, `global4` y `global8`. La relevancia de esta ficha es limitada para desarrolladores que buscan modelos generativos: se trata de un artefacto de despliegue para hardware específico, con métricas de validación publicadas (top-1 accuracy de 0,76384 sobre 50.000 muestras de ImageNet) y poca documentación adicional.

El checkpoint ocupa 7.548.721 bytes (aproximadamente 7,2 MB) y se distribuye bajo licencia Apache-2.0 heredada de timm. No incluye información sobre idiomas, contexto, capacidades generativas ni tool calling, porque su única tarea es la clasificación de imágenes en 1.000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (red convolucional con bloques residuales invertidos y convoluciones separables en profundidad), ancho 1.4 |
| Parametros totales | no disponible (no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 con modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 (código timm y checkpoint según la model card) |
| Formato de pesos | MXQv7 (ONNX-compatible), 7.548.721 bytes; SHA-256 `3edd858af32d71ea7a04afa04af12c86c4f5504c2dbc4fb09a28a49cb1efd0f1` |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV2 con factor de ancho 1.4, una red convolucional diseñada para inferencia eficiente en dispositivos con recursos limitados. Emplea bloques residuales invertidos con convoluciones separables en profundidad y conexiones residuales, lo que reduce el coste computacional frente a CNN clásicas como ResNet. La variante `ra_in1k` indica que el entrenamiento original usó la receta RandAugment sobre ImageNet-1k, tal como se documenta en la model card de timm.

No se proporcionan en la información disponible datos sobre el número exacto de tokens (no aplica), composición del dataset más allá de `imagenet-1k`, ni detalles de ajuste fino, RLHF o DPO. La innovación técnica destacable de esta publicación concreta es el empaquetado en MXQv7 para el acelerador Aries-RB, con soporte para cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) y una retención de precisión del 99,82 % en top-1 respecto al modelo de referencia tras la conversión.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia en formato ONNX/MXQv7 orientada a hardware Aries-RB de Mobilint.
- Ejecución en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en el borde (edge): el modelo puede etiquetar imágenes en 1.000 categorías con un checkpoint de unos 7,2 MB, adecuado para dispositivos con memoria y cómputo restringidos.
- Integración en el acelerador Aries-RB: los modos `single`, `multi`, `global4` y `global8` permiten adaptar el despliegue al presupuesto de latencia y paralelismo del hardware Mobilint.
- Filtrado previo en pipelines de visión: usar la clasificación top-1 como etapa de criba antes de modelos más pesados (detección, segmentación o modelos generativos).
- Prototipado rápido de clasificadores: al ser un checkpoint timm estándar convertido a MXQv7, sirve como referencia para validar el flujo de compilación y despliegue en Aries-RB.
- Evaluación comparativa de cuantización: la métrica de retención del 99,82 % permite medir el impacto de la conversión frente al modelo original en ImageNet.
- Aplicaciones de bajo consumo en cámaras o sensores: clasificación de escenas o categorías genéricas en dispositivos empotrados con presupuesto energético limitado.
- Benchmark de referencia para validar el toolchain de Mobilint: el run `20261205T111608Z-74cc5180` con toolchain `2ce0bc8a4676` sirve como caso reproducible de release check.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet (50.000 muestras, val) | Top-1 accuracy | 0,76384 | Release check 1.5.1, run `20261205T111608Z-74cc5180`, toolchain `2ce0bc8a4676` |
| ImageNet | Retención top-1 tras conversión | 99,82 % | Respecto al checkpoint de referencia |

No se han publicado otros resultados de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa unos 7,2 MB, por lo que el consumo de memoria es reducido.
- GPU recomendadas: no disponible; el modelo está orientado al acelerador Aries-RB de Mobilint, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al ser un formato MXQv7 específico, la ejecución en GPU estándar requeriría conversión previa.
- Opciones de despliegue: toolchain de Mobilint para Aries-RB; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilenetv2_140_ra_in1k (esta ficha) | no disponible | no aplica | Top-1 0,76384 en ImageNet | Apache-2.0 | Hugging Face (mobilint) |
| timm/mobilenetv2_140.ra_in1k | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |
| Otras variantes MobileNetV2 de timm | no disponible | no aplica | no disponible en esta ficha | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a la familia MobileNetV2 de timm porque no se han proporcionado datos de otros clasificadores comparables (ResNet, EfficientNet, etc.) en la información disponible.

## Limitaciones y advertencias

- Modelo de clasificación de imágenes, no de lenguaje: no admite prompts, contexto, generación de texto ni tool calling.
- Solo cubre las 1.000 clases de ImageNet-1k; no generaliza a categorías fuera de ese conjunto.
- Formato MXQv7 propietario: la ejecución está ligada al toolchain y al hardware Aries-RB de Mobilint; no es directamente portable a otros runtimes sin conversión.
- No se documentan sesgos específicos, pero hereda los sesgos del dataset ImageNet-1k.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card advierte que la publicación no otorga derechos adicionales sobre el checkpoint upstream de timm.
- No se registraron términos de dataset en el onboarding, lo que puede ser relevante para auditorías de cumplimiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación comunitaria.
- No hay información sobre latencia, throughput ni requisitos de memoria en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv2_140_ra_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/mobilenetv2_140.ra_in1k/blob/008fa2eb59c0080738c65898a7666059e11c0a75/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv2_140_ra_in1k
