# anan19990108/hae-s-ir-htp

## Resumen

HAE Small IR — ONNX / TFLite / QNN es un paquete de artefactos de despliegue para un modelo de deteccion de objetos en imagenes termicas, derivado del checkpoint `hae-s-ir_lwir.onnx` del repositorio `alexshynkarenk0/hae-s-ir`. El modelo detecta personas en imagenes termicas en escala de grises de 640 × 512 pixeles, con el preprocesado de imagen y la decodificacion de cajas ejecutandose en el host. Lo publica el usuario `anan19990108` como una distribucion orientada a IA en el borde (edge AI), con variantes en ONNX, TFLite y contextos nativos QNN para el acelerador HTP de Qualcomm.

El modelo base es un detector pequeno (los artefactos pesan entre 0,36 MB y 1,41 MB segun formato y precision), cuantizado a INT8 en varias de sus variantes. La relevancia de esta ficha no reside en la arquitectura del detector en si, sino en la cadena de herramientas y artefactos proporcionados: pesos FP32, FP16, W8A8 QDQ y contextos QNN precompilados para el SoC QCS8550 (HTP v73) con QAIRT 2.47.0.260601. Esto permite desplegar el detector en dispositivos Android y Linux aarch64 con aceleracion hardware sin necesidad de recompilar el grafo.

La licencia es MIT y el idioma declarado es ingles (las etiquetas de clase y la documentacion), aunque la tarea es de vision por computador y no depende del idioma de entrada. El repositorio tiene 167 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos; el autor no detalla la topologia interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 640 × 512 pixeles en escala de grises) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite), W8A8 QDQ (ONNX INT8), W8A8 (TFLite INT8), W8A8 con contexto nativo QNN INT8 |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (`context_qnn.bin`, `context_int8.bin`) |

## Arquitectura y entrenamiento

El autor no documenta la arquitectura interna del detector en la model card. Se trata de un modelo de deteccion de objetos para imagenes termicas (LWIR) en escala de grises de 640 × 512 pixeles, con una unica tarea declarada: detectar personas. El checkpoint de origen es `hae-s-ir_lwir.onnx` del repositorio `alexshynkarenk0/hae-s-ir`, revision `6997a567ad7441a3e52544428aaf8e7d3007c637`, tambien bajo licencia MIT.

No se proporcionan datos sobre el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a un detector de vision). La innovacion tecnica destacable de esta publicacion es la cadena de cuantizacion y empaquetado: se ofrecen artefactos W8A8 QDQ para ONNX Runtime con QNN EP, TFLite INT8 con delegado QNN y contextos QNN nativos precompilados para el HTP v73 del QCS8550 con QAIRT 2.47.0.260601. El preprocesado de imagen y la decodificacion de cajas se ejecutan en el host, no dentro del grafo.

## Capacidades

- Deteccion de personas en imagenes termicas LWIR en escala de grises de 640 × 512 pixeles.
- Salida de cajas, puntuaciones y IDs de clase (el ejemplo ONNX CPU escribe `detections.json`).
- Ejecucion en CPU via ONNX Runtime y en acelerador HTP via delegado QNN en Android y Linux aarch64.
- Cuantizacion W8A8 con precision de entrada/salida FP32 en las variantes INT8.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo thinking.
- No se declara soporte multilingue; el idioma declarado es ingles para etiquetas y documentacion.

## Casos de uso

- Vigilancia perimetral con camaras termicas: el modelo detecta personas en imagenes LWIR de 640 × 512 y puede ejecutarse en el propio dispositivo con el contexto QNN precompilado para QCS8550, evitando enviar video a la nube.
- Sistemas de conteo y ocupacion en interiores: al ejecutarse en HTP con latencias de invocacion de ~1,2 ms p50 en INT8 (segun las mediciones del autor), permite procesar flujos de video termico en tiempo real en hardware empotrado.
- Robots y drones con vision termica: el paquete ofrece variantes Linux aarch64 (TFLite INT8 con delegado QNN) adecuadas para plataformas embebidas que necesitan deteccion de personas con bajo consumo.
- Aplicaciones de seguridad industrial: deteccion de presencia humana en entornos con poca visibilidad (humo, oscuridad) donde la camara termica es mas fiable que la RGB.
- Prototipado rapido en CPU: la variante ONNX FP32 de 1,25 MB permite validar el pipeline de deteccion en un portatil con ONNX Runtime CPU antes de portar a HTP.
- Integracion en pipelines Android con QAIRT: los contextos `context_qnn.bin` y `context_int8.bin` permiten desplegar en Android sobre QCS8550 sin recompilar el grafo, reduciendo el tiempo de integracion en produccion.
- Evaluacion comparativa de cuantizacion: el repositorio incluye mediciones de AP y latencia entre baseline FP y INT8, util para decidir el compromiso precision/latencia en un despliegue concreto.

## Benchmarks y rendimiento

El autor publica resultados sobre un subconjunto de 100 imagenes de HIT-UAV con decodificacion de plateau emparejada:

| Variante | AP | AP50 | AP75 | Invoke p50 / p95 (ms) |
|---|---|---|---|---|
| Float baseline | 0.3928 | 0.7672 | 0.3923 | 3.399 / 3.433 |
| Full INT8 | 0.3924 | 0.7619 | 0.3960 | 1.199 / 1.293 |

Las mediciones de latencia corresponden a `Invoke` en TFLite sobre HTP en Linux, con 10 calentamientos y 100 frames de HIT-UAV. El autor indica que los resultados archivados cubren tambien las rutas Android INT8 ONNX y nativa. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no ser aplicables a un detector de objetos.

## Requisitos de hardware

- VRAM/huella de memoria: los artefactos ocupan entre 0,36 MB (TFLite INT8) y 1,41 MB (contexto QNN), por lo que la huella de pesos es minima; la memoria adicional depende del runtime y del buffer de entrada de 640 × 512.
- GPU recomendadas: no se declaran GPU; el diseno apunta a CPU (ONNX Runtime CPU) y al acelerador HTP de Qualcomm.
- Compatibilidad consumer: cabe en cualquier dispositivo con ONNX Runtime o TFLite, incluidos moviles y placas embebidas; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite con delegado QNN (C 2.11.1), contextos QNN nativos con QAIRT 2.47.0.260601.
- Latencia y throughput: 3,399 ms p50 / 3,433 ms p95 en baseline float y 1,199 ms p50 / 1,293 ms p95 en INT8 sobre HTP Linux (mediciones del autor).
- Plataformas objetivo de los artefactos QNN: Android y Linux aarch64 sobre QCS8550 con HTP v73.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card no incluye comparativas con otros detectores termicos ni con variantes del mismo modelo base fuera de las propias variantes de precision (float frente a INT8) ya recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Tarea muy acotada: solo detecta personas en imagenes termicas LWIR en escala de grises de 640 × 512; no es un detector generico ni soporta otras modalidades.
- Preprocesado y decodificacion en host: el grafo no incluye el preprocesado de imagen ni la decodificacion de cajas, por lo que el integrador debe replicar exactamente el pipeline del autor para obtener resultados comparables.
- Artefactos QNN especificos de hardware: los contextos `context_qnn.bin` y `context_int8.bin` estan compilados para QCS8550 HTP v73 con QAIRT 2.47.0.260601; no son portables a otros SoC ni a otras versiones de QAIRT sin recompilacion.
- Dependencia de versiones: las variantes INT8 requieren versiones concretas (QAIRT 2.47.0.260601, TFLite C 2.11.1 con delegado QNN); versiones distintas pueden invalidar los artefactos.
- Precision moderada: el AP global es 0,3928 en float y 0,3924 en INT8 sobre el subconjunto evaluado; el AP75 es bajo (~0,39), lo que indica localizacion imprecisa de cajas.
- Evaluacion limitada: los resultados publicados corresponden a 100 imagenes de HIT-UAV; no hay evaluacion en otros datasets termicos ni en dominios distintos.
- Sesgos y alucinacion: no se documentan sesgos especificos; al ser un detector, el riesgo relevante es de falsos positivos y falsos negativos, no de alucinacion textual.
- Licencia MIT: permite uso comercial, pero se recomienda revisar `NOTICE` y `THIRD_PARTY_LICENSES.txt` por dependencias de terceros.
- Repositorio con bajo respaldo comunitario (167 descargas, 0 likes) y sin documentacion de la arquitectura interna; conviene validar el modelo en el dominio de despliegue antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/hae-s-ir-htp
- Repositorio de artefactos referenciado en la model card: https://huggingface.co/anan19990108/hae-s-ir-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/alexshynkarenk0/hae-s-ir
- Checkpoint de origen: https://huggingface.co/alexshynkarenk0/hae-s-ir/blob/6997a567ad7441a3e52544428aaf8e7d3007c637/hae-s-ir_lwir.onnx
- Mediciones completas: https://huggingface.co/anan19990108/hae-s-ir-htp-onnx-tflite-qnn/blob/5e134e77183704947a0e018cf7e0cdf580cf702f/README.md
