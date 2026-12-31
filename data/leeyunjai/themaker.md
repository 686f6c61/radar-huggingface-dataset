# leeyunjai/themaker

## Resumen

TheMaker es un paquete de modelos de IA orientado a robótica educativa, publicado por el usuario leeyunjai en Hugging Face, que agrupa los modelos de dispositivo para los robots educativos Circulus Pibo y PiBrain junto con un conjunto de modelos pequeños para navegador y PC. El repositorio combina modelos de lenguaje en formato GGUF (mayoritariamente ajustes finos de Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B, más Gemma 3 1B IT sin modificar), módulos de voz (TTS y STT cuantizados a int8 de Supertonic 3 y SenseVoiceSmall con Silero VAD) y visión por computador (detección de objetos, caras, manos y mascarillas en ONNX/OpenVINO).

El objetivo es proporcionar una pila completa que funcione sin conexión en un dispositivo Raspberry Pi (ruta `/home/pi/.model`) y que, en paralelo, ofrezca modelos especializados de 0,34 GB a 2,26 GB para tareas concretas de aprendizaje: práctica de escritura en inglés, corrección de inglés y coreano, asistencia de programación por bloques, juego de las veinte preguntas y conversación educativa. Los metadatos del Hub indican 3.674.182.656 parámetros de pesos completos y un tamaño de repositorio de 21,9 GB.

Es relevante ahora porque muestra un patrón de despliegue de IA en el borde (edge) con modelos muy cuantizados, licencias permisivas en las partes derivadas y un enfoque de evaluación propio y reproducible mediante reglas, en lugar de benchmarks públicos. Cuenta con 4518 descargas y 2 likes, y se actualizó el 31 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (ajustes finos de Qwen3.5-0.8B, Qwen3.5-2B y Qwen3.5-4B; Gemma 3 1B IT sin modificar), más módulos TTS/STT y modelos de visión ONNX |
| Parametros totales | 3.674.182.656 (metadatos del Hub para el conjunto de pesos); por componente: 0,8B, 2B, 4B y 1B |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | 2048 tokens recomendados en llama.cpp (`--ctx-size 2048`) |
| Tipos de cuantizacion | GGUF con matriz de importancia (imatrix); módulos de voz en int8; visión en ONNX/OpenVINO |
| Idiomas soportados | Coreano (`ko`) y inglés (`en`) |
| Licencia | `other` en el Hub; Apache-2.0 para los ajustes finos de Qwen3.5, Gemma Terms of Use para Gemma 3 1B IT, OpenRAIL-M para TTS y licencia FunASR/MIT para STT |
| Formato de pesos | GGUF (LLM), ONNX y OpenVINO (visión y audio) |

## Arquitectura y entrenamiento

El componente central son modelos de lenguaje transformer de tipo decoder-only derivados de la familia Qwen3.5 en tres escalas: 0,8B (>=0,34 GB), 2B (>=0,90 GB) y 4B (>=2,24-2,26 GB). La model card indica explícitamente que se trata de ajustes finos (미세조정) sobre Qwen3.5, empleados como base tanto para los modelos de robot (conversación en coreano e inglés, modelo de emociones) como para las tareas web (escritura, corrección, programación y veinte preguntas). El modelo de conversación general del robot es Gemma 3 1B IT sin modificaciones. Para los modelos de tarea, la card advierte de que requieren el mismo mensaje de sistema utilizado en el entrenamiento para funcionar correctamente, y que los JSON de sistema y esquemas de respuesta están en el repositorio del Space de demostración.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Sí se detalla una innovación operativa: los archivos GGUF incorporan una matriz de importancia (etiqueta `imatrix`), lo que permite cuantizaciones de menor precisión con pérdida limitada en modelos pequeños que corren en CPU. La suma de pesos indicada en el Hub (3,67 mil millones) no se corresponde con un único modelo, sino con la agregación de varios componentes del repositorio.

## Capacidades

- Generación de texto en coreano e inglés con estilo conversacional ajustado para público infantil y educativo.
- Llamada a herramientas (tool calling) para acciones de robot: control de luz, movimiento y visión, con 85-100 % de acierto en las pruebas propias según el modelo y el idioma.
- Razonamiento multi-turno con continuidad de conversación (71-96 % de acierto en la prueba de "이어 묻기", es decir, seguimiento del diálogo previo).
- Clasificación de emociones con salida JSON: 9 emociones y palabra objetivo, en coreano e inglés.
- Corrección y valoración de escritura en inglés con explicación del error en coreano.
- Corrección de coreano con explicación en inglés sencillo para estudiantes extranjeros.
- Asistencia en programación por bloques (un bloque y su valor, o programas completos para Pibo/PiBrain).
- Juego de las veinte preguntas con tarjetas de hechos y respuestas sí/no (100 objetos, 90 % de acierto frente al 22 % de la base de 0,8B).
- Capacidades de voz: síntesis (Supertonic 3 int8) y reconocimiento de habla (SenseVoiceSmall int8) con detección de actividad vocal Silero.
- Visión por computador: detección de objetos, caras, manos y mascarillas (easydetect, OpenVINO OMZ, MediaPipe).
- Despliegue en navegador mediante un ejecutor de GGUF (WebAssembly) sin subida de datos.

## Casos de uso

- Tutor de inglés para estudiantes coreanos: el modelo `themaker-writing-0.8b.gguf` (0,34 GB) revisa si una frase en inglés corresponde a una frase en coreano, corrige y explica el motivo en coreano; en pruebas propias detecta el 90-98 % de errores y corrige el 90-95 %.
- Corrección de redacciones en inglés en el aula: con `themaker-engfix-0.8b.gguf` se corrige una frase y se explica el error en coreano; está pensado como material de lectura para que el alumno juzgue la explicación, no como veredicto automático.
- Enseñanza de coreano a extranjeros: `themaker-kofix-0.8b.gguf` corrige frases en coreano y explica el error en inglés fácil, sin sobrecorregir frases correctas (0 % de falsos positivos en la prueba propia).
- Control de robot por voz y por herramientas: los modelos `.model/llm/themaker-ko.gguf` y `themaker-en.gguf` interpretan órdenes del niño y llaman a las herramientas de luz, movimiento y visión; la prueba de no invocar herramientas innecesariamente es del 100 %, y la de invocarlas cuando toca, del 80-85 % (0,8B) o 98-100 % (4B).
- Detección de emociones y triaje de ayuda: `themaker-emotion.gguf` devuelve en JSON la emoción y la palabra objetivo; en las pruebas no se perdieron casos de "necesita ayuda" (0/60 en coreano, 0/100 en inglés), lo que permite activar protocolos de acompañamiento.
- Generación de programas por bloques para la placa: `themaker-code-4b.gguf` (2,24 GB) convierte una petición del estudiante en un programa de bloques para Pibo/PiBrain, con un 95 % de acierto en programas simples y un 80 % en tareas compuestas.
- Juego educativo de las veinte preguntas en modo offline: `themaker-twentyq-2b.gguf` (0,90 GB) responde sí/no contra una tarjeta de hechos sin revelar la respuesta, con un 90 % de acierto frente al 22 % del modelo base.
- Integración completa en un robot educativo sin conexión: el paquete `.model/` se instala en `/home/pi/.model` y se verifica con la suma SHA-256 incluida en `VERSION`; los módulos de visión y audio permiten un bucle cerrado de percepción, conversación y actuación sin enviar datos a la nube.

## Benchmarks y rendimiento

Las cifras proceden de pruebas propias del autor calificadas con reglas, no de benchmarks públicos (así lo advierte la model card).

| Prueba | TheMaker 0,8B (ko) | TheMaker 4B (ko) | TheMaker 0,8B (en) | TheMaker 4B (en) |
|---|---|---|---|---|
| Verificación de contenido en respuesta | 61 % | 88 % | 63 % | 82 % |
| Seguimiento del diálogo previo | 71 % | 96 % | 64 % | 89 % |
| Llamada correcta a herramienta | 85 % | 100 % | 80 % | 98 % |
| No invocar herramienta innecesaria | 100 % | 95 % | 100 % | 100 % |

| Prueba | Resultado |
|---|---|
| Emoción, coreano / inglés | 99 % (136/138) / 92 % (127/138) |
| Palabra objetivo, coreano / inglés | 94 % / 91 % |
| Casos de ayuda omitidos, coreano / inglés | 0/60 / 0/100 |
| Falsos positivos de ayuda, coreano / inglés | 0/180 / 7/200 |
| Programación 4B, programas simples / múltiples tareas | 95 % (38/40) / 80 % (24/30) |
| Veinte preguntas 2B frente a Qwen3.5-0.8B | 90 % (113/125) frente a 22 % (27/125) |
| Detección de errores en escritura (60 / 40 casos) | 98 % (59/60) / 90 % (36/40) |
| Corrección de errores en escritura (60 / 40 casos) | 95 % (57/60) / 90 % (36/40) |
| Corrección de inglés frente a Qwen3.5-0.8B | 92 % (55/60) frente a 28 % (17/60) |
| Corrección de coreano | 87 % (52/60), 0 % de falsos positivos |
| Amigo de inglés 0,8B frente a Qwen3.5-4B | 89 % (98/110) frente a 71 % (78/110) |

No hay puntuaciones publicadas en MMLU, HumanEval, GSM8K ni en otros benchmarks estándar.

## Requisitos de hardware

- VRAM/RAM para los modelos web: 0,34 GB (0,8B), 0,90 GB (2B), 2,24-2,26 GB (4B) en GGUF, ejecutables en CPU.
- Los modelos `.model/` están pensados para una Raspberry Pi con el sistema de archivos en `/home/pi/.model`, es decir, inferencia en CPU sin GPU.
- Caben en tarjetas de consumo de gama baja y media, así como en portátiles y en el propio navegador mediante WebAssembly.
- Despliegue con `llama.cpp` (se indica `llama-server` con `--ctx-size 2048`); el formato GGUF permite usar también las herramientas habituales compatibles con GGUF.
- Módulos de visión en ONNX/OpenVINO y módulos de voz en int8, lo que reduce la huella frente a los pesos originales.
- No se publican cifras de latencia ni de throughput; la calidad de las cuantizaciones con imatrix no se detalla.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheMaker (paquete) | 0,8B / 1B / 2B / 4B por componente; 3,67B en pesos | 2048 | `ko`, `en` | `other` del Hub; Apache-2.0 en los ajustes finos | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible en la información | No disponible en la información | No disponible en la información | Modelo base abierto |
| Qwen3.5-4B (base) | 4B | No disponible en la información | No disponible en la información | No disponible en la información | Modelo base abierto |
| Gemma 3 1B IT | 1B | No disponible en la información | Multilingüe (no detallado en la información) | Gemma Terms of Use | Usado sin cambios en `.model/llm/general.gguf` |

La comparativa se limita a los modelos base que la model card menciona; no se han publicado datos de terceros con tareas equivalentes en la información disponible.

## Limitaciones y advertencias

- Son modelos ajustados para hablar de forma breve y segura con niños; las preguntas de conocimiento general pueden contener errores.
- Los modelos de tarea (corrección, escritura, programación, veinte preguntas) devuelven JSON y exigen el mismo mensaje de sistema del entrenamiento; sin él, la calidad se degrada.
- Los modelos de corrección son pequeños: pueden omitir errores o dar un motivo equivocado; hay que usarlos como material que el alumno interpreta.
- Contexto corto (2048 tokens): no son adecuados para documentos largos ni diálogos extensos.
- Idiomas limitados a coreano e inglés.
- Licencias mixtas dentro del mismo repositorio: conviene revisar la licencia de cada archivo (`VERSION` y tabla de la model card) antes de usarlo comercialmente; la licencia del Hub es `other`.
- No se documenta la composición del dataset de entrenamiento, por lo que no se puede evaluar sesgo ni cobertura.
- Requisito de verificación de integridad: los archivos `.model/` deben validarse contra el SHA-256 de `VERSION`.
- El paquete incluye modelos de terceros (Gemma, Supertonic 3, SenseVoiceSmall, MediaPipe y OpenVINO OMZ) con sus propias condiciones de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leeyunjai/themaker
- Demostración: https://leeyunjai-themaker-llm-demo.static.hf.space/
- Ejecutor de GGUF en navegador: https://leeyunjai-themaker-llm-demo.static.hf.space/runner/index.html
- Archivos del Space de demostración (esquemas JSON de sistema): https://huggingface.co/spaces/leeyunjai/themaker-llm-demo/tree/main
