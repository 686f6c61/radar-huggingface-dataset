# mobilint/gernet_s_idstcv_in1k

## Resumen

`gernet_s_idstcv_in1k` es un modelo de clasificacion de imagenes publicado por mobilint, derivado del checkpoint `gernet_s.idstcv_in1k` de la libreria timm (huggingface/pytorch-image-models). Pertenece a la familia GeResNet-S (arquitectura CNN con bloques residuales y mecanismo de agregacion selectiva de caracteristicas), una red convolucional ligera entrenada sobre ImageNet-1k y orientada a inferencia de bajo coste.

El modelo se distribuye en formato MXQv7 (formato propietario de mobilint para su runtime y aceleradores, con soporte para los modos de ejecucion `single`, `multi`, `global4` y `global8`) y esta pensado para despliegue en dispositivos de borde o aceleradores dedicados, no como modelo generativo. Su relevancia practica es acotada: es una pieza de clasificacion de imagenes de 1000 clases, con un peso de fichero de unos 9,7 MB, lo que lo hace apto para tareas de vision de baja latencia y recursos muy limitados.

No es un modelo de lenguaje ni multimodelo generativo: no genera texto, no soporta tool calling ni razonamiento multi-paso. Su utilidad se limita a clasificacion de imagen a 1000 clases de ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (familia GeResNet-S, bloques residuales con agregacion selectiva de caracteristicas) |
| Parametros totales | no disponible (peso MXQv7 de 9.694.590 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (9.694.590 bytes; SHA-256 `0ce15e0728f9c3b277cd9e04da85c0dff46cbdf9591afe6fbd07dd1767a9f37d`) |

## Arquitectura y entrenamiento

GeResNet-S es una red convolucional de la familia ResNet con un mecanismo de agregacion selectiva de caracteristicas (GeM-like / selectiva) que reduce el coste computacional frente a variantes ResNet clasicas manteniendo precision competitiva en tareas de clasificacion. El checkpoint original proviene de timm (`gernet_s.idstcv_in1k`), entrenado sobre ImageNet-1k (1000 clases) con el recipe estandar de timm para esta familia.

El modelo publicado por mobilint es una reempaquetado del checkpoint de timm en formato MXQv7 para su runtime, con compilacion de inferencia en modo `all` y verificacion de release 1.5.1 (run `20261205T111608Z-e1b26e41`, toolchain `2ce0bc8a4676`). No se documentan detalles adicionales de datos de entrenamiento, aumentos, regimen de optimizacion ni tecnicas de regularizacion en la informacion disponible.

## Capacidades

- Clasificacion de imagenes en 1000 clases de ImageNet-1k.
- Inferencia en cuatro modos de ejecucion declarados: `single`, `multi`, `global4` y `global8` (seleccion de esquema de compilacion/paralelismo del runtime de mobilint).
- No soporta generacion de texto, codigo, matematicas ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en dispositivos de borde: el modelo, con un peso de ~9,7 MB en MXQv7, puede ejecutarse en aceleradores de mobilint o en CPU/GPU de baja potencia para etiquetar imagenes en 1000 clases de ImageNet con latencia baja.
- Filtrado y moderacion preliminar de contenido visual: usar la clasificacion top-1/top-k para descartar o enrutar imagenes antes de un modelo mayor, aprovechando el bajo coste de inferencia.
- Preetiquetado en pipelines de datos: generar etiquetas iniciales sobre grandes volumenes de imagenes para entrenamiento semi-supervisado o curacion de datasets, dado el reducido tamano del modelo.
- Clasificacion embebida en camaras o sensores: integracion en dispositivos con recursos limitados donde no cabe un modelo de vision de mayor tamano.
- Benchmark de runtime y toolchain: el propio modelo se publica como verificacion de release del toolchain de mobilint (release 1.5.1), por lo que sirve como caso de prueba de compilacion y ejecucion en los modos `single`/`multi`/`global4`/`global8`.
- Clasificacion de imagenes en servidores sin GPU dedicada: al ser una CNN pequena, puede ejecutarse en CPU con throughput razonable para cargas por lotes no criticas en latencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| Top-1 accuracy | 0,76584 | ImageNet (val) | 50.000 |
| Retencion top-1 respecto al checkpoint original | 99,589 % | ImageNet (val) | 50.000 |

Los datos provienen del release check 1.5.1 (run `20261205T111608Z-e1b26e41`, toolchain `2ce0bc8a4676`) sobre el conjunto de validacion completo de ImageNet (50.000 muestras), protocolo `imagenet/imagenet-top1@1`. No se han publicado en la informacion disponible resultados de otros benchmarks (top-5, throughput, latencia) ni comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el peso del fichero es de ~9,7 MB en MXQv7, por lo que el consumo de memoria es muy reducido (del orden de decenas de MB incluyendo activaciones, aunque no se documenta).
- GPU recomendadas: no disponible. El modelo esta empaquetado para el runtime de mobilint (tag `aries-rb`), por lo que el despliegue previsto es sobre aceleradores o runtime de mobilint, no sobre GPU de proposito general documentadas.
- Cabe en GPU consumer: previsiblemente si por tamano, pero no se documenta soporte ni rendimiento en GPUs consumer (RTX 4090, etc.).
- Opciones de despliegue: runtime de mobilint (formato MXQv7); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, el modelo es una CNN de clasificacion ImageNet de la familia GeResNet-S de timm; alternativas habituales de la misma familia y tamano serian otros checkpoints de timm (por ejemplo, variantes ResNet-18/34 o EfficientNet-B0), pero no se aportan numeros de comparacion en la informacion disponible.

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gernet_s_idstcv_in1k (mobilint) | no disponible (~9,7 MB en MXQv7) | no aplica | 0,76584 | Apache-2.0 | Hugging Face (mobilint) |
| Alternativas timm de tamano similar | no disponible | no aplica | no disponible | Apache-2.0 (code) | Hugging Face (timm) |

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes en 1000 clases de ImageNet; no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en clases ambiguas o fuera de distribucion (ImageNet-1k no cubre categorias abiertas).
- Sesgos conocidos: los derivados de ImageNet-1k (sesgos de representacion de clases, dominio y geografia) no se documentan en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y cumplimiento de la licencia; el codigo de timm es Apache-2.0 y el checkpoint declara apache-2.0. No se registraron terminos de dataset en el onboarding, lo que conviene verificar antes de uso comercial.
- El formato MXQv7 es propietario de mobilint; la portabilidad a otros runtimes no esta documentada.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que la evaluacion en produccion requiere medicion propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado/actualizado en 2026-12-15; se trata de una publicacion reciente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/gernet_s_idstcv_in1k
- Checkpoint upstream en timm: https://huggingface.co/timm/gernet_s.idstcv_in1k/blob/f07782a90ed90f4108204acbcd8cd0c156419b97/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mobilint/mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/gernet_s_idstcv_in1k
