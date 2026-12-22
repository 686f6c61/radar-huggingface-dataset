# mlboydaisuke/tiny-eco-LiteRT

## Resumen

tiny-eco-LiteRT es una conversion no oficial del modelo de reconocimiento automatico del habla (ASR) tiny-eco de n4ze3m, empaquetada en formato LiteRT/TFLite para ejecucion en dispositivo (on-device). El modelo original es un modelo de subtitulado de 9,95 millones de parametros que transcribe grabaciones en ingles a texto en minusculas, y esta version lo distribuye como un unico archivo `tiny-eco.tflite` de 39,7 MB en float32, junto con scripts en Python y NumPy para el preprocesado y la busqueda de texto.

El modelo resuelve la transcripcion de audio en ingles en entornos con recursos limitados, sin depender de servicios en la nube. Su relevancia radica en que permite inferencia local en moviles y CPUs convencionales con un consumo de memoria de unos 240 MB y latencias de 0,8 a 2,2 segundos por grabacion en un Intel Core Ultra 9 386H, y de 2,1 a 2,5 segundos en moviles Pixel con LiteRT 1.4.2.

La arquitectura subyacente es un modelo CTC (Connectionist Temporal Classification) orientado a grabaciones completas de hasta 30 segundos, con recorte automatico en puntos de silencio para audios mas largos. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo CTC para ASR (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 9,95 millones (modelo original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento |
| Tipos de cuantizacion | float32 (pesos sin cuantizar en esta conversion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`tiny-eco.tflite`, 39,7 MB) |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automatico del habla basado en CTC que procesa grabaciones completas de audio en ingles y produce texto en minusculas sin puntuacion, mayusculas ni digitos. Esta conversion mantiene los pesos en float32 y reimplementa en NumPy el preprocesado de las caracteristicas de entrada (media y escala en `norm.npz`) y la busqueda de texto (`reader.py`), que convierte las puntuaciones del modelo en palabras usando una cabeza de contexto de etiquetas, una lista de palabras y una tabla de contexto de palabras heredadas del original.

Los datos de entrenamiento, el numero de tokens o horas de audio y si hubo ajuste fino con RLHF/DPO no estan disponibles en la informacion proporcionada; la model card remite a la del modelo original para los datasets y creditos. Como innovacion practica, la conversion incluye el recorte de grabaciones de mas de 30 segundos en puntos de silencio para procesarlas por segmentos, replicando el comportamiento del original.

## Capacidades

- Transcripcion de voz a texto en ingles para grabaciones completas de audio.
- Salida en minusculas, sin puntuacion, mayusculas ni digitos.
- Procesamiento de grabaciones de mas de 30 segundos mediante recorte en puntos de silencio y lectura por segmentos.
- Manejo de silencio digital puro (devuelve una linea vacia).
- Ejecucion on-device en CPU con LiteRT, sin dependencia de red.
- No incluye subtitulado en directo (live captions) ni el modelo Everyday Talk del original.
- No dispone de soporte de tool calling, agentes, vision ni audio bidireccional.

## Casos de uso

- Transcripcion local de notas de voz en aplicaciones moviles: el modelo cabe en 39,7 MB y se ejecuta en CPU de telefonos Pixel con LiteRT 1.4.2, lo que permite transcribir grabaciones cortas sin enviar audio a la nube.
- Procesado por lotes de grabaciones en servidores modestos: con 240 MB de memoria pico y 0,8 a 2,2 segundos por archivo en un Intel Core Ultra 9 386H, es adecuado para transcribir conjuntos de clips de 2,8 a 39,3 segundos en pipelines locales.
- Prototipado de interfaces de voz en Linux x86-64: el script `tiny_eco_litert.py` permite integrar la transcripcion en herramientas de linea de comandos o scripts de Python con dependencias minimas (NumPy, ai-edge-litert, huggingface_hub).
- Sistemas embebidos y dispositivos con restricciones de memoria: el consumo de unos 240 MB y la ausencia de GPU obligatoria lo hacen viable en equipos con recursos limitados.
- Investigacion y evaluacion de ASR on-device: sirve como referencia reproducible para comparar latencias y calidad frente al modelo original en ONNX float32.
- Transcripcion de audios en entornos sin conectividad: al ejecutarse completamente en local, es util en escenarios offline donde no se puede usar un servicio de ASR remoto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las tasas de error de palabras (WER) del original no se midieron sobre este archivo. Como datos de rendimiento medidos por el autor:

| Medicion | Resultado |
|---|---|
| Latencia en Intel Core Ultra 9 386H (7 grabaciones de 2,8 a 39,3 s) | 0,8 a 2,2 s por grabacion, incluyendo carga del modelo |
| Memoria pico en escritorio | Aproximadamente 240 MB |
| Latencia en Pixel 8a (4 hilos, sin XNNPACK) | 2,4 a 2,5 s por ejecucion |
| Latencia en Pixel 11 Pro (4 hilos, sin XNNPACK) | 2,1 s por ejecucion |
| Consistencia con el original | Texto identico palabra por palabra en 7 grabaciones y en las 9 grabaciones de prueba del repositorio original |

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU. Memoria RAM pico de aproximadamente 240 MB en escritorio.
- GPU recomendadas: no se requiere GPU; en moviles, activar la GPU solo desplaza 102 de las 1.776 operaciones del modelo y aporta mejoras marginales (1,8 frente a 2,1 s en Pixel 11 Pro).
- Cabe en cualquier CPU consumer y en telefonos Android compatibles; probado en Pixel 8a y Pixel 11 Pro.
- Opciones de despliegue: LiteRT (`ai-edge-litert==2.5.0` en escritorio, LiteRT 1.4.2 en Android) con los scripts `tiny_eco_litert.py` y `reader.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: cada ejecucion consume una ventana completa de 30 segundos independientemente de la duracion de la grabacion; latencias de 0,8 a 2,5 segundos segun dispositivo.
- No probado en Macs, Windows, iPhone, NPUs ni telefonos distintos de los dos Pixel citados.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| tiny-eco-LiteRT | 9,95 M | 30 s de audio | Apache 2.0 | TFLite / LiteRT |
| tiny-eco (original) | 9,95 M | 30 s de audio | Apache 2.0 | ONNX float32 |

## Limitaciones y advertencias

- Solo ingles; no admite otros idiomas.
- La salida no incluye puntuacion, mayusculas ni digitos.
- Los acentos fuertes, el ruido y los nombres propios nuevos reducen la calidad de la transcripcion.
- Solo procesa grabaciones completas; no incluye subtitulado en directo ni el modelo Everyday Talk.
- En Android es obligatorio usar LiteRT 1.4.2; con 1.4.0 y 1.4.1 el archivo falla con `Input tensor 3 lacks data` en Pixel 8a. Las versiones mas recientes no se han probado en telefono.
- No se han medido las tasas de error de palabras (WER) sobre esta conversion.
- No incluye codigo de aplicacion Android; una app debe portar el preprocesado de `tiny_eco_litert.py` y la busqueda de texto de `reader.py`.
- No probado en Macs, Windows, iPhone, NPUs ni telefonos distintos de Pixel 8a y Pixel 11 Pro.
- La velocidad de inferencia sigue en ajuste segun el autor.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas en audio ruidoso o con acentos.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las licencias de los datasets y del texto de la tabla de contexto recogidas en `SOURCES.md` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/tiny-eco-LiteRT
- Modelo original: https://huggingface.co/n4ze3m/tiny-eco
- Revision del modelo original usada en la conversion: https://huggingface.co/n4ze3m/tiny-eco/tree/51fef7058fb6cc909d982913dcd0e019d2594eab
- Repositorio del original: https://github.com/n4ze3m/tiny-eco
- Vectores de prueba del original: https://github.com/n4ze3m/tiny-eco/tree/9d499f0dcae6baa8b4cc1daad56de899dbe7735f/spec/vectors
- Licencia: https://huggingface.co/mlboydaisuke/tiny-eco-LiteRT/blob/main/LICENSE
- Fuentes del texto de la tabla de contexto: https://huggingface.co/mlboydaisuke/tiny-eco-LiteRT/blob/main/SOURCES.md
