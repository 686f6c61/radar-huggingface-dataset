# mahfuz4223/hatlekha

## Resumen

HatLekha es un modelo OCR especializado en escritura manuscrita en bengalí (bangla), desarrollado por mahfuz4223 y publicado en Hugging Face bajo licencia Apache 2.0. Su objetivo es convertir texto manuscrito en bengalí a texto digital completamente offline, sin necesidad de servidor, conexión a internet ni hardware costoso, con un modelo de tan solo 2,1 MB de tamaño.

El modelo se distribuye en varios formatos (ONNX para Python, formato propietario `.bin` de 8 bits para JavaScript y Kotlin) y está pensado como bloque de construcción para desarrolladores que quieran integrar lectura de escritura manual en aplicaciones Android, web o pipelines de Python. Su relevancia radica en que buena parte del bengalí sigue existiendo en papel (apuntes, cartas, formularios, registros antiguos) y este modelo ofrece una alternativa ligera y ejecutable en dispositivo para digitalizarlo.

La arquitectura concreta del modelo no está detallada en la información disponible; la model card se centra en el rendimiento, los formatos de distribución y las limitaciones prácticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (peso del modelo: 2,1 MB con pesos de 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | pesos de 8 bits en los ficheros `.bin`; ONNX en Python |
| Idiomas soportados | bengalí (bn) únicamente |
| Licencia | Apache 2.0 (código y modelo OCR); ficheros de lista de palabras bajo CC BY-SA 4.0 |
| Formato de pesos | ONNX (`bangla-ocr.onnx`), formato propietario `.bin` (JavaScript y Kotlin), `words.txt`, `pairs.bin`, `text-find.bin` |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención, etc.) ni sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes utilizadas, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente indica que el modelo se ha entrenado para leer escritura manuscrita real de personas cuyos datos no forman parte del conjunto de entrenamiento, y que se ha optimizado para ocupar 2,1 MB con pesos de 8 bits.

La innovación técnica destacable es la ligereza extrema del modelo y su capacidad de ejecutarse offline en dispositivos móviles y navegadores. La versión JavaScript incluye procesamiento adicional (enderezado de líneas inclinadas y uso de palabras vecinas) que mejora la precisión en páginas completas respecto a las versiones Python y Kotlin, según los datos de la model card.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) de escritura manuscrita en bengalí.
- Conversión de imagen a texto (pipeline `image-to-text`).
- Funcionamiento completamente offline y en dispositivo (on-device), sin servidor ni conexión a internet.
- Disponible en múltiples lenguajes de programación: Python (ONNX), JavaScript/Node, Kotlin/Android y navegador web.
- Incluye un detector de texto experimental (`text-find.bin`) para carteles y letreros.
- Soporte de lista de palabras (`words.txt`) y pares de palabras (`pairs.bin`) para la versión JavaScript.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del bengalí.

## Casos de uso

- Digitalización de apuntes de clase en aplicaciones Android: el modelo, con 2,1 MB, puede integrarse en una app de notas para que el usuario escriba en bengalí sobre papel y la app lo convierta a texto editable, todo en el teléfono sin conexión.
- Procesamiento por lotes de páginas escaneadas en Python: usando el modelo ONNX, un pipeline de backend puede leer cientos de páginas escaneadas y extraer el texto para su indexación o búsqueda, con un tiempo medido de 1,3 s por página de unas 160 palabras en una CPU de servidor.
- Lectura de formularios y registros antiguos en papel: el modelo permite convertir formularios manuscritos en datos digitales, aunque la model card advierte de que conviene revisión humana en documentos médicos, legales o financieros.
- Integración en aplicaciones web sin subida a servidor: la versión JavaScript permite leer escritura manuscrita directamente en el navegador, lo que resulta útil en entornos con requisitos de privacidad o conectividad limitada.
- Aplicaciones de estudio y aprendizaje del bengalí: el modelo puede convertir ejercicios manuscritos en texto para corrección automática o comparación con respuestas esperadas.
- Investigación sobre OCR de bajo recurso: al ser un modelo pequeño y abierto con licencia Apache 2.0, sirve como línea base para experimentos sobre reconocimiento de escritura manuscrita en lenguas con pocos recursos.
- Detección experimental de texto en carteles y letreros: el fichero `text-find.bin` permite localizar texto en imágenes de carteles, aunque está marcado como experimental.

## Benchmarks y rendimiento

Los datos de precisión publicados en la model card se midieron sobre escritura de personas cuyos datos no se usaron en entrenamiento:

| Prueba | Palabras correctas | Error de carácter |
|---|---|---|
| 40 páginas completas | 89,3% | 6,7% |
| 1.000 palabras sueltas | 92,8% | no disponible |
| 477 fotos de móvil de 457 personas | 86,0% | 6,0% |

Comparativa entre implementaciones sobre las mismas 1.000 palabras:

| JavaScript | Python | Kotlin |
|---|---|---|
| 92,8% | 92,5% | 92,7% |

En páginas completas, Python y Kotlin pueden obtener puntuaciones inferiores a JavaScript, porque solo JavaScript endereza líneas inclinadas y utiliza palabras vecinas. La model card advierte de que algunos ajustes de la lista de palabras se afinaron sobre estas pruebas, por lo que en uso real cabe esperar resultados ligeramente inferiores; en una comprobación de tres páginas de muestra, una obtuvo alrededor del 41%, y una versión anterior obtuvo cerca del 70% en páginas de una fuente completamente distinta.

Velocidad medida para una página completa de unas 160 palabras en una CPU de servidor, incluyendo el arranque:

| Python (ONNX) | Kotlin (JVM) | JavaScript |
|---|---|---|
| 1,3 s | 9 s | 13 s |

La velocidad en teléfono no se ha medido todavía.

## Requisitos de hardware

- El modelo ocupa 2,1 MB, por lo que cabe en cualquier dispositivo con recursos mínimos; no requiere GPU.
- Ejecutable en CPU de servidor, teléfonos Android, navegadores web y entornos Node.js.
- No se especifican GPU recomendadas; el despliegue es fundamentalmente en CPU y en dispositivo.
- Opciones de despliegue: Python con ONNX Runtime, JavaScript/Node, Kotlin/JVM y Android, navegador web mediante la versión JavaScript.
- Latencia medida en CPU de servidor: 1,3 s por página de 160 palabras en Python (ONNX), 9 s en Kotlin (JVM) y 13 s en JavaScript.
- La model card recomienda ejecutar el modelo en un hilo en segundo plano o en un Web Worker para no bloquear la interfaz.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparativas con otros sistemas OCR de bengalí ni con modelos de reconocimiento de escritura manuscrita de propósito general.

## Limitaciones y advertencias

- Solo lee bengalí; no reconoce inglés ni otros idiomas.
- Rendimiento débil en papel rayado, palabras tachadas y escritura muy cursiva.
- Un nombre poco frecuente puede sustituirse por una palabra conocida similar; se recomienda revisión humana en documentos médicos, legales o financieros.
- Los resultados en uso real pueden ser inferiores a los de las pruebas publicadas porque algunos ajustes de la lista de palabras se afinaron sobre esos mismos conjuntos de prueba.
- En páginas difíciles la precisión puede caer drásticamente (se cita un caso de aproximadamente 41% en una página de muestra).
- La velocidad en teléfono no está medida.
- Licencia: código y modelo OCR bajo Apache 2.0, pero los ficheros de lista de palabras están bajo CC BY-SA 4.0; si se distribuyen los modelos en una aplicación, debe incluirse el fichero NOTICE.
- El detector de texto para carteles (`text-find.bin`) está marcado como experimental.
- No se ha publicado información sobre sesgos, arquitectura ni datos de entrenamiento, lo que dificulta evaluar su comportamiento en dominios no cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/mahfuz4223/hatlekha
- GitHub: https://github.com/mahfuz4223/hatlekha
- Modelo ONNX en GitHub: https://github.com/mahfuz4223/hatlekha/blob/main/models/bangla-ocr.onnx
- Instrucciones de uso en proyectos: https://github.com/mahfuz4223/hatlekha#use-it-in-your-project
