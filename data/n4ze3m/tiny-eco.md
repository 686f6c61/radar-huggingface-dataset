# n4ze3m/tiny-eco

## Resumen

tiny-eco es un reconocedor de voz en ingles de muy pequeno tamano (9,95 millones de parametros), desarrollado por n4ze3m y publicado con licencia Apache-2.0. Su propuesta principal es ejecutar reconocimiento automatico del habla (ASR) en un unico hilo de CPU, tanto en Node.js como dentro de un navegador, lo que lo hace adecuado para subtitulado en directo y transcripcion local sin GPU ni servicios en la nube.

El modelo combina un encoder Conformer de 16 capas con una cabeza CTC que puntua 256 word pieces cada 40 ms de audio, una cabeza auxiliar de contexto de etiqueta ("Logit-Residual Label-Context CTC") que corrige los logits a partir de las dos ultimas piezas ya escritas, y un decodificador de busqueda por prefijos apoyado en una lista de palabras y una tabla de contexto de palabras almacenadas. El resultado es un WER medio del 11,37 % en siete conjuntos de prueba publicos en ingles usando el scorer del Open ASR Leaderboard.

Es relevante ahora por su eficiencia extrema: los pesos del encoder ocupan entre 14,6 MB (int8) y 39,7 MB (fp32) en formato ONNX, por lo que cabe en cualquier dispositivo y permite privacidad total al procesar audio de forma local. Sus limitaciones son claras: solo ingles, entrada mono a 16 kHz y salida en minusculas sin puntuacion ni digitos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 16 capas con cabeza CTC y cabeza de contexto de etiqueta (Logit-Residual Label-Context CTC) |
| Parametros totales | 9.947.502 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa audio en tramas de 40 ms (256 word pieces por trama) |
| Tipos de cuantizacion | fp16, fp32 (32-bit) e int8 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder), PyTorch (`tiny-eco.pt`), word-piece model BPE (`bpe256.model`), binarios auxiliares (`head.bin`, `context.bin`), lista de palabras (`words.tsv.gz`) |

## Arquitectura y entrenamiento

La arquitectura se compone de tres piezas. Primero, un encoder Conformer de 16 capas con una capa CTC que asigna puntuaciones a 256 word pieces por cada 40 ms de audio; el encoder se ejecuta una sola vez por pasada. Segundo, una cabeza pequena de contexto de etiqueta que anade una correccion residual a esas puntuaciones utilizando las dos ultimas word pieces ya generadas, sin volver a ejecutar el encoder. Tercero, un lector de busqueda por prefijos que selecciona el texto final apoyandose en una lista de palabras y en una tabla de contexto de palabras (que palabras tienden a seguir a cuales); ambos recursos son datos almacenados, no pesos aprendidos.

El entrenamiento utilizo LibriSpeech, Common Voice, People's Speech, VoxPopuli, YODAS y AMI (a traves de LoquaciousSet), Earnings-22 y un conjunto de datos privado creado por el autor. El autor indica que esos conjuntos de evaluacion se leyeron muchas veces durante el desarrollo, por lo que no deben considerarse estrictamente no vistos. Las etiquetas y el entrenamiento contaron con la ayuda de `granite-speech-5.0-470m-turboctc` y `Rumble-2-Flash`, aunque ninguno es necesario para ejecutar el modelo. Las frases sinteticas de la tabla de contexto de palabras fueron generadas con Claude Haiku. No se menciona el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico de voz en ingles sobre audio mono a 16 kHz.
- Transcripcion de archivos completos y generacion de subtitulos en directo con aproximadamente 1,2 segundos de retraso respecto al hablante.
- Ejecucion en un unico hilo de CPU, tanto en Node.js como en navegador.
- Salida restringida a palabras en minusculas, sin puntuacion, mayusculas ni digitos.
- Decodificacion mejorada mediante busqueda por prefijos con lista de palabras y tabla de contexto de palabras.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio además de la transcripcion.

## Casos de uso

- Subtitulado en directo en aplicaciones web: el modelo puede generar subtitulos con un retraso de unos 1,2 segundos ejecutandose en el navegador, lo que evita enviar audio a servidores externos y reduce costes de infraestructura.
- Transcripcion offline en herramientas de escritorio: al ocupar apenas 20 MB en fp16, se puede distribuir dentro de un ejecutable en Electron o una CLI de Node.js para transcribir grabaciones sin conexion ni GPU.
- Procesamiento masivo de audio en CPU: en un servidor sin GPU, la ejecucion en un hilo de CPU permite procesar lotes de reuniones o llamadas en paralelo con baja huella de memoria (el repositorio completo ocupa 0,9 GB, y los artefactos de inferencia suman alrededor de 32 MB en fp16).
- Aplicaciones de privacidad y cumplimiento normativo: al no requerir la nube, las transcripciones de audio sensible (sanidad, atencion al cliente) permanecen en el dispositivo del usuario.
- Transcripcion de contenido audiovisual para busqueda y archivado: el modelo permite indexar podcasts, videos o grabaciones de reuniones en ingles a traves de la API de Node.js, generando texto en minusculas facil de normalizar posteriormente.
- Prototipado rapido de pipelines ASR: gracias al formato ONNX y al modelo `tiny-eco.pt` en PyTorch, se puede integrar en pruebas de concepto con ejecucion en CPU y migrar a variantes mayores solo si el WER es insuficiente.
- Dictado de voz local en editores o formularios en ingles, aceptando la ausencia de puntuacion y digitos en el texto resultante.

## Benchmarks y rendimiento

Word error rate (%) en siete conjuntos de prueba publicos en ingles, con el scorer del Open ASR Leaderboard:

| | Mean | AMI | Earnings22 | GigaSpeech | SPGISpeech | URGENT 2024 | Monsoon | VoxPopuli |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| tiny-eco | **11,37** | 12,15 | 13,72 | 11,45 | 5,23 | 21,87 | 10,46 | 4,69 |
| Sin la tabla de contexto de palabras | 11,86 | 12,58 | 14,63 | 11,85 | 5,55 | 22,46 | 11,11 | 4,86 |

El conjunto de evaluacion se reutilizo repetidamente durante el desarrollo, por lo que estos resultados no de deben interpretar como mediciones sobre datos estrictamente no vistos. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta disenado para ejecutarse en un hilo de CPU.
- Huella de memoria de los artefactos de inferencia: 14,6 MB (int8), 20,1 MB (fp16, el valor por defecto) o 39,7 MB (fp32) del encoder, mas 0,56 MB de la cabeza, 0,98 MB de la lista de palabras y 10,0 MB de la tabla de contexto, aproximadamente 46 MB en total en fp16.
- GPU recomendadas: no aplica; el modelo no esta pensado para GPU. Puede ejecutarse en cualquier CPU moderna, incluidos dispositivos de bajos recursos y navegadores.
- Despliegue: ONNX Runtime en Node.js o navegador (via el repositorio `n4ze3m/tiny-eco` y el comando `node read.mjs`), con pesos PyTorch (`tiny-eco.pt`) para integraciones en Python. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: aproximadamente 1,2 segundos de retraso en subtitulos en directo segun el autor. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-eco | 9,95 M | N/A (audio 16 kHz mono) | 11,37 % (media Open ASR Leaderboard en 7 sets) | Apache-2.0 | Hugging Face, ONNX, PyTorch |
| granite-speech-5.0-470m-turboctc | 470 M | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Rumble-2-Flash | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |

Los dos modelos mencionados solo se citan en la model card como apoyo para etiquetar y entrenar; no se proporcionan sus datos de rendimiento. Otros modelos comparables de ASR en ingles de muy bajo tamano no estan documentados en la informacion disponible.

## Limitaciones y advertencias

- Solo admite ingles y entrada de audio mono a 16 kHz.
- La salida es en minusculas y carece de puntuacion, mayusculas y digitos, lo que exige un postprocesado si se necesita texto formateado.
- Los acentos marcados, el ruido de fondo y los nombres propios nuevos degradan la precision.
- Los subtitulos en directo tienen un retraso de aproximadamente 1,2 segundos.
- Los resultados de los benchmarks se obtuvieron sobre conjuntos leidos repetidamente durante el desarrollo, por lo que pueden sobreestimar el rendimiento en datos nuevos.
- La tabla de contexto de palabras se genero con frases sinteticas de Claude Haiku, lo que puede introducir sesgos en las predicciones del lector.
- Parte de los datos de entrenamiento es un conjunto privado del autor, no auditable, y no se detalla su composicion ni su licencia.
- La licencia Apache-2.0 permite uso comercial, pero los terminos de los conjuntos de datos originales (CC BY, CC BY-SA) pueden imponer obligaciones de atribucion si se redistribuyen derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/n4ze3m/tiny-eco
- Demo: https://tiny-eco.n4ze3m.com
- Codigo: https://github.com/n4ze3m/tiny-eco
- Documentacion de formato (FORMAT.md) y fuentes (SOURCES.md): referenciados en el repositorio de GitHub
- Modelo auxiliar de etiquetado: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Modelo auxiliar de etiquetado: https://huggingface.co/Reson8/Rumble-2-Flash
