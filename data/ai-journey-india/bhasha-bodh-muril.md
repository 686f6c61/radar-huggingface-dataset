# ai-journey-india/bhasha-bodh-muril

## Resumen

Bhasha Bodh MuRIL es un clasificador de intenciones en hindi e hinglish desarrollado por ai-journey-india (Raj Patil y Bhavesh Patil) como parte del proyecto educativo Bhasha Bodh. Se construye sobre google/muril-base-cased, un BERT multilingue para 16 lenguas indias e ingles, al que se le anade una cabeza clasificadora que distingue 60 intenciones definidas en el esquema de MASSIVE (alarmas, clima, reproduccion de musica, llamadas, transporte, cocina, etc.). El modelo resuelve un problema acotado: enrutar peticiones cortas escritas en devanagari o en alfabeto latino (hinglish) hacia una de esas 60 intenciones.

El objetivo principal del autor es didactico: sirve para aprender como se hace fine-tuning de un transformer preentrenado y para clasificar peticiones simples en aplicaciones de voz o texto en hindi. No esta pensado para decisiones con coste economico o de seguridad, ni para peticiones fuera del conjunto de 60 intenciones, ya que el modelo no dispone de clase "ninguna de estas". El modelo suma 237,6 millones de parametros en 950 MB, admite entradas de hasta 64 piezas de texto y se distribuye tambien en una version ONNX int8 de 143 MB para ejecucion en navegador.

Con apenas 32 descargas y publicacion en diciembre de 2026, es un proyecto reciente y de nicho, con datos de evaluacion declarados por el autor (87% de accuracy macro-F1 de 0,839 en el test hindi de MASSIVE y 85% en un conjunto propio de 120 frases en hinglish). Su interes actual esta en la combinacion de contexto acotado, licencia Apache-2.0 y ejecucion ligera en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (google/muril-base-cased) con capa de clasificacion (pooler + capa lineal de 60 clases) |
| Parametros totales | 237.602.364 (238 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 64 piezas de texto (word pieces) |
| Tipos de cuantizacion | int8 ONNX (model_int8.onnx, 143 MB); safetensors en precision completa (950 MB) |
| Idiomas soportados | hi (hindi); evaluado tambien en hinglish (hindi en alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Version | v0.1.0 |
| Salida | 60 puntuaciones correspondientes a las intenciones de MASSIVE |
| Tarea | text-classification (intent-classification) |

## Arquitectura y entrenamiento

El modelo parte de google/muril-base-cased, un codificador BERT entrenado para 16 lenguas indias y el ingles, bajo licencia Apache-2.0. Sobre la salida del pooler se anaden pesos nuevos para una capa lineal de 60 clases que corresponden a las 60 intenciones del esquema de MASSIVE. La entrada se normaliza a Unicode NFC, minusculas y sin puntuacion, y se limita a 64 piezas de texto, lo que restringe el modelo a frases cortas y no a parrafos.

El entrenamiento se realizo sobre la particion hi-IN de AmazonScience/massive (FitzGerald et al., 2022, arXiv:2204.08582): 11.514 frases de entrenamiento, 2.033 de validacion para seleccionar hiperparametros y 2.974 de test. Se uso una unica GPU de portatil RTX 3050 Ti de 4 GB en fp16, 10 epocas y 14 minutos totales, con lotes de 16 y un paso de optimizacion cada dos lotes. Se empleo AdamW con learning rate de 1e-4 para MuRIL y 1e-3 para la capa de pooling y la capa nueva. Los embeddings (151 millones de los 238 millones de pesos) se mantuvieron congelados para ahorrar memoria. La epoca final se eligio por mejor macro-F1 en el conjunto de desarrollo.

Como innovacion practica, se publica una version ONNX int8 (model_int8.onnx) con un vocabulario reducido a 65.198 piezas (frente a las decenas de miles del vocabulario completo de MuRIL) eliminando las piezas de escrituras no relevantes. Segun el autor, el 99,5% de las predicciones en el test hindi se mantienen iguales tras cuantizar a int8.

## Capacidades

- Clasificacion de intenciones en hindi escrito en devanagari y en hindi romanizado (hinglish) sobre 60 clases del esquema MASSIVE.
- Entrada de una sola frase corta (hasta 64 piezas de texto), con preprocesamiento fijo: minusculas, sin puntuacion, normalizacion Unicode NFC.
- Acepta dos escrituras (devanagari y alfabeto latino) aunque se entreno casi exclusivamente con devanagari: 93% en devanagari y 85% en latin sobre el conjunto propio de 120 frases.
- Distribucion en formato ONNX int8 para ejecucion en navegador (con vocab_small.txt) y en safetensors para transformers.
- No realiza generacion de texto, razonamiento multi-paso, tool calling, uso de agentes ni vision.
- No dispone de clase "otra" ni mecanismo de rechazo ante intenciones fuera de las 60 definidas.

## Casos de uso

- Enrutado de comandos en asistentes de voz en hindi: dada una frase como "कल सुबह छह बजे अलार्म लगा दो", el modelo devuelve la clase `alarm_set` u otra de las 60 intenciones, y el sistema enruta la peticion al modulo adecuado. Apropiado porque el espacio de entrada es corto y las clases estan acotadas.
- Clasificacion de consultas en soporte con menu fijo: con 60 intenciones predefinidas (transporte, clima, llamadas, musica), se puede usar como primer filtro para derivar conversaciones a agentes humanos o a respuestas predefinidas. La precision del 87% en hindi es suficiente si el sistema admite revision humana en caso de baja confianza, aunque el modelo calibra mal sus confidencias.
- Prototipado de aplicaciones moviles o web con ONNX: la version int8 de 143 MB se puede ejecutar en navegador con aproximadamente 178 ms de mediana en un portatil, lo que permite una demo de clasificador sin infraestructura de servidor.
- Analitica de peticiones de voz en hindi: procesar lotes de transcripciones cortas para etiquetar la intencion y obtener distribuciones de uso; el modelo es pequeno y se ejecuta en CPU a 9,6 ms p95 por frase con ONNX, por lo que puede procesar miles de frases por minuto por nucleo.
- Investigacion sobre fine-tuning de transformers en lenguas indias: el autor documenta el proceso completo (datos, hiperparametros, seleccion de epoca, evaluacion) y publica cuadernos, lo que lo convierte en material de referencia para quien quiera replicar el procedimiento con una GPU de 4 GB.
- Ejemplo de cuantizacion int8 y despliegue ONNX en produccion ligera: sirve para comparar el comportamiento y la latencia de un BERT base frente a su version cuantizada en un caso real, con una perdida del 0,5% en coincidencia de predicciones segun el autor.
- Deteccion de escritura en sistemas de entrada mixtos: al funcionar tanto con devanagari como con alfabeto latino, puede usarse como capa previa para determinar la intencion sin exigir al usuario que escriba en un unico alfabeto.

## Benchmarks y rendimiento

Los datos siguientes provienen del model-index y de la model card del autor (no verificados). La comparacion es frente al modelo bi-GRU del mismo proyecto (ai-journey-india/bhasha-bodh-gru).

| Metrica | bi-GRU | MuRIL (este modelo) |
|---|---|---|
| Hindi test (MASSIVE, 2.974 frases), macro-F1 | 0,784 (IC95%: 0,760-0,814) | 0,839 (IC95%: 0,818-0,866) |
| Hindi test, accuracy | 0,821 (0,807-0,835) | 0,870 (0,857-0,882) |
| Hindi test, F1 en las 10 intenciones mas raras | 0,567 | 0,668 |
| Frases propias en devanagari (120), accuracy | 0,817 (0,750-0,883) | 0,933 (0,883-0,975) |
| Frases propias en hinglish (120), accuracy | 0,267 (0,183-0,350) | 0,850 (0,783-0,908) |
| Tiempo CPU por frase con ONNX, p95 | 0,3 ms | 9,6 ms |
| Tiempo en navegador en el mismo portatil, mediana | 0,2 ms | 178 ms |

Notas de la evaluacion del autor: el macro-F1 se calcula sobre las 59 intenciones presentes en el test; el conjunto propio de 120 frases contiene las 120 peticiones escritas una vez en latin y otra en devanagari, sin que el autor ajustara nada con esas frases. Los intervalos entre parentesis corresponden a un re-muestreo aleatorio de los conjuntos de test.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria estimada en inferencia: alrededor de 1 GB en GPU con safetensors fp16 (950 MB de pesos mas activaciones de secuencias de 64 tokens); el ONNX int8 ocupa 143 MB de ficheros.
- Cabe en GPU de consumo: el autor entreno con RTX 3050 Ti de 4 GB y el modelo se ejecuta con comodidad en cualquier GPU con 2 GB o mas (GTX 1650, RTX 3060, RTX 4090); incluso puede ejecutarse en CPU.
- GPU recomendadas para produccion con lotes grandes: T4, L4 o A10 con vLLM/TGI, aunque para clasificacion de texto corto la CPU es suficiente en muchos casos.
- Despliegue: transformers, ONNX Runtime (incluido en navegador con onnxruntime-web), text-embeddings-inference (tag `text-embeddings-inference` en Hub), endpoints compatibles (`endpoints_compatible` en Hub). No se documenta soporte oficial en llama.cpp ni Ollama al ser un clasificador BERT, no un modelo generativo.
- Latencia: 9,6 ms p95 en CPU para una frase con ONNX frente a 0,3 ms p95 del bi-GRU; 178 ms de mediana en navegador en el portatil del autor. No se han publicado cifras de throughput por segundo para GPU.

## Comparativa con modelos similares

| Modelo | Tipo / parametros | Contexto | Rendimiento en hindi test MASSIVE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhasha Bodh MuRIL (este) | BERT (MuRIL-base) + cabeza de 60 clases, 238 M | 64 piezas | macro-F1 0,839, accuracy 0,870 | Apache-2.0 | Hugging Face (32 descargas) |
| Bhasha Bodh bi-GRU | RNN bi-direccional + cabeza de 60 clases | frases cortas | macro-F1 0,784, accuracy 0,821 | no disponible | Hugging Face (proyecto del mismo autor) |
| google/muril-base-cased | BERT multilingue, sin cabeza especifica | hasta 512 tokens | no disponible (no esta entrenado para intents MASSIVE) | Apache-2.0 | Hugging Face |

No se han publicado en la informacion disponible comparaciones frente a otros clasificadores de intenciones en hindi como XLM-R o RemBERT ajustados a MASSIVE.

## Limitaciones y advertencias

- Mala calibracion: el 99% de las respuestas salen con probabilidad igual o superior al 50%, y solo el 88% de esas son correctas; los porcentajes de confianza no deben usarse como indicador de fiabilidad.
- Clasificacion forzada: el modelo debe elegir una de las 60 intenciones aunque ninguna encaje; no existe una clase "otra".
- Hinglish evaluado solo con 120 frases escritas por los propios autores; la variabilidad real de escritura en latin por usuarios es probablemente mayor.
- La intencion `general_quirky` se confunde con intenciones de datos, noticias y calendario, lo que genera errores sistematicos.
- Intenciones raras debiles: `cooking_query` se aprendio con 4 frases y el modelo fallo en las dos del conjunto propio; en el conjunto de 10 intenciones mas raras hay solo 74 frases de test en total.
- Datos de MASSIVE traducidos del ingles y adaptados a la India; posibles sesgos de traduccion.
- Restricciones de uso: licencia Apache-2.0 permite uso comercial, pero el propio autor desaconseja usos donde un error tenga coste economico, temporal o de seguridad.
- Clasificador acotado a 60 etiquetas y frases de hasta 64 piezas; no es un asistente generativo ni un motor de razonamiento.
- Uso de ONNX int8 reduce el vocabulario a 65.198 piezas eliminando escrituras no relevantes; si se procesan idiomas fuera del hindi o los mismos simbolos, la salida puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ai-journey-india/bhasha-bodh-muril
- Modelo base: https://huggingface.co/google/muril-base-cased
- Modelo bi-GRU comparado: https://huggingface.co/ai-journey-india/bhasha-bodh-gru
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Paper MASSIVE: https://arxiv.org/abs/2204.08582
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ai-journey-india/bhasha-bodh
- Repositorio Bhasha Bodh: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/05-bhasha-bodh
- Cuaderno de evaluacion: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/05-bhasha-bodh/notebooks/04_evaluation.ipynb
- Perfil del autor Raj Patil: https://github.com/rajpatil1390
- Perfil del autor Bhavesh Patil: https://github.com/bhaveshvinodpatil20
