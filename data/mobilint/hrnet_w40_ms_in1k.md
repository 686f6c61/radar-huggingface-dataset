# mobilint/hrnet_w40_ms_in1k

## Resumen

`mobilint/hrnet_w40_ms_in1k` es una compilación del modelo de clasificación de imágenes HRNet-W40 entrenado con ImageNet-1k y procedente del repositorio `timm` de Hugging Face. Lo publica la empresa Mobilint como artefacto compilado en formato MXQ (MXQv7), orientado a su acelerador Aries-RB, y no como un checkpoint de entrenamiento en PyTorch. El objetivo del repositorio es proporcionar un binario listo para ejecutar sobre el hardware de Mobilint, con una verificación de precisión reproducible.

La arquitectura subyacente es HRNet (High-Resolution Network), una red convolucional que mantiene de forma paralela ramas de alta resolución a lo largo de todo el backbone, en lugar de recuperar resolución mediante operaciones de upsampling al final. La variante W40 se refiere al ancho de los canales de la etapa inicial (40 canales), lo que sitúa al modelo en la gama media de la familia HRNet para clasificación.

Es relevante para desarrolladores que despliegan visión por computador en el silicio de Mobilint: el repositorio incluye hashes, modos de ejecución soportados y una medición de precisión top-1 de 0,78746 sobre las 50.000 muestras de validación de ImageNet, con una retención del 99,75 % respecto al modelo de referencia. El tamaño del artefacto es de 79.354.031 bytes (unos 75,7 MiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet (High-Resolution Network), red convolucional con ramas paralelas multi-resolución |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye compilado en MXQv7; no se detallan esquemas de cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT (model card del checkpoint); el código de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para Aries-RB); el upstream en timm es safetensors/PyTorch |
| Tamano del artefacto | 79.354.031 bytes (~75,7 MiB) |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Dataset de entrenamiento | ImageNet-1k |
| SHA-256 | 4093022a61fb1d4a68a0c9b946c528fc0d372098f83c2be1109de23d07c26522 |

## Arquitectura y entrenamiento

HRNet mantiene varias ramas de resolución en paralelo (desde la resolución de entrada hasta resoluciones reducidas) y fusiona información entre ellas de forma repetida, de modo que las representaciones de alta resolución nunca se pierden. La variante W40 fija el ancho de la primera etapa en 40 canales, lo que da un modelo de coste computacional moderado pensado para clasificación de ImageNet. El checkpoint original proviene de `timm` (`timm/hrnet_w40.ms_in1k`), entrenado sobre ImageNet-1k.

El artefacto publicado por Mobilint no es el checkpoint de entrenamiento, sino una compilación a MXQv7 generada con su toolchain (hash `2ce0bc8a4676`) y validada en la release check 1.5.1 (run `20261205T111608Z-23481993`). La model card no detalla hiperparámetros de entrenamiento, número de épocas, aumentos de datos ni si hubo destilación o ajuste posterior; esa información corresponde al upstream de timm y no se reproduce aquí. La innovación técnica del repositorio es la propia compilación: un binario verificado con hash y con modos de ejecución alternativos (`single`, `multi`, `global4`, `global8`) que permiten distintos esquemas de paralelismo o agrupación en el acelerador Aries-RB.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia compilada para el acelerador Aries-RB de Mobilint en formato MXQv7.
- Cuatro modos de ejecución: `single`, `multi`, `global4` y `global8`.
- Verificación de integridad mediante SHA-256 del artefacto.
- Precisión top-1 medida de 0,78746 sobre el conjunto de validación completo de ImageNet (50.000 muestras).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente, visión generativa ni audio: es un clasificador de imágenes puro.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el artefacto MXQv7 está compilado y verificado para este acelerador, por lo que se puede desplegar sin pasar por un pipeline de conversión propio; el SHA-256 permite comprobar la integridad del binario en el despliegue.
- Etiquetado automático de catálogos de producto: con una precisión top-1 del 78,7 % en ImageNet, el modelo sirve como etiquetador de primera pasada en imágenes de producto, dejando la revisión humana para las clases con menor confianza.
- Filtrado y moderación de contenido visual a gran volumen: al ser un modelo convolucional de ~76 MiB, el coste por imagen es bajo y permite procesar lotes grandes en el acelerador; se usaría como filtro previo antes de modelos más caros.
- Clasificación de imágenes en dispositivos de borde con el acelerador de Mobilint: el tamaño reducido del artefacto y los modos `single`/`multi` permiten ejecutar inferencia local en cámaras o equipos industriales sin depender de la nube.
- Benchmark de referencia para validar el toolchain de Mobilint: la model card documenta release check, hash de toolchain y retención de precisión (99,75 %), de modo que el modelo sirve como caso de prueba reproducible al actualizar el compilador o el runtime.
- Selección de subconjuntos de datos para entrenamiento: usar las predicciones del modelo para pre-etiquetar o descartar imágenes en un pipeline de curación de datasets de visión, reduciendo el trabajo manual de anotación.
- Control de calidad en líneas de fabricación: clasificación de piezas o defectos en categorías predefinidas cuando el conjunto de clases se ajusta a las 1.000 clases de ImageNet o a un subconjunto de ellas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,78746 | ImageNet (validación) | 50.000 |
| Retención de top-1 respecto al modelo de referencia | 99,75171645005194 % | ImageNet (validación) | 50.000 |
| Protocolo | imagenet/imagenet-top1@1 | ImageNet val/all-50000 | 50.000 |

Los datos provienen de la release check 1.5.1 (run `20261205T111608Z-23481993`, toolchain `2ce0bc8a4676`). No se han publicado en la información disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparaciones con otros modelos.

## Requisitos de hardware

- El artefacto está compilado en MXQv7 para el acelerador Aries-RB de Mobilint; no se indica que sea ejecutable directamente en GPU convencionales sin reconvertir al checkpoint original de timm.
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, el artefacto ocupa ~75,7 MiB, pero no se detalla el consumo de memoria del runtime de Aries-RB.
- GPU recomendadas: el repositorio está orientado a Aries-RB; para el checkpoint upstream de timm (HRNet-W40) se usaría una GPU convencional, pero no se aportan requisitos concretos.
- Cabe en GPU de consumo: no disponible para el artefacto MXQ; para el checkpoint de timm, HRNet-W40 es un modelo pequeño que en la práctica cabe en GPU de consumo, aunque no se documenta en esta ficha.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos `single`, `multi`, `global4` y `global8`; para el checkpoint original, `timm`/PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/hrnet_w40_ms_in1k | no disponible | no aplica | 0,78746 (medido en release check) | MIT (checkpoint), Apache-2.0 (código timm) | Hugging Face, compilado MXQv7 para Aries-RB |
| timm/hrnet_w40.ms_in1k | no disponible | no aplica | no disponible en esta ficha | MIT (model card) | Hugging Face, checkpoint PyTorch/safetensors |
| Otras variantes HRNet de timm (p. ej. w18, w32, w44, w48) | no disponible | no aplica | no disponible en esta ficha | MIT (model card) | Hugging Face |
| Otras CNN de clasificación de timm (ResNet, EfficientNet) | no disponible | no aplica | no disponible en esta ficha | variable según modelo | Hugging Face |

La comparación se limita a lo que consta en la información proporcionada; no se dispone de cifras de los modelos alternativos para completar la tabla con datos verificados.

## Limitaciones y advertencias

- El artefacto es específico del acelerador Aries-RB de Mobilint (formato MXQv7); no es un checkpoint portable a PyTorch, ONNX Runtime genérico ni GPU convencional sin reconvertir.
- La precisión top-1 de 0,78746 corresponde a ImageNet-1k; el rendimiento en dominios distintos (imágenes médicas, industriales, satelitales) no está documentado y puede degradarse.
- No hay información sobre sesgos del modelo: al entrenarse con ImageNet-1k hereda los sesgos de etiquetado y de representación de ese dataset.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza: no se documentan curvas de calibración ni umbrales de confianza recomendados.
- Restricciones de licencia: la model card del checkpoint declara MIT y el código de timm es Apache-2.0; la publicación de Mobilint no concede derechos adicionales según la propia model card. Los términos del dataset ImageNet-1k no quedaron registrados en el onboarding, por lo que conviene revisarlos antes de un uso comercial.
- El repositorio no documenta hiperparámetros de entrenamiento, composición del dataset ni procesos de ajuste; para reproducir el entrenamiento hay que acudir al upstream de timm.
- No se proporcionan datos de latencia, throughput ni consumo de memoria del runtime, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mobilint/hrnet_w40_ms_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/hrnet_w40.ms_in1k
- README upstream (commit d549a78b731549c6b589e1d2bd77741738348992): https://huggingface.co/timm/hrnet_w40.ms_in1k/blob/d549a78b731549c6b589e1d2bd77741738348992/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hrnet_w40_ms_in1k
