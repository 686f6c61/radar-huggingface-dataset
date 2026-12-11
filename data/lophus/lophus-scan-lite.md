# Lophus/lophus-scan-lite

## Resumen

Lophus Scan Lite es un identificador de especies para dispositivos, desarrollado por Lophus para su aplicación móvil. No es un modelo de lenguaje: se trata del codificador de imágenes de BioCLIP (MIT) exportado a ONNX con cuantización int8, combinado con un conjunto de embeddings de texto del árbol de la vida que cubre 9844 especies, de las cuales 344 son especies prioritarias de Malasia.

El modelo resuelve un problema concreto de clasificación zero-shot: dada una fotografía, calcula su embedding visual y lo compara por similitud coseno contra los embeddings textuales de los nombres de especie, devolviendo la coincidencia más probable. Al estar cuantizado a int8 y en formato ONNX, está pensado para ejecutarse localmente en un teléfono, sin conexión y sin enviar imágenes a un servidor.

Es relevante por su enfoque de despliegue: demuestra cómo adaptar un modelo científico de visión-lenguaje (BioCLIP) a un producto de consumo con restricciones de tamaño (0,1 GB de repositorio) y latencia, sacrificando parte de la precisión del modelo original a cambio de inferencia en el dispositivo. La información publicada es escasa: no hay datos de benchmarks ni de rendimiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes de BioCLIP (vision transformer) exportado a ONNX; clasificación zero-shot mediante similitud con embeddings de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | int8 (cuantización del export ONNX) |
| Idiomas soportados | no disponible (los nombres de especie proceden del árbol de la vida; el idioma de las etiquetas no se especifica) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de BioCLIP, un modelo de visión-lenguaje de tipo CLIP entrenado por Imageomics sobre el árbol de la vida para alinear imágenes de organismos con sus nombres taxonómicos. Lophus Scan Lite reutiliza únicamente el codificador de imágenes, lo exporta a ONNX y lo cuantiza a int8 para reducir tamaño y coste computacional en dispositivos móviles.

La parte específica del producto es el conjunto de embeddings de texto: 9844 especies, con 344 marcadas como prioritarias para Malasia. La clasificación se realiza comparando el embedding de la imagen con estos vectores de texto, de modo que el modelo no tiene una cabeza de clasificación entrenada con clases fijas, sino que depende de la calidad de esos embeddings. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino adicional sobre BioCLIP; tampoco se documenta el procedimiento exacto de cuantización ni la pérdida de precisión asociada.

## Capacidades

- Identificación de especies a partir de imágenes mediante clasificación zero-shot contra un vocabulario de 9844 especies.
- Cobertura específica de 344 especies prioritarias de Malasia.
- Inferencia local en el dispositivo gracias al formato ONNX int8, sin necesidad de conexión.
- Extracción de embeddings visuales reutilizables para búsqueda por similitud.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling ni de capacidades de agente.
- No se documentan capacidades multilingües ni modos especiales (visión general, audio, thinking).

## Casos de uso

- Identificación de fauna y flora en campo: el usuario fotografía un organismo y la aplicación compara el embedding con las 9844 especies del vocabulario, devolviendo la candidata más probable sin conexión.
- Aplicaciones de ciencia ciudadana: integración en apps de observación para preetiquetar avistamientos antes de la validación humana, reduciendo el esfuerzo de clasificación manual.
- Conservación en zonas remotas: al ejecutarse en el dispositivo, funciona en áreas sin cobertura, útil para inventarios en selva o Reservas.
- Educación ambiental: identificación inmediata de especies en actividades escolares o guiadas, con la ventaja de no requerir infraestructura de servidor.
- Filtrado previo en pipelines de imágenes: uso del codificador para generar embeddings y hacer búsqueda por similitud en bases de datos de cámaras trampa.
- Aplicaciones de biodiversidad regional: el conjunto de 344 especies prioritarias de Malasia permite ajustar la experiencia a la taxonomía local sin reentrenar el modelo.
- Prototipado rápido: el formato ONNX int8 facilita desplegar el modelo en Android, iOS o navegador con runtimes estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB, lo que sugiere un modelo compacto y apto para almacenamiento en móvil.
- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio, cabe holgadamente en GPUs de consumo e incluso en memoria unificada de dispositivos móviles.
- GPU recomendadas: no se especifican; el formato ONNX int8 está pensado para CPU y aceleradores móviles (NNAPI, Core ML) más que para GPU de servidor.
- Cabe en GPU de consumo: sí, con margen amplio, aunque no se publican requisitos concretos.
- Opciones de despliegue: ONNX Runtime (incluidas variantes móviles), integración en apps Android/iOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lophus Scan Lite | Codificador de imágenes BioCLIP + embeddings de texto | 9844 especies (344 prioritarias de Malasia) | ONNX int8 | MIT | Hugging Face |
| imageomics/bioclip | Modelo completo visión-lenguaje | Árbol de la vida (amplio) | Pesos originales | MIT | Hugging Face |
| CLIP (OpenAI) | Visión-lenguaje generalista | Dominio general | Diversos | MIT | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: la model card no publica métricas de precisión ni comparaciones con BioCLIP original, por lo que no es posible determinar la pérdida de exactitud introducida por la cuantización int8 ni por la restricción del vocabulario a 9844 especies.

## Limitaciones y advertencias

- El vocabulario está limitado a 9844 especies; cualquier organismo fuera de esa lista no podrá identificarse correctamente y el modelo devolverá igualmente una candidata.
- La cobertura prioriza Malasia, por lo que su utilidad fuera de esa región geográfica es limitada.
- La cuantización int8 puede degradar la precisión respecto a BioCLIP original; no se documenta el impacto.
- Riesgo de confusión entre especies visualmente similares, especialmente en grupos taxonómicos con gran solapamiento morfológico.
- No se publican métricas de evaluación, sesgos ni limitaciones conocidas en la model card.
- No hay información sobre el rendimiento en condiciones de baja calidad de imagen, oclusión o iluminación adversa.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las condiciones del modelo base BioCLIP.
- El repositorio tiene 0 descargas y 0 likes, y la información técnica publicada es mínima; debe tratarse como un artefacto poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lophus/lophus-scan-lite
- Modelo base BioCLIP: https://huggingface.co/imageomics/bioclip
