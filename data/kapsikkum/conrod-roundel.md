# kapsikkum/conrod-roundel

## Resumen

Conrod Roundel es un conjunto de dos modelos ONNX que implementan la etapa de lectura de dorsales de carrera dentro de Conrod 2.0, la herramienta de comunicación de 24th Frame Media para eventos deportivos. El objetivo es localizar números de carrera en vehículos y transcribirlos, con la posibilidad de abstenerse cuando la confianza es insuficiente para no emitir falsos positivos.

El pipeline combina un detector YOLO11n de vista aérea o general, que devuelve cajas de candidatos, con un lector PARSeq-tiny que reconoce la cadena de caracteres. La selección final entre varios candidatos, o la abstención, la resuelve un selector logístico de 20 características entrenado específicamente para el modo "ours" de Conrod. El umbral por defecto es 0,68 y 0,84 para la ruta rápida de listas de inscripción.

El registro tiene 0 descargas y 0 "likes" en el momento de la consulta, sin fecha de publicación visible más allá de su creación el 27 de diciembre de 2026. Es un recurso muy especializado, útil solo dentro de Conrod o de pipelines OCR equivalentes, y no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes separadas: detector YOLO11n y lector PARSeq-tiny; selector logístico de 20 características |
| Parametros totales | No disponible en la model card; tamaño de los pesos ONNX: 10,87 MB (detector) y 24,21 MB (lector) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de imagen: detector 960x960 px, lector 32x128 px) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en ONNX sin cuantización declarada |
| Idiomas soportados | No disponible (la tarea es reconocimiento de cadenas de dígitos/letras en dorsales) |
| Licencia | AGPL-3.0 para el detector; Apache-2.0 para el lector; el resto de archivos son trabajo de Conrod |
| Formato de pesos | ONNX (`number_det_v5.onnx`, `number_rec_v5.onnx`) y JSON para selector y configuración |

## Arquitectura y entrenamiento

El detector `number_det_v5.onnx` es un Ultralytics YOLO11-nano con entrada de 960x960 px en tres canales y salida `[1, 5, 18900]`: cinco valores por candidato y 18.900 cajas, correspondientes a una sola clase (dorsal). El lector `number_rec_v5.onnx` es un PARSeq-tiny con entrada 32x128 px y salida `[1, 26, 95]`; la secuencia de 26 posiciones codifica el reconocimiento a tres tramos horizontales y el vocabulario de 95 símbolos cubre dígitos, letras y tokens de relleno.

No hay información sobre el número de tokens, la composición del dataset ni si hubo RLHF, DPO o ajuste fino por refuerzo. La model card indica que el repositorio excluye las fotos de entrenamiento y las de paridad, por lo que no se pueden reproducir los datos utilizados. El selector es un clasificador entrenado aparte: `selector_v5_ours.json` contiene 20 características para el modo "ours" sin candidatos PP-OCR, y `selector_v5.json` está preparado para un modo "union" futuro que sí incluirá candidatos PP-OCR. Los umbrales se guardan en `config.json`: 0,68 por defecto y 0,84 en la ruta rápida de listas de inscripción.

## Capacidades

- Detección de dorsales en imágenes de vehículos con una única clase de salida.
- Reconocimiento de cadenas alfanuméricas de dorsal con tres cortes horizontales para cubrir distintos formatos de matrícula de carrera.
- Abstención explícita: el selector puede rechazar un candidato cuando la confianza no alcanza el umbral.
- Selección entre varios candidatos en una misma imagen según probabilidad y reglas de la lista de inscripción.
- Integración con Conrod 2.0: los dos ONNX se colocan juntos en su carpeta de modelos y los selectores y umbrales se cargan desde JSON.
- Verificación de integridad mediante `SHA256SUMS`.
- Sin soporte de tool calling, agentes, multilingüismo declarado ni capacidad de visión general; la funcionalidad está acotada a la lectura de dorsales.

## Casos de uso

- **Control de paso en carreras en ruta**: se pasa cada fotograma de la cámara de vehículos por `number_det_v5.onnx` y, sobre cada caja detectada, por `number_rec_v5.onnx`; el selector a 0,68 decide si se registra el dorsal o se descarta.
- **Verificación rápida contra la lista de inscripción**: con el umbral estricto de 0,84 en la ruta rápida, solo se aceptan lecturas muy seguras, lo que reduce falsos positivos en eventos con miles de participantes.
- **Trazabilidad de resultados en directo**: la detección y el reconocimiento se ejecutan por ONNX Runtime en un equipo con GPU o CPU y generan eventos de paso con marca temporal para incorporarlos a la clasificación.
- **Revisión de cámaras de archivo**: al procesar videos ya grabados se puede combinar el selector "ours" con el modo "union" con candidatos PP-OCR cuando esté disponible, para recuperar dorsales difíciles.
- **Sistemas de menores recursos**: el tamaño combinado de 35 MB de pesos ONNX permite desplegar en equipos de borde o mini-PC sin GPU dedicada.
- **Integración como librería de terceros**: al publicar los archivos con `INTEGRATION.md`, un tercero puede replicar exactamente el preprocesado, el scoring y las reglas de lista sin cargar Conrod completo.
- **Auditoría de calidad de lectura**: los recuentos de candidatos, la puntuación del selector y la decisión de abstención permiten medir la tasa de acierto y comparar configuraciones de umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1 ni tasas de acierto del detector, del lector o del selector; tampoco hay datos de latencia.

## Requisitos de hardware

- VRAM: no disponible de forma explícita. Con 10,87 MB y 24,21 MB de pesos ONNX, la inferencia cabría con holgura en cualquier GPU de consumo y probablemente en una CPU moderna.
- GPU recomendadas: no disponibles en la información publicada; no se especifica modelo mínimo ni tensor cores necesarios.
- Concordancia con GPU de consumo: los tamaños permiten anticipar ejecución en GPU de gama media o baja, pero al no haber datos de latencia no se puede confirmar.
- Despliegue: ONNX Runtime es la vía natural; no se mencionan vLLM, llama.cpp u Ollama, que además no son aplicables a este tipo de modelos. Conrod actúa como orquestador y el selector se embebe en la aplicación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no menciona modelos comparables de lectura de dorsales y no se han aportado resultados frente a alternativas como PP-OCR, LPRNet o wieder. Los únicos puntos de referencia internos son el modo "ours" frente al modo "union" con PP-OCR, no comparados en la información disponible.

## Limitaciones y advertencias

- La licencia efectiva es mixta: el detector se distribuye bajo AGPL-3.0, lo que impone obligaciones de publicación de modificaciones en servicios en red; el lector es Apache-2.0, pero el selector y los archivos de Conrod son trabajo propio del proyecto.
- El repositorio no contiene fotos de entrenamiento, datos ni fixtures de paridad; no se puede reproducir el entrenamiento ni verificar la calidad de forma directa.
- Sin datos publicados de precisión, recall o tasas de error, ni por tramo de lectura ni por tipo de vehículo; el umbral de 0,68 y el de 0,84 no están justificados con métricas en la documentación.
- La lista de inscripción se usa como filtro en la ruta rápida: si un dorsal no aparece en la lista, una lectura correcta puede rechazarse; existe riesgo de falsas abstenciones.
- La salida `[1, 26, 95]` y el uso de tres cortes horizontales implican una dependencia fuerte del formato de dorsal; dorsales inclinados, parcialmente tapados o con colores atípicos pueden no leerse.
- No hay información sobre sesgos de dominio: el modelo está ajustado a un tipo de vehículo y de dorsal; generalizar a motos, coches con tarjetas en cristal o placas de cabeza no está documentado.
- Ocupa 0 GB en el repo declarado en los metadatos de Hugging Face, que no coincide con el tamaño total de los archivos publicados en la model card (unos 35 MB de ONNX y 25 KB de JSON y documentación).
- No hay contribuciones de la comunidad, descargas ni "likes" en el momento del análisis, lo que impide estimar el grado de validación externa.

## Enlaces

- [Hugging Face: kapsikkum/conrod-roundel](https://huggingface.co/kapsikkum/conrod-roundel)
- [Repositorio Conrod en GitHub](https://github.com/24th-Frame-Media/conrod)
- [Modelo base del lector: baudm/parseq](https://huggingface.co/baudm/parseq)
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
