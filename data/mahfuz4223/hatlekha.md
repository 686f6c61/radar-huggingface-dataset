# mahfuz4223/hatlekha

## Resumen

HatLekha (হাতলেখা) es un modelo de OCR de escritura manuscrita en bengala (bangla) desarrollado por el usuario de Hugging Face mahfuz4223, diseñado específicamente para ejecutarse en dispositivos Android de gama media sin conexión a internet. El modelo ocupa 2,1 MB y resuelve un hueco concreto: la mayoría de soluciones de OCR para bangla son demasiado grandes para incrustarse en una aplicación móvil, y las alternativas en la nube requieren conexión, envían las imágenes a servidores externos y tienen costes por uso. Además, Google ML Kit en su modalidad on-device no cubre el alfabeto bengalí.

El modelo se distribuye bajo licencia Apache 2.0 y se ofrece con implementaciones en Python (ONNX), Kotlin (JVM/Android) y JavaScript, además de un formato propio `.bin` con pesos cuantizados a 8 bits. El autor declara una precisión del 90,0 % de palabras correctas en páginas completas y del 93,3 % en palabras sueltas, medidas sobre escritura de personas no incluidas en el entrenamiento. La ficha del repositorio en Hugging Face no incluye detalles de arquitectura ni de entrenamiento, por lo que buena parte de las especificaciones técnicas de esta ficha figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no especifica tipo de red; el autor menciona una "network of the same size" en referencia a la versión 0.4.1, sin detallarla) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos a 8 bits en los ficheros `.bin`; el autor menciona un modelo ONNX para Python sin detallar si mantiene los 8 bits |
| Idiomas soportados | Bengalí (bn) y, en menor medida, inglés (en) dentro de páginas en bengala |
| Licencia | Apache 2.0 para código y modelo; los ficheros de lista de palabras usan CC BY-SA 4.0 |
| Formato de pesos | `.bin` en formato propio de HatLekha (para JavaScript y Kotlin) y `bangla-ocr.onnx` (para Python) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo, el número de parámetros, la composición del conjunto de datos o si se emplearon técnicas como RLHF o DPO. La model card únicamente indica que se trata de un modelo pequeño, con pesos cuantizados a 8 bits en los ficheros `.bin`, y que en la versión 0.4.1 la red era de tamaño similar. El objetivo declarado del proyecto era mantener todo lo ajeno a la lectura de escritura manuscrita bengalí fuera del modelo para reducir su tamaño a 2,1 MB.

Respecto a la evaluación, el autor reporta que las métricas se midieron sobre escritura de personas cuyos textos no se usaron en entrenamiento, lo que indica una partición por autor. La model card también advierte de que algunos ajustes de la lista de palabras se afinaron sobre esos mismos conjuntos de prueba, por lo que cabe esperar resultados ligeramente peores en uso real. En la versión JavaScript se aplica enderezado de líneas inclinadas y se usan palabras vecinas para mejorar la decodificación, funcionalidad que no está presente en las versiones de Python y Kotlin.

## Capacidades

- Reconocimiento de texto manuscrito en bengala a partir de imágenes, con pipeline `image-to-text`.
- Reconocimiento de palabras en inglés cuando aparecen intercaladas en páginas en bengala.
- Funcionamiento completamente offline: no requiere internet ni clave de API.
- Despliegue on-device en Android mediante Kotlin (JVM), en navegador mediante JavaScript y en servidor o pipelines de datos mediante Python (ONNX).
- Lectura de páginas completas con pipeline integrado de procesamiento por palabras (`page`).
- Detección de texto en carteles y rótulos mediante el fichero experimental `text-find.bin`.
- Soporte de lista de palabras (`words.txt`) y pares de palabras (`pairs.bin`) para corregir o desambiguar resultados.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- **Entrada de texto manuscrito en aplicaciones Android de notas**: el modelo se incrusta en la app y el usuario fotografía una página; con 2,1 MB y funcionamiento offline no se necesita conexión ni cuenta de usuario, lo que encaja en apps de estudio y productividad personal.
- **Digitalización de formularios impresos y rellenados a mano con texto en bengala**: el pipeline `page` procesa la página completa y devuelve las palabras reconocidas, aprovechable para formularios administrativos o censales en bengala.
- **Digitalización masiva de escaneos en pipeline de datos con Python**: la versión ONNX procesa una página de unas 160 palabras en 1,3 s en una CPU de servidor, adecuada para lotes nocturnos de digitalización documental.
- **Lectura de manuscrito en el navegador sin subir la imagen a un servidor**: la versión JavaScript evita enviar documentos personales a terceros, útil para aplicaciones web con requisitos de privacidad.
- **Aplicaciones educativas de práctica de escritura en bengala**: el modelo permite comprobar automáticamente lo escrito por el alumno y devolver la transcripción, con la advertencia de que una hora de foto y una resolución pobres degradan el resultado.
- **Digitalización de carteles y rótulos en comercios**: el fichero experimental `text-find.bin` detecta texto en carteles, aunque el autor lo marca como experimental y no aporta métricas específicas.
- **Soporte a personas que redactan a mano y necesitan búsqueda o accesibilidad**: la transcripción permite convertir escritura manuscrita en texto indexable, siempre con revisión humana en documentos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible. El autor sí publica métricas internas de precisión sobre escritura de personas no vistas en entrenamiento:

| Prueba | Palabras correctas | Error de caracteres |
|---|---|---|
| 40 páginas completas | 90,0 % | 5,0 % |
| 1.000 palabras sueltas | 93,3 % | 2,2 % |
| 477 fotos de móvil de 457 personas | 85,9 % | 6,1 % |
| Palabras en inglés dentro de páginas en bengala | 84,6 % (77 de 91) | No disponible |

Las tres primeras filas corresponden a la versión JavaScript y cuentan palabras en bengala. Todas las versiones se comportan de forma muy similar en palabras sueltas: 93,3 % en JavaScript, 93,5 % en Python y 93,4 % en Kotlin. En páginas completas, Python y Kotlin pueden puntuar por debajo de JavaScript porque solo la versión JavaScript endereza líneas inclinadas y usa palabras vecinas.

Respecto a velocidad, una página de unas 160 palabras procesada en una CPU de servidor tarda 1,3 s en Python (ONNX), 9 s en Kotlin sobre JVM y 13 s en JavaScript. En un móvil real, la versión 0.4.1 tardaba entre 15 y 25 s por página en un Xiaomi 24115RA8EC con Android 16, con aproximadamente 1 s de carga del modelo. El autor recomienda ejecutar la inferencia en un hilo en segundo plano o en un Web Worker.

## Requisitos de hardware

- **VRAM estimada**: no disponible; el modelo pesa 2,1 MB con pesos de 8 bits y está pensado para ejecutarse en CPU, por lo que no requiere GPU dedicada.
- **GPU recomendadas**: no aplica. No se documenta aceleración por GPU.
- **Cabe en GPU consumer**: sí, con un consumo de memoria despreciable, aunque la ejecución documentada es sobre CPU y JVM.
- **Despliegue**: Python mediante ONNX (`pip install git+https://github.com/mahfuz4223/hatlekha`), Node y navegador mediante JavaScript (`npm install github:mahfuz4223/hatlekha`), y Android mediante Kotlin con los ficheros `.bin`.
- **Latencia y throughput**: 1,3 s por página de 160 palabras en Python sobre CPU de servidor, 9 s en Kotlin sobre JVM y 13 s en JavaScript; en móvil Android de gama media, 15-25 s por página.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bengalí manuscrito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HatLekha | No disponible (2,1 MB de pesos) | No disponible | Sí, especializado en bangla manuscrito | Apache 2.0 (modelo), CC BY-SA 4.0 (listas de palabras) | Hugging Face, GitHub, npm, Android |
| Google ML Kit Text Recognition v2 (on-device) | No disponible | No disponible | No cubre el alfabeto bengalí | Propietaria de Google | SDK Android |
| Modelos grandes de OCR de Bangla (sin especificar) | Cientos de MB a varios GB, según el autor | No disponible | Sí | Variable según el modelo | No disponible |

El autor compara explícitamente HatLekha con Google ML Kit on-device, señalando que este último cubre latino, chino, devanagari, japonés y coreano pero no bangla. Frente a modelos grandes de OCR de Bangla, la ventaja declarada es el tamaño (2,1 MB frente a cientos de MB o varios GB), sin que el autor haya comparado precisión con ellos.

## Limitaciones y advertencias

- El autor no ha comparado la precisión con modelos grandes; la elección de HatLekha se justifica por tamaño, coste o privacidad, no por precisión superior.
- El inglés funciona bien solo como palabras sueltas dentro de texto en bengala; en líneas escritas únicamente en inglés la precisión cae a aproximadamente el 58 % de palabras correctas.
- Rendimiento débil en papel rayado, palabras tachadas y escritura muy cursiva.
- Los nombres poco frecuentes pueden sustituirse por otra palabra conocida de la lista; el autor recomienda revisión humana en documentos médicos, legales o financieros.
- Algunos ajustes de la lista de palabras se afinaron sobre los mismos conjuntos de prueba que se usan como referencia, por lo que en uso real cabe esperar resultados ligeramente inferiores.
- El autor informa de que una página de tres muestras obtuvo en torno al 45 % de acierto y que una versión anterior rondó el 70 % en páginas de una fuente completamente distinta.
- La detección de texto en carteles (`text-find.bin`) está marcada como experimental.
- Los ficheros de lista de palabras usan CC BY-SA 4.0, una licencia distinta a la del modelo; si se distribuye el modelo en una aplicación hay que incluir el fichero NOTICE.
- Conviene ejecutar la inferencia en un hilo en segundo plano o en un Web Worker, ya que en móvil las páginas completas tardan entre 15 y 25 s.

## Enlaces

- Hugging Face: https://huggingface.co/mahfuz4223/hatlekha
- Repositorio GitHub: https://github.com/mahfuz4223/hatlekha
- Modelo ONNX en GitHub: https://github.com/mahfuz4223/hatlekha/blob/main/models/bangla-ocr.onnx
- Documentación de Google ML Kit Text Recognition v2: https://developers.google.com/ml-kit/vision/text-recognition/v2
