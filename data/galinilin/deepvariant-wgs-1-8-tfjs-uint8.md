# galinilin/deepvariant-wgs-1.8-tfjs-uint8

## Resumen

DeepVariant WGS 1.8 TFJS uint8 es una conversion del modelo de llamada de variantes DeepVariant v1.8 de Google (whole-genome sequencing) al formato TensorFlow.js con cuantizacion uint8 de pesos. El modelo original, una red InceptionV3 con cabeza softmax de tres clases, clasifica imagenes de pileup genomicas para determinar el genotipo de una posicion candidata (hom_ref, het u hom_alt). Esta version reduce el checkpoint original de aproximadamente 350 MB a 22 MB, lo que permite cargarlo en una pestana de navegador.

El modelo no es un fine-tune ni una reimplementacion: los pesos son los de Google, unicamente convertidos y cuantizados por Gali Ün. La relevancia de esta ficha es acotada: se trata de una herramienta de visualizacion y ensenanza, no de un modelo de lenguaje ni de un sistema de produccion. El repositorio contiene solo el clasificador; los pasos de `make_examples` (construccion de pileups) y `postprocess_variants` (generacion de VCF) no forman parte del mismo.

La licencia es BSD 3-Clause, heredada de DeepVariant, y el autor advierte explicitamente que no debe usarse para fines clinicos o diagnosticos. La arquitectura es una CNN InceptionV3 que opera sobre tensores de forma `[batch, 100, 221, 7]`, sin contexto textual ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | InceptionV3 convolucional con cabeza softmax de 3 clases |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 100x221x7) |
| Tipos de cuantizacion | uint8 en pesos (activaciones en float32) |
| Idiomas soportados | no aplica (modelo genomico) |
| Licencia | BSD 3-Clause |
| Formato de pesos | TensorFlow.js layers model (`model.json` + 6 shards) |

## Arquitectura y entrenamiento

La arquitectura es una InceptionV3 convolucional con una cabeza de clasificacion softmax de tres clases, disenada para procesar imagenes de pileup de 100 filas por 221 columnas y 7 canales. Cada canal codifica una senal genomica distinta: base de la lectura, calidad de base, calidad de mapeo, hebra, soporte de variante, diferencia respecto a la referencia y tamano de inserto. DeepVariant codifica cada canal como una intensidad en el rango [0, 254].

El entrenamiento fue realizado integramente por Google; esta ficha no aporta datos sobre el numero de tokens ni la composicion del dataset. La conversion consistio en restaurar el checkpoint v1.8 WGS en Keras, eliminar la capa `Lambda` de preprocesado (que TensorFlow.js no puede serializar), exportar con el conversor de TensorFlow.js v4.22.0 desde Keras 2.15 (88 MB en float32) y aplicar cuantizacion uint8 de pesos (22 MB). Las activaciones permanecen en float32 y los pesos se desquantizan al cargar. No hubo RLHF, DPO ni entrenamiento adicional.

## Capacidades

- Clasificacion de genotipos en tres clases: hom_ref, het y hom_alt, a partir de imagenes de pileup.
- Procesamiento de tensores de entrada de forma fija `[batch, 100, 221, 7]` con valores normalizados mediante `(pixel - 128) / 128`.
- Inferencia en navegador (WebGL o CPU) y en Node.js mediante tfjs-node.
- Ejecucion client-side sin backend, gracias al tamano reducido (22 MB) del modelo cuantizado.
- Capacidad de visualizacion interactiva del proceso de llamada de variantes (demo en Hugging Face Spaces).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues.

## Casos de uso

- Docencia de bioinformatica: el modelo permite mostrar en un navegador como una CNN clasifica genotipos a partir de pileups, sin necesidad de instalar DeepVariant ni disponer de GPU.
- Visualizacion interactiva de llamadas de variantes: la demo asociada permite observar la entrada y la salida del clasificador para posiciones concretas, util para explicar el funcionamiento interno del pipeline.
- Prototipado de interfaces genomicas: desarrolladores pueden integrar el clasificador en aplicaciones web de demostracion que consuman tensores de pileup construidos manualmente.
- Pruebas de concepto de inferencia en el cliente: sirve como ejemplo de despliegue de modelos genomicos en TensorFlow.js con cuantizacion uint8 y WebGL.
- Validacion de paridad de conversiones: el repositorio documenta la diferencia maxima absoluta frente al modelo Keras original (1.72e-2 en uint8), lo que lo hace util como referencia para quien convierta modelos similares.
- Experimentacion con datos de test curados: sobre los 84 tensores de `golden.calling_examples` predice hom_alt en 84 de 84 casos, lo que permite reproducir la comprobacion de sanidad descrita por el autor.

## Benchmarks y rendimiento

Paridad frente al modelo original en Python (Keras), diferencia absoluta maxima en la salida softmax:

| Runtime | float32 | uint8 (este repo) |
|---|---|---|
| Node, tfjs-node | 2.38e-7 | 1.72e-2 |
| Navegador, CPU (Chromium) | 2.38e-7 | 1.72e-2 |
| Navegador, WebGL (SwiftShader) | 1.19e-7 | 1.72e-2 |

La cuantizacion desplaza las probabilidades de clase menos de 2 puntos porcentuales y la clase predicha (argmax) coincide con el modelo original en todas las entradas de prueba. En la comprobacion sobre `golden.calling_examples` (84 tensores hom_alt), el modelo predice hom_alt en 84 de 84; al anular el canal `read_supports_variant` la prediccion pasa a 82 het y 2 hom_alt.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa 22 MB en disco y las activaciones son de dimensiones reducidas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en WebGL de cualquier navegador moderno.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (Node.js con tfjs-node o navegador con backend CPU).
- Opciones de despliegue: TensorFlow.js en navegador (WebGL o CPU), tfjs-node en Node.js, o Hugging Face Spaces.
- Latencia y throughput: no disponibles de forma cuantificada; el autor advierte que en WebGL la primera prediccion compila los shaders de todas las capas, por lo que recomienda ejecutar una prediccion sobre ceros al cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Uso previsto |
|---|---|---|---|---|---|
| DeepVariant v1.8 WGS original (Google) | no disponible | no aplica | checkpoint Keras/TF | BSD 3-Clause | Llamada de variantes en produccion |
| DeepVariant WGS TFJS float32 (misma conversion) | no disponible | no aplica | TensorFlow.js (88 MB) | BSD 3-Clause | Visualizacion en navegador con mayor fidelidad numerica |
| Este modelo (uint8) | no disponible | no aplica | TensorFlow.js (22 MB) | BSD 3-Clause | Visualizacion y docencia en navegador |

La comparativa se limita a variantes del mismo modelo, ya que no se dispone de informacion sobre otros clasificadores genomicos convertidos a TensorFlow.js en la documentacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico, diagnostico ni ninguna decision sobre la salud de una persona.
- No apto para llamada de variantes en produccion: solo incluye el clasificador, sin `make_examples` ni `postprocess_variants`.
- La cuantizacion uint8 altera las probabilidades de clase hasta 1.72e-2 en diferencia absoluta maxima, aunque el argmax se mantiene.
- Entrenado unicamente para el tipo de secuenciacion del modelo WGS; no cubre exomas, PacBio ni ONT, que tienen modelos separados en DeepVariant.
- Requiere que el usuario construya y normalice manualmente los tensores de pileup, ya que la capa `Lambda` de preprocesado fue eliminada.
- No esta afiliado ni respaldado por Google; los pesos son de Google y la conversion es independiente.
- No dispone de datos de sesgos, alucinacion ni comportamiento multilingue por no ser un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad de validacion documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/deepvariant-wgs-1.8-tfjs-uint8
- Demo interactiva: https://huggingface.co/spaces/galinilin/deepvariant-browser
- Codigo de la aplicacion web: https://github.com/galinilin/deepvariant-tfjs
- Articulo del autor: https://galinilin.com/writing/looking-through-deepvariants-eyes/
- Repositorio upstream de DeepVariant: https://github.com/google/deepvariant
- Release v1.8.0: https://github.com/google/deepvariant/releases/tag/v1.8.0
- Paper: Poplin et al., Nature Biotechnology 36, 983-987 (2018), https://doi.org/10.1038/nbt.4235
- Guia de entrenamiento: https://github.com/google/deepvariant/blob/r1.8/docs/deepvariant-training-case-study.md
- Metricas: https://github.com/google/deepvariant/blob/r1.8/docs/metrics.md
