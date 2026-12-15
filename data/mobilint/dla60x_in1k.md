# mobilint/dla60x_in1k

## Resumen
`dla60x_in1k` es una red neuronal convolucional de la familia DLA (Deep Layer Aggregation) originalmente publicada en la libreria `timm` (PyTorch Image Models) y redistribuida por Mobilint en formato ONNX/MXQ para su compilacion en el runtime `aries-rb`. El modelo esta entrenado sobre ImageNet-1k y realiza clasificacion de imagenes en 1.000 clases, con una precision top-1 de 0,78116 medida sobre las 50.000 imagenes de validacion.

La publicacion de Mobilint no es un modelo nuevo, sino un artefacto de despliegue: el checkpoint original de `timm/dla60x.in1k` convertido al formato propietario MXQv7 (58.168.196 bytes, aproximadamente 58 MB) y validado con su toolchain de release check 1.5.1. Su relevancia practica esta en que ofrece un modelo de vision compacto y con licencia permisiva (BSD-3-Clause) listo para compilar y ejecutar en el runtime de Mobilint con modos de ejecucion single, multi, global4 y global8.

No se trata de un modelo generativo ni multimodal: es un clasificador de imagenes puro, sin capacidades de texto, codigo, tool calling ni razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DLA (Deep Layer Aggregation), red neuronal convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato MXQv7 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause (checkpoint); el codigo de timm es Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX compilado para el runtime `aries-rb`); SHA-256 `7df70f9ffa6afa8d85b48ac5c6c74e8ab55ca35cf591ecbb52c8090d16bbd08d` |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura DLA (Deep Layer Aggregation), una familia de CNN disenada para agregar informacion de forma jerarquica entre capas, combinando conexiones de agregacion en arbol y en profundidad. La variante `dla60x` corresponde a una configuracion ancha de la familia. No se dispone de detalles del numero de capas, canales ni parametros totales en la informacion proporcionada.

El entrenamiento se realizo sobre ImageNet-1k, segun declara la model card original de `timm`. No se especifican el numero de tokens (imagenes) de entrenamiento, la composicion exacta del dataset, el uso de tecnicas de data augmentation, regularizacion o ajuste fino, ni si hubo tecnicas de destilacion. La redistribucion de Mobilint anade una capa de compilacion al runtime `aries-rb` con modos de ejecucion `single`, `multi`, `global4` y `global8`, y una verificacion de retencion de precision (retention_percent de 99,83 % en top-1 respecto al modelo de referencia).

## Capacidades
- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre imagenes individuales o por lotes, segun el modo de ejecucion configurado (`single`, `multi`, `global4`, `global8`).
- Salida de probabilidades por clase (top-1 y top-k), adecuada para pipelines de vision por computador.
- No soporta generacion de texto, codigo, matematicas ni razonamiento.
- No soporta tool calling, function calling ni agentes.
- No dispone de capacidades multilingues ni de procesamiento de lenguaje.
- No dispone de vision multimodal, audio, thinking mode ni capacidades especiales mas alla de la clasificacion de imagenes.

## Casos de uso
- Moderacion de contenido visual: el modelo puede clasificar imagenes entrantes en un servicio de publicacion de contenido y filtrar categorias sensibles usando la salida top-k del clasificador, con un coste de inferencia bajo gracias a su tamano reducido (58 MB en disco).
- Etiquetado automatico de catalogos de producto: en un e-commerce, el modelo asigna categorias ImageNet a las imagenes subidas por vendedores para prellenar metadatos, aprovechando su precision top-1 de 0,78116.
- Filtrado previo en pipelines de vision: como etapa de pre-clasificacion barata antes de modelos mas grandes (deteccion, segmentacion o VLM), descartando imagenes irrelevantes o agrupandolas por clase.
- Clasificacion en dispositivos edge con el runtime de Mobilint: el artefacto MXQv7 esta compilado para `aries-rb`, por lo que puede desplegarse en hardware compatible con ese runtime sin conversion adicional.
- Organizacion automatica de bibliotecas de imagenes: clasificar lotes de fotos para agruparlas por contenido y facilitar busquedas o archivado.
- Validacion de calidad de datasets: ejecutar el modelo sobre un conjunto etiquetado para detectar imagenes mal etiquetadas o fuera de distribucion comparando la prediccion con la etiqueta de referencia.
- Benchmark de runtime: usar el modelo como referencia de precision y latencia al evaluar compilaciones o configuraciones del toolchain de Mobilint, dado que la model card documenta el protocolo de evaluacion y los hashes de datos.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Muestras | Protocolo |
|---|---|---|---|---|
| ImageNet (validacion) | Top-1 accuracy | 0,78116 | 50.000 | `imagenet/imagenet-top1@1`, `imagenet/val/all-50000` |
| ImageNet (validacion) | Retention top-1 | 99,83 % | 50.000 | Respecto al modelo de referencia |

Los resultados provienen del release check 1.5.1 de Mobilint, run `20261205T111608Z-aed12dcc`, toolchain `2ce0bc8a4676`. No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto ocupa 58.168.196 bytes (aproximadamente 58 MB) en formato MXQv7, por lo que el modelo es muy ligero y cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: no se especifican en la informacion proporcionada; el modelo esta compilado para el runtime `aries-rb` de Mobilint, por lo que el hardware objetivo depende de la compatibilidad de dicho runtime.
- Cabe en GPU consumer: si, dado el tamano del artefacto (58 MB), es compatible con tarjetas de gama baja y media con varios GB de VRAM.
- Opciones de despliegue: runtime `aries-rb` de Mobilint con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion de imagenes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dla60x_in1k (Mobilint) | DLA (CNN) | no disponible | no aplica | 0,78116 | BSD-3-Clause (checkpoint) / Apache-2.0 (codigo timm) | Hugging Face, formato MXQv7 |
| dla60x.in1k (timm) | DLA (CNN) | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause (checkpoint) | Hugging Face, pesos PyTorch |
| Otras variantes DLA de timm (dla34, dla46, dla102, dla169) | DLA (CNN) | no disponible | no aplica | no disponible en esta ficha | BSD-3-Clause (checkpoint) | Hugging Face, pesos PyTorch |
| Otras CNN de timm (ResNet, EfficientNet) | CNN | no disponible | no aplica | no disponible en esta ficha | variable segun checkpoint | Hugging Face |

La comparativa se limita a la familia DLA de `timm` porque no se han proporcionado datos de benchmarks de modelos alternativos en la informacion disponible. La diferencia clave de esta publicacion frente al checkpoint original es el formato MXQv7 y la integracion con el runtime `aries-rb`.

## Limitaciones y advertencias
- Es un clasificador de imagenes cerrado a las 1.000 clases de ImageNet-1k; no puede clasificar categorias fuera de ese conjunto ni generar texto o descripciones.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion o con clases ambiguas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado sobre ImageNet-1k hereda los sesgos de ese dataset (representacion desigual de clases y contextos geograficos).
- Limitaciones de contexto o idioma: no aplica, al no procesar texto.
- Restricciones de licencia: el checkpoint declara BSD-3-Clause, mientras que el codigo de `timm` es Apache-2.0. La model card advierte de que la publicacion no otorga derechos adicionales y que la licencia upstream sigue siendo aplicable. No se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene verificar antes de un uso comercial.
- Caveat de produccion: el artefacto esta compilado para el runtime `aries-rb` de Mobilint; no es un checkpoint PyTorch estandar y no puede cargarse directamente con `torchvision` o `timm` sin el toolchain correspondiente.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La fecha de creacion del repositorio (2026-12-15) es posterior a la fecha de la consulta habitual; conviene verificar la vigencia del artefacto y del toolchain referenciado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mobilint/dla60x_in1k
- Checkpoint original en timm: https://huggingface.co/timm/dla60x.in1k/blob/036c10f08ddaa7c6c8fec94128f6d64ee4d42e04/README.md
- Repositorio de timm: https://github.com/huggingface/pytorch-image-models
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en el archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/dla60x_in1k
