# AXERA-TECH/yolo26

## Resumen

AXERA-TECH/yolo26 es un paquete de pesos YOLO26 convertidos y cuantizados a INT8 (u8) para su ejecucion sobre las NPU de la plataforma Axera. Lo publica la cuenta de Hugging Face de AXERA-TECH, el equipo vinculado al ecosistema de aceleradores Axera, y toma como base el modelo YOLO26 de Ultralytics, orientado a deteccion de objetos en tiempo real. El problema que resuelve es practico: ofrecer artefactos listos para desplegar en hardware de borde (SoC y tarjetas aceleradoras Axera) sin que el usuario tenga que ejecutar el proceso de conversion con Pulsar2.

El repositorio incluye variantes para cinco escalas del modelo (n, s, m, l y x) en formato axmodel para AX650N/AX8850, AX630C, AX637 y AX615, ademas de los ONNX de referencia y scripts de inferencia y evaluacion sobre COCO val2017. El tamano del repositorio es de 0,8 GB. La relevancia actual esta en el segmento de vision por computador en el borde: la model card documenta latencias de 1,378 ms a 20,405 ms segun la escala en AX650N en modo NPU3, con precision mAP50 entre 0,533 y 0,730.

La ficha describe un modelo de deteccion de objetos, no un modelo de lenguaje: no hay parametros de contexto, cuantizacion GGUF ni capacidades de generacion de texto. Los campos de la plantilla que no aplican se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics YOLO, red de deteccion de objetos); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | INT8 (u8), generada con Pulsar2 4.2 |
| Idiomas soportados | en (etiqueta declarada por el autor) |
| Licencia | AGPL-3.0 |
| Formato de pesos | axmodel (NPU Axera), ONNX (referencia) |
| Escalas disponibles | yolo26n, yolo26s, yolo26m, yolo26l, yolo26x |
| Plataformas soportadas | AX650N/AX8850, AX630C, AX637, AX615 |
| Tarea (pipeline) | object-detection |

## Arquitectura y entrenamiento

La model card identifica el modelo base como YOLO26 de Ultralytics y describe el artefacto como una conversion de YOLOv26 a la NPU de Axera con cuantizacion u8 (INT8). No se detallan en la informacion disponible la arquitectura interna (bloques, cabezas de deteccion, mecanismos de asignacion de etiquetas), el numero de parametros por escala ni los datos de entrenamiento originales del modelo base (tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas). Tampoco se documenta si el entrenamiento del modelo base emplea decodificacion especulativa o attention linear, ya que no es un modelo autoregresivo.

Lo que si se documenta es el proceso de cuantizacion y su impacto medido: sobre COCO val2017, la precision del ONNX oficial es aproximadamente entre 0,4 y 0,9 puntos porcentuales inferior a la publicada por Ultralytics, y la perdida adicional de la cuantizacion a axmodel resulta menor que esa desviacion. La tabla de rendimiento en AX650N (modo NPU3) reporta mAP50 de 0,533 (yolo26n), 0,619 (s), 0,684 (m), 0,698 (l) y 0,730 (x), frente a 0,557, 0,646, 0,698, 0,715 y 0,741 del ONNX de referencia. El consumo de memoria CMM va de 3,26 MB a 70,4 MB.

## Capacidades

- Deteccion de objetos en imagenes: salida de cajas delimitadoras con clase y puntuacion de confianza (ejemplo en la model card sobre `bus.jpg`: 5 detecciones, con `bus` al 94 % y cuatro `person` entre el 94 % y el 50 %).
- Inferencia en NPU Axera mediante ficheros axmodel cuantizados a INT8, con latencias documentadas por plataforma.
- Evaluacion reproducible sobre COCO val2017: los scripts `src/infer/yolo26_infer_onnx.py`, `src/infer/yolo26_infer_axmodel.py` y `src/tool/evaluate_yolo26.py` permiten volcar salidas densas (`raw_outputs.npz`, `manifest.json`, `image_ids.json`) y comparar metricas ONNX frente a axmodel, incluida la consistencia uno a uno por imagen.
- Diagnostico de tensores: modo `--debug` con volcado NPZ para inspeccionar salidas densas en imagen unica.
- Exportacion y conversion propias mediante la herramienta Pulsar2 (documentacion enlazada) y el repositorio ax-samples.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, vision multimodal con componentes de lenguaje, audio ni modo de razonamiento.

## Casos de uso

- Deteccion de personas y vehiculos en camaras de trafico en el borde: con yolo26n en AX650N a 726 FPS y 1,378 ms de latencia por imagen, un SoC puede procesar varias fuentes de video de forma simultanea; yolo26x, con 41 FPS, cubre escenarios de mayor exigencia de precision (mAP50 de 0,730).
- Control de aforo y seguridad en interiores: los modelos l y m (90 y 116 FPS en AX650N) permiten contar personas en flujos de camara con margen de sobra y con CMM de 33,88 MB y 27,6 MB respectivamente.
- Dispositivos de bajo consumo basados en AX630C o AX615: con latencias de 6,309 ms (yolo26n, modo npu2) en AX630C y 9,706 ms (yolo26n, npu2) en AX615, resultan adecuados para camaras IP o kits embebidos donde AX650 no sea viable.
- Inspeccion visual industrial: yolo26m o yolo26l sobre M.2 Accelerator card o LLM8850 en un PC industrial, con 8,644 ms y 11,174 ms por inferencia, para deteccion de defectos en linea de produccion.
- Reproduccion y auditoria de resultados: los scripts de evaluacion sobre COCO val2017 permiten medir la perdida real de cuantizacion en el hardware concreto antes de desplegar, comparando el archivado ONNX y el AX con consistencia por imagen.
- Formacion y prototipado con Ultralytics: al incluir ONNX de entrada 640x640 y scripts en Python independientes, se puede desarrollar en estacion de trabajo con el entorno virtual del proyecto y trasladar despues el axmodel a placa.
- Comparativa de cuantizacion entre versiones de Pulsar2: la model card fija la version 4.2 como compatible, lo que permite usar el mismo pipeline para validar regresiones de precision tras cambios de herramienta.

## Benchmarks y rendimiento

AX650N (modo NPU3), segun la model card:

| Modelo | ONNX (mAP50) | AXModel (mAP50) | FPS | CMM (MB) | Latencia (ms) |
|---|---|---|---|---|---|
| yolo26n | 0,557 | 0,533 | 726 | 3,26 | 1,378 |
| yolo26s | 0,646 | 0,619 | 316 | 10,2 | 3,166 |
| yolo26m | 0,698 | 0,684 | 116 | 27,6 | 8,644 |
| yolo26l | 0,715 | 0,698 | 90 | 33,88 | 11,174 |
| yolo26x | 0,741 | 0,730 | 41,0 | 70,4 | 20,405 |

AX630C (latencia en ms):

| Modelo | Latencia (ms) |
|---|---|
| yolo26n_npu1.axmodel | 10,706 |
| yolo26s_npu1.axmodel | 23,188 |
| yolo26n_npu2.axmodel | 6,309 |
| yolo26s_npu2.axmodel | 16,347 |

AX637 (latencia en ms):

| Modelo | Latencia (ms) |
|---|---|
| yolo26n | 4,059 |
| yolo26s | 10,933 |

AX615 (latencia en ms):

| Modelo | Latencia (ms) |
|---|---|
| yolo26n_npu1.axmodel | 15,937 |
| yolo26s_npu1.axmodel | 53,186 |
| yolo26n_npu2.axmodel | 9,706 |
| yolo26s_npu2.axmodel | 22,767 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible, dado que se trata de un modelo de deteccion de objetos y no de lenguaje. Tampoco se reportan metricas COCO completas (mAP50-95) en la model card, solo mAP50.

## Requisitos de hardware

- No se ejecuta en GPU convencional: los artefactos son axmodel y requieren NPU Axera. La inferencia ONNX de referencia si puede ejecutarse en una maquina de desarrollo con Python.
- Plataformas con latencia documentada: AX650N/AX8850 (M4N-Dock / 爱芯派Pro, M.2 Accelerator card LLM-8850), AX630C (爱芯派2, Module-LLM, LLM630 Compute Kit), AX637 y AX615.
- Huella de memoria en NPU: CMM de 3,26 MB (yolo26n) a 70,4 MB (yolo26x) en AX650N.
- Existen dos modos de ejecucion en AX630C y AX615 (npu1 y npu2); npu2 reduce la latencia aproximadamente a la mitad en los casos documentados (por ejemplo, yolo26s pasa de 23,188 ms a 16,347 ms en AX630C).
- Opciones de despliegue: runtime nativo de Axera con el binario `ax_yolo26` (carpeta `install_650`), scripts Python `yolo26_infer_axmodel.py` en placa y `yolo26_infer_onnx.py` en estacion de desarrollo. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Rendimiento estimado: 726 FPS y 1,378 ms por imagen para yolo26n en AX650N; 41 FPS y 20,405 ms para yolo26x en la misma plataforma.
- No cabe en GPU de consumo como RTX 4090 en su forma axmodel; para ONNX FP32 se puede ejecutar en CPU o GPU generica con ONNX Runtime, aunque no se publican latencias para ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/yolo26 (esta ficha) | no disponible | no aplica | mAP50 0,533-0,730 en AXModel AX650N; 41-726 FPS | AGPL-3.0 | Hugging Face, 44 descargas, 1 like |
| YOLO26 (Ultralytics, ONNX de referencia) | no disponible | no aplica | mAP50 0,557-0,741 | AGPL-3.0 (segun el paquete publicado) | ONNX referenciado en la model card |
| Otras conversiones de YOLO a NPU Axera (ax-samples) | no disponible | no aplica | no disponible | no disponible | Repositorio AXERA-TECH/ax-samples |

No se dispone en la informacion proporcionada de comparativas con otras familias de deteccion (por ejemplo, variantes de YOLO11 u otros detectores) sobre la misma NPU, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- La licencia AGPL-3.0 impone obligaciones de copyleft: si se distribuye el modelo o software derivado en red, hay que liberar el codigo fuente correspondiente. Es un punto critico para uso comercial en producto cerrado.
- La cuantizacion INT8 reduce la precision respecto al ONNX de referencia (por ejemplo, de 0,741 a 0,730 mAP50 en yolo26x y de 0,557 a 0,533 en yolo26n); el impacto debe validarse en el dominio concreto de aplicacion.
- La model card no publica mAP50-95 ni metricas por clase, por lo que la evaluacion fina de falsos positivos y negativos queda en manos del usuario.
- Solo se declara el idioma ingles en los metadatos; no hay informacion sobre sesgos del dataset de entrenamiento del modelo base ni sobre el rendimiento en escenarios con condiciones adversas (iluminacion, oclusion, dominios no COCO).
- Riesgo de alucinacion en el sentido de detecciones espurias por umbrales de confianza bajos (en el ejemplo se reporta una persona con 50 % de confianza): es necesario ajustar el umbral en produccion.
- Dependencia de la version de Pulsar2 4.2 para la conversion; otras versiones pueden no ser compatibles.
- El despliegue esta restringido al ecosistema Axera: no hay pesos en safetensors, GGUF ni formatos para GPU generica.
- No se documentan garantias de mantenimiento ni actualizaciones periodicas del repositorio.
- La cuenta publica solo 44 descargas y 1 like, lo que indica una adopcion muy baja y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/yolo26
- Repositorio ax-samples de AXera: https://github.com/AXERA-TECH/ax-samples
- Documentacion de Pulsar2: https://pulsar2-docs.readthedocs.io/en/latest/pulsar2/introduction.html
- Pagina oficial de YOLO26 en Ultralytics Platform (fuente de los datos ONNX mAP50): https://platform.ultralytics.com/ultralytics/yolo26/
- Documentacion de M4N-Dock (爱芯派Pro): https://wiki.sipeed.com/hardware/zh/maixIV/m4ndock/m4ndock.html
- Documentacion de M.2 Accelerator card LLM-8850: https://docs.m5stack.com/en/ai_hardware/LLM-8850_Card
- Documentacion de 爱芯派2: https://axera-pi-2-docs-cn.readthedocs.io/zh-cn/latest/index.html
- Documentacion de Module-LLM: https://docs.m5stack.com/zh_CN/module/Module-LLM
- Documentacion de LLM630 Compute Kit: https://docs.m5stack.com/zh_CN/core/LLM630%20Compute%20Kit
