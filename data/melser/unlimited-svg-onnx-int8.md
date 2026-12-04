# melser/Unlimited-SVG-ONNX-INT8

## Resumen

Unlimited-SVG ONNX INT8 es una exportación cuantizada a 8 bits del modelo baidu/Unlimited-SVG, un sistema image-to-SVG desarrollado por Baidu que convierte imágenes raster en gráficos vectoriales SVG. Esta variante, publicada por el usuario melser, no introduce cambios de arquitectura ni reentrenamiento: se limita a aplicar cuantización weight-only sobre la conversión ONNX validada de wesleymatosdev/Unlimited-SVG-ONNX, reduciendo el artefacto de aproximadamente 7,5 GB a unos 3,9 GB.

El modelo se distribuye como dos grafos ONNX separados (encoder y decoder MoE) con pesos en archivos externos, pensados para inferencia local y en navegador mediante ONNX Runtime y onnxruntime-web con WebGPU. La cuantización del decoder requiere una reescritura específica porque sus tensores de expertos se consumen dinámicamente mediante operaciones Gather; los expertos se almacenan en INT8 y solo se desquantizan las filas seleccionadas.

Es relevante para desarrolladores que necesitan vectorización de imágenes en el cliente sin depender de servicios en la nube, ya que el tamaño reducido permite apuntar a equipos con alrededor de 16 GB de memoria direccionable por GPU. No obstante, el autor advierte que no se ha ejecutado ninguna evaluación de calidad visual extremo a extremo, por lo que la idoneidad en producción debe validarse en cada aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decoder MoE (mezcla de expertos), exportado a ONNX como encoder y decoder separados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el decoder es MoE, pero no se especifica el número de expertos ni los activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 weight-only; encoder con MatMulNBits (bloque 128, simétrico); decoder con expertos INT8 recogidos antes de desquantizar |
| Idiomas soportados | no disponible (modelo image-to-SVG, la dimensión lingüística no aplica) |
| Licencia | MIT |
| Formato de pesos | ONNX con datos externos (.onnx + .onnx.data) |

## Arquitectura y entrenamiento

El modelo subyacente es baidu/Unlimited-SVG, un sistema de conversión de imagen a SVG estructurado en un encoder y un decoder con mezcla de expertos (MoE). Esta exportación no modifica la arquitectura ni reentrena pesos: parte de la conversión ONNX validada de wesleymatosdev/Unlimited-SVG-ONNX y aplica cuantización weight-only a 8 bits mediante la herramienta modelsuite-onnx.

El encoder se cuantiza con el operador MatMulNBits (bloque de 128, simétrico), mientras que el decoder requiere una reescritura personalizada porque sus tensores de expertos se consumen dinámicamente a través de Gather. En esa reescritura, los expertos cuantizados se recogen primero y solo se desquantizan las filas del experto seleccionado, evitando materializar todos los expertos en coma flotante. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Conversión de imágenes raster a gráficos vectoriales SVG (image-to-SVG).
- Generación de trayectorias vectoriales a partir de una imagen de entrada mediante el par encoder-decoder.
- Inferencia local y en navegador mediante ONNX Runtime y onnxruntime-web con WebGPU.
- Ejecución con CPUExecutionProvider validada para carga de grafos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni visión general más allá de la vectorización.
- No se documentan capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Vectorización de logotipos en el navegador: el modelo puede convertir imágenes de logotipos en SVG editables dentro de una aplicación web usando onnxruntime-web y WebGPU, sin enviar la imagen a un servidor.
- Herramientas de diseño gráfico offline: integración en editores que necesitan generar vectores a partir de bocetos raster en local, aprovechando que el artefacto de 3,9 GB cabe en equipos con unos 16 GB de memoria de GPU.
- Procesamiento por lotes en estaciones de trabajo: uso del encoder y decoder ONNX con ONNX Runtime en CPU o GPU para convertir catálogos de imágenes a SVG en pipelines internos.
- Prototipado de aplicaciones de accesibilidad: conversión de diagramas e iconos raster a SVG escalable para interfaces que requieren gráficos redimensionables sin pérdida.
- Investigación en cuantización: el repositorio sirve como referencia para estudiar la cuantización weight-only de decoders MoE con expertos consumidos vía Gather y comparar fidelidad numérica frente al export fp32/fp16.
- Automatización de assets web: generación de SVG a partir de capturas o mockups para reducir peso de recursos en sitios web, validando previamente la calidad de salida en la aplicación concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta validaciones de humo: similitud coseno del encoder de aproximadamente 0,99785 y del decoder de aproximadamente 0,99741 frente a la referencia, y coincidencia del token top-1 del decoder en la validación de humo. No se ha ejecutado ninguna evaluación de calidad visual image-to-SVG extremo a extremo.

## Requisitos de hardware

- VRAM estimada: el autor indica que la variante INT8 está orientada a máquinas con alrededor de 16 GB de memoria total direccionable por GPU; el almacenamiento de pesos es de unos 3,9 GB, pero la memoria en ejecución es mayor por activaciones, KV cache, tensores de imagen de entrada, filas de expertos desquantizadas temporalmente y buffers del execution provider.
- GPU recomendadas: no se especifican modelos concretos; se menciona compatibilidad con WebGPU en navegador y con CPUExecutionProvider para carga de grafos.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo concretas; el requisito declarado es de aproximadamente 16 GB de memoria GPU-addressable, lo que excluye muchas GPUs de gama media.
- Opciones de despliegue: ONNX Runtime, onnxruntime-web con WebGPU; el encoder requiere una versión reciente de ONNX Runtime/onnxruntime-web que soporte el operador MatMulNBits en el execution provider objetivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melser/Unlimited-SVG-ONNX-INT8 | no disponible | no disponible | ONNX INT8 (~3,9 GB) | MIT | Hugging Face |
| baidu/Unlimited-SVG | no disponible | no disponible | pesos originales | MIT | Hugging Face |
| wesleymatosdev/Unlimited-SVG-ONNX | no disponible | no disponible | ONNX fp32/fp16 (~7,5 GB) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las validaciones de similitud coseno reportadas para la versión INT8.

## Limitaciones y advertencias

- No se ha ejecutado ninguna evaluación de calidad visual image-to-SVG extremo a extremo; la calidad de salida debe validarse en la aplicación antes de usarla en producción.
- La cuantización INT8 introduce una pérdida de fidelidad numérica respecto al export fp32/fp16 (similitud coseno en torno a 0,997 en validaciones de humo), cuyo impacto visual no está cuantificado.
- Los archivos de datos externos (.onnx.data) deben permanecer junto a sus .onnx correspondientes con el mismo nombre; de lo contrario, los grafos no cargarán.
- El encoder depende del operador MatMulNBits, que requiere una versión reciente de ONNX Runtime/onnxruntime-web y soporte en el execution provider objetivo.
- El consumo de memoria en ejecución supera ampliamente el tamaño de los pesos; no es apto para equipos con menos de aproximadamente 16 GB de memoria GPU-addressable.
- No se incluyen archivos de integración del tokenizer ni de la aplicación; hay que consultar el repositorio de conversión original y unlimited-svg-web.
- El modelo está orientado a experimentos de inferencia local/en navegador; no se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por tratarse de una tarea image-to-SVG.
- La licencia MIT permite uso comercial, pero se recomienda conservar los avisos de copyright de Baidu y de los autores de la conversión y del tooling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melser/Unlimited-SVG-ONNX-INT8
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Conversión ONNX de referencia: https://huggingface.co/wesleymatosdev/Unlimited-SVG-ONNX
- Herramienta de cuantización: https://github.com/nglmercer/modelsuite-onnx
- Aplicación web de referencia: https://github.com/wesleymatosdev/unlimited-svg-web
