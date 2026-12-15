# anan19990108/hae-s-ir-qcs8550-htp

## Resumen

HAE Small IR es un modelo de deteccion de objetos en imagenes termicas en escala de grises (LWIR) de 640 × 512 pixeles, especializado en la deteccion de personas. Lo desarrolla el usuario anan19990108 sobre el checkpoint upstream `alexshynkarenk0/hae-s-ir` y se publica como un paquete de artefactos compilados y cuantizados para despliegue en el borde: ONNX (FP32 e INT8), TFLite (FP16 e INT8) y contextos nativos QNN para el HTP v73 del Qualcomm QCS8550 con QAIRT 2.47.

El modelo resuelve el problema de ejecutar deteccion de personas sobre camaras termicas en hardware embebido con aceleracion NPU, manteniendo el preprocesado de imagen y la decodificacion de cajas en el host. Su relevancia practica esta en el empaquetado: incluye artefactos listos para el HTP del QCS8550, resultados de evaluacion con decodificacion de heatmap emparejada y ejemplos de inferencia para Linux y Android.

El modelo base es un detector de imagenes termicas de tamano pequeno (los artefactos pesan entre 0,36 MB y 1,41 MB), con entrada en escala de grises de 640 × 512, licencia MIT, idioma ingles en metadatos y pipeline `object-detection`. La cuantizacion INT8 reduce la latencia de invocacion en el HTP de aproximadamente 3,4 ms a 1,2 ms (p50) sin perdida apreciable de AP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos por heatmap; arquitectura interna no documentada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite), W8A8 QDQ INT8 (ONNX y TFLite), INT8 nativo QNN |
| Idiomas soportados | en (metadatos); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (`context_qnn.bin`, `context_int8.bin`) |
| Entrada | imagen termica en escala de grises de 640 × 512 |
| Salida | cajas, puntuaciones y clases (decodificacion de heatmap en el host) |
| Tamano de artefactos | ONNX FP32 1,25 MB; TFLite FP16 0,64 MB; QNN context 1,41 MB; ONNX INT8 0,39 MB; TFLite INT8 0,36 MB; QNN INT8 0,76 MB |
| Hardware objetivo | Qualcomm QCS8550 (HTP v73), QAIRT 2.47.0.260601 |
| Modelo base | alexshynkarenk0/hae-s-ir (revision 6997a567ad7441a3e52544428aaf8e7d3007c637) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del detector ni los datos de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a un detector de vision). Lo que si se describe es el pipeline de despliegue: el modelo opera sobre imagenes termicas LWIR en escala de grises de 640 × 512, el preprocesado de imagen y la decodificacion de cajas se ejecutan en el host, y la salida del modelo es un heatmap que se decodifica con un esquema de "plateau decoding" emparejado entre las variantes flotante e INT8 para que la comparacion de metricas sea justa.

La innovacion tecnica destacable es el empaquetado multi-formato orientado a NPU: se ofrecen contextos QNN nativos precompilados para el HTP v73 del QCS8550 (en version flotante e INT8), ademas de ONNX y TFLite con delegado QNN. Los artefactos INT8 usan cuantizacion W8A8 con entradas y salidas en FP32, lo que simplifica la integracion en aplicaciones existentes sin cambiar el tipo de los tensores de E/S. El checkpoint upstream es `hae-s-ir_lwir.onnx` y el repositorio incluye sumas SHA-256 y verificacion de procedencia en `evaluation/results.json`.

## Capacidades

- Deteccion de personas en imagenes termicas LWIR en escala de grises de 640 × 512.
- Salida de cajas delimitadoras, puntuaciones de confianza y clases, con decodificacion de heatmap en el host.
- Ejecucion en CPU (ONNX Runtime) y en NPU Qualcomm HTP v73 mediante QNN y el delegado QNN de TFLite.
- Variantes cuantizadas INT8 (W8A8) con E/S en FP32 para despliegue de baja latencia en el borde.
- Ejemplos de inferencia para Linux (TFLite INT8) y Android (flotante e INT8).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de vision.

## Casos de uso

- Vigilancia perimetral con camaras termicas: el modelo detecta personas en imagenes LWIR de 640 × 512 y puede ejecutarse en el HTP del QCS8550 con latencias p50 de ~1,2 ms en INT8, lo que permite procesar flujos de video en tiempo real en dispositivos embebidos sin GPU dedicada.
- Busqueda y rescate nocturno con drones o camaras termicas: la entrada en escala de grises LWIR y el bajo consumo de recursos permiten integrar el detector en payloads con restricciones termicas y de energia.
- Control de aforo y seguridad en edificios: el detector se integra en pipelines de video locales, con la decodificacion de cajas en el host para aplicar zonas de interes y reglas de conteo.
- Automatizacion industrial con vision termica: deteccion de presencia de operarios en zonas restringidas o junto a maquinaria caliente, usando los artefactos TFLite INT8 sobre Linux aarch64 con el delegado QNN.
- Prototipado rapido en CPU: la variante ONNX FP32 de 1,25 MB permite validar el pipeline completo (preprocesado, inferencia, decodificacion) en un portatil con ONNX Runtime antes de portar a NPU.
- Despliegue en dispositivos Android con Qualcomm: los contextos QNN nativos y los ejemplos de Android permiten cargar el modelo directamente en el HTP v73 sin recompilar, reduciendo el tiempo de integracion.
- Evaluacion comparativa de cuantizacion: los resultados publicados con decodificacion emparejada permiten usar el modelo como referencia para medir el impacto de INT8 frente a FP32 en un detector termico.

## Benchmarks y rendimiento

Resultados publicados sobre el mismo subconjunto de 100 imagenes (HIT-UAV) con decodificacion de plateau emparejada, en Linux HTP TFLite `Invoke`, 10 calentamientos:

| Variante | AP | AP50 | AP75 | Invoke p50 (ms) | Invoke p95 (ms) |
|---|---|---|---|---|---|
| Float baseline | 0,3928 | 0,7672 | 0,3923 | 3,399 | 3,433 |
| Full INT8 | 0,3924 | 0,7619 | 0,3960 | 1,199 | 1,293 |

La cuantizacion INT8 mantiene el AP practicamente identico (-0,0004) y reduce la latencia p50 de invocacion en el HTP de 3,399 ms a 1,199 ms (aproximadamente 2,8x). La model card indica que los resultados archivados cubren tambien las rutas Android INT8 ONNX y nativa. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser aplicables a un detector de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato explicito; por el tamano de los artefactos (0,36 MB a 1,41 MB) el modelo cabe holgadamente en memoria de cualquier dispositivo, incluidos microcontroladores con NPU.
- GPU recomendadas: no aplica; el objetivo es CPU (ONNX Runtime) y NPU Qualcomm HTP v73 del QCS8550.
- Cabe en consumer GPU: si, aunque no es su escenario objetivo; puede ejecutarse en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite C 2.11.1 con delegado QNN, contextos QNN nativos con QAIRT 2.47.0.260601, y ejemplos para Linux aarch64 y Android.
- Latencia y throughput estimados: p50 de 1,199 ms y p95 de 1,293 ms por invocacion en HTP con TFLite INT8; p50 de 3,399 ms y p95 de 3,433 ms en la variante flotante, medidos sobre 100 frames de HIT-UAV.
- Compatibilidad de versiones: los artefactos QNN estan compilados para QAIRT 2.47.0.260601 y HTP v73; el TFLite INT8 requiere TFLite C 2.11.1 con delegado QNN.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Despliegue en borde | Notas |
|---|---|---|---|---|---|
| HAE Small IR (este) | Detector termico LWIR | 640 × 512 gris | MIT | ONNX, TFLite, QNN HTP v73 | Artefactos INT8 de 0,36-0,76 MB; AP 0,3924 en HIT-UAV |
| alexshynkarenk0/hae-s-ir | Detector termico LWIR (upstream) | LWIR | MIT | ONNX | Checkpoint fuente sin empaquetado QNN ni INT8 |
| Otros detectores termicos de proposito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparativas publicadas frente a otros detectores termicos en la informacion proporcionada; la unica referencia directa es el checkpoint upstream, del que este repositorio deriva.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado para imagenes termicas LWIR en escala de grises de 640 × 512; no se ha validado sobre imagenes RGB, otras resoluciones ni otros espectros.
- La evaluacion publicada se limita a 100 imagenes de HIT-UAV; el AP de 0,3924 indica margen de mejora y no garantiza el rendimiento en dominios distintos (interiores, multitudes, oclusiones).
- La arquitectura interna y los datos de entrenamiento no estan documentados en la model card, lo que dificulta evaluar sesgos de dominio o condiciones de captura.
- Los artefactos QNN estan ligados a QAIRT 2.47.0.260601 y al HTP v73 del QCS8550; otras versiones de QAIRT o chips Qualcomm pueden requerir recompilacion.
- El TFLite INT8 requiere TFLite C 2.11.1 con delegado QNN; el TFLite de referencia (FP16) necesita el delegado QNN emparejado para ejecutar en HTP.
- El preprocesado y la decodificacion de cajas se ejecutan en el host; el rendimiento extremo a extremo depende tambien de esa parte del pipeline.
- Licencia MIT: permite uso comercial, pero se deben respetar los avisos de terceros incluidos en `THIRD_PARTY_LICENSES.txt` y `NOTICE`.
- El repositorio tiene 0 likes y 167 descargas en el momento de la consulta; es un artefacto reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/hae-s-ir-qcs8550-htp
- Repositorio de artefactos (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/hae-s-ir-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/alexshynkarenk0/hae-s-ir
- Checkpoint upstream: https://huggingface.co/alexshynkarenk0/hae-s-ir/blob/6997a567ad7441a3e52544428aaf8e7d3007c637/hae-s-ir_lwir.onnx
- Resultados de evaluacion: https://huggingface.co/anan19990108/hae-s-ir-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado (revision fijada): https://huggingface.co/anan19990108/hae-s-ir-htp-onnx-tflite-qnn/blob/5e134e77183704947a0e018cf7e0cdf580cf702f/README.md
