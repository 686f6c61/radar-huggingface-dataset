# BoborkoYT/utalume

## Resumen

Utalume es un paquete de modelos ONNX publicado por el usuario BoborkoYT en diciembre de 2026 para el reproductor de música Sona Lab, orientado a dos tareas concretas de audio musical: la alineación forzada de letras (determinar en qué instante se canta cada palabra) y la separación de fuentes en dos pistas (voz y resto del acompañamiento). El repositorio no contiene un único modelo generativo, sino varios artefactos ONNX empaquetados junto a un entorno Python portátil para ejecutarse en local.

La parte de alineación forzada se basa en XLS-R 300M y se ha reentrenado con voz mezclada con música; la parte de separación corresponde a la conversión a ONNX del modelo de dos stems de Spleeter de Deezer. Todo está pensado para ejecutarse en la CPU del ordenador del oyente, sin tarjeta gráfica y sin conexión a internet, lo que es relevante para aplicaciones de karaoke y letras sincronizadas en escritorio.

El repositorio ocupa 0,7 GB, no tiene descargas ni likes, carece de pipeline declarado en Hugging Face y su licencia es un documento `see-credits` con atribuciones detalladas. No se dispone de información sobre arquitectura completa, número de parámetros propio o datos de entrenamiento detallados más allá de la base preentrenada indicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos ONNX heterogéneos: alineador basado en XLS-R 300M (transformer de audio) y separador de fuentes Spleeter de dos stems (arquitectura no detallada) |
| Parametros totales | No disponible en la información proporcionada; el alineador deriva de XLS-R 300M (300 millones de parámetros en la base) |
| Parametros activos | No aplica (no se describe un modelo MoE) |
| Longitud de contexto | No aplica (tareas de audio, no de texto); no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés, japonés y eslovaco (en, ja, sk) |
| Licencia | other, con nombre `see-credits`; enlace en `CREDITS.md` y ficheros `music-credits.txt` y `SPLEETER-LICENSE.txt` |
| Formato de pesos | ONNX (`utalume-*.onnx`, `vocals-*.onnx`, `rest-*.onnx`), más un zip con Python, NumPy y ONNX Runtime para Windows |

## Arquitectura y entrenamiento

El repositorio está formado por tres tipos de piezas. En primer lugar, ficheros `utalume-*.onnx` que implementan alineación forzada: reciben una letra conocida y un audio musical y estiman el instante de inicio y fin de cada palabra cantada. El autor indica que están basados en XLS-R 300M, un modelo de reconocimiento de voz de gran tamaño para más de cien idiomas, reentrenado con voz mezclada con música. En segundo lugar, los ficheros `vocals-*.onnx` y `rest-*.onnx` separan la voz del cantante del resto del acompañamiento; se trata de la conversión del modelo de dos stems de Spleeter de Deezer. En tercer lugar, un ZIP `python-*.zip` que incluye Python, NumPy y ONNX Runtime para Windows, necesario para ejecutar los modelos en local.

No se proporcionan datos sobre el número de tokens de audio, la composición del conjunto de entrenamiento, los ajustes de RLHF o DPO (no aplicables a estas tareas) ni sobre innovaciones técnicas como cuantización, decodificación especulativa o atención lineal. El autor indica que el reproductor Sona descarga automáticamente estos componentes, de modo que el usuario no necesita gestionar los ficheros manualmente. Los metadatos de terceros y licencias se almacenan en `CREDITS.md`, `music-credits.txt` y `SPLEETER-LICENSE.txt`.

## Capacidades

- Alineación forzada de letras conocidas sobre audio musical: identifica el instante en que se canta cada palabra para generar letras sincronizadas.
- Separación de fuentes en dos stems: extrae la pista vocal y la pista con el resto instrumental del acompañamiento.
- Funcionamiento en CPU, sin tarjeta gráfica.
- Ejecución local sin conexión a internet, con el paquete Python, NumPy y ONNX Runtime incluido para Windows.
- Soporte multilingüe limitado a inglés, japonés y eslovaco según la cabecera de `language`.
- Integración con el reproductor Sona Lab, que descarga automáticamente los componentes.

## Casos de uso

- Karaoke con letras iluminadas palabra por palabra: Sona Lab combina la alineación forzada de `utalume-*.onnx` con la letra sincronizada para resaltar cada palabra en el instante en que se canta.
- Generación automática de ficheros LRC o SRT con marcas por palabra: procesar una canción y su letra y emitir marcas temporales para reproductores externos.
- Eliminación de voz para bases instrumentales: usar `vocals-*.onnx` y `rest-*.onnx` para extraer la pista de acompañamiento en aplicaciones de karaoke o práctica musical.
- Transcripción con sincronización temporal para subtitulado de directos musicales: alinear letras conocidas con la grabación para publicar subtítulos en red.
- Estudio de reentrenamiento en alineación forzada: usar los ONNX como línea base en entornos con recursos limitados y comparar con modelos de mayor tamaño o cuantizaciones distintas.
- Uso en portátiles sin GPU para reproductores de música en escritorio: aplicar la separación de dos stems y la alineación con razón de compromiso moderada de recursos, ya que todo está empaquetado para CPU y Windows.
- Integración en aplicaciones multimedia en local sin conectividad: ofrecer karaoke y letras sincronizadas en entornos con restricciones de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se dispone de estimaciones de VRAM en la información proporcionada; el autor declara explícitamente que funciona sin tarjeta gráfica.
- Se incluyen Python, NumPy y ONNX Runtime para Windows en `python-*.zip`; el repo ocupa 0,7 GB, con lo que el espacio en disco deberá cubrir los modelos ONNX y el entorno Python.
- Opciones de despliegue: ONNX Runtime sobre CPU en Windows (y, si se adapta, sobre Linux/macOS usando ONNX Runtime, aunque no se documenta oficialmente).
- No se indican latencia ni throughput estimados.
- No cabe plantear cuantizaciones adicionales: no se documentan.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Utalume (Sona Lab, BoborkoYT) | Alineación forzada + separación 2 stems en ONNX | No disponible (deriva de XLS-R 300M en la alineación) | No disponible | Sin benchmarks publicados | other, see-credits | Hugging Face, licencia con atribuciones |
| XLS-R 300M (Meta) | Modelo de voz preentrenado | 300M | No aplica | No disponible en la información | No disponible aquí | Hugging Face / Meta releases |
| Spleeter de Deezer (2 stems) | Separación de fuentes en 2 pistas | No disponible | No aplica | No disponible en la información | No disponible aquí | GitHub de Deezer |
| Whisper (OpenAI) | ASR con marcas temporales a nivel de token | 39M-1,5B | 30 s de audio | Reconocido en ASR, no alineación | MIT (versiones repositorio) | Sagrada: Hugging Face |

No hay suficientes datos en la información proporcionada para construir una comparativa cuantitativa; la tabla recoge únicamente la información declarada y referencias generales de los modelos base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el paquete hereda los posibles sesgos de XLS-R y de Spleeter.
- Riesgo de alucinación: no procede generación de texto libre; los errores se manifiestan como desalineaciones de palabras o artefactos en la separación de voces.
- Limitaciones de contexto e idioma: los idiomas declarados son inglés, japonés y eslovaco; no se garantiza funcionamiento en castellano ni en otros idiomas sin reentrenamiento.
- Restricciones de licencia: la licencia es `other` con nombre `see-credits`; las redistribuciones deben incluir `CREDITS.md`, `music-credits.txt` y `SPLEETER-LICENSE.txt`, y han de respetarse las licencias de XLS-R y Spleeter originales.
- No se documenta la arquitectura completa de los ficheros ONNX, ni los datos de entrenamiento, ni tuplas de cuantización; la reproductibilidad del reentrenamiento no está garantizada con la información ofrecida.
- En producción, el alineador puede fallar con mezclas densas, cambios de tempo o letras con abreviaturas coloquiales; no se documentan umbrales de confianza ni resultados sobre conjuntos de evaluación públicos.
- Tamaño y descargas: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la calidad y el soporte comunitario no están contrastados.
- Edición: creado el 25 de diciembre de 2026 y actualizado el mismo día, sin historial posterior de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BoborkoYT/utalume
- `CREDITS.md`: https://huggingface.co/BoborkoYT/utalume/blob/main/CREDITS.md
- `SPLEETER-LICENSE.txt`: https://huggingface.co/BoborkoYT/utalume/blob/main/SPLEETER-LICENSE.txt
- `music-credits.txt`: https://huggingface.co/BoborkoYT/utalume/blob/main/music-credits.txt
