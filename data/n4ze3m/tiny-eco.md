# n4ze3m/tiny-eco

## Resumen

tiny-eco es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por n4ze3m, distribuido bajo licencia Apache-2.0. Se trata de un modelo extremadamente compacto, con 9.947.502 parametros (aproximadamente 9,9 millones), disenado para ejecutarse en un unico hilo de CPU tanto en Node.js como en el navegador. Su proposito es ofrecer transcripcion de audio y subtitulos en vivo sin necesidad de GPU ni infraestructura de servidor dedicada.

El modelo emplea una arquitectura de encoder Conformer de 16 capas con una capa CTC que puntua 256 word pieces por cada 40 ms de audio. Sobre esa base incorpora una innovacion propia denominada Logit-Residual Label-Context CTC: una cabeza ligera que anade una correccion a las puntuaciones del encoder utilizando los dos ultimos word pieces ya escritos, de modo que el encoder se ejecuta una sola vez. La decodificacion se realiza mediante una busqueda de prefijos asistida por una lista de palabras y una tabla de contexto de palabras (que palabras tienden a seguir a cuales).

Su relevancia actual radica en la combinacion de un tamano minimo (el encoder en fp16 ocupa 20,1 MB) con un rendimiento competitivo en la Open ASR Leaderboard: un WER medio del 11,37 % en siete conjuntos de prueba publicos en ingles. Esto lo hace adecuado para escenarios de despliegue en el borde (navegador, dispositivos con recursos limitados) donde modelos ASR de cientos de millones de parametros no son viables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 16 capas con capa CTC y cabeza Logit-Residual Label-Context CTC |
| Parametros totales | 9.947.502 (aproximadamente 9,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 40 ms por frame) |
| Tipos de cuantizacion | fp16 (16 bits), fp32 (32 bits), int8 (8 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | ONNX (encoder), binario (cabeza y tabla de contexto), PyTorch (.pt), modelo BPE |
| Entrada | Audio mono a 16 kHz |
| Salida | Palabras en minusculas, sin puntuacion, mayusculas ni digitos |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo se compone de tres piezas. El encoder es un Conformer de 16 capas con una capa CTC que produce puntuaciones sobre 256 word pieces cada 40 ms de audio. La cabeza de contexto de etiquetas (label-context head) es un modulo pequeno que anade una correccion a esas puntuaciones basandose en los dos ultimos word pieces ya generados; el encoder sigue ejecutandose una sola vez, por lo que el coste computacional adicional es minimo. Finalmente, el lector (reader) realiza una busqueda de prefijos apoyada en una lista de palabras y una tabla de contexto de palabras que modela que terminos tienden a seguir a cuales.

Los datos de entrenamiento incluyen LibriSpeech, Common Voice, People's Speech, VoxPopuli, YODAS y AMI (a traves de LoquaciousSet), Earnings-22 y un conjunto de datos privado creado por el autor que podria publicarse en el futuro. La lista de palabras y la tabla de contexto son datos almacenados, no pesos aprendidos; las frases sinteticas de la tabla de contexto fueron generadas por Claude Haiku. El autor senala que los conjuntos de prueba se leyeron muchas veces durante el desarrollo, por lo que no son datos no vistos. Los modelos ibm-granite/granite-speech-5.0-470m-turboctc y Reson8/Rumble-2-Flash ayudaron en el etiquetado y el entrenamiento, aunque no son necesarios para ejecutar el modelo. No se detalla en la informacion disponible el numero total de tokens de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en ingles sobre audio mono a 16 kHz.
- Transcripcion de archivos de audio completos.
- Generacion de subtitulos en vivo (live captions) con un retardo de aproximadamente 1,2 segundos respecto al hablante.
- Ejecucion en un unico hilo de CPU, tanto en Node.js como en el navegador.
- Decodificacion asistida por lista de palabras y tabla de contexto de palabras para mejorar la precision.
- Salida de texto en minusculas, sin puntuacion, mayusculas ni digitos.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla del ASR.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Subtitulos en vivo en aplicaciones web: el modelo puede ejecutarse en el navegador mediante ONNX y generar subtitulos con un retardo de aproximadamente 1,2 segundos, sin necesidad de enviar audio a un servidor.
- Transcripcion de reuniones y notas de voz en herramientas de escritorio basadas en Node.js: al ejecutarse en un solo hilo de CPU y ocupar apenas 20 MB en fp16, puede integrarse en aplicaciones Electron o CLI sin dependencias de GPU.
- Asistentes de voz en dispositivos con recursos limitados: su tamano reducido permite desplegarlo en entornos de borde donde no hay GPU disponible.
- Accesibilidad para personas con discapacidad auditiva: generacion de subtitulos en tiempo real en videos o retransmisiones con audio en ingles.
- Procesamiento por lotes de archivos de audio en pipelines de bajo coste: la version int8 (14,6 MB) permite transcribir grandes volumenes en CPU con un coste computacional minimo.
- Prototipado rapido de funcionalidades de voz en aplicaciones: la disponibilidad de pesos ONNX y un repositorio de codigo con scripts de ejemplo facilita la integracion y las pruebas.
- Indexacion y busqueda de contenido hablado: transcripcion de archivos de audio para generar texto buscable en sistemas de gestion documental.

## Benchmarks y rendimiento

Word error rate (%) en siete conjuntos de prueba publicos en ingles, con el scorer de la Open ASR Leaderboard:

| Modelo | Mean | AMI | Earnings22 | GigaSpeech | SPGISpeech | URGENT 2024 | Monsoon | VoxPopuli |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| tiny-eco | 11,37 | 12,15 | 13,72 | 11,45 | 5,23 | 21,87 | 10,46 | 4,69 |
| Sin la tabla de contexto de palabras | 11,86 | 12,58 | 14,63 | 11,85 | 5,55 | 22,46 | 11,11 | 4,86 |

El autor advierte que estos conjuntos se leyeron muchas veces durante el desarrollo, por lo que no son datos no vistos. No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para ejecutarse en CPU.
- GPU recomendadas: no aplica; el modelo no necesita GPU. Puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU de consumo: si, aunque no es necesario; el encoder fp16 ocupa 20,1 MB y el int8 14,6 MB, por lo que cabe en cualquier GPU, incluida una RTX 4090, pero su uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (Node.js y navegador), PyTorch (pesos .pt disponibles), scripts propios del repositorio (read.mjs). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput estimados: los subtitulos en vivo presentan un retardo de aproximadamente 1,2 segundos respecto al hablante. No se proporcionan cifras de throughput en la informacion disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables en los mismos conjuntos de prueba. Como referencia de categoria, el propio autor cita ibm-granite/granite-speech-5.0-470m-turboctc (470 M de parametros) y Reson8/Rumble-2-Flash como modelos que ayudaron en el etiquetado y entrenamiento, pero no se ofrecen comparaciones de rendimiento ni especificaciones detalladas de estos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-eco | 9,9 M | no disponible | WER medio 11,37 % | Apache-2.0 | Hugging Face, ONNX, PyTorch |
| ibm-granite/granite-speech-5.0-470m-turboctc | 470 M | no disponible | no disponible | no disponible | Hugging Face |
| Reson8/Rumble-2-Flash | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo admite ingles; no soporta otros idiomas.
- La entrada debe ser audio mono a 16 kHz.
- La salida son palabras en minusculas: no genera puntuacion, mayusculas ni digitos.
- Los acentos marcados, el ruido de fondo y los nombres nuevos son mas dificiles de transcribir.
- Los subtitulos en vivo presentan un retardo de aproximadamente 1,2 segundos.
- Los conjuntos de prueba se leyeron repetidamente durante el desarrollo, por lo que las metricas publicadas no reflejan rendimiento sobre datos no vistos.
- La lista de palabras y la tabla de contexto son datos almacenados, no pesos aprendidos, lo que puede introducir sesgos derivados de su composicion.
- El conjunto de datos privado de entrenamiento podria no publicarse, lo que limita la reproducibilidad completa del entrenamiento.
- No se han documentado sesgos especificos en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las licencias de los conjuntos de datos de entrenamiento citados (AMI CC BY 4.0, YODAS CC BY 3.0, LibriSpeech CC BY 4.0, People's Speech CC BY y CC BY-SA, Earnings-22 CC BY-SA 4.0, LoquaciousSet CC BY 3.0 y CC BY 4.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/n4ze3m/tiny-eco
- Demo: https://tiny-eco.n4ze3m.com
- Codigo: https://github.com/n4ze3m/tiny-eco
- Documentacion de formato: FORMAT.md (en el repositorio)
- Fuentes de datos: SOURCES.md (en el repositorio)
- ibm-granite/granite-speech-5.0-470m-turboctc: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
