# imsg8/kalparso-muril

## Resumen

KalParso-MuRIL es un modelo de clasificación de tokens (token classification) desarrollado por imsg8 (Shivang Gulati y Archana Praveen Kumar, Manipal Institute of Technology, MAHE) que convierte entradas informales de agenda en hinglish (mezcla de hindi y english) en un tipo de entrada y una fecha y hora exactas. Se trata de un fine-tuning de google/muril-base-cased, un encoder transformer de 237,5 millones de parámetros, al que se le añaden tres cabezas lineales pequeñas: una para marcar las expresiones temporales (13 etiquetas BIO), otra para el tipo de entrada (3 clases: reminder, note, goal) y otra para el tiempo verbal o dirección (2 clases). La aritmética de calendario no la hace el modelo, sino un grounder determinista de unas 250 líneas (`ground.py`) incluido en el repositorio.

El problema que resuelve es concreto: la resolución de expresiones temporales relativas en texto code-mixed. Expresiones como *parso* o *kal* son ambiguas en hindi (pueden significar pasado mañana o anteayer, mañana o ayer) y su interpretación depende del tiempo verbal de la frase. Los LLM generalistas fallan con frecuencia en este punto; este modelo lo aborda de forma explícita con una cabeza de dirección temporal. El ejemplo de la model card es ilustrativo: la entrada *"parso shaam saade 5 baje dentist"* escrita un sábado 31 de octubre de 2026 a las 14:00 se resuelve como `reminder, 2026-11-02, 17:30`.

Es relevante ahora por su eficiencia: funciona en CPU, sin PyTorch, con ONNX Runtime, en 29 ms de mediana por entrada en un solo hilo de un Intel Core i7-9700. Frente a modelos generativos de 26 a 32 mil millones de parámetros que tardan entre 10 y 11 segundos por entrada en la misma CPU, ofrece una precisión competitiva (86,4% en el conjunto de test humano) con dos órdenes de magnitud menos de latencia y una huella de 948 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MuRIL base) con tres cabezas lineales de clasificación de tokens y secuencia |
| Parametros totales | 237.570.066 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | Solo fp32. El autor advierte explícitamente de que la cuantización dinámica int8 con los valores por defecto de ONNX Runtime degrada el modelo al 11% de precisión; no se proporciona ningún fichero int8 |
| Idiomas soportados | Hindi (hi) e inglés (en), principalmente en escritura latina (hinglish); también acepta devanagari en la detección de spans |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx`, fp32, 948 MB) y safetensors (`model.safetensors`, fp16, para fine-tuning en PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un encoder MuRIL base (google/muril-base-cased) con tres cabezas lineales superpuestas: `tag` con 13 etiquetas BIO para marcar expresiones temporales, `typ` con 3 clases para el tipo de entrada y `dir` con 2 clases para la dirección temporal, calculada sobre el primer token. En el fichero safetensors el encoder aparece bajo el prefijo `enc.` y el módulo completo se define como `Tagger` en `training/train_encoder.py` del repositorio de código. La salida del modelo no es una fecha: es un conjunto de spans etiquetados, un tipo y una dirección temporal; el grounder determinista incluido (`ground.py`) aplica las convenciones de calendario del dataset para producir la fecha y hora finales.

El entrenamiento se realizó sobre 29.911 entradas sintéticas generadas por plantillas (KalParso v3, con spans a nivel de carácter) más 3.300 tuits de PHINC con etiquetas débiles de tiempo verbal derivadas de sus traducciones al inglés. Hiperparámetros: AdamW, learning rate 5e-5, batch de 32, 3 épocas, decaimiento lineal con 6% de warm-up, longitud máxima de 64, una única NVIDIA T4. Ninguna entrada del test humano está presente en los datos de entrenamiento. El checkpoint publicado corresponde a la semilla 7 de cinco semillas de entrenamiento, seleccionado por puntuación de calibración y nunca por puntuación de test; la media de las cinco semillas es 86,1 ± 0,3%.

## Capacidades

- Clasificación de expresiones temporales en hinglish con spans a nivel de token (13 etiquetas BIO): detecta palabras como *parso*, *shaam* o *saade 5 baje*.
- Clasificación del tipo de entrada en tres categorías: `reminder`, `note` y `goal`.
- Determinación del tiempo verbal o dirección temporal (pasado o futuro), lo que desambigua términos como *kal* o *parso*.
- Normalización a fecha y hora exactas (`YYYY-MM-DD`, `HH:MM`) mediante el grounder determinista incluido.
- Inferencia en CPU sin PyTorch, usando ONNX Runtime, tokenizers y numpy.
- Detección zero-shot de expresiones temporales en hindi formal en devanagari (span F1 de 87,0 en NTX), aunque el léxico del grounder no cubre esas expresiones.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto libre, visión ni audio: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Gestión de recordatorios y agendas personales: el modelo convierte una nota rápida en hinglish ("parso shaam saade 5 baje dentist") en un evento con fecha y hora exactas, apto para integración directa en una API de calendario.
- Asistentes de voz o chat para usuarios hindi-hablantes que escriben en escritura latina: permite interpretar entradas informales sin exigir al usuario un formato estructurado ni un idioma formal.
- Enrutado y clasificación de notas entrantes: la cabeza de tipo distingue entre recordatorio, nota y objetivo, lo que permite dirigir cada entrada al flujo de trabajo adecuado (notificaciones, archivo o seguimiento de metas).
- Extracción de fechas en pipelines de procesamiento de texto de redes sociales: los 3.300 tuits de PHINC usados en el entrenamiento indican cierta robustez ante texto informal y ruidoso, útil para analítica de menciones temporales.
- Despliegue en dispositivos de bajos recursos o entornos sin GPU: con 948 MB en fp32 y 29 ms por entrada en un solo hilo de CPU, encaja en servidores modestos, contenedores sin acelerador o incluso equipos de sobremesa.
- Preprocesamiento previo a un LLM generativo: usar KalParso-MuRIL para resolver la parte temporal de forma determinista y barata, y reservar el modelo generativo para el resto de la tarea, reduciendo coste y latencia global.
- Investigación en normalización temporal code-mixed: el modelo, el dataset y el grounder publicados permiten reproducir y extender experimentos sobre expresiones temporales en hinglish.

## Benchmarks y rendimiento

Precisión de fecha y hora simultáneamente correctas sobre las 706 entradas humanas de held-out (`human/test`) del dataset KalParso, y sobre el split de calibración de 262 entradas. Latencia medida en un Intel Core i7-9700 (2019) limitado a 35 W, un hilo, de extremo a extremo incluyendo tokenización y grounding.

| Modelo | Test held-out | Calibración | Latencia por entrada | Notas |
|---|---|---|---|---|
| KalParso-MuRIL fp32 ONNX | 86,4% | 93,8% | 29 ms (1 núcleo) | 948 MB |
| gemma4:26b (sin entrenar, con las mismas convenciones) | 89,0% | no disponible | 10,8 s (8 núcleos) | Prompting, no fine-tuning |
| gemma3:27b | 82,3% | no disponible | no disponible | Prompting |
| qwen3:32b | 69,8% | no disponible | no disponible | Prompting |
| llama3.1:8b | 52,3% | no disponible | no disponible | Prompting |
| dateparser | 20,8% | no disponible | no disponible | Librería determinista |

Media sobre cinco semillas de entrenamiento: 86,1 ± 0,3%. Detección de spans en hindi devanagari zero-shot sobre NTX: span F1 de 87,0 (solo detección; el grounder no cubre esas expresiones).

## Requisitos de hardware

- VRAM estimada: no requiere GPU. En fp32 el fichero ONNX ocupa 948 MB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no necesarias. El autor entrenó con una NVIDIA T4, pero la inferencia publicada está pensada para CPU.
- Cabe en cualquier CPU moderna de consumo; el benchmark de referencia usa un Intel Core i7-9700 de 2019 limitado a 35 W con un solo hilo.
- Opciones de despliegue: ONNX Runtime (vía oficial, con el paquete `kalparso` incluido en el repo), tokenizers y numpy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 29 ms de mediana por entrada en un núcleo (extremo a extremo). El throughput escala aproximadamente con el número de hilos y procesos, aunque el autor no publica cifras de concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (test humano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KalParso-MuRIL | 237,5 M | 64 tokens | 86,4% | Apache 2.0 | Hugging Face, ONNX fp32 |
| KalParso-XLM-R | no disponible en la información | no disponible | no disponible (el autor lo recomienda) | no disponible | Hugging Face |
| KalParso-mDistil | no disponible en la información | no disponible | no disponible (el autor lo describe como el más pequeño) | no disponible | Hugging Face |
| dateparser | no aplica (librería) | no aplica | 20,8% | no disponible | Librería Python |

La model card menciona dos variantes hermanas del mismo proyecto (kalparso-xlmr, recomendada, y kalparso-mdistil, la más pequeña), pero no incluye sus especificaciones ni sus resultados en la información disponible. Frente a los LLM generativos comparados en la model card (gemma4:26b, gemma3:27b, qwen3:32b, llama3.1:8b), KalParso-MuRIL ofrece una precisión en el mismo orden con una latencia tres órdenes de magnitud menor y sin necesidad de GPU.

## Limitaciones y advertencias

- El grounder sigue las convenciones escritas del dataset: por ejemplo, *agle Friday* significa el viernes de la semana calendario siguiente (de lunes a domingo). Es necesario leer `spec.md` del dataset antes de confiar en casos límite.
- Entrenado mayoritariamente con hinglish en escritura latina. En hindi formal en devanagari detecta expresiones temporales zero-shot (span F1 de 87,0 en NTX), pero el léxico del grounder no las cubre, por lo que la normalización a fecha fallará en ese registro.
- El conjunto de test humano lo escribió un único hablante, de modo que la precisión para los hábitos de otros hablantes puede diferir.
- No debe cuantizarse a int8: la cuantización dinámica con los valores por defecto de ONNX Runtime degrada el modelo al 11%. Solo se distribuye fp32.
- Riesgo de alucinación bajo en la parte de etiquetado, pero el modelo puede marcar spans incorrectos o asignar un tipo erróneo; el grounder es determinista y no inventa fechas, pero propaga los errores de los spans.
- Longitud máxima de 64 tokens: las entradas más largas deben truncarse o dividirse, con posible pérdida de expresiones temporales.
- Licencia Apache 2.0, que permite uso comercial; aun así, conviene verificar las condiciones del dataset KalParso y de PHINC si se redistribuyen datos derivados.
- El artículo asociado está en revisión en el momento de la publicación, por lo que las cifras pueden cambiar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/imsg8/kalparso-muril
- Dataset KalParso: https://huggingface.co/datasets/imsg8/kalparso
- Código, entrenamiento y evaluación: https://github.com/imsg8/kalparso
- Variante kalparso-xlmr (recomendada): https://huggingface.co/imsg8/kalparso-xlmr
- Variante kalparso-mdistil (la más pequeña): https://huggingface.co/imsg8/kalparso-mdistil
- Modelo base google/muril-base-cased: https://huggingface.co/google/muril-base-cased
