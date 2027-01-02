# bulltech-sarl/Depth-Anything-V2-Small-makenessai-coreml-int8

## Resumen

Depth-Anything-V2-Small-makenessai-coreml-int8 es una copia redistribuida del modelo de estimacion de profundidad monocular Depth-Anything-V2-Small, convertido a Core ML por Apple y cuantizado a int8/F16 para su ejecucion en dispositivos Apple (iPhone, iPad y Mac). La copia la mantiene bulltech-sarl (MakeNess AI) con el unico proposito de fijar los ficheros exactos que utiliza su aplicacion MakeNess AI, de modo que la app siempre encuentre la misma version del modelo que fue probada.

El modelo resuelve el problema de estimar un mapa de profundidad denso a partir de una unica imagen RGB. Es un transformer de vision de tamano pequeno (variante Small de la familia Depth Anything V2), pensado para inferencia en el borde. El repositorio no contiene pesos en safetensors ni GGUF, sino un paquete Core ML (`.mlpackage`) compatible con el runtime de Apple.

Su relevancia para desarrolladores es limitada y muy especifica: sirve como ejemplo de despliegue de un modelo de profundidad en el ecosistema Core ML con cuantizacion int8, pero el propio autor recomienda acudir al modelo original o a la conversion oficial de Apple para cualquier otro uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision para estimacion de profundidad monocular (Depth Anything V2, variante Small); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | int8 con precision F16 en el paquete Core ML (`DepthAnythingV2SmallF16INT8.mlpackage`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlpackage`) |

## Arquitectura y entrenamiento

El modelo base es Depth-Anything-V2-Small, de Lihe Yang y los autores de Depth Anything, un estimador de profundidad monocular basado en un backbone transformer de vision. La variante Small esta disenada para un equilibrio entre calidad de prediccion y coste computacional reducido, lo que facilita su ejecucion en dispositivos de consumo.

La version publicada en este repositorio no ha sido entrenada ni reentrenada por bulltech-sarl: es una copia sin modificaciones del paquete Core ML generado por Apple en `apple/coreml-depth-anything-v2-small` (revision `cfef6f6`), con cuantizacion a int8 y soporte F16. No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset, ni si el modelo original empleo RLHF/DPO (en un modelo de vision-regresion de profundidad no seria el mecanismo habitual, pero no se confirma).

## Capacidades

- Estimacion de profundidad monocular densa a partir de una imagen RGB.
- Generacion de mapas de profundidad utilizables para efectos de desenfoque, parallax o reconstruccion aproximada de escena.
- Inferencia en dispositivo (on-device) mediante el runtime de Core ML de Apple.
- Ejecucion optimizada para Apple Silicon y neuronas de iPhone/iPad/Mac.
- No se documentan capacidades de texto, codigo, tool calling, agentes ni multimodalidad mas alla de la entrada de imagen.

## Casos de uso

- Efecto retrato y desenfoque de fondo en apps de fotografia para iOS/macOS: el modelo produce un mapa de profundidad por pixel que permite segmentar primer plano y fondo y aplicar bokeh sintetico sin salir del dispositivo.
- Edicion de imagen con capas de profundidad: en un editor movil, el mapa de profundidad sirve para separar sujeto y fondo y permitir recortes o reencuadres con parallax.
- Realidad aumentada en iPhone/iPad: la profundidad estimada ayuda a colocar objetos virtuales con oclusion aproximada respecto a la escena real.
- Filtros y efectos generativos en apps de video: la profundidad por fotograma permite aplicar transiciones de desenfoque o desplazamiento entre capas.
- Escaneo aproximado de escenas para prototipado: en una app de Mac, estimar la geometria gruesa de una habitacion a partir de fotos para previsualizacion 3D.
- Demostracion y evaluacion de pipelines Core ML: el paquete sirve como referencia para medir latencia y consumo de un modelo de profundidad cuantizado int8 en hardware Apple.
- Integracion en la app MakeNess AI: uso previsto por el propio autor, que fija esta copia para garantizar reproducibilidad de los ficheros probados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/hardware estimado: no disponible en la informacion proporcionada; al ser un modelo Core ML de variante Small cuantizado a int8, esta pensado para ejecutarse en Apple Silicon y chips A-series de iPhone/iPad.
- GPU recomendadas: hardware Apple con soporte Core ML (iPhone, iPad, Mac con Apple Silicon). No se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en el sentido de que esta disenado para hardware Apple de consumo; no aplica a GPU NVIDIA en este formato.
- Opciones de despliegue: runtime Core ML (Core ML Tools, Xcode, APIs de Vision/Core ML en iOS, iPadOS y macOS). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLM.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything-V2-Small-makenessai-coreml-int8 (este) | no disponible | no aplica | Core ML (.mlpackage) | Apache 2.0 | Hugging Face (copia no oficial) |
| depth-anything/Depth-Anything-V2-Small (original) | no disponible en la informacion | no aplica | safetensors/PyTorch (segun modelo original) | Apache 2.0 | Hugging Face (oficial) |
| apple/coreml-depth-anything-v2-small | no disponible | no aplica | Core ML (.mlpackage) | Apache 2.0 | Hugging Face (conversion oficial de Apple) |

La diferencia practica entre este repositorio y la conversion oficial de Apple es unicamente la redistribucion: el paquete `DepthAnythingV2SmallF16INT8.mlpackage` se copia sin cambios. Para cualquier uso distinto de la app MakeNess AI, el autor recomienda usar el modelo original o la conversion de Apple.

## Limitaciones y advertencias

- Es una copia no oficial: los autores originales del modelo y de la conversion no patrocinan ni respaldan este repositorio.
- El propio autor indica que la copia "no es mejor ni mas rapida" que el original; no aporta mejoras tecnicas.
- No se dispone de informacion sobre sesgos, tasa de alucinacion (en el sentido de errores de profundidad) ni idiomas, ya que es un modelo de vision.
- La calidad de la profundidad estimada en escenas ambiguas, transparentes o con reflejos no esta documentada en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero las marcas y nombres pertenecen a sus propietarios.
- El repositorio aparece con 0 descargas y 0 likes y un tamano de 0.0 GB reportado, lo que sugiere que los ficheros pueden no estar completamente disponibles o que el repo es muy reciente (creado el 2027-01-01).
- Para produccion en iOS/macOS, conviene validar el paquete contra el runtime Core ML de la version de sistema objetivo, dado que no hay mediciones de latencia publicadas.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/bulltech-sarl/Depth-Anything-V2-Small-makenessai-coreml-int8
- Modelo base original: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- Conversion oficial de Apple: https://huggingface.co/apple/coreml-depth-anything-v2-small/tree/cfef6f6f2a70783dedc0bfae40cecbc2052285d3
- Sitio de MakeNess AI: https://makenessai.com
