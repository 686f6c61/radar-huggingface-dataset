# mobilint/focalnet_base_srf_ms_in1k

## Resumen

`mobilint/focalnet_base_srf_ms_in1k` es un checkpoint de clasificacion de imagenes publicado por Mobilint a partir del modelo `focalnet_base_srf.ms_in1k` de la libreria timm (Hugging Face pytorch-image-models). Se trata de un FocalNet (Focal Modulation Network) de tamano base entrenado sobre ImageNet-1k, empaquetado en formato ONNX/MXQ para su ejecucion en el runtime propietario de Mobilint (target `aries-rb`). No es un modelo generativo ni un modelo de lenguaje: su tarea es asignar una de las 1000 clases de ImageNet a una imagen de entrada.

El modelo resuelve el problema de clasificacion de imagenes de proposito general con un coste computacional moderado, sirviendo como backbone o clasificador listo para produccion en pipelines de vision. Su relevancia radica en que Mobilint distribuye una version compilada y verificada (release check 1.5.1) con metricas reproducibles: 0,83708 de top-1 accuracy sobre las 50.000 imagenes de validacion de ImageNet, con una retencion del 99,88 % respecto al modelo original. El repositorio ocupa aproximadamente 0,1 GB y el fichero MXQ pesa 100.635.424 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (Focal Modulation Network), tamano base, variante SRF (sparse focal modulation) |
| Parametros totales | no disponible (la model card no indica el recuento; por la variante timm base se estima del orden de decenas de millones, dato no confirmado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible; se distribuye en formato MXQv7 con modos de ejecucion `single`, `multi`, `global4`, `global8` |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | MIT segun la model card del checkpoint; el codigo de timm es Apache-2.0 |
| Formato de pesos | ONNX / MXQv7 (runtime Mobilint); SHA-256 `8c71be36a56c2d6c223f3733087900fc41dd5e7859efcf23e05267f0c3699bfd` |

## Arquitectura y entrenamiento

FocalNet es una red neuronal convolucional/transformer hibride que sustituye la self-attention clasica por "modulacion focal": un mecanismo de agregacion de contexto local y global mediante kernels de modulacion aprendidos. La variante `srf` corresponde a sparse focal modulation, una version con modulacion dispersa que reduce el coste computacional respecto a la modulacion densa. El checkpoint procede de la coleccion timm de Ross Wightman y se entreno sobre ImageNet-1k (1000 clases, aproximadamente 1,28 millones de imagenes de entrenamiento). No se dispone de detalles sobre el numero exacto de epocas, recetas de aumento de datos ni uso de tecnicas como destilacion o regularizacion especifica.

La publicacion de Mobilint no reentrena el modelo: toma el checkpoint de timm, lo compila al formato MXQv7 para su runtime `aries-rb` y verifica que la accuracy se mantiene. El informe de release check 1.5.1 (run `20261205T111608Z-237dbe8e`, toolchain `2ce0bc8a4676`) reporta una retencion de top-1 del 99,88 % frente al modelo de referencia, lo que indica que la compilacion introduce una perdida minima de precision.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k (top-1 accuracy 0,83708 sobre el conjunto de validacion completo).
- Extraccion de caracteristicas visuales como backbone para tareas downstream (deteccion, segmentacion, retrieval), aunque la model card no documenta interfaces para ello.
- Ejecucion en runtime Mobilint (`aries-rb`) con cuatro modos de compilacion: `single`, `multi`, `global4` y `global8`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision por computador.
- No dispone de modo de pensamiento, vision-language, audio ni ninguna capacidad multimodal mas alla de la clasificacion de imagen.

## Casos de uso

- Moderacion de contenido visual: clasificar imagenes subidas por usuarios en categorias de ImageNet para filtrar contenido no deseado antes de su publicacion; el modelo ofrece 1000 clases y una accuracy de referencia del 83,7 % en top-1.
- Etiquetado automatico de activos digitales: generar metadatos de categoria para bibliotecas de imagenes en un pipeline batch, aprovechando el formato compilado para despliegue en el hardware de Mobilint.
- Control de calidad en linea de produccion: inspeccion visual de piezas y productos clasificandolos en categorias conocidas, con la ventaja de un modelo ligero (100 MB) apto para inferencia en el borde.
- Clasificacion de imagenes medicas o cientificas como punto de partida: usar el modelo como extractor de caracteristicas con fine-tuning posterior sobre un dataset especifico del dominio.
- Sistemas de recuperacion visual: emplear las representaciones internas del backbone FocalNet para indexar imagenes y realizar busqueda por similitud.
- Clasificacion en dispositivos con recursos limitados: el checkpoint de 0,1 GB y los modos `global4`/`global8` permiten ajustar el compromiso entre latencia y precision en el runtime `aries-rb`.
- Benchmarking de hardware: comparar el rendimiento del runtime Mobilint frente a ONNX Runtime o PyTorch usando la accuracy de referencia (0,83708) como control de calidad.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Conjunto |
|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,83708 | 50.000 imagenes de validacion |
| ImageNet-1k | Retencion top-1 vs. modelo original | 99,8759 % | 50.000 imagenes de validacion |

No se han publicado resultados de benchmarks adicionales (top-5, throughput, latencia) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero MXQ ocupa 100.635.424 bytes (aproximadamente 96 MiB), por lo que la huella de memoria es del orden de cientos de MiB incluyendo activaciones.
- GPU recomendadas: el modelo esta compilado para el target `aries-rb` de Mobilint; no se documentan GPU de proposito general (A100, H100, RTX 4090) en la model card.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: runtime Mobilint (`aries-rb`) con modos `single`, `multi`, `global4` y `global8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de clasificacion de imagen).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/focalnet_base_srf_ms_in1k | no disponible | imagen (ImageNet-1k) | top-1 0,83708 | MIT (checkpoint) / Apache-2.0 (codigo timm) | Hugging Face, formato MXQv7 |
| timm/focalnet_base_srf.ms_in1k | no disponible | imagen (ImageNet-1k) | no disponible en la informacion | MIT (checkpoint) | Hugging Face, pesos PyTorch |
| Otras variantes FocalNet de timm (tiny, large) | no disponible | imagen (ImageNet-1k) | no disponible en la informacion | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa mas alla de la accuracy reportada para este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de etiquetado y de representacion de dicho dataset; no se documenta ningun analisis de sesgo.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en imagenes fuera de distribucion o de clases no representadas en ImageNet.
- Limitaciones de contexto o idioma: solo clasifica imagenes en las 1000 clases de ImageNet-1k; no admite texto ni otras modalidades, y las etiquetas estan en ingles.
- Restricciones de licencia: la model card declara MIT para el checkpoint, pero el codigo de timm es Apache-2.0; la publicacion de Mobilint no concede derechos adicionales y la licencia upstream sigue siendo aplicable. No se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding.
- Caveat para produccion: el modelo depende del runtime propietario `aries-rb` de Mobilint y del formato MXQv7; no es directamente portable a ONNX Runtime, PyTorch o TensorRT sin conversion. Ademas, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion nula y ausencia de validacion por parte de la comunidad.
- No se documenta el recuento de parametros ni la arquitectura exacta de la variante `base_srf`, lo que dificulta estimar requisitos de computo con precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/focalnet_base_srf_ms_in1k
- Modelo original en timm: https://huggingface.co/timm/focalnet_base_srf.ms_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Carpeta de archivo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/focalnet_base_srf_ms_in1k
- Licencia de timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
