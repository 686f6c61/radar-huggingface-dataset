# mobilint/rexnetr_200_sw_in12k_ft_in1k

## Resumen

`mobilint/rexnetr_200_sw_in12k_ft_in1k` es un modelo de clasificacion de imagenes basado en la arquitectura ReXNet-R (ReXNet revisada), publicado por Mobilint como artefacto compilado en formato MXQv7 para su plataforma de aceleracion ARIES-RB. El modelo deriva del checkpoint original de `timm` (`rexnetr_200.sw_in12k_ft_in1k`), un ReXNet con factor de expansion 2.0 preentrenado en ImageNet-12k y ajustado finamente en ImageNet-1k.

El problema que resuelve es la clasificacion de imagenes en 1.000 clases (ImageNet-1k) con un modelo convolucional compacto y eficiente, pensado para despliegue en hardware de borde o aceleradores dedicados. Su relevancia practica radica en que Mobilint publica el artefacto ya compilado y verificado (MXQv7, 22.755.152 bytes) con un protocolo de evaluacion reproducible sobre las 50.000 imagenes de validacion de ImageNet, lo que facilita su integracion en pipelines de inferencia sobre el runtime `mobilint`.

No es un modelo generativo ni tiene capacidades de lenguaje: es exclusivamente un clasificador de imagenes. El repositorio de Hugging Face no contiene pesos en safetensors ni GGUF, sino el directorio `aries-rb/` con el binario MXQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReXNet-R (CNN con expansion lineal), variante 200, factor de expansion 2.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); no se detallan niveles de cuantizacion |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | apache-2.0 (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQv7 (binario compilado, 22.755.152 bytes, SHA-256 `0db15281...08d`) |
| Tarea | image-classification (ImageNet-1k, 1.000 clases) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Libreria | mobilint |
| Tamano del repositorio | 0.0 GB (segun metadatos de Hugging Face) |

## Arquitectura y entrenamiento

ReXNet es una familia de redes convolucionales disenadas para corregir el "representational bottleneck" de las CNN modernas mediante una capa de expansion lineal y ajustes en la asignacion de canales por bloque. La variante `rexnetr_200` corresponde a un ReXNet con factor de expansion 2.0 y una profundidad/anchura superior a las variantes 100 y 150. La variante `rexnetr` (con la "r") incorpora las revisiones posteriores de la arquitectura publicadas en el repositorio de `timm`.

El entrenamiento se realizo en dos fases segun la nomenclatura del checkpoint: preentrenamiento en ImageNet-12k (`sw_in12k`) y ajuste fino en ImageNet-1k (`ft_in1k`). No se dispone de datos sobre el numero exacto de tokens/imagenes, composicion del dataset, uso de tecnicas de aumento, regularizacion o destilacion. Tampoco se documenta el proceso de compilacion a MXQv7 ni si hubo cuantizacion de pesos o activaciones durante ese paso.

La innovacion tecnica destacable en este artefacto no es la arquitectura en si, sino el pipeline de publicacion: Mobilint ejecuta un "release check" reproducible (version 1.5.1, run `20261205T111608Z-2b2de5ef`, toolchain `2ce0bc8a4676`) que evalua el modelo compilado sobre ImageNet y reporta la retencion de precision respecto al checkpoint original (99,31 % de retencion de top-1).

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia sobre el runtime `mobilint` con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), orientados a distintos esquemas de paralelismo o batching en el acelerador ARIES-RB.
- Ejecucion compilada para hardware especifico (ARIES-RB); no se documenta soporte para CPU/GPU genericos.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre aceleradores ARIES-RB: el modelo ya esta compilado en MXQv7 y verificado, por lo que puede desplegarse directamente en el runtime de Mobilint sin conversion adicional.
- Sistemas de inspeccion visual en entornos de borde: al ser una CNN compacta (22,7 MB en MXQv7), es adecuada para dispositivos con memoria limitada donde se requiere clasificar imagenes en tiempo real.
- Filtrado y moderacion de contenido: clasificacion rapida de imagenes en categorias de ImageNet como paso previo a revisiones mas costosas.
- Etiquetado automatico de datasets: generacion de etiquetas top-1 para grandes volumenes de imagenes, usando los modos `multi` o `global8` para aumentar el throughput.
- Benchmark de referencia para validar el toolchain de Mobilint: el release check documentado (top-1 0,8258 sobre 50.000 muestras) sirve como linea base para comparar versiones del compilador o del runtime.
- Investigacion en eficiencia de CNN: permite reproducir resultados de ReXNet-R 2.0 en ImageNet-1k con un artefacto ya compilado y con hashes verificables.
- Componente de un pipeline de vision mas amplio: el modelo puede actuar como extractor de caracteristicas o clasificador de primera etapa en sistemas que combinen deteccion y clasificacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet | Top-1 accuracy | 0,8258 | ImageNet val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-2b2de5ef` |
| ImageNet | Retencion de top-1 | 99,31 % | Respecto al checkpoint original | `retention_percent.top1_accuracy` |
| ImageNet | Protocolo | imagenet-top1@1 | `imagenet/val/all-50000` | annotation_sha256 `f80f13d5...0673`, sample_list_sha256 `3d4b3ee1...90c6` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, throughput, latencia o comparativas con otras variantes de ReXNet) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: acelerador ARIES-RB de Mobilint; el modelo esta compilado en MXQv7 para ese runtime.
- VRAM/RAM estimada: el binario ocupa 22.755.152 bytes (aproximadamente 21,7 MiB); no se detalla el consumo adicional de activaciones ni de memoria del runtime.
- GPU recomendadas: no aplica; no se documenta soporte para A100, H100, RTX 4090 ni otras GPU genericas.
- Cabe en GPU consumer: no disponible (el artefacto es especifico de ARIES-RB).
- Opciones de despliegue: runtime `mobilint` con los modos `single`, `multi`, `global4` y `global8`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador de imagenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/rexnetr_200_sw_in12k_ft_in1k | ReXNet-R 2.0 (CNN) | no disponible | no aplica | 0,8258 (compilado MXQv7) | apache-2.0 | Hugging Face (MXQv7) |
| timm/rexnetr_200.sw_in12k_ft_in1k | ReXNet-R 2.0 (CNN) | no disponible | no aplica | no disponible en la informacion | apache-2.0 | Hugging Face (checkpoint timm original) |
| Otras variantes ReXNet (100, 150) | ReXNet (CNN) | no disponible | no aplica | no disponible en la informacion | apache-2.0 | Hugging Face (timm) |

La comparativa se limita al checkpoint original de `timm` del que deriva este artefacto y a otras variantes de la misma familia; no se dispone de datos de modelos de otras familias (por ejemplo, EfficientNet o ConvNeXt) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificacion de imagenes: no genera texto, no razona y no procesa lenguaje.
- El artefacto esta compilado para ARIES-RB (MXQv7); no es portable a runtimes genericos sin reconversion, y no se documenta el proceso de conversion.
- El repositorio de Hugging Face reporta 0.0 GB de tamano, lo que sugiere que los pesos pueden no estar subidos o que el metadato no refleja el contenido real; conviene verificar la descarga.
- La licencia Apache-2.0 se aplica al checkpoint y al codigo de timm; no se registraron terminos de dataset en el onboarding, por lo que el uso comercial de los datos de entrenamiento (ImageNet-1k, ImageNet-12k) debe verificarse por separado.
- Riesgo de sesgo heredado de ImageNet-1k: las 1.000 clases y la distribucion del dataset condicionan los errores del modelo.
- No se documentan niveles de cuantizacion ni posibles perdidas de precision mas alla de la retencion reportada (99,31 % de top-1).
- No se dispone de informacion sobre latencia, throughput ni consumo energetico en ARIES-RB.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/rexnetr_200_sw_in12k_ft_in1k
- Checkpoint original timm: https://huggingface.co/timm/rexnetr_200.sw_in12k_ft_in1k/blob/511091d83c0288c5a25dd582117b4d24f7baeb71/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/rexnetr_200_sw_in12k_ft_in1k
