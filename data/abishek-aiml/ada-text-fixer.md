# abishek-aiml/ada-text-fixer

## Resumen

ADA Text Fixer v0.3 es un modelo de etiquetado de tokens (*token classification*) en formato ONNX desarrollado por abishek-aiml. Su funcion es convertir la salida sin formato de sistemas de reconocimiento automatico del habla (*speech-to-text*) en texto legible: anade puntuacion, aplica mayusculas en ingles (*truecasing*), normaliza numeros escritos con palabras a digitos (*inverse text normalization*) y corrige errores ortograficos claros en tamil.

El modelo parte de google/muril-base-cased, recortado a 9 capas y al vocabulario de tamil e ingles, y se distribuye en un unico paquete de 107 MB que no requiere GPU ni PyTorch. Segun la model card, una linea de 20 palabras se procesa en aproximadamente 0,02 segundos con 4 hilos de CPU. Su relevancia radica en que aborda un cuello de botella habitual en pipelines de STT en produccion (texto continuo sin separadores ni mayusculas) con un coste computacional minimo y buenos resultados declarados en tamil e ingles.

Se publica bajo licencia CC BY 4.0, con codigo MIT, y el repositorio ocupa 0,1 GB. El modelo fue creado el 25 de diciembre de 2026 y, en el momento de redactar esta ficha, acumula 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en google/muril-base-cased, recortado a 9 capas y vocabulario tamil-ingles |
| Parametros totales | No disponible (el modelo base muRIL es de tamano base; el recorte a 9 capas reduce el conteo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en ONNX optimizada para CPU) |
| Idiomas soportados | Tamil (ta) e ingles (en) |
| Licencia | CC BY 4.0 (codigo MIT) |
| Formato de pesos | ONNX (tamano del paquete: 107 MB) |

## Arquitectura y entrenamiento

ADA Text Fixer es un etiquetador de tokens ligeros: para cada palabra predice que marca de puntuacion va despues y, en ingles, si debe llevar mayuscula inicial. El diseno garantiza que el modelo no puede anadir ni eliminar palabras, solo etiquetarlas, lo que limita el riesgo de alucinacion en la reconstruccion del texto.

Se construye sobre MuRIL de Google (licencia Apache 2.0), recortado a 9 capas y reducido al vocabulario de tamil e ingles. El entrenamiento combina datos del corpus Bharat Parallel Corpus Collection (AI4Bharat), parrafos web de FineWeb y FineWeb-2 (Hugging Face, ODC-BY 1.0), y conversaciones de tareas en ingles procedentes de Taskmaster (Google, CC BY 4.0). La entrada se formateo imitando la salida de ADA-STT para acercar el dominio de entrenamiento al de inferencia. La normalizacion de numeros se realiza mediante reglas, no por aprendizaje, y la correccion ortografica en tamil solo se activa cuando una palabra no aparece en una lista lexica amplia y existe una palabra frecuente muy cercana. La seleccion de hiperparametros y del punto de parada se hizo sobre oraciones de desarrollo separadas; el conjunto de test se puntuo una unica vez al final.

## Capacidades

- Restauracion de puntuacion: puntos, comas, signos de interrogacion y otros separadores en tamil e ingles.
- Truecasing en ingles: mayusculas al inicio de oracion y en nombres propios, sin tocar en texto mixto las palabras inglesas dentro de una oracion en tamil.
- Normalizacion inversa de numeros: convierte palabras numericas en digitos ("two hundred fifty" pasa a "250"); comportamiento configurable con el parametro `digits=False`.
- Correccion ortografica en tamil para errores claros, segun la model card repara el 49 % de los errores tipograficos con un 0,13 % de falsos positivos.
- Correccion ortografica en ingles desactivada por defecto por el exceso de cambios sobre nombres propios.
- Deteccion automatica del idioma a partir del sistema de escritura del texto, sin seleccion manual.
- Incluye interfaz de linea de comandos (`ada-fix`) para encadenarse con sistemas STT (`ada-stt talk.wav | ada-fix`).
- Pipeline de token classification consumible via libreria ONNX.
- No soporta tool calling, ni razonamiento multi-paso, ni agentes.

## Casos de uso

- Postprocesado de transcripciones STT en produccion: encadenar la salida de un sistema de reconocimiento del habla a ADA Text Fixer para obtener texto con puntos, comas y mayusculas sin coste adicional en GPU.
- Subtitulado y generacion de transcripciones para audio en tamil e ingles: añadir puntuacion y normalizar horas y numeros antes de servir el resultado a revisores humanos o a buscadores.
- Informes de atencion al cliente basados en llamadas gravadas: convertir transcripciones largas en texto legible para su indexacion, resume automatico o archivo documental.
- Datos sinteticos para entrenar modelos de puntuacion: generar pares de oraciones sin puntuacion y con puntuacion para augmentar datasets de entrenamiento en tamil e ingles.
- Integracion en CDs de investigacion sobre procesamiento de lenguas bajas en recursos: usar el modelo como baseline o como componente de puntuacion en pipelines academicos para tamil.
- Normalizacion previa de texto para busqueda web y sistemas de QA: convertir "two hundred fifty" en "250" y añadir signos que mejoran la tokenizacion y la recuperacion.
- Anonimizacion y auditoria sobre transcripciones de reuniones: procesar en CPU instalada, sin necesidad de infraestructura GPU, escenarios con requisitos de privacidad y despliegue on-premise.
- Etiquetado interactivo para edicion humana: marcar automaticamente las zonas donde el modelo predice puntuacion para ayudar en la revision de transcripciones.

## Benchmarks y rendimiento

La model card incluye una comparativa de F1 (mayor es mejor) frente a 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase y Horizon-Labs/multilingual-punctuation-truecase-base. Los datos disponibles en la informacion del modelo son:

| Benchmark (F1) | ADA Text Fixer v0.3 | 1-800-BAD-CODE | Horizon-Labs |
|---|---|---|---|
| Tamil, fin de oracion | 91.2 | 85.5 | No disponible |
| Tamil, comas | 70.8 | 60.7 | No disponible |
| Tamil, signos de interrogacion | 97.2 | 88.9 | No disponible |
| Ingles, fin de oracion | 91.3 | No disponible | 89.7 |
| Ingles, comas | 69.5 | No disponible | 69.1 |
| Ingles, signos de interrogacion | 90.2 | No disponible | 86.9 |
| Tamano de descarga | 107 MB | 1.112 MB | 1.230 MB |

Resumen agregado declarado por el autor: F1 medio de las tres marcas de puntuacion de 86,4 en tamil frente a 78,3 del mejor competidor (intervalo de confianza del 95 %: 5,5 a 10,8) y de 82,8 en ingles frente a 81,2 (0,8 a 2,5). En grabaciones reales (FLEURS, transcritas por ADA-STT con errores), F1 de fin de oracion de 82,3 en tamil y 89,2 en ingles; comas de 55,7 y 68,8. Comentario adicional del autor sobre noticias: en ingles empata con Horizon-Labs (76,7 frente a 77,9) y en tamil empata con 1-800-BAD-CODE en fin de oracion (73,1 frente a 72,4) pero queda por debajo en signos de interrogacion (73,5 frente a 79,5).

## Requisitos de hardware

- VRAM para inferencia: 0 GB, el modelo se ejecuta en CPU; el paquete ONNX ocupa 107 MB y el repositorio 0,1 GB.
- GPU recomendadas: no aplica; el banco de pruebas declarado es una CPU de 4 hilos.
- Cabe en cualquier consumer GPU y tambien en equipos sin GPU (portatiles, servidores con CPU unicamente).
- Opciones de despliegue: libreria ONNX directamente; el autor ofrece el paquete `ada-speech[fix]` de PyPI con la clase `Fixer` y la CLI `ada-stt talk.wav | ada-fix`. vLLM, llama.cpp, Ollama y TGI no estan soportados, el formato ONNX no es compatible con esos servidores de inferencia.
- Latencia aproximada: 0,02 s por linea de 20 palabras en 4 hilos de CPU, segun la model card.
- Throughput: no disponible mas alla de la cifra de latencia anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 tamil (media) | F1 ingles (media) | Licencia | Descarga |
|---|---|---|---|---|---|---|
| ADA Text Fixer v0.3 | Base de MuRIL recortado a 9 capas | No disponible | 86,4 | 82,8 | CC BY 4.0, codigo MIT | 107 MB |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | No disponible | No disponible | 78,3 | No disponible | No disponible | 1.112 MB |
| Horizon-Labs/multilingual-punctuation-truecase-base | No disponible | No disponible | No disponible | 81,2 | No disponible | 1.230 MB |

La ventaja declarada por el autor es un F1 medio superior con un tamano aproximadamente diez veces menor que los competidores citados, ademas de una licencia permisiva que permite uso comercial siempre que se atribuya la autoria.

## Limitaciones y advertencias

- Las comas son parcialmente subjetivas; es esperable que el sistema coloque algunas de forma distinta a la preferida por un revisor humano.
- No corrige palabras mal transcritas por sistemas STT, salvo los errores ortograficos claros que detecta el corrector en tamil.
- Las horas se convierten en dos numeros separados ("ten thirty" pasa a "10 30") y los ceros a la izquierda se eliminan ("zero eight" pasa a 8).
- Las noticias son el genero mas dificil: en ingles empatan con Horizon-Labs (76,7 frente a 77,9) y en tamil empata en fin de oracion con 1-800-BAD-CODE pero cae 6 puntos en signos de interrogacion (73,5 frente a 79,5).
- El conjunto de test en tamil procede de textos de salud y solo contiene 35 signos de interrogacion, por lo que la precision en ese tipo de marca puede estar sobrestimada.
- Solo cubre tamil e ingles. En texto mixto, las palabras inglesas dentro de una oracion en tamil no reciben mayuscula inicial.
- Correccion ortografica en ingles desactivada por defecto; en tamil, aunque conservadora, puede modificar nombres propios poco frecuentes.
- No puede anadir ni eliminar palabras por diseno, por lo que no debe usarse para reescribir o cribar el contenido, solo para anotar marcas y mayusculas.
- Licencia CC BY 4.0: requiere atribucion en usos derivados, tambien en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-text-fixer
- Perfil del autor: https://huggingface.co/abishek-aiml
- Paquete PyPI de codigo de inferencia: https://pypi.org/project/ada-speech/
- Dataset de entrenamiento (puntuacion): https://huggingface.co/datasets/abishek-aiml/ada-punctuation-train
- Dataset de benchmark: https://huggingface.co/datasets/abishek-aiml/ada-punctuation-bench
- Modelo base: https://huggingface.co/google/muril-base-cased
- Competidor 1-800-BAD-CODE: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Competidor Horizon-Labs: https://huggingface.co/Horizon-Labs/multilingual-punctuation-truecase-base
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Dataset BPCC de AI4Bharat: https://huggingface.co/datasets/ai4bharat/BPCC
