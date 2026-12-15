# blackora/hotosm-highway-260-weights

## Resumen

`blackora/hotosm-highway-260-weights` es un paquete de pesos de inferencia publicado por el usuario `blackora` en Hugging Face, orientado a la extraccion de carreteras mediante segmentacion de imagenes (pipeline `image-segmentation`). No es un unico modelo, sino una coleccion de 13 checkpoints en formato PyTorch (`.pt`) que se cargan desde el script `download_weights.sh` de un paquete de codigo de solucion; el repositorio reproduce la estructura de la carpeta `weights/` de dicho paquete e incluye un fichero `MD5SUMS.txt` con las sumas de comprobacion.

El conjunto combina cinco cabezales de segmentacion y deteccion de finales de carretera basados en EVA02-L, dos segmentadores DINOv2-L, dos segmentadores U-Net con encoder ConvNeXtV2-B, y cuatro clasificadores de teselas (tile classifiers) que actuan como compuertas: ConvNeXtV2-B, EfficientNet-B0, Swin-B y ConvNeXt-B. Los datos de entrenamiento proceden del conjunto de entrenamiento de una competicion y de SpaceNet 3 Roads (CC BY-SA 4.0) para el preentrenamiento de los encoders de segmentacion.

Su relevancia es acotada: se trata de un artefacto de competicion con 0 descargas y 0 likes en el momento de la consulta, sin model card descriptiva de uso, sin idiomas declarados y con licencias heterogeneas por componente (MIT, Apache-2.0, CC BY-NC 4.0 y componentes sin licencia declarada). El tamano del repositorio es de 10,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 13 checkpoints: segmentadores EVA02-L, DINOv2-L y U-Net con encoder ConvNeXtV2-B; clasificadores de teselas ConvNeXtV2-B, EfficientNet-B0, Swin-B y ConvNeXt-B |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en `.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Mixta (`mixed`): MIT, Apache-2.0, CC BY-NC 4.0 y componentes sin licencia |
| Formato de pesos | PyTorch (`.pt`) |

Detalle de licencias por fichero segun la model card:

| Fichero | Modelo | Licencia del backbone |
|---|---|---|
| `seg/evafullori.pt`, `seg/evalowfulloj.pt`, `seg/evasn3.pt`, `seg/evalowori.pt`, `seg/end_r10.pt` | Segmentacion EVA02-L / cabeza de final de carretera | MIT |
| `seg/dinoori.pt`, `seg/dinosn3.pt` | Segmentacion DINOv2-L | Apache-2.0 |
| `seg/unetori.pt`, `seg/unet.pt` | U-Net con encoder ConvNeXtV2-B | CC BY-NC 4.0 (no comercial) |
| `cls/gate_convnextv2_base.pt` | Clasificador de teselas ConvNeXtV2-B | CC BY-NC 4.0 (no comercial) |
| `cls/gate_efficientnet_b0.pt` | Clasificador de teselas EfficientNet-B0 | Ninguna (entrenado desde inicializacion aleatoria) |
| `cls/all_swinb_ctx64.pt` | Clasificador de teselas Swin-B | MIT |
| `cls/all_cnb_ctx128.pt` | Clasificador de teselas ConvNeXt-B | Apache-2.0 |

## Arquitectura y entrenamiento

La solucion es un ensamblado heterogeneo de modelos de vision. La parte de segmentacion emplea tres familias de encoder: EVA02-L (cinco checkpoints, incluida una cabeza especifica de deteccion de finales de carretera, `end_r10.pt`), DINOv2-L (dos checkpoints) y U-Net con encoder ConvNeXtV2-B (dos checkpoints). La parte de clasificacion usa cuatro clasificadores de teselas que actuan como compuertas de filtrado previo o posterior: ConvNeXtV2-B, EfficientNet-B0, Swin-B con contexto 64 y ConvNeXt-B con contexto 128, segun los nombres de fichero (`ctx64`, `ctx128`).

No se especifica en la informacion disponible el numero de parametros, la resolucion de entrada, el numero de clases de salida, la funcion de perdida ni el esquema de entrenamiento (epocas, aumentos de datos, optimizador). Los datos de entrenamiento declarados son el conjunto de entrenamiento de la competicion y SpaceNet 3 Roads (CC BY-SA 4.0) para el preentrenamiento de los encoders de segmentacion. El clasificador EfficientNet-B0 se entrena desde inicializacion aleatoria. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a un modelo de segmentacion.

## Capacidades

- Segmentacion de imagenes para extraccion de carreteras a partir de imagenes de satelite o aerea.
- Deteccion de finales de carretera mediante una cabeza dedicada (`seg/end_r10.pt`).
- Clasificacion de teselas para filtrar regiones candidatas antes o despues de la segmentacion.
- Inferencia con multiples backbones (EVA02-L, DINOv2-L, ConvNeXtV2-B, Swin-B, ConvNeXt-B) para ensamblado o consenso.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, function calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.
- No hay soporte declarado de audio ni de video.

## Casos de uso

- Extraccion de red viaria a partir de ortoimagenes: el ensamblado de segmentadores EVA02-L y DINOv2-L puede producir mascaras de carretera sobre teselas de imagen aerea, y los clasificadores de teselas descartan regiones sin carretera antes de la segmentacion para reducir coste computacional.
- Actualizacion de cartografia vectorial: las mascaras de segmentacion pueden rasterizarse y vectorizarse para comparar con bases de datos de carreteras existentes y detectar tramos nuevos o desaparecidos.
- Analisis de accesos y finales de carretera: la cabeza `end_r10.pt` permite localizar puntos terminales de la red, util para inventarios de caminos rurales o control de cambios en infraestructura.
- Control de calidad de datos de competicion: los checkpoints pueden usarse como referencia para evaluar el rendimiento de un pipeline propio sobre el conjunto de entrenamiento de la competicion.
- Preprocesado en pipelines de teledeteccion: el clasificador Swin-B con contexto 64 y el ConvNeXt-B con contexto 128 pueden actuar como etapa de filtrado de teselas en un flujo de procesamiento por lotes de imagenes de satelite.
- Investigacion en segmentacion de carreteras: los pesos permiten reproducir o comparar arquitecturas (EVA02-L frente a DINOv2-L frente a U-Net ConvNeXtV2-B) sobre SpaceNet 3 Roads y sobre el conjunto de la competicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 10,6 GB en disco para 13 checkpoints; los backbones EVA02-L y DINOv2-L son los componentes mas pesados y, en precision FP32, cada uno puede requerir del orden de varios GB de VRAM, pero no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. Por el tamano de los backbones (EVA02-L, DINOv2-L, Swin-B, ConvNeXt-B), se requiere una GPU con memoria suficiente para el backbone mas grande; no se indica un modelo concreto.
- Cabe en GPU de consumo: no disponible. No se confirma ni descarta su ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: los pesos estan en formato PyTorch (`.pt`) y se cargan mediante el script `download_weights.sh` del paquete de codigo de la solucion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de segmentacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada. Como referencia de categoria, la tarea de extraccion de carreteras en imagenes de satelite se aborda habitualmente con segmentadores basados en U-Net, DeepLabV3+ o backbones de vision como ResNet, Swin o ConvNeXt, pero no se han facilitado metricas de este paquete frente a alternativas concretas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `blackora/hotosm-highway-260-weights` | no disponible | no aplica | no disponible | Mixta (MIT, Apache-2.0, CC BY-NC 4.0, sin licencia) | Hugging Face, 0 descargas |
| Alternativas de segmentacion de carreteras | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al entrenarse con el conjunto de una competicion y con SpaceNet 3 Roads, el rendimiento puede degradarse fuera de las condiciones de captura, resolucion y region geografica de esos datos.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la segmentacion, sin metricas publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no aplica; es un modelo de vision sin capacidades linguisticas declaradas.
- Restricciones de licencia para uso comercial: la licencia es mixta y varios componentes (`seg/unetori.pt`, `seg/unet.pt` y `cls/gate_convnextv2_base.pt`) estan bajo CC BY-NC 4.0, lo que prohibe el uso comercial de esos ficheros. `cls/gate_efficientnet_b0.pt` no declara licencia. Cualquier uso comercial debe limitarse a los componentes MIT o Apache-2.0 o requerir autorizacion expresa.
- Caveats para produccion: el repositorio no incluye model card de uso, no declara parametros, resolucion de entrada ni clases de salida, y depende de un script externo (`download_weights.sh`) y de un paquete de codigo no enlazado en la informacion disponible. El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion por la comunidad.
- Los pesos estan en `.pt`, formato que requiere PyTorch y no es directamente compatible con runtimes de inferencia ligeros sin conversion.

## Enlaces

- Hugging Face: https://huggingface.co/blackora/hotosm-highway-260-weights
- SpaceNet 3 Roads (dataset de preentrenamiento citado, CC BY-SA 4.0): no se proporciona URL en la informacion disponible.
- Paquete de codigo de la solucion (referenciado por `download_weights.sh`): no se proporciona URL en la informacion disponible.
- Paper, blog, repositorio o demo adicionales: no disponible.
