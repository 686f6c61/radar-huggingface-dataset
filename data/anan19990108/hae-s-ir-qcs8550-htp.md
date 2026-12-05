# anan19990108/hae-s-ir-qcs8550-htp

## Resumen

HAE Small IR es un modelo de deteccion de objetos especializado en localizar personas en imagenes termicas de escala de grises de 640 × 512 pixeles. Lo desarrolla el usuario anan19990108 a partir del checkpoint original `hae-s-ir_lwir.onnx` de alexshynkarenk0, y se distribuye como un paquete de artefactos precompilados y cuantizados para aceleracion en hardware de borde, en concreto el DSP Hexagon (HTP v73) del SoC Qualcomm QCS8550.

El modelo no es un transformer generativo, sino una red de deteccion densa con decodificacion de mapas de calor que se ejecuta en el host. Su relevancia practica radica en que ofrece el mismo modelo en multiples formatos (ONNX FP32/INT8, TFLite FP16/INT8 y contexto QNN nativo) con pesos de entre 0,36 MB y 1,25 MB, lo que permite desplegarlo en dispositivos empotrados con recursos muy limitados y con una latencia de inferencia en HTP de aproximadamente 1,2 ms (p50) en INT8.

La ficha describe un artefacto de despliegue para edge AI mas que un modelo fundacional: el interes esta en la cadena de cuantizacion, la compatibilidad con QAIRT 2.47 y la conservacion de precision tras la cuantizacion W8A8 (AP 0,3924 frente a 0,3928 en FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de deteccion de objetos con decodificacion de mapas de calor (heatmap decoding); detalles de capas no disponibles |
| Parametros totales | no disponible (pesos de 0,36 MB a 1,25 MB segun formato) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640 × 512 pixeles en escala de grises) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite), W8A8 QDQ (ONNX INT8), W8A8 (TFLite INT8), W8A8 nativo QNN |
| Idiomas soportados | en (etiqueta de idioma; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context binary (.bin) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna (numero de capas, tipo de backbone ni funcion de perdida). La model card indica que el modelo detecta personas en imagenes termicas de 640 × 512 en escala de grises y que el preprocesado de imagen y la decodificacion de cajas se ejecutan en el host, es decir, el grafo desplegado en el acelerador se limita a la red y la decodificacion de mapas de calor se hace fuera. El checkpoint de origen es `hae-s-ir_lwir.onnx` del repositorio alexshynkarenk0/hae-s-ir, revision `6997a567ad7441a3e52544428aaf8e7d3007c637`, con licencia MIT.

No se dispone de informacion sobre el dataset de entrenamiento (numero de imagenes, composicion, procedencia del conjunto LWIR), ni sobre si hubo ajuste fino, destilacion o tecnicas de aumento de datos. La innovacion tecnica documentada es la cadena de conversion y cuantizacion: generacion de contextos QNN para HTP v73 con QAIRT 2.47, exportacion TFLite con delegado QNN y verificacion de precision mediante decodificacion de mapas de calor emparejada sobre un subconjunto de 100 imagenes de HIT-UAV.

## Capacidades

- Deteccion de personas en imagenes termicas (LWIR) en escala de grises de 640 × 512 pixeles.
- Salida de cajas, puntuaciones y etiquetas de clase, volcadas a JSON en el ejemplo de inferencia ONNX en CPU.
- Ejecucion acelerada en el DSP Hexagon HTP v73 del QCS8550 mediante contexto QNN nativo.
- Despliegue en Android (contextos QNN y ejemplos INT8/flotantes) y en Linux aarch64 (TFLite INT8 con delegado QNN).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues: es un modelo puramente visual y la etiqueta `en` es meramente administrativa.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Vigilancia perimetral en dispositivos empotrados: el modelo detecta personas en imagenes termicas y puede ejecutarse en el HTP del QCS8550 con latencia p50 de 1,2 ms, lo que permite procesar flujos de video a alta cadencia sin depender de la CPU.
- Deteccion nocturna en camaras de seguridad: al operar sobre LWIR en escala de grises, funciona en condiciones de baja iluminacion donde los detectores RGB convencionales pierden rendimiento.
- Sistemas de conteo de personas en interiores: la ventana de entrada 640 × 512 y el bajo coste computacional permiten integrarlo en paneles o controladores de aforo con presupuesto energetico reducido.
- Robotica movil y drones: el tamano de 0,36-1,25 MB y la ejecucion en DSP facilitan su integracion en plataformas con restricciones severas de memoria y consumo.
- Seguridad industrial: deteccion de presencia de operarios en zonas de riesgo mediante camaras termicas conectadas a un SoC Qualcomm, con inferencia local sin enviar video a la nube.
- Investigacion en edge AI: sirve como referencia reproducible de cuantizacion W8A8 y despliegue QNN, con resultados de precision y latencia archivados para comparar cadenas de conversion.

## Benchmarks y rendimiento

Resultados sobre el mismo subconjunto de 100 imagenes de HIT-UAV con decodificacion de mapas de calor emparejada (Linux HTP TFLite `Invoke`, 10 calentamientos):

| Variante | AP | AP50 | AP75 | Invoke p50 / p95 (ms) |
|---|---|---|---|---|
| Float baseline | 0,3928 | 0,7672 | 0,3923 | 3,399 / 3,433 |
| Full INT8 | 0,3924 | 0,7619 | 0,3960 | 1,199 / 1,293 |

La cuantizacion INT8 reduce la latencia aproximadamente un 65 % con una perdida de AP de 0,0004 puntos. No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para inferencia en CPU o DSP de borde. El artefacto mayor (ONNX FP32) ocupa 1,25 MB.
- Acelerador objetivo: DSP Hexagon HTP v73 del Qualcomm QCS8550, con QAIRT 2.47.0.260601.
- CPU: cualquier CPU capaz de ejecutar ONNX Runtime o TFLite; el ejemplo de referencia usa ONNX Runtime en CPU.
- Cabe holgadamente en cualquier GPU consumer, aunque no es su destino; no se documentan requisitos de VRAM para GPU.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite C 2.11.1 con delegado QNN (Linux aarch64), QNN EP en Android, contextos QNN nativos.
- Latencia: 1,199 ms p50 y 1,293 ms p95 en HTP TFLite INT8; 3,399 ms p50 en la linea base flotante.
- Throughput: no disponible de forma explicita, aunque la latencia por invocacion permite estimar varias centenas de inferencias por segundo en el acelerador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, se puede contrastar con el checkpoint de origen:

| Modelo | Parametros | Contexto/entrada | Formatos | Licencia |
|---|---|---|---|---|
| hae-s-ir-qcs8550-htp | no disponible (0,36-1,25 MB) | 640 × 512 termico | ONNX, TFLite, QNN | MIT |
| alexshynkarenk0/hae-s-ir (origen) | no disponible | 640 × 512 termico | ONNX | MIT |

No se conocen alternativas directas de deteccion termica de personas con despliegue QNN documentado en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo detecta personas; no cubre otras clases de objetos.
- Entrada restringida a imagenes termicas LWIR en escala de grises de 640 × 512; no procesa RGB ni otros tamanos sin adaptacion.
- El preprocesado y la decodificacion de cajas deben implementarse en el host; el grafo del acelerador no los incluye.
- Los artefactos QNN estan ligados a hardware y version concretos (QCS8550 HTP v73, QAIRT 2.47); no son portables a otros SoC o versiones del SDK sin reconversion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en escenas termicas con baja relacion senal-ruido.
- No se documentan sesgos demograficos ni de otro tipo; al ser deteccion de personas, conviene validar el rendimiento en distintos entornos y condiciones climaticas.
- Licencia MIT: permite uso comercial, pero deben respetarse los avisos de terceros incluidos en THIRD_PARTY_LICENSES.txt y el NOTICE del repositorio.
- El repo indica un tamano de 0,0 GB, lo que sugiere que los pesos pueden no estar alojados en el repositorio principal; verificar la disponibilidad de los ficheros antes de integrar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/hae-s-ir-qcs8550-htp
- Modelo base: https://huggingface.co/alexshynkarenk0/hae-s-ir
- Checkpoint de origen: https://huggingface.co/alexshynkarenk0/hae-s-ir/blob/6997a567ad7441a3e52544428aaf8e7d3007c637/hae-s-ir_lwir.onnx
- Resultados completos de evaluacion (referencia en la model card): https://huggingface.co/anan19990108/hae-s-ir-htp/blob/5e134e77183704947a0e018cf7e0cdf580cf702f/evaluation/results.json
- README detallado (referencia en la model card): https://huggingface.co/anan19990108/hae-s-ir-htp/blob/5e134e77183704947a0e018cf7e0cdf580cf702f/README.md
- Ejemplos Linux INT8, Android y Android INT8: rutas relativas `./examples/LINUX_INT8.md`, `./examples/ANDROID.md`, `./examples/ANDROID_INT8.md` dentro del repositorio.
