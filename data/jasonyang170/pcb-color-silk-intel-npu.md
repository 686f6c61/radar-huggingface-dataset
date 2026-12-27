# JasonYANG170/PCB-Color-Silk-Intel-NPU

## Resumen

PCB-Color-Silk Intel NPU es una variante optimizada para aceleracion por NPU de Intel del proyecto PCB-Color-Silk, publicado por JasonYANG170. No es un modelo generativo de texto ni de imagenes al uso: es un modelo de puntuacion de composicion (layout) entrenado especificamente para decidir donde colocar una ilustracion (silk screen) sobre una placa de circuito impreso a partir de la geometria de la placa: contorno, pads, taladros, ranuras y posiciones de componentes.

El flujo de trabajo combina este modelo de layout con un generador de imagen (FLUX.2 Klein, ejecutado mediante stable-diffusion.cpp con Qwen3 y VAE) y herramientas de procesado geometrico en CPU, con el objetivo de producir un PNG transparente importable directamente en el editor de PCB EasyEDA (JLCEDA) Professional como capa de serigrafia superior. El paquete OpenVINO de esta variante contiene exclusivamente el modelo de composicion, no los pesos de difusion.

Su relevancia radica en que demuestra un caso de uso vertical de IA local en el dominio EDA (diseño electronico): la inferencia de la puntuacion de composicion se ejecuta en la NPU integrada (Intel AI Boost) de un Core Ultra 9 275HX, con errores numericos frente a la implementacion de referencia en NumPy del orden de 0.0008 en NPU y 0.0018 en GPU integrada. El repositorio no indica parametros, arquitectura ni licencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se especifica en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato OpenVINO IR: layout.xml y layout.bin) |
| Idiomas soportados | chino (zh) para las instrucciones de uso; el modelo opera sobre imagenes y geometria de placa |
| Licencia | no disponible |
| Formato de pesos | OpenVINO IR (xml + bin) |
| Pipeline | image-to-image |
| Libreria | openvino |
| Tamano del repositorio | 0.0 GB en Hugging Face (pesos del modelo de layout referenciados en models/intel/) |
| Aceleracion soportada | Intel NPU (NPU.0), Intel GPU (GPU.0), CPU |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo de layout: la model card unicamente indica que fue entrenado por el autor para el proyecto ("OpenVINO IR solo gestiona el modelo de layout entrenado para este proyecto") y que se exporta a formato OpenVINO IR con dos ficheros, `layout.xml` y `layout.bin`, que deben colocarse en el mismo directorio. No se han publicado datos sobre numero de parametros, capas, mecanismo de atencion ni tipo de red.

Respecto al entrenamiento, solo se enlaza un documento de metodologia (`docs/layout.md`) sin que la model card incluya cifras de tokens, composicion del dataset, uso de RLHF o DPO, ni detalles de la funcion de perdida. Si se documenta la verificacion numerica del export: frente a la implementacion original en NumPy del propio autor, el error absoluto maximo es de 0.00080228 en NPU.0, 0.00183428 en GPU.0 y 0.000000477 en CPU (Core Ultra 9 275HX). Ademas, al aplicar el mismo encuadre a la ilustracion de ejemplo, la imagen PNG final producida por las tres rutas (NPU, GPU y CPU) es byte a byte identica a la generada por la version NumPy local. Los datos completos de validacion se publican en `models/intel/validation.json`.

## Capacidades

- Puntuacion de composicion (layout scoring): dado un contorno de placa, pads, taladros, ranuras y posiciones de componentes, el modelo puntua posibles encuadres de una ilustracion sobre la placa.
- Generacion de encuadre para toda la placa: selecciona el posicionamiento de la ilustracion antes del render final.
- Integracion con generacion text-to-image: el flujo completo admite un preset de texto (`--preset mountains`) que genera la ilustracion via FLUX.2 Klein y despues la compone sobre la placa.
- Salida en PNG transparente apta para importacion en EasyEDA Professional como capa de serigrafia superior.
- Ejecucion local en hardware Intel: NPU (Intel AI Boost), iGPU (Intel Graphics) o CPU, con OpenVINO.
- Interfaz de linea de comandos (`run_device.py`) y modulo de validacion de resultados (`pcb_silk.check_png`).
- No consta soporte de tool calling, agentes, razonamiento multi-paso, vision general, audio ni otras capacidades fuera del ambito EDA/serigrafia.

## Casos de uso

- Personalizacion de placas para proyectos de aficionados: un fabricante de PCBs puede aplicar una ilustracion artistica (paisaje, motivo grafico, logotipo) sobre la serigrafia superior seleccionando automaticamente un encuadre que respete pads y taladros; el modelo puntua la composicion y el flujo produce un PNG transparente importable en EasyEDA.
- Prototipado rapido con Intel Core Ultra: desarrolladores con un portatil Core Ultra pueden ejecutar todo el pipeline en local (NPU para layout, iGPU para difusion, CPU para geometria y verificacion), sin depender de servicios en la nube; la model card reporta 215.32 segundos para el flujo completo de generacion desde prompt en cuatro pasos.
- Diseno de placas de coleccion o ediciones limitadas: aplicar ilustraciones generadas por texto (por ejemplo, un motivo de montanas) sobre placas de tamano reducido como la de ejemplo (44 x 22 mm), con registro de dimensiones segun las medidas reales de la placa.
- Integracion en pipelines de fabricacion: automatizar la generacion de la capa de serigrafia para lotes de placas personalizadas, validando la salida con `python -m pcb_silk.check_png` antes de exportar a Gerber.
- Evaluacion de aceleracion en NPU de Intel para tareas de vision/geometria: util como referencia para equipos que quieran medir la viabilidad de inferencia OpenVINO en NPU frente a GPU y CPU (errores y tiempos publicados en `models/intel/validation.json` y `docs/device_metrics.json`).
- Docencia y demostracion de IA local en EDA: el ejemplo publico con Gerber, JSON de placa y captura de importacion en EasyEDA permite explicar un flujo completo de diseño asistido por IA sin conexion a servidores externos.
- Portabilidad a otras plataformas: el mismo proyecto ofrece variantes para Rockchip RK3576/RK3588 (RKNN) y una version general, lo que permite reutilizar el modelo de layout en placas embebidas para dispositivos de fabricacion in situ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye la tabla de verificacion numerica del export a OpenVINO frente a la implementacion de referencia en NumPy:

| Dispositivo de composicion | Dispositivo de ejecucion OpenVINO | Error absoluto maximo |
|---|---|---:|
| Intel AI Boost | NPU.0 | 0.00080228 |
| Intel Graphics | GPU.0 | 0.00183428 |
| Core Ultra 9 275HX | CPU | 0.000000477 |

Ademas se indica que la misma ilustracion de ejemplo produce el mismo PNG byte a byte con los tres dispositivos, y que el flujo completo desde prompt (text-to-image + composicion, 4 pasos) tardo 215.32 segundos, medido en el equipo de pruebas del autor.

## Requisitos de hardware

- Modelo de layout: se ejecuta en Intel NPU (AI Boost), iGPU (Intel Graphics) o CPU; requiere drivers que permitan a OpenVINO reconocer la NPU para el uso por defecto (el comando falla si el dispositivo no esta disponible; se puede seleccionar `--layout-device intel-gpu` o `--layout-device intel-cpu`).
- Entorno de referencia: Windows, Python 3.12 o superior, Core Ultra 9 275HX con Intel AI Boost e Intel Graphics en el equipo de pruebas del autor.
- VRAM/ memoria: no se especifica cuanta memoria necesita el modelo de layout; el peso de los ficheros `layout.xml` y `layout.bin` no se indica, aunque el tamano del repositorio en Hugging Face figura como 0.0 GB.
- Generacion text-to-image opcional: requiere descargar unos 5.27 GB de pesos preentrenados (FLUX.2 Klein, Qwen3, VAE) para stable-diffusion.cpp; se puede ejecutar en Vulkan (iGPU, `--backend vulkan1` en el ejemplo) o en CPU (`--backend cpu`).
- Despliegue: OpenVINO para el modelo de layout (`run_device.py`, `requirements-intel.txt`); stable-diffusion.cpp (`sd-cli.exe`) para la difusion; CPU para geometria, descarga en memoria y verificacion de PNG.
- Latencia y throughput: no se publican tiempos aislados de la puntuacion de layout; el dato reportado (215.32 s para el flujo completo con 4 pasos de difusion) no sirve para estimar el coste de una sola puntuacion.

## Comparativa con modelos similares

| Modelo | Enfoque | Plataforma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCB-Color-Silk Intel NPU (este) | Puntuacion de layout de serigrafia sobre PCB + render PNG | Intel NPU/GPU/CPU via OpenVINO | OpenVINO IR | no disponible | Hugging Face: JasonYANG170/PCB-Color-Silk-Intel-NPU |
| PCB-Color-Silk (general) | Igual, version generica | No especificada | no disponible | no disponible | Hugging Face: JasonYANG170/PCB-Color-Silk |
| PCB-Color-Silk RKNN | Igual, para Rockchip RK3576/RK3588 | NPU Rockchip via RKNN | RKNN | no disponible | Hugging Face: JasonYANG170/PCB-Color-Silk-RKNN |
| Generadores de imagen genericos (p. ej. FLUX.2 Klein) | Texto a imagen; no optimizan composicion sobre PCB | GPU/CPU/Vulkan | stable-diffusion.cpp y otros | no disponible en esta ficha | Usados como componente dentro del propio pipeline |

No se identifican en la informacion proporcionada otros modelos de composicion de serigrafia sobre PCB para comparar con datos de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- No se declara licencia: no puede asumirse permiso de uso comercial, modificacion o redistribucion. Es un riesgo relevante para produccion.
- El repositorio aparece con 0 descargas y 0 likes y con fecha de creacion 2026-12-27, por lo que no hay evidencia publica de uso en produccion, mantenimiento o soporte de la comunidad.
- Sesgos y robustez: el modelo se ha verificado con una placa de ejemplo de 44 x 22 mm y presets concretos; no se documenta comportamiento con placas de otras dimensiones, densidades de componentes o geometrias no vistas. La model card avisa de que dimensiones diferentes requieren recalibrar con el tamano real de la placa.
- Riesgo de alucinacion/artefactos: el modelo no genera la ilustracion (la delega en FLUX.2 Klein); los fallos de composicion pueden derivar en solapamiento con pads o zonas no imprimibles, y el autor indica que dispositivos y drivers distintos pueden producir diferencias en los detalles de la imagen final.
- Idiomas y entrada: la documentacion y los tags apuntan solo a chino (zh); no se garantiza documentacion en otras lenguas.
- Dependencia de hardware Intel y drivers: el uso por defecto exige que OpenVINO detecte la NPU; en otros equipos hay que forzar GPU o CPU, y no se documenta el impacto de ese cambio en el resultado ni en la latencia.
- El paquete OpenVINO IR no incluye los generadores de imagen: para el flujo completo hace falta descargar unos 5.27 GB adicionales de pesos de terceros cuyas licencias no se detallan en la model card.
- El tiempo de 215.32 s corresponde a un flujo completo en el equipo del autor; no es representativo de otros hardware, y no se aporta latencia del modelo de layout aislado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JasonYANG170/PCB-Color-Silk-Intel-NPU
- Version general: https://huggingface.co/JasonYANG170/PCB-Color-Silk
- Version RKNN (RK3576 / RK3588): https://huggingface.co/JasonYANG170/PCB-Color-Silk-RKNN
- Guia completa: GUIDE.md (en el repositorio del modelo en Hugging Face)
- Documentacion de despliegue y evaluacion OpenVINO: docs/intel.md
- Metodologia de entrenamiento del layout: docs/layout.md
- Conversion de Gerber e importacion en EasyEDA: docs/board-format.md
- Metricas por dispositivo: docs/device_metrics.json
- Validacion numerica (errores y checksums): models/intel/validation.json
- Ejemplos y preview: examples/intel/preview.png, examples/intel/import.png, examples/intel/report.json
- Registro de medicion: examples/intel/report.json
