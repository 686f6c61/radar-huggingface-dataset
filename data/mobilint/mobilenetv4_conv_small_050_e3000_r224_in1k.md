# mobilint/mobilenetv4_conv_small_050_e3000_r224_in1k

## Resumen

`mobilint/mobilenetv4_conv_small_050_e3000_r224_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura MobileNetV4 (variante convolucional "small", factor de ancho 0.5), redistribuido por Mobilint en formato MXQv7 para su plataforma de aceleracion ARIES-RB. El checkpoint original procede del repositorio `timm` de Hugging Face, donde fue entrenado sobre ImageNet-1k durante 3000 epocas con resolucion de entrada de 224x224.

Se trata de un modelo muy compacto (2,84 MB en disco) disenado para inferencia de baja latencia en dispositivos con recursos limitados. Su relevancia radica en que Mobilint publica una version compilada y verificada del checkpoint, con resultados de exactitud medidos sobre las 50.000 imagenes de validacion de ImageNet y modos de ejecucion definidos (`single`, `multi`, `global4`, `global8`), lo que facilita su despliegue en hardware de borde sin necesidad de recompilar desde PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 convolucional (variante small, factor de ancho 0.5) |
| Parametros totales | no disponible (el checkpoint MXQ ocupa 2.837.864 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | no disponible; el artefacto publicado esta en formato MXQv7 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (artefacto compilado para ARIES-RB); checkpoint original en timm/PyTorch |

## Arquitectura y entrenamiento

MobileNetV4 es una familia de redes neuronales convolucionales disenada para eficiencia en dispositivos moviles y de borde. La variante `conv_small` emplea bloques convolucionales optimizados (incluyendo Universal Inverted Bottleneck y operaciones tipo Mobile MQA en las variantes mayores) con un factor de ancho de 0.5, lo que reduce drasticamente el numero de canales y el coste computacional. La resolucion de entrada es de 224x224 pixeles.

El entrenamiento se realizo sobre ImageNet-1k durante 3000 epocas (`e3000`), segun la nomenclatura del checkpoint original de `timm`. No se dispone de informacion sobre composicion exacta del dataset, tecnicas de aumento de datos, regularizacion o si se aplicaron fases de destilacion o ajuste fino adicional. Mobilint publica el modelo compilado en MXQv7 con cuatro modos de ejecucion soportados (`single`, `multi`, `global4`, `global8`) y una verificacion de release (version 1.5.1, run `20261205T111608Z-7886c336`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Inferencia de baja latencia orientada a hardware de borde (plataforma ARIES-RB de Mobilint).
- Ejecucion en cuatro modos de compilacion: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, codigo, matematicas ni razonamiento conversacional.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni video.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo ocupa menos de 3 MB en formato MXQv7 y esta compilado para ARIES-RB, por lo que puede ejecutarse en camaras inteligentes, sensores industriales o dispositivos IoT con memoria muy limitada.
- Filtrado previo en pipelines de vision: al ser un modelo de 0.5 de ancho, es adecuado como primera etapa de clasificacion rapida para descartar imagenes irrelevantes antes de pasar a modelos mas pesados.
- Monitorizacion industrial: clasificacion de piezas o defectos visuales en lineas de produccion donde la latencia y el consumo energetico son criticos.
- Clasificacion de contenido en aplicaciones moviles: categorizacion de fotos en galerias o apps de camara sin enviar datos a la nube.
- Prototipado de sistemas de vision: punto de partida rapido para validar pipelines de clasificacion antes de escalar a arquitecturas mayores.
- Inferencia en entornos con restricciones de privacidad: al ejecutarse localmente en hardware ARIES-RB, evita el envio de imagenes a servidores externos.
- Benchmarking de hardware: el modelo sirve como referencia reproducible (top-1 de 0,64496 sobre ImageNet val) para comparar el rendimiento de la plataforma ARIES-RB frente a otras alternativas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dataset | ImageNet (validacion, 50.000 muestras) |
| Top-1 accuracy | 0,64496 |
| Protocolo | imagenet/imagenet-top1@1 |
| Release check | 1.5.1, run `20261205T111608Z-7886c336` |
| Toolchain | `2ce0bc8a4676` |
| Retention top-1 | 98,018 % |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto MXQv7 ocupa 2.837.864 bytes (aproximadamente 2,7 MiB), por lo que el requisito de memoria es minimo.
- GPU recomendadas: el modelo esta compilado para la plataforma ARIES-RB de Mobilint; no se especifican GPU comerciales compatibles.
- Cabe en GPU consumer: no disponible; al tratarse de un formato MXQv7 propietario, la ejecucion en GPU consumer requeriria reconvertir al checkpoint original de timm.
- Opciones de despliegue: runtime de Mobilint para ARIES-RB; para el checkpoint original de timm, seria desplegable via PyTorch o exportacion a ONNX (el tag `onnx` aparece en los metadatos del repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilenetv4_conv_small_050 (este) | no disponible (2,84 MB en MXQ) | 224x224 | 0,64496 | Apache-2.0 | Hugging Face (mobilint), timm |
| MobileNetV4 conv_small (timm original) | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |
| Otras variantes MobileNetV4 | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face (timm) |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas (por ejemplo, EfficientNet-Lite o MobileNetV3); se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo realiza clasificacion de imagenes en las 1000 clases de ImageNet-1k; no es un modelo de lenguaje ni multimodal generativo.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento (ImageNet-1k tiene sesgos conocidos de representacion y etiquetado).
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- El artefacto publicado esta en formato MXQv7, propietario de Mobilint, lo que limita su portabilidad a otras plataformas sin reconversion.
- La licencia Apache-2.0 permite uso comercial, pero el aviso del autor indica que la licencia del codigo de timm (Apache-2.0) sigue siendo aplicable y que la publicacion no otorga derechos adicionales.
- No se registraron terminos de dataset en el onboarding; el entrenamiento se realizo sobre ImageNet-1k, cuyos terminos de uso deben verificarse por separado.
- No hay informacion sobre latencia, throughput ni comportamiento en produccion bajo cargas concurrentes.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/mobilenetv4_conv_small_050_e3000_r224_in1k
- Checkpoint original en timm: https://huggingface.co/timm/mobilenetv4_conv_small_050.e3000_r224_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/mobilenetv4_conv_small_050_e3000_r224_in1k
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
