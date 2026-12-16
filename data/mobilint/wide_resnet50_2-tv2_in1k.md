# mobilint/Wide_ResNet50_2.tv2_in1k

## Resumen

Wide_ResNet50_2.tv2_in1k (publicado por mobilint como `mobilint/Wide_ResNet50_2.tv2_in1k`) es una version cuantizada y compilada de la red convolucional Wide ResNet-50-2 de la familia torchvision/timm, entrenada sobre ImageNet-1k con el recetario de datos de `timm` (variante V2). El modelo original pertenece a la familia Wide ResNet, una CNN con conexiones residuales y un factor de ensanchamiento de 2x respecto a ResNet-50 estandar, pensada para clasificacion de imagenes en 1.000 clases.

La relevancia de esta ficha concreta no esta en la arquitectura (que es un clasificador de imagenes clasico, no un modelo de lenguaje), sino en el formato de despliegue: mobilint distribuye los pesos compilados en su formato propietario MXQ v7 para sus aceleradores ARIES-RB, con modos de ejecucion `single`, `multi`, `global4` y `global8`. El repositorio ocupa 0,8 GB e incluye el artefacto `aries-rb/` generado por su release check 1.5.1.

Se trata, por tanto, de un modelo de vision por computador para inferencia en hardware de borde/acelerador, no de un LLM: no tiene contexto, no genera texto y no soporta tool calling. Su interes para desarrolladores es disponer de una referencia de cuantizacion con metricas verificadas (top-1 de 0,81332 sobre las 50.000 imagenes de validacion de ImageNet) y trazabilidad de hash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (Wide ResNet-50-2, factor de ensanchamiento 2x) |
| Parametros totales | no disponible en la informacion proporcionada (la arquitectura Wide ResNet-50-2 de torchvision ronda los 68,9 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagenes) |
| Tipos de cuantizacion | compilado a MXQ v7 (formato propietario de mobilint); no se detalla el esquema numerico interno |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | MXQ v7 (artefacto `aries-rb/`, 70.206.202 bytes); el modelo base en timm usa safetensors/PyTorch |
| Resolucion de entrada | no disponible explicitamente (heredada de timm/wide_resnet50_2.tv2_in1k) |
| Numero de clases | 1.000 (ImageNet-1k) |
| Modos de ejecucion soportados | `single`, `multi`, `global4`, `global8` |
| Tamano del repositorio | 0,8 GB |
| SHA-256 del artefacto | `7bb1ce3aeeb8d9b177e5958c024f6fa17f86950acc38cd9efe4bab47e9d2c9bd` |

## Arquitectura y entrenamiento

La arquitectura subyacente es Wide ResNet-50-2: una red neuronal convolucional con bloques residuales de cuello de botella y un factor de ensanchamiento de 2 sobre los canales de ResNet-50, lo que incrementa la capacidad representacional manteniendo una profundidad moderada (50 capas). El modelo base `timm/wide_resnet50_2.tv2_in1k` se entrena sobre ImageNet-1k con el pipeline de datos y aumento de `timm` en su version V2, que incluye tecnicas como Random Erasing, Mixup/CutMix y ajuste fino con resolucion progresiva.

Sobre ese modelo base, mobilint aplica un proceso de cuantizacion y compilacion a su formato MXQ v7 para el acelerador ARIES-RB. La model card documenta el release check 1.5.1 (run `20261205T091501Z-30d479dd`, toolchain `2ce0bc8a4676`) y reporta una retencion de precision top-1 del 99,669 % respecto al modelo de referencia, es decir, una perdida de aproximadamente 0,33 puntos porcentuales de top-1 tras la cuantizacion. No se describe en la informacion disponible el esquema numerico concreto (por ejemplo, INT8 simetrico o asimetrico) ni si se aplica calibracion por capa o por canal.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k (top-1 de 0,81332 sobre las 50.000 muestras de validacion).
- Inferencia optimizada para el acelerador ARIES-RB de mobilint en cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`), orientados a distintos niveles de paralelismo o agregacion de cores.
- Extraccion de caracteristicas intermedias potencialmente utilizable como backbone, aunque la model card no documenta explicitamente esta capacidad.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, agentes ni capacidades multilingues: es un clasificador puro.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de imagenes en produccion sobre hardware de borde: el modelo compilado a MXQ v7 se ejecuta directamente en el acelerador ARIES-RB, lo que permite desplegar un clasificador ImageNet con latencia baja y sin dependencia de GPU de servidor.
- Filtrado y moderacion de contenido visual: como clasificador generico de 1.000 categorias, puede usarse como primera etapa para descartar o etiquetar imagenes antes de pasar a un modelo mas costoso o a revision humana.
- Etiquetado automatico de catalogos de producto: las clases de ImageNet cubren gran parte de objetos cotidianos, animales, vehiculos y escenas, utiles para pre-anotar inventarios o bases de datos de imagenes.
- Backbone para transfer learning: al estar disponible tambien el modelo base `timm/wide_resnet50_2.tv2_in1k`, se puede reentrenar la cabeza de clasificacion para dominios especificos (medico, industrial, retail) y despues cuantizar de nuevo con el toolchain de mobilint.
- Verificacion de pipelines de cuantizacion: el repositorio incluye metricas de retencion y hashes SHA-256, lo que lo convierte en una referencia reproducible para validar que un proceso de compilacion no degrada la precision mas alla de un umbral.
- Benchmarking de aceleradores: los cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) permiten medir escalado de throughput en ARIES-RB con una carga de trabajo estandar y bien caracterizada.
- Deteccion de imagenes fuera de distribucion en pipelines de vision: la confianza del clasificador sobre las 1.000 clases sirve como senal barata para marcar entradas anomalas antes de etapas posteriores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,81332 | ImageNet val (50.000 muestras) | Release check 1.5.1, run `20261205T091501Z-30d479dd`, toolchain `2ce0bc8a4676` |
| Retencion top-1 | 99,669 % | ImageNet val | Respecto al modelo base antes de cuantizar |
| Top-5 accuracy | no disponible | ImageNet val | No reportado en la model card |
| Throughput / latencia | no disponible | no disponible | No reportado |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en otros datasets de vision) en la informacion disponible.

## Requisitos de hardware

- El artefacto MXQ v7 esta pensado para ejecutarse en el acelerador ARIES-RB de mobilint; no se documenta soporte para GPU convencional en la informacion disponible.
- VRAM estimada: no disponible. El artefacto compilado ocupa 70.206.202 bytes (aproximadamente 67 MiB), por lo que el modelo es muy pequeno y cabe holgadamente en cualquier acelerador o GPU de gama baja si se dispusiera de un runtime compatible.
- GPU recomendadas: no disponible para el formato MXQ. Para el modelo base `timm/wide_resnet50_2.tv2_in1k` en PyTorch, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente dado el tamano de la red.
- Cabe en GPU consumer: si, en el caso del modelo base en PyTorch; para MXQ depende del soporte de ARIES-RB.
- Opciones de despliegue: runtime de mobilint para ARIES-RB (libreria `mobilint`); para el modelo base, PyTorch/torchvision, ONNX Runtime o TensorRT tras exportacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Top-1 ImageNet | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| mobilint/Wide_ResNet50_2.tv2_in1k (esta ficha) | no disponible (Wide ResNet-50-2) | no aplica | 0,81332 (medido en MXQ) | BSD-3-Clause | MXQ v7 para ARIES-RB |
| timm/wide_resnet50_2.tv2_in1k | no disponible (Wide ResNet-50-2) | no aplica | no disponible en esta ficha | BSD-3-Clause (heredada de torchvision/timm) | safetensors / PyTorch en Hugging Face |
| ResNet-50 (torchvision) | no disponible en esta ficha | no aplica | no disponible en esta ficha | BSD-3-Clause | PyTorch / ONNX |
| ConvNeXt-T / EfficientNet-B0 (alternativas CNN modernas) | no disponible en esta ficha | no aplica | no disponible en esta ficha | variable segun modelo | PyTorch / ONNX |

La comparativa se limita a la familia CNN de clasificacion de imagenes; no procede comparar con LLM ni con modelos multimodales. Los datos de los modelos alternativos no estaban incluidos en la informacion proporcionada, por lo que se marcan como no disponibles.

## Limitaciones y advertencias

- Modelo de vision puro: no procesa texto, no genera respuestas y no admite instrucciones en lenguaje natural. Cualquier uso conversacional o de agente queda fuera de su alcance.
- Restringido a 1.000 clases de ImageNet-1k; no reconoce categorias fuera de ese vocabulario y puede asignar etiquetas incorrectas con alta confianza a objetos no cubiertos.
- La cuantizacion a MXQ v7 introduce una perdida de aproximadamente 0,33 puntos de top-1 (retencion del 99,669 %). En dominios distintos de ImageNet la degradacion podria ser mayor y no esta medida.
- El formato MXQ v7 es propietario de mobilint y depende del acelerador ARIES-RB y de su toolchain; no es portable a GPU estandar sin volver al modelo base.
- La licencia BSD-3-Clause permite uso comercial con atribucion, pero conviene revisar tambien las condiciones del modelo base `timm/wide_resnet50_2.tv2_in1k` y de los datos de entrenamiento (ImageNet) para usos concretos.
- No se documentan sesgos especificos del modelo; como cualquier clasificador entrenado en ImageNet, hereda los sesgos de etiquetado y de distribucion del dataset.
- Riesgo de alucinacion en el sentido habitual de LLM: no aplica; el riesgo equivalente es la clasificacion erronea con confianza alta.
- El repositorio tiene muy poca traccion (33 descargas, 0 likes en el momento de la consulta) y la model card es escueta; la informacion sobre calibracion, resolucion de entrada y runtime es limitada.
- No se especifican requisitos de version del runtime de mobilint ni compatibilidad con versiones anteriores del formato MXQ.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/Wide_ResNet50_2.tv2_in1k
- Modelo base en Hugging Face: https://huggingface.co/timm/wide_resnet50_2.tv2_in1k
- Repositorio de artefactos de mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/Wide_ResNet50_2_IMAGENET1K_V2
- Codigo fuente original (torchvision): https://github.com/pytorch/vision
