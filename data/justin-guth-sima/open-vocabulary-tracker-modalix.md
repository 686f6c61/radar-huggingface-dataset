# justin-guth-sima/open-vocabulary-tracker-modalix

## Resumen

`justin-guth-sima/open-vocabulary-tracker-modalix` es un paquete de artefactos de vision por computador compilados para la plataforma SiMa.ai Modalix, publicado por el usuario `justin-guth-sima`. No se trata de un unico modelo, sino del conjunto de grafos y metadatos que alimentan una demo de seguimiento de objetos con vocabulario abierto: el detector YOLOE localiza aquello que el usuario nombra y el rastreador NanoTrack lo sigue en el tiempo. El repositorio actua como dependencia de descarga de la demo alojada en GitHub, que verifica la integridad de cada fichero contra un manifiesto.

La pieza central es YOLOE-26s en variante `seg`, cuantizado a INT8 con entrada de 640x384 y 16 espacios de clase, mientras que la codificacion del texto que define las clases corre a cargo de un encoder de texto MobileCLIP2-B en BF16 limitado a 16 tokens. El seguimiento lo resuelven dos grafos de NanoTrack v3 (plantilla y seguimiento fusionado) tambien en BF16. Todo el material ocupa 0,2 GB y esta empaquetado como ficheros MPK en formato propietario de SiMa, sin pesos en safetensors ni GGUF.

Su relevancia es acotada pero concreta: muestra como llevar un pipeline de deteccion zero-shot y tracking a un acelerador de borde concreto, combinando modelos de tres proyectos distintos y resolviendo las diferencias de licencia y de tipo de dato entre ellos. El repo registra 0 descargas y 0 likes en el momento de la consulta, y la licencia global del repositorio no esta declarada: cada componente mantiene la suya.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision compuesto: detector YOLOE-26s (variante seg), encoder de texto MobileCLIP2-B con tokenizador BPE de CLIP y rastreador NanoTrack v3 (plantilla + seguimiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; MobileCLIP2-B procesa hasta 16 tokens de texto |
| Tipos de cuantizacion | INT8 para YOLOE-26s; BF16 para MobileCLIP2-B y NanoTrack v3; pesos `reprta` y embeddings de tokens en NPZ |
| Idiomas soportados | no disponible (el vocabulario de clases es texto libre codificado con el tokenizador BPE de CLIP) |
| Licencia | No declarada a nivel de repositorio: YOLOE AGPL-3.0; MobileCLIP2-B bajo terminos "ML Research Model" de Apple (solo investigacion); NanoTrack v3 Apache-2.0; tabla BPE de CLIP MIT |
| Formato de pesos | MPK (formato compilado de SiMa.ai, Model Compiler 3.0, build `3.0.0.dev0+master.194`) mas ficheros JSON de metadatos y NPZ; ejecucion con Neat 0.6.2 |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye pesos upstream ya entrenados y los empaqueta para un compilador de modelos concreto. El detector es YOLOE-26s en su variante de segmentacion tal como la empaqueta Ultralytics, exportado con entrada 640x384, 16 espacios de clase y cuantizacion INT8; junto al grafo MPK se incluyen el JSON de exportacion (tamano de entrada, strides, numero de espacios de clase y nombre del fichero `reprta`) y el propio fichero `yoloe-26s_384x640_open16.reprta.npz`, que el host aplica sobre una caracteristica de texto para obtener el embedding de clase. Es decir, la parte de vocabulario abierto se completa fuera del grafo NPU: el texto del usuario se tokeniza con `bpe_simple_vocab_16e6.txt.gz`, se pasa por MobileCLIP2-B en BF16 para producir la caracteristica textual y se proyecta mediante `reprta`.

El segundo bloque es NanoTrack v3, dividido en dos grafos: `nanotrack-v3_template_bf16_mpk.tar.gz` (operaciones einsum y shift) y `nanotrack-v3_track_bf16_mpk.tar.gz` (busqueda y cabeza fusionadas), ambos BF16 y acompanados de `nanotrack-v3_meta.json` con la preparacion de entrada y el acabado de salida. No hay informacion en el repositorio sobre volumenes de datos de entrenamiento, composicion del dataset ni etapas de RLHF/DPO, ya que esos datos pertenecen a los proyectos upstream y no se reproducen en la model card. Tampoco se documenta ninguna innovacion propia mas alla del empaquetado: la relevancia tecnica esta en la combinacion de tres grafos con precisiones mixtas (INT8, BF16) y un paso en host.

## Capacidades

- Deteccion de objetos con vocabulario abierto: las clases no estan fijas en el peso del detector, se derivan del texto introducido por el usuario en 16 espacios de clase.
- Segmentacion, al estar construido sobre la variante `yoloe-26s-seg` de YOLOE.
- Seguimiento de un objeto elegido a lo largo de la secuencia de video mediante NanoTrack v3, con un grafo de plantilla inicial y un grafo de seguimiento.
- Codificacion de texto en el rango de hasta 16 tokens con MobileCLIP2-B, suficiente para nombres de clase o etiquetas cortas.
- Operacion en el acelerador SiMa.ai Modalix, con parte de la carga (tokenizacion, busqueda de embeddings, `reprta`) ejecutandose en host.
- Inferencia de un solo objeto seguido simultaneamente; no hay soporte documentado de multiples instancias.
- No hay capacidad de generacion de texto, razonamiento, codigo, tool calling, agentes, audio ni capacidad multilingue mas alla del comportamiento del tokenizador BPE de CLIP.

## Casos de uso

- Vigilancia de perimetro con consultas ad hoc: un operador escribe "persona con casco" o "furgoneta" y el pipeline localiza y sigue ese objetivo en el video de una camara fija en el borde, sin reentrenar el detector.
- Robotica de almacen: el operador delimita en la plantilla el objeto de interes (una caja, un palet, un carrito) y NanoTrack mantiene el seguimiento durante la maniobra, con YOLOE aportando la localizacion inicial.
- Control de calidad en linea: introducir por texto la clase de defecto o de pieza a inspeccionar y reutilizar el mismo detector INT8 en el acelerador Modalix sobre el flujo de camara.
- Investigacion en vision y modelos de borde: el paquete permite reproducir el pipeline completo con Neat 0.6.2 y medir el reparto de carga entre NPU y host (por ejemplo, el coste del paso `reprta` por fotograma).
- Prototipos de interfaz sobre video: demo de seguimiento activada por nombre, util para validar la latencia del encoder de texto de 16 tokens en el bucle de entrada de clases.
- Evaluacion de compilacion de modelos para SiMa.ai: los MPK generados con Model Compiler 3.0 sirven como referencia de como se resuelven precisiones mixtas (INT8 en el detector, BF16 en el rastreador) en un unico pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mAP, precision de seguimiento (por ejemplo, AUC/Success en MOT), latencia ni throughput.

## Requisitos de hardware

- Hardware objetivo: acelerador SiMa.ai Modalix, con los grafos compilados mediante Model Compiler 3.0 (build `3.0.0.dev0+master.194`) y ejecutados con Neat 0.6.2; no se puede ejecutar en GPU generica sin recompilar o reexportar los modelos desde sus proyectos upstream.
- VRAM o memoria estimada: no disponible. Como referencia de tamano, el repositorio completo de artefactos ocupa 0,2 GB.
- GPU recomendadas: no aplica al paquete tal cual; para reaprovechar los modelos en CUDA habria que partir de YOLOE (Ultralytics), MobileCLIP2 y NanoTrack v3 en sus formatos originales.
- Cabe en consumer GPU: no disponible; el despliegue documentado es en Modalix, no en GPU de consumo.
- Opciones de despliegue: Neat 0.6.2 sobre Modalix y la demo `./demo.py setup` del repositorio `justin-guth-sima/open-vocabulary-tracker`. No hay soporte declarado de vLLM, llama.cpp, Ollama ni TGI, que tampoco aplican a un pipeline de vision compilado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `justin-guth-sima/open-vocabulary-tracker-modalix` | Detector YOLOE + MobileCLIP2-B + NanoTrack v3 en MPK | no disponible | entrada 640x384; 16 tokens de texto; 16 espacios de clase | Mixta: AGPL-3.0 / solo investigacion / Apache-2.0 / MIT | Solo SiMa.ai Modalix con Neat 0.6.2 |
| YOLOE (`THU-MIG/yoloe`, paquete Ultralytics) | Detector open-vocabulary y segmentacion | no disponible | texto de prompt abierto | AGPL-3.0 | Pesos upstream, GPU/CPU en PyTorch |
| MobileCLIP2 (`apple/ml-mobileclip`) | Encoders de imagen y texto (CLIP) | variantes B, S y otras | 16 tokens en la variante B | Apple "ML Research Model" (solo investigacion) | Pesos upstream, PyTorch |
| NanoTrack (`HonglinChu/SiamTrackers`, v3) | Rastreador siames | no disponible | plantilla + region de busqueda | Apache-2.0 | Pesos upstream |

Frente a las alternativas, la unica diferencia sustantiva es el destino de ejecucion: este repositorio entrega grafos compilados y cuantizados para un acelerador concreto, mientras que los proyectos de origen ofrecen modelos entrenables e inspeccionables en PyTorch.

## Limitaciones y advertencias

- Restriccion de licencia en piezas clave: los pesos de MobileCLIP2-B se publican bajo los terminos "ML Research Model" de Apple, es decir, solo para investigacion. Cualquier uso comercial del pipeline completo requiere revisar esos terminos o sustituir el encoder de texto.
- YOLOE se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft sobre el codigo que lo integra; es un punto critico para producto cerrado.
- La licencia a nivel de repositorio no esta declarada: las licencias listadas provienen de las notas de las builds, no de las model cards upstream, segun advierte el propio autor.
- El uso esta ligado al hardware SiMa.ai Modalix y a versiones concretas de herramientas (Model Compiler 3.0 build `3.0.0.dev0+master.194`, Neat 0.6.2); un cambio de version del compilador o del runtime puede invalidar los MPK.
- El vocabulario abierto depende de 16 espacios de clase y de 16 tokens de texto, lo que limita etiquetas largas o descripciones compuestas.
- El diccionario BPE de CLIP condiciona como se tokenizan los nombres de clase; no hay datos sobre cobertura multilingue ni sobre el comportamiento con terminos fuera del vocabulario frecuente del ingles.
- No hay informacion de sesgos del detector ni de la precision del rastreador, y el repositorio no publica evaluacion cuantitativa.
- Repositorio sin traccion: 0 descargas y 0 likes, sin pipeline declarado ni idiomas declarados; no es una dependencia estable para produccion sin validacion propia.
- El seguimiento de NanoTrack opera sobre un objeto; no hay evidencia en el repositorio de soporte para multiples objetivos con reasociacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justin-guth-sima/open-vocabulary-tracker-modalix
- Demo y repositorio asociado: https://github.com/justin-guth-sima/open-vocabulary-tracker
- YOLOE (upstream): https://github.com/THU-MIG/yoloe
- YOLOE en Ultralytics: https://docs.ultralytics.com/models/yoloe/
- MobileCLIP2 (Apple): https://github.com/apple/ml-mobileclip
- NanoTrack / SiamTrackers: https://github.com/HonglinChu/SiamTrackers
- Tabla BPE de CLIP: https://github.com/openai/CLIP
