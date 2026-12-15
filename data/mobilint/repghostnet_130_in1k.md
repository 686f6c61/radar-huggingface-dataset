# mobilint/repghostnet_130_in1k

## Resumen

repghostnet_130_in1k es un modelo de clasificación de imágenes basado en la arquitectura RepGhostNet, publicado por Mobilint como un paquete optimizado para su toolchain propietaria. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, donde fue entrenado sobre ImageNet-1k, y Mobilint lo ha reempaquetado en formato MXQv7 (formato propio de compilación de modelos) para su despliegue en hardware Aries-RB.

Se trata de una red convolucional ligera orientada a clasificación de imágenes en el espacio de 1.000 clases de ImageNet. El checkpoint ocupa aproximadamente 7,5 MB (7.538.548 bytes), lo que indica un modelo muy compacto pensado para entornos con recursos limitados o aceleradores de borde. La precisión top-1 reportada en el conjunto de validación completo de ImageNet (50.000 muestras) es del 76,016 %, con una retención del 99,52 % respecto al modelo de referencia.

Su relevancia radica en que demuestra el flujo de conversión de modelos timm a formatos compilados para aceleradores específicos, con verificación de precisión documentada mediante hashes y protocolos reproducibles. No obstante, la información pública es escasa: el repositorio tiene 0 descargas y 0 likes, y no se documentan parámetros totales ni detalles de entrenamiento más allá de la fuente original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RepGhostNet (red convolucional con bloques RepGhost) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7; modos single, multi, global4, global8) |
| Idiomas soportados | no disponible (no aplica; tarea de visión) |
| Licencia | MIT (checkpoint); código timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); modelo original en timm/safetensors no disponible en este repo |

## Arquitectura y entrenamiento

RepGhostNet es una familia de redes convolucionales eficientes que emplea bloques RepGhost, una variante de los bloques reparametrizados (RepVGG) combinada con módulos GhostNet que generan mapas de características redundantes mediante operaciones baratas. La variante `_130` hace referencia a un escalado concreto de anchura/profundidad dentro de la familia, aunque el número exacto de parámetros y FLOPs no se detalla en la información disponible.

El modelo fue entrenado sobre ImageNet-1k (1.000 clases, 50.000 imágenes de validación) según la model card original de timm. No se documentan en la información proporcionada el número de tokens o épocas, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco se detalla si hubo destilación o fine-tuning posterior. La innovación destacable es de tipo de despliegue: Mobilint compila el modelo a MXQv7 y soporta cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`) sobre su hardware Aries-RB, con una retención de precisión del 99,52 % respecto al modelo original.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre hardware Aries-RB de Mobilint en cuatro modos de ejecución (`single`, `multi`, `global4`, `global8`).
- Modelo compacto (7,5 MB) adecuado para despliegue en entornos de borde o aceleradores de bajo consumo.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de visión generativa (solo clasificación).
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo, con solo 7,5 MB, puede ejecutarse en aceleradores Aries-RB para tareas de reconocimiento de objetos en cámaras industriales o IoT, donde el consumo y el espacio son críticos.
- Filtrado previo en pipelines de visión por computador: usar la salida top-1/top-k de ImageNet como etapa de cribado rápido antes de modelos más pesados, reduciendo el coste computacional en sistemas de vigilancia o monitorización.
- Prototipado de clasificadores con timm: al proceder de `pytorch-image-models`, puede servir como punto de partida para fine-tuning en dominios específicos (defectos de fabricación, especies, productos) antes de recompilar a MXQv7.
- Evaluación de toolchains de compilación: útil como caso de referencia para validar que una pipeline de compilación (Mobilint) preserva la precisión del modelo original (retención del 99,52 %).
- Benchmarking de aceleradores: el protocolo de evaluación documentado (ImageNet val, 50.000 muestras, hashes de anotaciones y listas de muestra) permite comparar el rendimiento de distintos modos de ejecución (`single`, `multi`, `global4`, `global8`) sobre el mismo hardware.
- Educación y demostraciones: modelo pequeño y con licencia MIT que facilita ejemplos reproducibles de clasificación de imágenes y de conversión de formatos en entornos académicos o de formación.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,76016 (76,016 %) | Release check 1.5.1, run `20261205T111608Z-d0b55b36`, toolchain `2ce0bc8a4676` |
| ImageNet-1k (val) | Retencion top-1 | 99,5234 % | Respecto al modelo de referencia |
| ImageNet-1k (val) | Top-5 accuracy | no disponible | No reportado |

No se han publicado resultados de benchmarks adicionales (FLOPs, latencia, throughput) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint ocupa 7,5 MB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: el modelo está compilado para hardware Aries-RB de Mobilint; no se documentan requisitos para GPU convencionales (A100, H100, RTX 4090).
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 es propietario y no se indica soporte en CUDA/ROCm.
- Opciones de despliegue: toolchain de Mobilint sobre Aries-RB; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a clasificación de imágenes en este formato).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repghostnet_130_in1k (este) | no disponible | Clasificacion ImageNet-1k | Top-1 76,016 % | MIT (checkpoint) | Hugging Face, formato MXQv7 |
| repghostnet_100_in1k (timm) | no disponible | Clasificacion ImageNet-1k | no disponible en la informacion | MIT (checkpoint timm) | Hugging Face (timm) |
| GhostNetV2 (familia) | no disponible | Clasificacion ImageNet-1k | no disponible en la informacion | Apache-2.0 / MIT segun variante | Hugging Face (timm) |
| MobileNetV3 (familia) | no disponible | Clasificacion ImageNet-1k | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |

La comparativa se limita a familias de redes convolucionales ligeras de propósito similar; no se dispone de cifras de rendimiento de las alternativas en la información proporcionada, por lo que no se puede establecer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse sobre ImageNet-1k hereda los sesgos de dicha taxonomía y distribución.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en clases ambiguas o fuera de distribución.
- Limitaciones de contexto o idioma: no aplica (tarea de visión); el dominio de clases está restringido a las 1.000 categorías de ImageNet-1k.
- Restricciones de licencia: el checkpoint declara MIT, pero el código de timm es Apache-2.0 y la model card indica que "la licencia upstream sigue siendo aplicable; la publicación no otorga derechos adicionales". Conviene revisar ambas licencias antes de uso comercial.
- Formato propietario: los pesos están en MXQv7, no en safetensors ni GGUF, lo que limita su uso fuera del hardware y toolchain de Mobilint.
- Datos de entrenamiento: no se registraron términos del dataset (ImageNet-1k) en el onboarding, lo que puede afectar a la trazabilidad legal del uso.
- Repositorio con 0 descargas y 0 likes: no hay evidencia pública de validación por la comunidad ni de mantenimiento continuado.
- No se documentan parámetros totales, FLOPs ni latencia, lo que dificulta evaluar su idoneidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/repghostnet_130_in1k
- Modelo original en timm: https://huggingface.co/timm/repghostnet_130.in1k/blob/efb0a7881fada70cec140ce2810f9c0a7d416704/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/repghostnet_130_in1k
