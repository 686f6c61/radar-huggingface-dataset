# mobilint/hardcorenas_a_miil_green_in1k

## Resumen

`hardcorenas_a_miil_green_in1k` es un clasificador de imágenes derivado de la familia HardCoRe-NAS-A, una arquitectura de búsqueda neuronal (NAS) con restricciones de recursos publicada originalmente en el ecosistema `timm` (PyTorch Image Models). El modelo ha sido convertido y empaquetado por Mobilint en su formato propietario MXQv7 para su despliegue en aceleradores de la familia Aries-RB, con soporte para distintos modos de ejecución (`single`, `multi`, `global4`, `global8`).

El problema que resuelve es la clasificación de imágenes en 1.000 clases de ImageNet con un coste computacional muy reducido: el artefacto pesa 6.413.777 bytes (aproximadamente 6,1 MiB), lo que lo hace apto para dispositivos de borde con memoria y cómputo limitados. Su relevancia radica en que ofrece un punto de partida ya validado (top-1 de 0,7511 sobre las 50.000 muestras de validación de ImageNet) para pipelines de visión por computador en hardware Mobilint, con retención de precisión del 98,94 % respecto al modelo de referencia.

No es un modelo generativo ni multimodal: es un clasificador de imagen puro, sin capacidades de texto, tool calling ni razonamiento multi-paso. La ficha se centra, por tanto, en su uso como extractor/clasificador en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HardCoRe-NAS-A (red neuronal convolucional con búsqueda de arquitectura restringida por recursos, familia `hardcorenas` de timm) |
| Parametros totales | no disponible (no se declara el recuento en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible explícitamente; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (no aplica; clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto de 6.413.777 bytes, SHA-256 `1de8f79edeb29dcb89e55a9c54d070b0d22b69642ed171d39e52336b123491ed`); origen timm en PyTorch |

## Arquitectura y entrenamiento

La arquitectura subyacente es HardCoRe-NAS-A, una CNN diseñada mediante búsqueda neuronal con restricciones de recursos (resource-constrained NAS) y publicada en el repositorio `huggingface/pytorch-image-models`. El checkpoint original es `timm/hardcorenas_a.miil_green_in1k`, entrenado sobre ImageNet-1k con la receta `miil_green` de timm (procedimiento de entrenamiento con aumento de datos y regularización propios de la librería). No se dispone en la información proporcionada del número exacto de tokens, épocas, composición del dataset ni de si se aplicó RLHF/DPO (no aplica a un clasificador supervisado).

La innovación destacable de esta publicación no está en el entrenamiento, sino en la conversión: Mobilint compila el checkpoint a su formato MXQv7 para ejecutarse en aceleradores Aries-RB, con cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`) y un esquema de inferencia `all`. La verificación de release (versión 1.5.1, run `20261205T111608Z-4c4726bc`, toolchain `2ce0bc8a4676`) reporta una retención de precisión top-1 del 98,9383 % frente al modelo de referencia, lo que indica que la cuantización/compilación introduce una pérdida mínima.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) según el compromiso entre latencia y throughput en hardware Aries-RB.
- Extracción de características visuales de bajo nivel (al ser una CNN de la familia HardCoRe-NAS, es reutilizable como backbone con fine-tuning, aunque no se documenta en la model card).
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo "thinking", visión generativa, audio ni ninguna capacidad multimodal más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el artefacto de ~6,1 MiB cabe en memoria de microcontroladores o SoCs con NPU Aries-RB, permitiendo etiquetar imágenes localmente sin conexión a la nube.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa para descartar o etiquetar rápidamente imágenes antes de pasarlas a modelos más pesados (detección, segmentación, OCR), reduciendo el coste computacional aguas abajo.
- Monitorización industrial con cámaras: clasificación de piezas o estados de producción en tiempo real en hardware embebido, aprovechando los modos `global4`/`global8` para maximizar throughput cuando la latencia no es crítica.
- Control de calidad en línea de montaje: verificación de categorías de producto o defectos gruesos con un modelo de 0,7511 top-1, suficiente para tareas de triaje y no para inspección fina.
- Clasificación de imágenes en aplicaciones móviles o IoT: integración en apps con NPU Mobilint para etiquetado offline de fotos, sin depender de APIs externas.
- Benchmarking y validación de toolchains: el modelo sirve como referencia reproducible (SHA-256 y run_id documentados) para verificar que una versión del compilador MXQ o del runtime Aries-RB mantiene la precisión esperada en ImageNet.
- Investigación en NAS y eficiencia: punto de comparación para estudiar el impacto de la cuantización MXQv7 sobre arquitecturas HardCoRe-NAS con restricciones de recursos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,7511 | Release check 1.5.1, run `20261205T111608Z-4c4726bc`, toolchain `2ce0bc8a4676` |
| ImageNet-1k (val) | Retención top-1 vs. referencia | 98,9383 % | Calculado sobre el top-1 del modelo de referencia |
| ImageNet-1k (val) | Top-5 accuracy | no disponible | No se reporta en la información proporcionada |

No se han publicado resultados de benchmarks adicionales (latencia, throughput, consumo energético) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; el artefacto MXQv7 ocupa 6.413.777 bytes (~6,1 MiB), por lo que el peso en memoria es mínimo y el consumo dominante será el de activaciones y buffers de ejecución.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está compilado para aceleradores Mobilint Aries-RB. No se documenta soporte para GPU NVIDIA/AMD en la información proporcionada.
- Cabe en GPU consumer: no disponible (el formato MXQv7 es específico de Mobilint; no se indica compatibilidad con CUDA, ROCm ni Metal).
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime en la información proporcionada (aunque el tag `onnx` aparece en los metadatos del repo, no se detalla el flujo de exportación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hardcorenas_a_miil_green_in1k` (este) | no disponible | Imagen (ImageNet-1k) | Top-1 0,7511 en ImageNet val | Apache-2.0 | Hugging Face (formato MXQv7) |
| `timm/hardcorenas_a.miil_green_in1k` (referencia) | no disponible | Imagen (ImageNet-1k) | Top-1 de referencia (base del 98,94 % de retención) | Apache-2.0 | Hugging Face (PyTorch) |
| Otras variantes `hardcorenas_b`/`_c`/`_d`/`_e`/`_f` de timm | no disponible | Imagen (ImageNet-1k) | no disponible en esta ficha | Apache-2.0 | Hugging Face (PyTorch) |
| MobileNetV3 / EfficientNet-lite (alternativas típicas de borde) | no disponible | Imagen (ImageNet-1k) | no disponible en esta ficha | Apache-2.0 / BSD | Hugging Face, TF Hub |

La comparación cuantitativa con alternativas de borde no está disponible en la información proporcionada; solo se conoce el top-1 de este checkpoint y su relación con el modelo de referencia de timm.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no soporta tool calling ni razonamiento, y no debe evaluarse con criterios de LLM.
- Sesgos conocidos: hereda los sesgos de ImageNet-1k (desequilibrio de clases, sesgos de género, raza y contexto geográfico en las anotaciones). No se documenta análisis de sesgo en la model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en clases poco representadas o imágenes fuera de dominio; el top-1 de 0,7511 implica ~25 % de errores en ImageNet val.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); las etiquetas de salida son las 1.000 clases de ImageNet-1k en inglés.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia. La model card advierte de que la licencia del código de timm (Apache-2.0) sigue siendo aplicable y que la publicación no concede derechos adicionales. No se registró un hallazgo de términos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que puede ser relevante para uso comercial según la jurisdicción.
- Caveat de producción: el artefacto está en formato MXQv7 y depende del runtime de Mobilint; no es portable a otros backends sin reconversión. El tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face, aunque el artefacto declarado pesa 6.413.777 bytes, por lo que conviene verificar la integridad con el SHA-256 indicado.
- El modelo no ha sido validado en dominios distintos de ImageNet-1k; su uso en aplicaciones industriales o médicas requerirá fine-tuning y validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hardcorenas_a_miil_green_in1k
- Checkpoint de referencia en timm: https://huggingface.co/timm/hardcorenas_a.miil_green_in1k/blob/8043f94dc3f54de7662abf53696ce29a9bb811be/README.md
- Repositorio timm (PyTorch Image Models): https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hardcorenas_a_miil_green_in1k
