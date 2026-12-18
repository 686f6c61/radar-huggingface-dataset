# mouthful/wav2vec2-large-lv60-greek-phone-onnx-fp16

## Resumen

`mouthful/wav2vec2-large-lv60-greek-phone-onnx-fp16` es un reconocedor de fonemas para griego derivado de `wav2vec2-large-lv60` (arquitectura Wav2Vec2 de Meta AI) y exportado a formato ONNX con pesos en media precision (fp16). Lo publica el usuario `mouthful` como artefacto de despliegue del modelo base `mouthful/wav2vec2-large-lv60-greek-phone`, orientado al juego de pronunciacion Mouthful para dispositivos moviles.

El modelo recibe una forma de onda de audio mono a 16 kHz normalizada (media cero, varianza unidad) y devuelve logits por fotograma con una resolucion temporal de 20 ms, pensados para decodificacion CTC. Su relevancia practica es de ingenieria: permite ejecutar un modelo de ~300 M de parametros en entornos con recursos limitados gracias a ONNX Runtime y fp16, manteniendo las tasas de acierto del modelo en precision completa segun el autor.

No es un modelo de lenguaje generativo, sino un clasificador acustico de fonemas; su utilidad se limita a tareas de reconocimiento fonetico y evaluacion de pronunciacion en griego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional + encoder de auto-atencion, CTC) |
| Parametros totales | no disponible (el modelo base `wav2vec2-large` tiene ~317 M; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; salida a 1 fotograma cada 20 ms) |
| Tipos de cuantizacion | fp16 (pesos en media precision); no se indican otras variantes |
| Idiomas soportados | griego (fonemas); no se detalla el conjunto de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`), mas `vocab.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Wav2Vec2-large-lv60: un extractor de caracteristicas convolucional seguido de un encoder transformer que produce representaciones por fotograma, entrenado con objective contrastivo auto-supervisado (lv60) y afinado para reconocimiento de fonemas con CTC. La salida son logits de vocabulario fonetico (ids definidos en `vocab.json`), con `pad_token_id` como blank de CTC.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o horas de audio, ni sobre el uso de tecnicas de ajuste adicionales. La unica innovacion documentada es la exportacion a ONNX con pesos fp16 para reducir el tamano y facilitar la inferencia en movil: el repo ocupa aproximadamente 0,6 GB. El autor reporta que las tasas de acierto del juego con esta version coinciden con las del modelo en precision completa.

## Capacidades

- Reconocimiento de fonemas en audio griego a partir de formas de onda de 16 kHz.
- Salida de logits por fotograma cada 20 ms, apta para decodificacion CTC.
- Inferencia via ONNX Runtime con pesos fp16, pensada para dispositivos moviles.
- Evaluacion de pronunciacion en el contexto del juego Mouthful (aceptacion de palabras correctas e imperfectas).
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes.
- Capacidades multilingues: no disponibles; el modelo esta orientado al griego.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones educativas de griego: el modelo compara la secuencia de fonemas reconocida con la esperada y puntua el grado de acierto, usando la resolucion de 20 ms para localizar errores.
- Juegos de pronunciacion en movil: el formato ONNX fp16 y el tamano de ~0,6 GB permiten integrar el reconocedor en apps con memoria y computo limitados, como el juego Mouthful.
- Practica de lectura en voz alta: transcripcion fonetica de frases griegas para dar retroalimentacion al alumno sobre fonemas concretos.
- Investigacion en fonetica computacional: extraccion de alineamientos foneticos y analisis de variacion de pronunciacion en corpus de habla griega.
- Sistemas de dictado asistido por fonemas: uso como capa acustica intermedia en pipelines de reconocimiento de voz en griego.
- Deteccion de errores de articulacion en terapia del habla: comparacion de la salida fonetica con patrones de referencia para identificar fonemas problematicos.

## Benchmarks y rendimiento

El autor reporta las siguientes metricas de aceptacion en el juego (modelo fp16 frente a precision completa):

| Metrica | fp16 | Precision completa |
|---|---|---|
| Palabras del juego correctas | 97,5 % | no disponible |
| Palabras con un error aceptadas | 36,6 % | 35,0 % |

No se han publicado resultados de benchmarks estandar (por ejemplo, PER/WER sobre corpus publicos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con pesos fp16 y un repo de ~0,6 GB, la inferencia en CPU o GPU con unos pocos GB de memoria es viable.
- GPU recomendadas: no se especifican; al ser un modelo de ~300 M de parametros, cabe en GPUs consumer (RTX 3060, RTX 4090) y en aceleradores como A100/H100 sin problemas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2-4 GB de VRAM disponible.
- Opciones de despliegue: ONNX Runtime (formato nativo del repo); tambien es posible convertir a otros runtimes, aunque no se documenta.
- Latencia y throughput: no disponibles; la salida a 20 ms por fotograma condiciona la granularidad temporal, no la latencia de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mouthful/wav2vec2-large-lv60-greek-phone-onnx-fp16` | ~300 M (no confirmado) | audio variable, 20 ms/fotograma | 97,5 % palabras correctas en el juego (autor) | Apache 2.0 | Hugging Face |
| `mouthful/wav2vec2-large-lv60-greek-phone` (base) | ~300 M (no confirmado) | audio variable | referencia de precision completa | Apache 2.0 (segun el repo base) | Hugging Face |
| Wav2Vec2-large-lv60 original (Meta) | ~317 M | audio variable | no disponible para griego | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros reconocedores foneticos griegos en la informacion proporcionada.

## Limitaciones y advertencias

- Orientado exclusivamente al griego; no se documenta cobertura de otros idiomas.
- Es un clasificador fonetico, no un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- La precision en palabras con un error (36,6 % aceptadas) indica una tolerancia moderada a pronunciaciones imperfectas; puede rechazar variantes validas.
- No se documentan sesgos, composicion del dataset ni condiciones de grabacion; el rendimiento puede degradarse con ruido, acentos no representados o audio distinto de 16 kHz.
- Requiere normalizacion previa de la forma de onda (media cero, varianza unidad) y remuestreo a 16 kHz.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; no se indican restricciones adicionales.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mouthful/wav2vec2-large-lv60-greek-phone-onnx-fp16
- Modelo base: https://huggingface.co/mouthful/wav2vec2-large-lv60-greek-phone
- Paper de Wav2Vec2 (referencia de arquitectura, no enlazado en la informacion): no disponible en los resultados de busqueda
- Resultados de busqueda web: solo entradas de diccionario sobre la palabra "mouthful" (WordReference, Linguee, Cambridge, Reverso), sin relacion tecnica con el modelo.
