# mobilint/hardcorenas_d_miil_green_in1k

## Resumen

`hardcorenas_d_miil_green_in1k` es un modelo de clasificacion de imagenes publicado por mobilint, derivado del checkpoint `timm/hardcorenas_d.miil_green_in1k` del repositorio `pytorch-image-models` (timm). Se trata de una red neuronal convolucional de la familia HardCoRe-NAS, entrenada sobre ImageNet-1k, empaquetada en el formato propietario MXQv7 (compatible con el runtime `aries-rb` de mobilint) para su despliegue en hardware de aceleracion de inferencia.

El modelo resuelve la tarea de clasificacion de imagenes en 1.000 clases de ImageNet con una precision top-1 de 0,76616 sobre el conjunto de validacion completo (50.000 muestras), segun la release check 1.5.1 del autor. Su relevancia es practica: es un artefacto ya compilado y verificado (hash SHA-256 y trazabilidad de toolchain) orientado a despliegue en produccion sobre el runtime de mobilint, no a entrenamiento o investigacion desde cero.

El repositorio ocupa 0,0 GB y el fichero MXQ tiene un tamano de 9.327.921 bytes (aproximadamente 8,9 MiB), lo que indica un modelo muy ligero, adecuado para inferencia en el borde o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de la familia HardCoRe-NAS (hardware-aware neural architecture search), variante `d` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | no disponible en detalle; el artefacto se distribuye en formato MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 (checkpoint); codigo timm Apache-2.0 |
| Formato de pesos | MXQv7 (runtime `aries-rb` de mobilint) |
| Tamano del artefacto | 9.327.921 bytes (~8,9 MiB) |
| SHA-256 | `53e9c6b24a2f9b3904ef93b328ee8a66af17af0cce72787d0f14cbb11b4f18c6` |
| Dataset de entrenamiento | ImageNet-1k |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

La arquitectura base es HardCoRe-NAS, un metodo de busqueda de arquitecturas neuronales consciente del hardware que produce redes convolucionales con restricciones de latencia o recursos. La variante `d` (variante `baseline-setcal` segun los metadatos de release) es un checkpoint preentrenado de timm sobre ImageNet-1k. No se proporcionan en la informacion disponible el numero de capas, canales, parametros totales ni el detalle del proceso de busqueda de arquitectura.

El artefacto distribuido no son los pesos originales de PyTorch, sino una compilacion al formato MXQv7 generada por la toolchain de mobilint (hash `2ce0bc8a4676`, release 1.5.1, run `20261205T111608Z-6269f3cb`). La compilacion soporta cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) y el esquema de inferencia `all`. La retencion de precision top-1 tras la compilacion es del 98,95 % respecto al modelo de referencia, lo que indica una perdida minima por cuantizacion/compilacion. No se documentan en la informacion disponible detalles sobre tecnicas de entrenamiento como RLHF, DPO o aumento de datos.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1k.
- Inferencia optimizada para el runtime `aries-rb` de mobilint con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- Artefacto precompilado y verificado con hash SHA-256 y trazabilidad de toolchain, listo para despliegue.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un clasificador de imagenes.
- No se documentan capacidades de deteccion, segmentacion ni extraccion de embeddings en la informacion disponible.

## Casos de uso

- Clasificacion de imagenes en el borde: con un artefacto de ~8,9 MiB y modos de ejecucion adaptables, el modelo puede desplegarse en dispositivos con recursos limitados para etiquetar imagenes en tiempo real sobre el runtime `aries-rb`.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes entrantes en un pipeline para categorizarlas antes de un analisis mas profundo o de un modelo generativo.
- Organizacion automatica de bibliotecas de imagenes: etiquetado de fotos o assets en 1.000 categorias para indexacion y busqueda.
- Preprocesado en pipelines de vision: como clasificador de primera etapa que enruta imagenes hacia modelos especializados (deteccion, OCR, segmentacion) segun la clase predicha.
- Control de calidad industrial basado en imagen: clasificacion de productos o piezas en categorias conocidas cuando la tarea encaja con las clases de ImageNet.
- Benchmarking y validacion de hardware de inferencia: al ser un artefacto con precision top-1 documentada (0,76616) y hash verificable, sirve para medir latencia y throughput de un acelerador o runtime concreto.
- Prototipado rapido de aplicaciones de clasificacion: punto de partida ligero antes de decidir si se necesita un modelo mayor o un fine-tuning especifico.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,76616 (76,62 %) | Val, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-6269f3cb` |
| Retencion tras compilacion | Top-1 accuracy retention | 98,95 % | — | Respecto al modelo de referencia |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, latencia, throughput) ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto MXQ ocupa ~8,9 MiB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer o acelerador de borde.
- GPU recomendadas: no se especifican; el runtime objetivo es `aries-rb` de mobilint. Por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, aunque no hay datos de compatibilidad documentados.
- Cabe en GPU consumer: si, por el tamano del artefacto (~8,9 MiB), aunque la compatibilidad depende del runtime `aries-rb`.
- Opciones de despliegue: runtime `aries-rb` de mobilint con formato MXQv7. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y no aplican a este clasificador).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hardcorenas_d_miil_green_in1k` (este) | no disponible | Clasificacion de imagen (ImageNet-1k) | Top-1 0,76616 en ImageNet val | apache-2.0 | Hugging Face, formato MXQv7 |
| `timm/hardcorenas_d.miil_green_in1k` (upstream) | no disponible | Clasificacion de imagen (ImageNet-1k) | no disponible en esta ficha | apache-2.0 | Hugging Face, pesos PyTorch/timm |
| Otras variantes HardCoRe-NAS de timm (p. ej. `hardcorenas_a`, `_b`, `_c`, `_e`, `_f`) | no disponible | Clasificacion de imagen (ImageNet-1k) | no disponible en esta ficha | apache-2.0 | Hugging Face, pesos PyTorch/timm |

La comparativa numerica con alternativas no esta disponible en la informacion proporcionada. La diferencia principal frente al checkpoint upstream de timm es el formato: este artefacto esta compilado a MXQv7 para el runtime `aries-rb`, mientras que el original se distribuye como pesos de PyTorch/timm.

## Limitaciones y advertencias

- Es un clasificador de imagenes de proposito unico: no genera texto, no razona, no soporta tool calling ni agentes.
- El dominio esta limitado a las 1.000 clases de ImageNet-1k; las imagenes fuera de esas categorias se forzaran a una de ellas con posible error.
- Riesgo de alucinacion en el sentido de falsos positivos: el modelo siempre devuelve una clase, incluso ante entradas ambiguas o fuera de distribucion.
- No se documentan sesgos conocidos ni evaluaciones de robustez, calibracion o rendimiento por subgrupo.
- La licencia apache-2.0 permite uso comercial, pero el checkpoint upstream declara apache-2.0 y el codigo timm es Apache-2.0; no se registraron terminos del dataset de entrenamiento (ImageNet-1k) en el onboarding, lo que conviene revisar antes de un uso comercial estricto.
- El artefacto depende del runtime propietario `aries-rb` y del formato MXQv7; no es directamente portable a frameworks estandar sin reconversion.
- No hay informacion sobre latencia, throughput ni requisitos de hardware verificados en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/hardcorenas_d_miil_green_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/hardcorenas_d.miil_green_in1k/blob/6100bd03c505711a60eb632332b36bfe7c34393d/README.md
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/hardcorenas_d_miil_green_in1k
