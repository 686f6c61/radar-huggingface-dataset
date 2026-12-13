# AETV/AETV

## Resumen

AETV es un conjunto de checkpoints de entrenamiento y grafos ONNX publicados en Hugging Face por el autor homonimo AETV, asociados al proyecto de codigo abierto AETV alojado en GitHub (plaingca/AETV). No se trata de un modelo de lenguaje ni de un modelo generativo de proposito general, sino de un codec de video aprendido combinado con un modem OFDM, disenado especificamente para transmitir video sobre canales de radioaficionado HF/VHF especialmente hostiles. El repositorio actua como almacen de distribucion desde el que la aplicacion de escritorio descarga los bundles de ejecucion seleccionados por el operador.

El modelo resuelve un problema de ingenieria muy concreto: la transmision de video a traves de canales de radio con desvanecimiento (fading), ruido y ancho de banda extremadamente limitado, empleando codificacion conjunta fuente-canal (joint source-channel coding). En lugar de comprimir el video de forma convencional y anadir capas de correccion de errores, la red aprende de extremo a extremo una representacion latente tolerante al canal y la modula directamente sobre OFDM. Los checkpoints incluidos cubren varias generaciones (V7, V8, V9) con distintos compromisos entre resolucion, tasa de fotogramas y ancho de banda ocupado.

La relevancia actual es de nicho pero significativa: demuestra que las tecnicas de codificacion neuronal de video y de aprendizaje conjunto fuente-canal pueden llevarse a un entorno real de radioaficionado, con bundles ONNX verificados por SHA-256 y modos de operacion seleccionables por el operador. El repositorio ocupa 12,7 GB e incluye tanto pesos PyTorch de entrenamiento como grafos ONNX de inferencia. No hay informacion publica sobre arquitectura interna, numero de parametros ni datos de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (codec de video aprendido con modem OFDM; sin detalle de capas en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `.pt` y grafos ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: procesa video, no texto) |
| Licencia | Artistic-2.0 |
| Formato de pesos | PyTorch (`.pt`) y ONNX (`.onnx`, pares encoder/decoder) |
| Tamano del repositorio | 12,7 GB |
| Modalidades de video | 256x144 a 12 fps (V7); 192x108 a 6 fps (V8 y V9) |
| Ancho de banda | Flex-8k (V7), HF-3k (V8), banda de 3,8 kHz para filtros de transmision de 6 kHz (V9) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no se indica si se trata de un autoencoder convolutional, un transformer o un esquema hibrido, ni se detalla el numero de capas, dimensiones latentes o mecanismo de modulacion. Lo que si se documenta es el planteamiento funcional: un codec de video aprendido acoplado a un modem OFDM, con codificacion conjunta fuente-canal, de modo que el encoder de video y el modulador se optimizan de forma coordinada para el canal objetivo. El repositorio incluye checkpoints de entrenamiento (con estado del optimizador y del discriminador en algunos casos) y exports de inferencia en los que ese estado se ha eliminado.

Los datos de entrenamiento no se detallan: no se especifica el numero de tokens, horas de video, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (lo cual, por otra parte, no aplica a este tipo de modelo). Si se mencionan elementos reveladores del proceso: el checkpoint `v8-hf3k-mpp12-ft.pt` es un modelo basado en una face-GAN afinado a traves del modem V8 y de un modelo de desvanecimiento denominado `mpp12`; el checkpoint `v8-flex8k-ota-rxfix.pt` incorpora una correccion del receptor derivada de pruebas over-the-air (OTA); y existe un refinador opcional de fronteras de GOP (`v8-gop-refiner-motion.pt`, modulo `aetv.gop_boundary`) que anade un GOP (1 segundo) de latencia en el receptor. Los ficheros `v7-flex8k-severe*.pt` son exports solo de inferencia. La innovacion tecnica destacable es precisamente la integracion de codificacion fuente-canal aprendida con un modem OFDM operando en canales de radioaficionado reales.

## Capacidades

- Codificacion y decodificacion de video a resoluciones y tasas muy bajas: 256x144 a 12 fps (modo V7) y 192x108 a 6 fps (modos V8 y V9).
- Modulacion y demodulacion OFDM integradas en el mismo pipeline, con codificacion conjunta fuente-canal.
- Operacion sobre canales HF/VHF con desvanecimiento modelado (modelo `mpp12`) y condiciones OTA reales.
- Tres modos de operacion seleccionables por el operador (V7, V8, V9) con distintos compromisos de ancho de banda y geometria de filtros de transmision.
- Refinado opcional de fronteras de GOP en el receptor para mejorar la continuidad temporal, a costa de 1 segundo de latencia adicional.
- Ejecucion mediante grafos ONNX con pares encoder/decoder separados, aptos para despliegue en la aplicacion de escritorio AETV.
- Verificacion de integridad de los bundles descargados mediante recuento de bytes y SHA-256, con indice completo en `manifest.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generica, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Transmision de video en HF/VHF para radioaficionados: el modo V7 (256x144 a 12 fps) permite enviar video en movimiento sobre canales Flex-8k con correccion de receptor derivada de pruebas OTA, adecuado para enlaces experimentales entre estaciones.
- Enlaces de bajo ancho de banda con filtros estrechos: el modo V9 (`v9-wide4k`) opera en una banda de 3,8 kHz pensada para filtros de transmision de 6 kHz, lo que encaja en equipos de radioaficionado con limitaciones de ancho de banda tipicas de HF.
- Comunicaciones de emergencia o apoyo civil: un enlace de video a 6 fps y 192x108 puede bastar para monitorizar una zona o verificar el estado de una persona en escenarios donde no hay infraestructura de red, usando el modo V8.
- Investigacion en codificacion conjunta fuente-canal: los checkpoints y el refinador de GOP permiten reproducir experimentos y comparar puntos de operacion (V7, V8, V9, variantes `severe` y `robust`) sobre el mismo pipeline.
- Evaluacion de robustez frente a desvanecimiento: el checkpoint `v8-hf3k-mpp12-ft.pt`, afinado con el modelo de fading `mpp12`, sirve para medir el comportamiento del codec en condiciones controladas de canal antes de pasar a pruebas OTA.
- Transmision de rostros en condiciones adversas: la variante basada en face-GAN (`v8-hf3k-face-gan.pt`) esta orientada a preservar detalle facial a baja resolucion, util en videollamadas de emergencia o identificacion visual remota.
- Integracion en la aplicacion de escritorio AETV: el gestor de modelos descarga bundles seleccionados y verifica su integridad, lo que facilita desplegar el codec en estaciones de operador sin gestion manual de dependencias.
- Prototipado de modems aprendidos: los grafos ONNX encoder/decoder separados permiten sustituir o evaluar etapas del pipeline en entornos de investigacion sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (PSNR, SSIM, LPIPS, tasa de error de bit, throughput) ni comparaciones cuantitativas con otros codecs o modems.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,7 GB e incluye multiples checkpoints y exports; el peso individual de cada bundle no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un codec de video a resoluciones muy bajas (192x108 y 256x144) con grafos ONNX, es plausible que la inferencia sea ligera, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada. No se especifica si cabe en tarjetas tipo RTX 4090, RTX 3060 u otras.
- Opciones de despliegue: la via documentada es la aplicacion AETV, que descarga los bundles ONNX desde Hugging Face y verifica su integridad. No se mencionan vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aqui). El runtime ONNX puede integrarse en otros entornos, pero no se documenta.
- Latencia y throughput: no disponibles. El unico dato relacionado es que el refinador de fronteras de GOP anade 1 segundo de latencia en el receptor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de codificacion neuronal de video para canales de radioaficionado ni datos de rendimiento frente a codecs tradicionales (H.264, H.265, AV1) o modems OFDM convencionales.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AETV | no disponible | no aplica | no disponible | Artistic-2.0 | Hugging Face + GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los checkpoints estan disenados especificamente para la geometria de modem y modo de AETV; no son modelos generales de generacion de video y no deben usarse como tales.
- El detalle generado puede ser plausible pero no exacto respecto a la fuente, especialmente en canales degradados y en rostros pequenos. Esto es un riesgo directo si el video se usa como evidencia.
- Ambos extremos de un enlace V8 deben usar el mismo checkpoint; mezclar versiones puede degradar o romper la comunicacion.
- El refinador de GOP anade 1 segundo de latencia, lo que puede ser inaceptable en aplicaciones interactivas.
- No hay informacion publica sobre sesgos del modelo, composicion del dataset de entrenamiento ni evaluacion de robustez fuera de los canales previstos.
- La licencia Artistic-2.0 permite uso comercial, pero conviene revisar sus condiciones de redistribucion y atribucion antes de integrar los pesos en un producto.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion externa muy limitada por parte de la comunidad.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en produccion.
- La ausencia de benchmarks publicados impide verificar las afirmaciones de rendimiento del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AETV/AETV
- Repositorio del proyecto AETV en GitHub: https://github.com/plaingca/AETV
