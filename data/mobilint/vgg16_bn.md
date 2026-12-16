# mobilint/VGG16_BN

## Resumen

VGG16_BN es una version cuantizada y empaquetada en formato MXQ del clasico modelo VGG-16 con Batch Normalization, originalmente entrenado sobre ImageNet-1K y disponible en la libreria `timm` como `vgg16_bn.tv_in1k`. Lo publica la empresa coreana Mobilint, especializada en aceleradores de inferencia (NPU), y esta pensado para ejecutarse sobre su hardware Aries-RB mediante su toolchain propietario.

No se trata de un modelo generativo ni de un transformer: es una red convolucional de 16 capas de peso con normalizacion por lotes, orientada exclusivamente a clasificacion de imagenes en 1000 clases de ImageNet. Su relevancia es practica: sirve como referencia de exactitud y como artefacto listo para desplegar en el acelerador de Mobilint, con una retencion de precision del 99,92 % respecto al modelo original tras la cuantizacion.

El repositorio ocupa 2,1 GB e incluye los pesos en formato ONNX y el binario MXQ compilado para el chip. La licencia es BSD-3-Clause, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN VGG-16 con Batch Normalization (13 capas convolucionales + 3 capas fully connected) |
| Parametros totales | Aproximadamente 138,4 millones (VGG-16 con BN de torchvision/timm) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagen, entrada 224x224 RGB) |
| Tipos de cuantizacion | Variante `c0923-asym-gptaq` (cuantizacion asimetrica, esquema GPTAQ) en formato MXQv7 |
| Idiomas soportados | No disponible (modelo de vision, sin componente textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX y MXQv7 (binario propietario para NPU Aries-RB) |

## Arquitectura y entrenamiento

VGG16_BN sigue la arquitectura VGG-16 descrita en Simonyan y Zisserman (2014), con cinco bloques de convoluciones 3x3 separados por max-pooling y tres capas densas finales (4096, 4096, 1000). La variante con Batch Normalization incorpora capas de normalizacion por lotes tras cada convolucion, lo que acelera la convergencia y mejora la estabilidad del entrenamiento respecto a la VGG-16 original.

El modelo base `timm/vgg16_bn.tv_in1k` fue entrenado sobre ImageNet-1K (1,28 millones de imagenes de entrenamiento, 1000 clases) siguiendo la receta estandar de `timm`/torchvision. Mobilint no ha realizado un reentrenamiento: ha tomado los pesos preentrenados, los ha cuantizado de forma asimetrica y los ha compilado para su NPU Aries-RB, generando el artefacto MXQv7. La evaluacion de release (release 1.5.1, run `20261205T091501Z-379c9a68`) reporta una top-1 accuracy de 0,7332 sobre las 50.000 imagenes de validacion de ImageNet, lo que supone retener el 99,92 % de la precision del modelo flotante original. El binario MXQ ocupa 138.949.286 bytes (unos 132,5 MiB).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1K.
- Extraccion de caracteristicas visuales intermedias (utilizable como backbone congelado para transfer learning).
- Inferencia sobre NPU Aries-RB en cuatro modos de nucleo: `single`, `multi`, `global4` y `global8`.
- Ejecucion mediante el toolchain de Mobilint (libreria `mobilint`), no mediante frameworks genericos de LLM.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de entrada multimodal mas alla de imagen RGB.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware edge de Mobilint: el modelo se despliega directamente en el NPU Aries-RB usando el binario MXQ, con latencia baja y sin necesidad de GPU, adecuado para camaras inteligentes o dispositivos IoT.
- Control de calidad industrial: clasificar piezas o productos en linea de montaje en 1000 categorias o, tras fine-tuning de la cabeza, en categorias especificas de defectos, aprovechando la arquitectura convolucional como extractor de caracteristicas.
- Filtrado y moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias predefinidas de ImageNet como primera capa de un pipeline de moderacion, con la ventaja de la licencia BSD-3-Clause para uso comercial.
- Backbone congelado para transfer learning: extraer caracteristicas de la penultima capa densa (4096 dimensiones) y entrenar un clasificador ligero encima para dominios especificos (medicina, satelite, retail) cuando no se dispone de GPU para entrenar modelos mayores.
- Benchmarking de cuantizacion en NPU: servir como referencia reproducible para validar el toolchain de Mobilint (release check 1.5.1) y comparar la retencion de precision entre modos `single`, `multi`, `global4` y `global8`.
- Clasificacion en entornos sin conectividad: al ser un modelo autocontenido de 132,5 MiB en MXQ, puede desplegarse en dispositivos remotos de agricultura, vigilancia o logistica sin acceso a la nube.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Top-1 accuracy | 0,7332 | ImageNet-1K validacion (50.000 muestras) |
| Retencion de top-1 respecto al modelo flotante | 99,92 % | ImageNet-1K validacion |
| Tamano del binario MXQ | 138.949.286 bytes (~132,5 MiB) | — |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- Inferencia nativa sobre NPU Mobilint Aries-RB mediante el binario MXQv7 y la libreria `mobilint`.
- El repositorio incluye tambien pesos ONNX, por lo que puede ejecutarse en CPU o GPU con ONNX Runtime, aunque no se documentan requisitos especificos para ese camino.
- VRAM/RAM estimada para la variante ONNX en precision completa: aproximadamente 550 MB para pesos en fp32 mas activaciones; la variante MXQ cuantizada ocupa unos 132,5 MiB.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo; al ser un modelo de vision de 138 M de parametros, en fp32 cabria en cualquier GPU con 2 GB o mas, y en cuantizacion int8 en menos de 200 MB.
- Opciones de despliegue: toolchain de Mobilint (ruta soportada), ONNX Runtime (ruta no documentada por el autor), no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato |
|---|---|---|---|---|---|
| VGG16_BN (este) | ~138 M | 224x224 | 0,7332 (cuantizado) | BSD-3-Clause | MXQv7, ONNX |
| VGG-16 (sin BN, torchvision) | ~138 M | 224x224 | ~0,716 | BSD-3-Clause | PyTorch |
| ResNet-50 | ~25,6 M | 224x224 | ~0,761 | BSD-3-Clause | PyTorch, ONNX |
| EfficientNet-B0 | ~5,3 M | 224x224 | ~0,774 | Apache-2.0 | PyTorch, ONNX |

VGG16_BN ofrece menos precision que ResNet-50 o EfficientNet-B0 con muchas mas parametros; su interes no es la eficiencia sino la disponibilidad de un artefacto compilado y cuantizado para el NPU de Mobilint. No se dispone de comparativas publicadas por el autor con otros modelos en el mismo hardware.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto ni responde a instrucciones.
- La precision top-1 de 0,7332 sobre ImageNet es modesta frente a arquitecturas modernas; no es adecuado para tareas que exijan alta exactitud sin fine-tuning.
- La variante MXQ esta ligada al hardware Aries-RB y al toolchain de Mobilint; fuera de ese ecosistema solo es utilizable la exportacion ONNX.
- No se documenta el proceso de cuantizacion (calibracion, rango dinamico) ni el impacto por clase, solo la retencion global.
- Riesgo de sesgo heredado del dataset ImageNet-1K: desequilibrios de representacion por clase y geografia.
- La licencia BSD-3-Clause permite uso comercial, pero conviene verificar los terminos del toolchain y del hardware de Mobilint por separado.
- Repositorio con 5 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido, soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/VGG16_BN
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/VGG16_BN_IMAGENET1K_V1
- Modelo base en timm: `timm/vgg16_bn.tv_in1k`
- Codigo fuente original de VGG en torchvision: https://github.com/pytorch/vision
