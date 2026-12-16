# mobilint/Wide_ResNet101_2.tv2_in1k

## Resumen

`mobilint/Wide_ResNet101_2.tv2_in1k` es una version cuantizada y compilada del clasificador de imagenes Wide ResNet-101_2 (variante V2 de torchvision/timm, entrenada sobre ImageNet-1k) publicada por Mobilint para su runtime y aceleradores propietarios. No es un modelo de lenguaje: es un modelo de vision por computador para clasificacion de imagenes en 1.000 clases, distribuido en formato MXQv7 (el formato de pesos compilado de Mobilint) y no en safetensors ni GGUF.

El modelo deriva de `timm/wide_resnet101_2.tv2_in1k` y se publica como artefacto de despliegue: incluye un fichero MXQ de 129.371.247 bytes (unos 123 MiB) con SHA-256 verificado, junto a metadatos de evaluacion. La relevancia es acotada: solo es util si el objetivo es ejecutar inferencia sobre hardware o runtime de Mobilint (referenciado como `aries-rb`), no como checkpoint generico de PyTorch.

La evaluacion declarada por el autor sobre el conjunto de validacion de ImageNet (50.000 muestras) reporta una top-1 accuracy de 0,82434, con una retencion del 99,91 % respecto al modelo base, lo que indica una perdida de precision inferior al 0,1 % tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (Wide ResNet-101_2, variante torchvision V2) |
| Parametros totales | no disponible (el modelo base Wide ResNet-101_2 tiene del orden de 126,9 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto cuantizado en formato MXQv7; no se detalla el esquema numerico) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el repo incluye tambien ONNX segun los tags |
| Tamano del repositorio | 1,4 GB |
| Tamano del artefacto MXQ | 129.371.247 bytes (~123 MiB) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Resolucion de entrada | no disponible (el modelo base usa 224x224) |
| Numero de clases | 1.000 (ImageNet-1k) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional residual del tipo Wide ResNet, en concreto la variante 101_2: 101 capas con un factor de ensanchamiento de 2 en los canales de las convoluciones. El bloque basico es el residual bottleneck estandar de ResNet, con normalizacion por lotes y activaciones ReLU. El modelo procede de torchvision y se corresponde con la receta de entrenamiento "V2" de torchvision, que aplica mejoras de aumento de datos y regularizacion (entre ellas RandAugment, Mixup y CutMix en la receta original de torchvision) sobre ImageNet-1k.

La version publicada por Mobilint no es el checkpoint original, sino el resultado de un pipeline de cuantizacion y compilacion propietario que genera el fichero MXQv7. La model card no detalla el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste posteriores; unicamente documenta el resultado de la "release check" 1.5.1 (run `20261205T091501Z-482d361a`, toolchain `2ce0bc8a4676`) sobre 50.000 muestras de validacion de ImageNet, con top-1 de 0,82434 y una retencion del 99,91 % frente al modelo base. No se documenta el esquema de cuantizacion (por ejemplo, INT8 simetrico por canal) ni el metodo de calibracion.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en modo `single` (una imagen) y en modos por lotes (`multi`, `global4`, `global8`), orientados a procesar varias imagenes por pasada.
- Extraccion de caracteristicas potencialmente posible al ser una CNN, aunque no se documenta en la model card.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente discriminativo de vision.
- No dispone de modo de razonamiento ni etiquetas think; no hay componentes de vision-lenguaje.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores Mobilint: el artefacto MXQv7 esta compilado para el runtime `aries-rb` y los modos `single`/`multi`/`global4`/`global8`, por lo que se usaria directamente como endpoint de inferencia de clasificacion con 1.000 clases.
- Etiquetado automatico de datasets de imagen: con una top-1 de 0,82434 en ImageNet, el modelo sirve para pre-etiquetar grandes volumenes de imagenes antes de revision humana, reduciendo el coste de anotacion.
- Filtrado y moderacion de contenido por categoria: clasificacion rapida de imagenes entrantes en pipelines de subida para descartar o enrutar categorias concretas.
- Clasificacion en dispositivos de borde (edge): el artefacto ocupa unos 123 MiB, un tamano compatible con memoria limitada en SoC o aceleradores de bajo consumo, siempre que el runtime de Mobilint este disponible.
- Control de calidad industrial: inspeccion visual de piezas o productos clasificandolos en categorias predefinidas, aprovechando los modos por lotes para throughput.
- Base para fine-tuning o destilacion: al derivar de `timm/wide_resnet101_2.tv2_in1k` con licencia BSD-3-Clause, puede servir como punto de partida o referencia de precision para modelos propios, aunque el artefacto MXQ no es directamente reentrenable.
- Benchmarking de cuantizacion: util como caso de estudio de retencion de precision (99,91 %) tras cuantizar una CNN de ~127 M de parametros.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,82434 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T091501Z-482d361a` |
| Retencion top-1 vs. base | 99,9103 % | ImageNet val | Perdida inferior al 0,1 % tras cuantizacion |
| Top-5 accuracy | no disponible | no disponible | No reportada en la model card |
| Throughput / latencia | no disponible | no disponible | No reportados |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en otros datasets o tareas de deteccion/segmentacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa ~123 MiB, por lo que la huella de pesos es pequena, pero el consumo real depende del runtime y de los buffers de activacion, no documentados.
- GPU recomendadas: no disponibles; el modelo esta orientado a aceleradores y runtime de Mobilint (`aries-rb`), no a GPU genericas.
- Compatibilidad con GPU de consumo: no confirmada. El formato MXQv7 no es directamente ejecutable en CUDA sin el runtime de Mobilint; para GPU consumer habria que usar el modelo base `timm/wide_resnet101_2.tv2_in1k` en PyTorch/ONNX.
- Opciones de despliegue: runtime de Mobilint (`mobilint`, `aries-rb`) con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/Wide_ResNet101_2.tv2_in1k | no disponible (~127 M en el base) | no disponible (224x224 en el base) | 0,82434 (reportado) | BSD-3-Clause | MXQv7 + ONNX, runtime Mobilint |
| timm/wide_resnet101_2.tv2_in1k (base) | ~126,9 M (dato no confirmado en la info) | 224x224 | no disponible en la info | BSD-3-Clause | PyTorch / safetensors en timm |
| ResNet-50 (torchvision V2) | ~25,6 M (dato no confirmado en la info) | 224x224 | no disponible en la info | BSD-3-Clause | PyTorch / ONNX |
| ConvNeXt-Base (timm) | ~88,6 M (dato no confirmado en la info) | 224x224 | no disponible en la info | BSD-3-Clause | PyTorch / safetensors |

La comparativa cuantitativa con alternativas no puede completarse con rigor porque la informacion proporcionada solo incluye la metrica del modelo publicado; los datos de los modelos de referencia se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- El artefacto esta en formato MXQv7, propietario de Mobilint: sin el runtime `aries-rb` no es utilizable, lo que limita su portabilidad frente a un checkpoint PyTorch o ONNX estandar.
- La model card no documenta el esquema de cuantizacion ni el metodo de calibracion, por lo que no se puede evaluar el impacto en clases minoritarias o imagenes fuera de distribucion.
- Solo se reporta top-1 en ImageNet val; no hay datos de top-5, robustez a corrupciones, sesgo por clase ni rendimiento en dominios distintos de ImageNet.
- Al ser un clasificador de 1.000 clases fijas, no generaliza a categorias fuera de ImageNet sin reentrenamiento, y el artefacto cuantizado no es directamente reentrenable.
- Riesgo de sesgos heredados del dataset ImageNet-1k y de la receta de entrenamiento original de torchvision (sesgos de representacion por clase y por origen geografico de las imagenes).
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes ambiguas o fuera de distribucion.
- La licencia BSD-3-Clause permite uso comercial con atribucion y sin endoso; conviene revisar tambien las condiciones de uso del runtime de Mobilint, que no se detallan en la model card.
- El repositorio ocupa 1,4 GB pese a que el artefacto MXQ son ~123 MiB, lo que sugiere artefactos adicionales no descritos; conviene inspeccionar el repo antes de integrarlo.
- El numero de descargas (11) y de likes (0) es muy bajo, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Wide_ResNet101_2.tv2_in1k
- Repositorio de artefactos de Mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/Wide_ResNet101_2_IMAGENET1K_V2
- Modelo base en timm: https://huggingface.co/timm/wide_resnet101_2.tv2_in1k
- Codigo fuente de torchvision (origen del modelo): https://github.com/pytorch/vision
