# gear-productions/gear-comp-models

## Resumen

`gear-productions/gear-comp-models` es un repositorio de solo lectura en formato ONNX que agrupa los archivos de modelos que consume el programa Gear Comp, una aplicacion de procesado de imagen y video orientada a tareas de rotoscopia, croma, matting y reduccion de ruido en RAW. No es un modelo generativo de texto ni un LLM: es un contenedor de varios modelos independientes de vision por computador (matting, segmentacion, seguimiento de puntos y denoising), cada uno en su propia carpeta y con su propia licencia. El autor es la organizacion `gear-productions` de Hugging Face y el repositorio ocupa 3,5 GB en total.

El interes del repositorio es que reune, empaquetados en ONNX, componentes de terceros bien conocidos junto con redes propias del autor: SAM 2.1 para el nodo Matte, TAPNext++ para los trackers Fast y Fine, BiRefNet para los bordes HD de sujetos, SAM para Auto Cryptomatte y una red propia de matting sobre backbone DINOv2 ViT-S/14. Las redes de denoising RAW son propias y ademas vienen integradas en la aplicacion, por lo que no requieren descarga.

El repositorio se publico el 7 de diciembre de 2026 y su ultima actualizacion es del 1 de enero de 2027. Tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de redes de vision: SAM / SAM 2.1, BiRefNet, TAPNext++, DINOv2 ViT-S/14 (backbone del matting propio) y redes propias de denoising RAW |
| Parametros totales | No disponible (no se declara el numero de parametros de los modelos) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible; los artefactos se distribuyen en formato ONNX |
| Idiomas soportados | No disponible |
| Licencia | `other` a nivel de repo; por carpeta: SAM License (`aicrypto/job32_f075_hd`), MIT (`birefnet`), Apache 2.0 (`matte/small`, `matte/base_plus`, `track/tapnextpp_256`, `track/tapnextpp_512`, `raw-denoise`) |
| Formato de pesos | ONNX; las redes propias de RAW usan extension `.gxn` (`bayer.gxn`, `xtrans_xt5.gxn`) |

Tabla de contenido del repositorio segun la model card:

| Carpeta | Uso en Gear Comp | Tamano | Licencia |
|---|---|---|---|
| `aicrypto/job32_f075_hd` | Auto Cryptomatte con bordes HD (`point_decoder.onnx`, `matting.onnx`) | 1,1 GB | SAM License; `matting.onnx` es modelo propio sobre backbone DINOv2 ViT-S/14 (Apache 2.0) |
| `birefnet` | Bordes HD de los sujetos de Auto Cryptomatte | 0,9 GB | MIT |
| `matte/small`, `matte/base_plus` | Nodo Matte (SAM 2.1) | 0,6 GB | Apache 2.0 |
| `track/tapnextpp_256`, `track/tapnextpp_512` | Guia de trackers, Fast y Fine (TAPNext++) | 0,8 GB | Apache 2.0 |
| `raw-denoise` | Deep Denoise en RAW (`bayer.gxn` para sensores 2x2, `xtrans_xt5.gxn` para X-Trans) | 11 MB | Apache 2.0 |

## Arquitectura y entrenamiento

El repositorio no contiene un unico modelo, sino varios artefactos inferidos mediante ONNX Runtime. Los componentes de terceros corresponden a familias conocidas de la literatura: SAM 2.1 para segmentacion y matting promptable, TAPNext++ para seguimiento de puntos en video, BiRefNet para segmentacion de sujetos con bordes finos y SAM para la generacion de mascaras de tipo cryptomatte a partir de anotaciones de puntos. El componente `matting.onnx` es una red propia del autor construida sobre un backbone DINOv2 ViT-S/14 con licencia Apache 2.0, segun indica el archivo `LISEZMOI.txt` de la carpeta. Las redes de denoising RAW son tambien propias y se exportan en el formato `.gxn`, con variantes especificas para patrones de Bayer 2x2 y para sensores X-Trans.

La model card no especifica datos de entrenamiento, numero de tokens de imagen, composicion del dataset ni si hubo fases de ajuste fino (RLHF, DPO o similares) en los modelos propios. Tampoco detalla hiperparametros, resolucion de entrada o tecnicas de aumentacion. La documentacion del repositorio se limita a la tabla de carpetas, los avisos de licencia por carpeta, un `MANIFEST.txt` con tamanos por archivo y un `dst.sha` con los SHA-256 correspondientes.

## Capacidades

- Segmentacion y matting de sujetos y objetos en imagen y video mediante SAM 2.1.
- Generacion de mascaras de bordes HD para Auto Cryptomatte a partir de anotaciones de puntos (`point_decoder.onnx`, `matting.onnx`).
- Separacion de bordes finos de sujetos mediante BiRefNet.
- Seguimiento de puntos a lo largo de secuencias de video con TAPNext++ en dos configuraciones de resolucion (256 y 512).
- Reduccion de ruido en archivos RAW de camara con redes especificas para mosaicos Bayer 2x2 y X-Trans.
- Ejecucion mediante ONNX, lo que permite desplegar los modelos en el runtime de Gear Comp o en cualquier entorno compatible con ONNX Runtime.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Rotoscopia en postproduccion: el nodo Matte (SAM 2.1) permite obtener mascaras iniciales de sujetos sobre planos de video y refinar con `matte/base_plus` los contornos dificiles, algo util en flujos de composicion VFX donde se necesitan alfa limpios por fotograma.
- Cryptomatte automatico: `aicrypto/job32_f075_hd` y `birefnet` generan bordes HD de objetos y sujetos a partir de anotaciones de puntos, lo que acelera la extraccion de mate de varios objetos a la vez en escenas complejas.
- Seguimiento de objetos en video: `track/tapnextpp_256` y `track/tapnextpp_512` siguen puntos concretos a lo largo del tiempo en dos niveles de detalle (Fast y Fine), aplicable a estabilizacion, tracking 2D y sincronizacion de capas.
- Limpieza de RAW: `raw-denoise` aplica denoising sobre archivos RAW con sensores Bayer 2x2 y Fujifilm X-Trans, util en pipelines de revelado que trabajan con material de alta sensibilidad.
- Preprocesado para fotografia de producto: combinar BiRefNet y SAM 2.1 para obtener recortes de producto con contornos definidos y alfa suave, reduciendo el trabajo manual en catalogos grandes.
- Investigacion sobre segmentacion y matting: al distribuirse en ONNX y con licencias abiertas en la mayoria de las carpetas, los modelos sirven de base para evaluar pipelines de matting promptable en entornos academicos o para comparar contra implementaciones originales.
- Integracion en aplicaciones de terceros: dado que el autor publica los archivos con `MANIFEST.txt` y hashes SHA-256, un desarrollador puede verificar integridad y cargar los modelos por su cuenta mediante ONNX Runtime en su propio pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia orientativa a partir del tamano en disco de cada carpeta, los modelos de SAM 2.1 requieren en torno a 0,6 GB en disco y los conjuntos mayores (`aicrypto/job32_f075_hd`, 1,1 GB; `birefnet`, 0,9 GB; trackers, 0,8 GB) deben cargarse segun el flujo de trabajo activo.
- GPU recomendadas: no disponibles. Al tratarse de artefactos ONNX, funcionan con cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML); deberia comprobarse el backend segun el sistema operativo.
- Cabe en GPU consumer: si, por los tamanos individuales por carpeta (todos por debajo de 1,2 GB en disco); la VRAM real depende del modelo cargado y de la resolucion de entrada, dato que no se publica.
- Opciones de despliegue: ONNX Runtime (integracion nativa en Gear Comp), y cualquier motor compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Los propios componentes individuales son las referencias naturales de la comparativa, ya que el repositorio empaqueta versiones ONNX de modelos publicos.

| Modelo o componente | Familia / origen | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `matte/small`, `matte/base_plus` | SAM 2.1 (Meta) | No disponible en la model card | No aplica | Apache 2.0 | Publicado en este repo y en release oficial de SAM 2.1 |
| `birefnet` | BiRefNet | No disponible en la model card | No aplica | MIT | Publicado en este repo y en su repo original |
| `track/tapnextpp_256`, `track/tapnextpp_512` | TAPNext++ | No disponible en la model card | No aplica | Apache 2.0 | Publicado en este repo y en su repo original |
| `matting.onnx` | Red propia sobre DINOv2 ViT-S/14 | No disponible | No aplica | Apache 2.0 (backbone) | Solo en este repo |
| `raw-denoise` | Redes propias (formato `.gxn`) | No disponible | No aplica | Apache 2.0 | Incluido en Gear Comp y en este repo |

No se dispone de datos comparativos de rendimiento entre estos componentes y alternativas equivalentes publicados en la informacion disponible.

## Limitaciones y advertencias

- El repositorio no es un modelo unico: es una coleccion de modelos heterogeneos con licencias diferentes por carpeta. Cualquier uso debe revisar la licencia concreta del directorio que se vaya a cargar.
- La carpeta `aicrypto/job32_f075_hd` esta sujeta a SAM License, con condiciones potencialmente restrictivas si el uso que se pretende es comercial; no se detallan en la model card.
- La model card no documenta sesgos, dominios de entrenamiento, resolucion de entrada, idioma de anotaciones ni comportamiento esperado en dominios fuera de imagen natural.
- No hay datos de benchmarks, latencias ni requisitos de hardware, por lo que cualquier cifra de rendimiento debe medirse localmente.
- El autor no publica parametros, cuantizaciones ni tamanos de contexto; solo tamanos de archivo y hashes SHA-256.
- El directorio `raw-denoise` esta integrado dentro de la aplicacion Gear Comp; sus redes se distribuyen en el formato propietario `.gxn`, lo que puede limitar su uso fuera del programa.
- No se han documentado restricciones especificas de atribucion mas alla de las licencias por carpeta; para SAM y componentes derivados conviene consultar los `LICENSE` y `NOTICE` que acompanan a cada archivo.
- Al tener 0 descargas y 0 likes, el repositorio no tiene aun validacion de la comunidad; conviene aplicar pruebas propias antes de integrarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gear-productions/gear-comp-models
