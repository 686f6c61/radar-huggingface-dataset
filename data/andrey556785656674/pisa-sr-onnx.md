# andrey556785656674/PiSA-SR-onnx

## Resumen

PiSA-SR-onnx es un paquete de modelos ONNX distribuido por el usuario andrey556785656674 que agrupa los componentes de inferencia de la aplicacion Dream Camera. No es un modelo de lenguaje, sino un conjunto heterogeneo de redes de vision: un pipeline de superresolucion basado en PiSA-SR sobre Stable Diffusion 2.1-base (UNet, VAE y embeddings del codificador de texto), un tagger de imagenes con OpenCLIP ViT-B-32-256 entrenado en DataComp, decodificadores TAESD, un modulo de superresolucion rapida Real-ESRGAN Compact y variantes optimizadas para la NPU Hexagon de Qualcomm (QNN runtime 2.42) y para el acelerador de Qualcomm AI Hub.

El repositorio ocupa 1,4 GB y se publica con licencia mixta: cada subcarpeta conserva la licencia del modelo original del que fue convertida (Apache-2.0, CreativeML Open RAIL++-M, MIT, BSD-3-Clause, CC-BY-4.0 y la licencia de Qualcomm QNN). Es relevante para desarrolladores moviles que necesitan ejecutar superresolucion y etiquetado de imagenes en Android con aceleracion NPU, sin depender de PyTorch en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes de vision: UNet + VAE de difusion (PiSA-SR sobre SD 2.1-base), ViT-B-32-256 (OpenCLIP), decodificador TAESD, PLKSR/Real-ESRGAN Compact |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Pesos de 8 bits en el tower de imagen de OpenCLIP; build w8a8 en Real-ESRGAN x4plus (Qualcomm AI Hub); 8 bits en 4xNomosWebPhoto_RealPLKSR para NPU |
| Idiomas soportados | no disponible (modelos de vision; el tagger usa etiquetas en JSON) |
| Licencia | Mixta: Apache-2.0, CreativeML Open RAIL++-M, MIT, BSD-3-Clause, CC-BY-4.0 y licencia Qualcomm QNN |
| Formato de pesos | ONNX, ficheros binarios (.bin) y JSON de etiquetas |

## Arquitectura y entrenamiento

El paquete combina varios modelos independientes. El componente principal, `pisa_sr/`, proviene de PiSA-SR (csslc/PiSA-SR), un metodo de superresolucion de imagen unico construido sobre Stable Diffusion 2.1-base: incluye el UNet, el VAE, el fichero `pisa_empty_sd.bin` con embeddings del codificador de texto para prompt vacio y `pisa_tag_sd.bin`. El etiquetado se realiza con `pisa_tagger2.onnx`, el tower de imagen de OpenCLIP ViT-B-32-256 entrenado sobre DataComp (laion/CLIP-ViT-B-32-256x256-DataComp-s34B-b86K) con pesos de 8 bits, acompanado de `pisa_tag_clip2.bin` y `pisa_tags2.json`.

El resto de carpetas aportan decodificacion y superresolucion alternativas: `taesd/` es el autoencoder TAESD de madebyollin/taesd; `fastsr/` es Real-ESRGAN Compact (realesr-general-x4v3 + wdn con denoise 0.5); `esrgan/` es Real-ESRGAN x4plus en build w8a8 de Qualcomm AI Hub; `nomos/` es 4xNomosWebPhoto_RealPLKSR (Phips, OpenModelDB) en 8 bits para la NPU Snapdragon, con las operaciones Mish y las operaciones in-place reescritas a operaciones HTP equivalentes; y `npu/` contiene el runtime Qualcomm QNN 2.42 (compilador de grafos HTP y esqueletos NPU V68-V81) tal como se distribuye en el paquete Android qnn-runtime. No se documentan datos de entrenamiento propios ni proceso de ajuste adicional por parte del autor del repositorio.

## Capacidades

- Superresolucion de imagenes mediante el pipeline PiSA-SR basado en difusion (UNet + VAE de SD 2.1-base).
- Superresolucion rapida con Real-ESRGAN Compact y Real-ESRGAN x4plus (build w8a8).
- Superresolucion 4x con 4xNomosWebPhoto_RealPLKSR optimizada para NPU Snapdragon.
- Etiquetado automatico de imagenes (image tagging) con OpenCLIP ViT-B-32-256 sobre DataComp, con salida en JSON.
- Decodificacion latente con TAESD.
- Ejecucion acelerada en NPU Hexagon mediante el runtime QNN 2.42 (esqueletos V68-V81).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Mejora de fotos en una app movil: el pipeline PiSA-SR permite ampliar y mejorar imagenes tomadas con la camara del telefono directamente en el dispositivo, sin enviar los datos a un servidor.
- Restauracion rapida de imagenes en tiempo real: Real-ESRGAN Compact y Real-ESRGAN x4plus w8a8 ofrecen superresolucion de baja latencia para vistas previas o miniaturas.
- Superresolucion 4x en dispositivos Snapdragon: 4xNomosWebPhoto_RealPLKSR en 8 bits y reescrito para HTP aprovecha la NPU Hexagon para reducir consumo y latencia.
- Etiquetado automatico de la galeria: el tagger OpenCLIP genera etiquetas JSON que permiten busqueda por contenido y clasificacion local de fotos.
- Integracion en flujos de vision por computador en Android: el runtime QNN 2.42 incluido en `npu/` permite desplegar los grafos ONNX compilados sin dependencias de PyTorch.
- Decodificacion rapida en pipelines de difusion: TAESD sustituye al VAE completo cuando se prioriza velocidad frente a fidelidad en la decodificacion latente.
- Prototipado multiplataforma: al estar en ONNX, los modelos pueden ejecutarse con ONNX Runtime en escritorio y movil antes de portar a NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1,4 GB, por lo que el pipeline PiSA-SR (UNet + VAE de SD 2.1-base) requiere del orden de varios GB de memoria en ejecucion en funcion de la resolucion de entrada.
- GPU recomendadas: no disponible; los modelos estan orientados a ejecucion en Android, con soporte especifico para NPU Hexagon (V68-V81) via QNN.
- Cabe en GPU de consumo: no disponible; las variantes w8a8 y 8 bits estan pensadas para reducir huella en movil, no se documentan requisitos de GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (incluido en Android), Qualcomm QNN runtime 2.42 (carpeta `npu/`), Qualcomm AI Hub para el build w8a8 de Real-ESRGAN.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PiSA-SR-onnx (este repo) | Paquete ONNX de vision (SR + tagging) | no disponible | no disponible | no disponible | Mixta | Hugging Face |
| PiSA-SR (csslc/PiSA-SR) | Modelo de superresolucion sobre SD 2.1-base | no disponible | no disponible | no disponible | Apache-2.0 (codigo) / CreativeML Open RAIL++-M (pesos SD) | Repositorio original |
| Real-ESRGAN | Superresolucion de imagenes | no disponible | no disponible | no disponible | BSD-3-Clause | GitHub / Hugging Face |
| 4xNomosWebPhoto_RealPLKSR | Superresolucion 4x | no disponible | no disponible | no disponible | CC-BY-4.0 | OpenModelDB |

## Limitaciones y advertencias

- Licencia mixta: cada subcarpeta tiene su propia licencia; en particular, los pesos derivados de Stable Diffusion 2.1 estan sujetos a CreativeML Open RAIL++-M, que impone restricciones de uso.
- El runtime QNN de Qualcomm se distribuye bajo su propia licencia, con terminos especificos de redistribucion.
- 4xNomosWebPhoto_RealPLKSR exige atribucion (CC-BY-4.0, autor Philip Hofmann / Phips).
- El build de Real-ESRGAN x4plus procede de Qualcomm AI Hub y esta sujeto a los terminos de modelos de Qualcomm AI Hub.
- Al ser modelos de vision, no hay capacidades de lenguaje, razonamiento ni agentes.
- No se documentan sesgos, tasas de alucinacion (no aplica) ni evaluaciones de calidad de la superresolucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La calidad de la superresolucion con PiSA-SR depende de la resolucion de entrada y del prompt (aunque se usa el embedding de prompt vacio en este paquete).

## Enlaces

- Hugging Face: https://huggingface.co/andrey556785656674/PiSA-SR-onnx
- PiSA-SR original: https://github.com/csslc/PiSA-SR
- OpenCLIP DataComp ViT-B-32-256: https://huggingface.co/laion/CLIP-ViT-B-32-256x256-DataComp-s34B-b86K
- TAESD: https://github.com/madebyollin/taesd
- Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- 4xNomosWebPhoto_RealPLKSR: https://openmodeldb.info/models/4x-NomosWebPhoto-RealPLKSR
- Qualcomm AI Hub: https://aihub.qualcomm.com
- Qualcomm QNN SDK: https://www.qualcomm.com/developer/software/qualcomm-ai-engine-direct-sdk
