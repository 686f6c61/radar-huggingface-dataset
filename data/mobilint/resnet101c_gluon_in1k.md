# mobilint/resnet101c_gluon_in1k

## Resumen

`mobilint/resnet101c_gluon_in1k` es una versión compilada y empaquetada de la red convolucional ResNet-101c (variante "c" de la familia ResNet con bloques bottleneck y atajos de proyección) original del repositorio `timm` (PyTorch Image Models), preparada por Mobilint para su despliegue en sus aceleradores NPU Aries-RB. El modelo resuelve clasificación de imágenes sobre las 1000 clases de ImageNet-1k y se publica en formato propietario MXQv7, no en safetensors ni GGUF.

El interés de esta ficha es práctico: no se trata de un modelo nuevo entrenado por Mobilint, sino de un artefacto de compilación verificado con su toolchain (release check 1.5.1, hash de toolchain `2ce0bc8a4676`) que reporta una precisión top-1 de 0,79464 sobre las 50 000 muestras de validación de ImageNet, con una retención del 99,89 % respecto al checkpoint de referencia. Es relevante para quien necesite desplegar un clasificador de imagen maduro y bien conocido en hardware Aries-RB con modos de ejecución predefinidos (`single`, `multi`, `global4`, `global8`).

Pese a la etiqueta `onnx` en los metadatos, el artefacto publicado es un fichero MXQ de 46 342 033 bytes (unos 44,2 MiB) con SHA-256 `bb74aec09df800d1feca9b2ee48490a29fe46f1d31ebf8c52236f2aa4e66a680`. La licencia declarada es Apache-2.0, heredada del código de `timm` y de la model card del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-101c (familia ResNet, bloques bottleneck con atajos de proyección), variante Gluon de `timm` |
| Parametros totales | no disponible en la informacion proporcionada (el fichero MXQ ocupa 46 342 033 bytes) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto es un MXQv7 compilado con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (propietario de Mobilint); etiqueta `onnx` en metadatos |
| Tarea | Clasificacion de imagenes (ImageNet-1k, 1000 clases) |
| Hardware objetivo | Acelerador NPU Aries-RB de Mobilint |
| Libreria | `mobilint` |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-101c, es decir, una red neuronal convolucional residual con 101 capas de profundidad en la que los bloques bottleneck emplean convoluciones 1x1, 3x3 y 1x1 y los atajos descendentes usan convolución de proyección en lugar de identidad pura. La variante "c" de `timm` corresponde a la implementación de la familia ResNet de GluonCV, que difiere del ResNet-101 estándar de torchvision en detalles de los atajos y de la inicialización. El checkpoint original se entrenó sobre ImageNet-1k, según indica la model card.

Mobilint no ha reentrenado el modelo: lo ha compilado con su toolchain (release 1.5.1, toolchain hash `2ce0bc8a4676`) y lo ha empaquetado en MXQv7 con cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`), lo que sugiere distintas estrategias de paralelismo o de reparto de memoria en el acelerador. No se documenta en la información disponible el número de tokens ni el pipeline de entrenamiento (RLHF, DPO, etc.), que no aplican a un clasificador convolucional. Tampoco se detalla la composición exacta del dataset más allá de la referencia a ImageNet-1k.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet-1k.
- Extracción de características visuales intermedias (el backbone ResNet-101c es reutilizable como extractor para tareas descendentes, aunque el artefacto MXQ está orientado a inferencia de clasificación).
- Inferencia en acelerador NPU Aries-RB en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión generativa.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingües: la salida es un vector de 1000 logits de clase, sin texto.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en producción sobre hardware Aries-RB: el modelo está compilado específicamente para esta NPU y reporta una top-1 de 0,79464 en ImageNet, por lo que sirve para etiquetar imágenes en el borde con un clasificador consolidado y sin necesidad de reentrenar.
- Moderación de contenido visual: al clasificar entre categorías ImageNet, puede usarse como primera etapa de filtrado para detectar clases sensibles (armas, contenido no deseado) antes de un modelo más específico.
- Etiquetado automático de catálogos: clasificación de productos en 1000 categorías genéricas como paso previo a un clasificador fino por dominio.
- Extracción de características para búsqueda visual: el backbone ResNet-101c puede alimentar un índice vectorial para recuperación de imágenes por similitud, aunque requeriría acceso a las activaciones intermedias, no solo a la salida del MXQ.
- Control de calidad en líneas de fabricación: clasificación de defectos o piezas en categorías predefinidas cuando el dominio se mapea a clases ImageNet o se reutiliza el backbone con una cabeza nueva.
- Procesamiento por lotes en servidor con NPU: los modos `multi`, `global4` y `global8` permiten repartir la inferencia entre varios dispositivos o núcleos, útil para lotes grandes de imágenes en pipelines de datos.
- Benchmark de referencia en evaluaciones de hardware: al ser un modelo estándar con precisión conocida, sirve para validar el rendimiento y la fidelidad numérica del toolchain de Mobilint frente al checkpoint original.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50 000 muestras) | Top-1 accuracy | 0,79464 | Release check 1.5.1, run `20261205T111608Z-ae716134`, toolchain `2ce0bc8a4676` |
| Retencion frente al checkpoint de referencia | Top-1 accuracy | 99,8944 % | `retention_percent.top1_accuracy` |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador NPU Aries-RB de Mobilint; el artefacto MXQv7 está compilado para esta plataforma y no es directamente ejecutable en GPU convencional.
- VRAM estimada para inferencia: no disponible; el fichero MXQ ocupa 46 342 033 bytes (aproximadamente 44,2 MiB), lo que da una cota inferior del espacio de pesos, pero no se documenta el consumo total de memoria del runtime.
- GPU recomendadas: no aplica para el artefacto MXQ; para el checkpoint original de `timm` (ResNet-101c) cabría en cualquier GPU consumer moderna, pero no se proporcionan cifras en la información disponible.
- Cabe en GPU consumer: no disponible para el formato MXQ; para el checkpoint original de `timm`, sí, aunque sin datos de VRAM verificados en esta ficha.
- Opciones de despliegue: runtime de Mobilint con soporte MXQv7 y modos `single`, `multi`, `global4`, `global8`; para el checkpoint original, `timm` sobre PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/resnet101c_gluon_in1k | no disponible (MXQ de 46,3 MB) | no aplica | 0,79464 (medido en release check) | Apache-2.0 | MXQv7 | Hugging Face, repo de 0,0 GB |
| timm/resnet101c.gluon_in1k | no disponible en esta ficha | no aplica | no disponible en esta ficha | Apache-2.0 | safetensors / PyTorch | Hugging Face |
| ResNet-101 estándar (torchvision) | ~44,5 M | no aplica | ~0,779 (referencia habitual, no verificada aquí) | BSD-3-Clause | PyTorch | torchvision |

La comparativa se limita al checkpoint original de `timm` y a la familia ResNet-101; no se dispone de datos verificados de otros clasificadores en la información proporcionada.

## Limitaciones y advertencias

- El artefacto es un MXQv7 propietario: no se puede cargar con PyTorch, ONNX Runtime ni `timm` sin el runtime de Mobilint, pese a la etiqueta `onnx` en los metadatos.
- La precisión reportada (0,79464 top-1) procede de un único release check interno (run `20261205T111608Z-ae716134`); no hay validación independiente publicada.
- El modelo solo clasifica en las 1000 clases de ImageNet-1k; fuera de ese vocabulario su utilidad es limitada y puede asignar etiquetas incorrectas con alta confianza.
- Sesgos conocidos: los heredados de ImageNet-1k (desequilibrio de clases, sesgos geográficos y demográficos en las anotaciones); no se documenta un análisis específico de sesgos.
- Riesgo de alucinación en sentido estricto no aplica (no genera texto), pero sí de clasificaciones erróneas en imágenes fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y conservación del aviso; la model card advierte de que la publicación no concede derechos adicionales y que la licencia upstream sigue siendo aplicable. No se registró un hallazgo sobre los términos del dataset ImageNet-1k en el onboarding, lo que conviene verificar antes de un uso comercial.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en la ficha de Hugging Face, lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- No se documentan requisitos de memoria, latencia ni compatibilidad con versiones concretas del runtime de Mobilint más allá del release check 1.5.1.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/resnet101c_gluon_in1k
- Checkpoint original en `timm`: https://huggingface.co/timm/resnet101c.gluon_in1k/blob/3e0c5fa83e10bcbcc146118b59eed5fa70436450/README.md
- Repositorio `pytorch-image-models`: https://github.com/huggingface/pytorch-image-models
- Licencia de `timm`: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resnet101c_gluon_in1k
