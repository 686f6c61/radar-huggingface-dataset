# altslate/indic-gliner-base-onnx

## Resumen

indic-gliner-base-onnx es la version ONNX de altslate/indic-gliner-base, un modelo de reconocimiento de entidades nombradas (NER) en modo zero-shot desarrollado por el usuario altslate. Resuelve la extraccion de entidades sin necesidad de reentrenamiento: se le pasan las etiquetas deseadas en tiempo de inferencia (por ejemplo "person name", "city" o "date") y el modelo devuelve los fragmentos de texto que corresponden a cada etiqueta con una puntuacion de confianza. Esta version concreta no altera los pesos: mantiene los mismos parametros en fp32 y produce predicciones identicas al modelo PyTorch original, pero se ejecuta aproximadamente 2,8 veces mas rapido en CPU (34 ms de mediana frente a 95 ms en el conjunto de validacion reportado por el autor).

El modelo esta pensado para 11 idiomas indios (hindi, bengali, tamil, telugu, kannada, malayo, marathi, gujarati, punjabi, oriya, assames y urdu), ademas de hinglish e ingles, lo que lo hace relevante para pipelines de extraccion de informacion en entornos multilingues del subcontinente indio. Se distribuye bajo licencia Apache-2.0 y se integra con la libreria gliner, con soporte de onnxruntime para despliegue ligero en CPU.

La relevancia actual del modelo radica en su caracter zero-shot y su formato ONNX: permite incorporar NER multilingue a produccion sin GPU y sin anotar datos, algo poco habitual en el ecosistema de lenguas indicas. El repositorio pesa 1,3 GB y se mantiene separado del modelo principal para que los usuarios de PyTorch no descarguen el archivo ONNX de 1,27 GB de forma innecesaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer para NER zero-shot); modelo base jhu-clsp/mmBERT-base |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (publicado); int8 dinamico probado internamente pero no publicado |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (mas hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 19), archivo model.onnx de 1,27 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER, un enfoque de NER zero-shot que combina un encoder transformer con un mecanismo de emparejamiento entre representaciones de texto y representaciones de etiquetas. El encoder subyacente es jhu-clsp/mmBERT-base (licencia MIT), un modelo multilingue entrenado sobre lenguas indicas. La exportacion a ONNX se realizo con la funcion export_to_onnx de la libreria gliner, en opset 19, manteniendo los pesos en fp32.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor remite a la model card del modelo principal (altslate/indic-gliner-base) para resultados, datos de entrenamiento y limitaciones. La innovacion tecnica destacable de esta version es la exportacion ONNX con verificacion de equivalencia: el autor comprobo que las predicciones coinciden al 100% con las del modelo PyTorch en 589 textos de validacion, y descarto publicar la cuantizacion int8 dinamica porque alteraba las predicciones en un tercio de los textos y costaba hasta 0,05 de F1 (Naamapadam Tamil 0,677 a 0,632).

## Capacidades

- Extraccion de entidades nombradas en modo zero-shot: el usuario define las etiquetas en tiempo de inferencia sin reentrenar.
- Soporte multilingue para 11 lenguas indicas, hinglish e ingles.
- Reconocimiento de entidades en texto conversacional y mensajes informales (el ejemplo de la model card procesa un mensaje en hindi con nombre, ciudad y fecha).
- Clasificacion por token (pipeline token-classification) con puntuacion de confianza por entidad y umbral configurable.
- Integracion con la libreria gliner mediante GLiNER.from_pretrained con load_onnx_model=True.
- Ejecucion en CPU con onnxruntime, sin necesidad de GPU.
- No se documentan en la informacion disponible capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; es un modelo exclusivamente de extraccion de entidades.

## Casos de uso

- Extraccion de datos de atencion al cliente: procesar mensajes de usuarios en hindi, tamil o bengali para identificar nombres, ciudades, fechas y numeros de pedido, y enrutar la consulta al departamento adecuado. El modo zero-shot permite definir las etiquetas segun el flujo sin anotar datos.
- Digitalizacion de formularios y documentos en lenguas indicas: detectar personas, organizaciones, direcciones y fechas en texto OCR o transcripciones, con ejecucion en CPU que abarata el procesamiento por lotes.
- Analisis de resenas y redes sociales en hinglish: extraer marcas, productos y ubicaciones de comentarios informales, donde el modelo esta especificamente entrenado y evaluado.
- Enriquecimiento de bases de datos CRM: identificar entidades en correos y notas de soporte en varios idiomas indios para poblar campos estructurados.
- Pipelines de moderacion y compliance: localizar nombres de personas y entidades sensibles en texto para anonimizacion o revision, con la ventaja de que las etiquetas se ajustan por politica sin reentrenamiento.
- Despliegue en entornos sin GPU: gracias al formato ONNX y a los 34 ms de latencia mediana en CPU, es viable en servidores ARM o contenedores ligeros para extraccion de entidades en tiempo casi real.
- Procesamiento de transcripciones de call centers: el autor evaluo el modelo sobre mensajes de llamadas en hindi e ingles, lo que respalda su uso en analitica de conversaciones.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; remite a la model card del modelo principal. Si se documentan comprobaciones de equivalencia y latencia en el conjunto de validacion:

| Medicion | PyTorch (repo principal) | ONNX fp32 (este repo) |
|---|---|---|
| Predicciones identicas a PyTorch | – | 100% de los textos |
| Latencia mediana | 95 ms | 34 ms |
| Percentil 90 | 108 ms | 46 ms |
| Tamano del archivo | no disponible | 1,27 GB |

Las mediciones se realizaron sobre 589 textos de validacion (MultiCoNER Hindi y Bengali, Naamapadam Hindi y Tamil, hinglish, y mensajes de llamadas en hindi e ingles), con 4 hilos de CPU en un servidor ARM (CPU Grace del NVIDIA GB10), procesando un texto a la vez. La cuantizacion int8 dinamica (320 MB, 23 ms) no se publico por la perdida de calidad descrita.

## Requisitos de hardware

- VRAM: no aplica para la version ONNX, que esta pensada para CPU; el modelo PyTorch equivalente requiere memoria proporcional a los pesos fp32 (archivo de 1,27 GB).
- GPU recomendadas: no se especifican; el modelo ONNX se ejecuta en CPU con onnxruntime.
- Cabe en GPU de consumo: si, en el caso de la version PyTorch, dado el tamano de pesos; para ONNX el objetivo declarado es CPU.
- Opciones de despliegue: gliner con onnxruntime (probado con gliner 0.2.30 y onnxruntime 1.32.0); la version PyTorch puede servirse con los backends habituales de transformers, aunque no se documentan en la informacion disponible.
- Latencia y throughput: 34 ms de mediana y 46 ms de percentil 90 por texto en CPU ARM con 4 hilos, un texto a la vez; el throughput agregado no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Idiomas indicos | Licencia | Formato |
|---|---|---|---|---|---|---|
| indic-gliner-base-onnx | no disponible | no disponible | NER zero-shot (GLiNER) | 11 + hinglish + en | Apache-2.0 | ONNX |
| indic-gliner-base (PyTorch) | no disponible | no disponible | NER zero-shot (GLiNER) | 11 + hinglish + en | Apache-2.0 | safetensors/PyTorch |
| GLiNER original (urchade) | no disponible | no disponible | NER zero-shot (GLiNER) | principalmente ingles | Apache-2.0 | safetensors/ONNX |

La comparacion se limita a la familia GLiNER porque la informacion disponible no incluye otros modelos de NER zero-shot para lenguas indicas con datos verificables. La diferencia principal frente al modelo PyTorch es el formato y la velocidad en CPU (2,8 veces mas rapido con predicciones identicas); frente al GLiNER original, la cobertura de 11 lenguas indicas y hinglish.

## Limitaciones y advertencias

- La cuantizacion int8 no esta disponible: el autor la descarto por degradar las predicciones en un tercio de los textos y perder hasta 0,05 de F1, por lo que no debe asumirse que una version cuantizada mantenga la calidad.
- El modelo es exclusivamente de extraccion de entidades; no genera texto ni razona, y no debe usarse para tareas fuera de token-classification.
- La longitud de contexto no esta documentada; textos muy largos pueden requerir fragmentacion y perder entidades en los limites.
- Los sesgos concretos no se detallan en la informacion disponible; al ser un modelo entrenado sobre corpus indicos, puede reflejar desequilibrios de los datasets de origen (MultiCoNER, Naamapadam).
- Riesgo de alucinacion de entidades: como todo modelo zero-shot, puede asignar etiquetas a fragmentos que no corresponden; se recomienda umbral de confianza (el ejemplo usa 0,5) y validacion en produccion.
- La cobertura linguistica se limita a las 11 lenguas indicas listadas, hinglish e ingles; otras lenguas no estan soportadas.
- Aunque la licencia es Apache-2.0, el modelo base mmBERT-base es MIT; conviene verificar las condiciones de los datasets de entrenamiento en la model card principal antes de un uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopcion en produccion.

## Enlaces

- Modelo ONNX: https://huggingface.co/altslate/indic-gliner-base-onnx
- Modelo principal (PyTorch): https://huggingface.co/altslate/indic-gliner-base
- Modelo base del encoder: https://huggingface.co/jhu-clsp/mmBERT-base
- Libreria gliner: https://github.com/urchade/GLiNER
- Libreria indic-nlp-library: https://github.com/anoopkunchukuttan/indic_nlp_library
- Paper de GLiNER: no disponible en la informacion proporcionada
