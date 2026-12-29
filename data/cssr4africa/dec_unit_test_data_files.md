# cssr4africa/dec_unit_test_data_files

## Resumen

El repositorio `cssr4africa/dec_unit_test_data_files` no contiene un modelo de IA, sino un conjunto de datos de pruebas unitarias para robótica en formato rosbag2 de ROS 2. Lo publica la organización cssr4africa y reúne grabaciones del sensor Intel RealSense D435i junto con sesiones de audio de eventos de voz, destinadas a validar las pruebas de detección de caras y personas y de actividad de voz del proyecto pepper4dec (guía turística sobre robot Pepper para el Upanzi Digital Experience Center de la Universidad Carnegie Mellon en África).

El paquete ocupa aproximadamente 0,9 GB e incluye nueve rosbags con temas de cámara (color JPEG a 640x480 y 15 fps, profundidad alineada y calibración) y dos sesiones de audio de 486 y 514 segundos con los micrófonos del robot Pepper. Se trata de material de referencia reproducible, no de pesos entrenados: la licencia no está declarada en la ficha de Hugging Face y las condiciones de uso remiten a los términos de los originales de ROS 1.

Su relevancia actual es acotada al ámbito de la verificación de software robótico: permite reproducir pruebas de detección con datos controlados (iluminación variable, múltiples caras, mirada mutua) y pruebas de actividad de voz con planes de ensayo anotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Tipo de artefacto | Conjunto de datos (rosbag2), no es un modelo de IA |
| Arquitectura | No aplica (no es un modelo) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (etiquetas de idioma no informadas) |
| Licencia | No disponible en la ficha; la model card indica que se aplican los mismos términos que a los originales de ROS 1 |
| Formato de pesos | No aplica; datos en rosbag2 (`metadata.yaml` + `.db3` sqlite3), versión de metadatos 8 y 5 |
| Pipeline declarado | robotics |
| Tamaño del repositorio | 0,9 GB |
| Versión de ROS 2 | Humble (metadatos versión 8, máxima compatible con Humble) |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-11-14 |
| Última actualización | 2026-12-27 |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado: el repositorio es una colección de datos de sensor. La sección de detección de caras y personas incluye cinco grabaciones únicas procedentes de los bags de ROS 1 de `cssr4africa/cssr4africa_unit_tests_data_files`, convertidas con la herramienta `rosbags` (`rosbags-convert --dst-version 8`) sin alterar temas ni mensajes. Los cuatro bags de detección de personas son byte-a-byte idénticos a los de detección de caras indicados en la tabla del autor (single_face, multiple_faces, lighting_1 y lighting_2).

Los temas de cámara cubren imagen de color comprimida en JPEG a 640x480 y 15 fps, profundidad alineada a color en formato `16UC1; compressedDepth png`, información de cámara de ambos temas y transformaciones estáticas en `/tf_static` con durabilidad transient local. Las duraciones oscilan entre 24,9 y 43,2 segundos, con 373 a 649 fotogramas por grabación. El paquete de voz contiene dos sesiones en las que Pepper lee cinco textos de guía mientras una persona sigue un plan de 17 ensayos (interrupciones a 1 m y 1,5 m, mirada desviada, backchannel "Mm-hmm.", preguntas con el robot en silencio y ensayos sin habla); el plan y las marcas de inicio y fin de ensayo se publican en `/voice_session/prompt` como JSON.

## Capacidades

- Reproducción de datos de cámara RGB y profundidad alineada mediante `ros2 bag play`.
- Inspección de metadatos y temas con `ros2 bag info`.
- Suministro de entradas reproducibles para pruebas de detección de caras (una cara, varias caras, mirada mutua, dos condiciones de iluminación).
- Suministro de entradas para pruebas de detección de personas, reutilizando las mismas grabaciones.
- Suministro de audio de cuatro micrófonos a 48 kHz (4096 muestras por canal) y de la voz sintetizada del robot como referencia.
- Anotación de ensayos de voz mediante mensajes String con JSON en `/voice_session/prompt`.
- Salidas en vivo de actividad de voz y de dirección del habla (`/speech_event/voice_activity`, `/speech_event/addressed`) en la segunda sesión.
- No ofrece generación de texto, razonamiento, código, visión por computador de extremo a extremo ni tool calling.

## Casos de uso

- Validación de pruebas unitarias de detección de caras: reproducir cada bag con `ros2 bag play` y comparar la salida del detector frente a las condiciones esperadas (una cara, varias, mirada mutua, iluminación).
- Validación de pruebas de detección de personas: reutilizar las grabaciones duplicadas para comprobar que el detector de personas mantiene el comportamiento esperado con los mismos datos de referencia.
- Pruebas de regresión en integración continua robótica: ejecutar los bags en un entorno de CI con ROS 2 Humble para detectar regresiones en los nodos de percepción de pepper4dec.
- Evaluación de filtros de actividad de voz: usar las dos sesiones con planes de 17 ensayos para medir detección de interrupciones a distinta distancia y volumen, y distinguir habla del robot de habla humana.
- Análisis de detección de dirección del habla (addressed): comparar `/speech_event/addressed` con las marcas de `/voice_session/prompt` para ajustar umbrales.
- Depuración de sincronización entre audio, estado de habla del robot (`/text_to_speech/speaking`) y audio de referencia.
- Desarrollo de nuevas pruebas de percepción con datos de RealSense D435i sin necesidad de hardware físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un conjunto de datos, no un modelo de inferencia.
- Almacenamiento: aproximadamente 0,9 GB para el repositorio completo; conviene contar con espacio adicional para desempaquetado y caché de rosbag2.
- CPU y RAM: suficientes para reproducir bags con `ros2 bag play`; la carga depende de los nodos suscritos a los temas de imagen y audio.
- Despliegue: paquetes `rosbag2` de ROS 2 Humble (`ros2 bag info`, `ros2 bag play`); los bags de voz usan metadatos versión 5 y los de cámara versión 8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No aplica: el artefacto es un conjunto de datos de pruebas, no un modelo. Como referencia del origen de los datos, el repositorio de ROS 1 `cssr4africa/cssr4africa_unit_tests_data_files` contiene las grabaciones originales en formato `.bag`; este repositorio ofrece las mismas grabaciones convertidas a rosbag2 con todos los temas y mensajes conservados.

| Repositorio | Formato | Contenido | Licencia |
|---|---|---|---|
| cssr4africa/dec_unit_test_data_files | rosbag2 (ROS 2 Humble) | Cámara RealSense + audio Pepper | No disponible |
| cssr4africa/cssr4africa_unit_tests_data_files | ROS 1 bag | Grabaciones originales | No disponible en la información |

## Limitaciones y advertencias

- No es un modelo de IA: no tiene pesos, parámetros, contexto ni licencia de modelo declarada.
- La licencia figura como no disponible, por lo que el uso comercial no está claro; la model card remite a los términos de los originales de ROS 1.
- Las grabaciones contienen imágenes de personas y voz de un miembro del equipo; el autor indica que se publicó con su consentimiento y que los datos se ofrecen para probar CSSR4Africa y pepper4dec.
- Los bags de detección de personas son byte-a-byte idénticos a los de detección de caras, por lo que no aportan datos independientes.
- Los bags de cámara tienen metadatos versión 8, compatible con ROS 2 Humble; versiones anteriores de ROS 2 pueden no leerlos.
- La segunda sesión de voz es la única que incluye los temas en vivo de actividad de voz y dirección del habla.
- No se han informado idiomas ni benchmarks; la ausencia de etiquetas de idioma no permite suposiciones sobre el contenido lingüístico más allá de lo descrito en la model card.
- Los bags con imágenes y audio invalidan el supuesto de anonimato si se redistribuyen; hay que tratarlos como datos personales.

## Enlaces

- Hugging Face: https://huggingface.co/cssr4africa/dec_unit_test_data_files
- Repositorio ROS 1 original: https://huggingface.co/cssr4africa/cssr4africa_unit_tests_data_files
- Proyecto pepper4dec: https://github.com/yohatad/pepper4dec
- Script de conversión: https://github.com/yohatad/pepper4dec/blob/devel/scripts/convert_cssr4africa_bags.sh
- Herramienta de conversión rosbags: https://gitlab.com/ternaris/rosbags
