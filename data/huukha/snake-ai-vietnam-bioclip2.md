# huukha/snake-ai-vietnam-bioclip2

## Resumen

SNAKE AI VIỆT NAM – BioCLIP2 Android Model es una exportación a ONNX del modelo BioCLIP 2 del Imageomics Institute, adaptada por el usuario huukha para su uso en una aplicación Android de reconocimiento de serpientes en Vietnam. El repositorio no contiene un modelo entrenado desde cero, sino una conversión del checkpoint BioCLIP 2 original a formato ONNX junto con un fichero de 139 etiquetas de especie (`classes.json`) y los pesos externos (`model.onnx.data`), pensados para inferencia offline en dispositivos móviles mediante ONNX Runtime embebido en una aplicación Flutter.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo con model card técnica detallada ni con benchmarks propios. La información disponible se limita a la estructura de ficheros, el pipeline de clasificación de imágenes, la licencia MIT declarada y la referencia al modelo base BioCLIP 2. No se publican parámetros, longitud de contexto, datos de entrenamiento ni resultados de evaluación en la información proporcionada.

Por tanto, esta ficha describe lo que se puede verificar (formato, propósito, integración Android, licencia) y marca explícitamente como "no disponible" todo aquello que el autor no documenta. Cualquier dato sobre arquitectura interna o rendimiento debe consultarse en la model card del BioCLIP 2 original, no en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: BioCLIP 2, vision-language de Imageomics Institute; detalles no documentados en este repo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes, no generativo) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se especifica precisión ni cuantización) |
| Idiomas soportados | no disponible (la salida son 139 etiquetas de especie, presumiblemente en latín/vietnamita, no documentado) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`) |
| Tamano del repositorio | 1,2 GB |
| Numero de clases | 139 especies (fichero `classes.json`) |
| Pipeline | image-classification |
| Runtime objetivo | ONNX Runtime en Android (app Flutter) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna en este repositorio. El autor indica que el modelo pertenece a la familia BioCLIP 2 del Imageomics Institute y enlaza al checkpoint original (`imageomics/bioclip-2`) y al repositorio GitHub del proyecto. BioCLIP 2 es un modelo vision-language orientado a biodiversidad, pero los detalles de arquitectura, composición del dataset, número de tokens de entrenamiento, uso de RLHF/DPO o innovaciones técnicas no se documentan en esta model card y no deben atribuirse a partir de la información proporcionada.

Lo único verificable a nivel de entrenamiento/exportación es que el artefacto distribuido aquí es una conversión a ONNX con pesos externos (`model.onnx.data`), separada del grafo (`model.onnx`), y acompañada de un fichero de etiquetas (`classes.json`) cuyo orden es crítico para la interpretación correcta de las predicciones. El autor advierte explícitamente de no renombrar ficheros, no reordenar etiquetas, no separar el grafo de los pesos y no mezclar versiones; recomienda verificar SHA-256 antes de activar el modelo.

## Capacidades

- Clasificación de imágenes de serpientes en 139 clases de especie, según el fichero `classes.json`.
- Inferencia offline en Android tras la descarga e integridad verificada del modelo.
- Integración con ONNX Runtime dentro de una aplicación Flutter.
- Carga diferida: el modelo se descarga la primera vez que la app lo necesita y se almacena en el espacio privado de la aplicación.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general más allá de la clasificación, audio ni modo "thinking".
- Capacidades multilingües: no disponible; la salida es un conjunto cerrado de etiquetas de especie.

## Casos de uso

- Identificación de serpientes en campo por parte de usuarios de la app SNAKE AI VIỆT NAM: el modelo clasifica una foto contra 139 especies y la app muestra información educativa asociada; es adecuado porque funciona offline y no requiere servidor en el momento de la inferencia.
- Educación y concienciación sobre biodiversidad: la app puede mostrar la especie detectada y material formativo, apoyándose en la clasificación cerrada de 139 etiquetas.
- Guía de actuación ante encuentros con serpientes: tras la clasificación, la app puede ofrecer pautas de manejo seguro; el modelo aporta la etiqueta de especie que activa esa guía.
- Despliegue en zonas con conectividad limitada o nula: al ejecutarse en ONNX Runtime sobre el dispositivo, el reconocimiento no depende de red una vez descargado el modelo.
- Integración en aplicaciones móviles de ciencia ciudadana: el clasificador puede servir como primer filtro de imágenes de serpientes antes de una revisión humana, siempre que se valide su precisión con datos propios.
- Prototipado de pipelines de clasificación de fauna en Android: el par `model.onnx` + `model.onnx.data` es un artefacto listo para ONNX Runtime, útil para equipos que quieran evaluar BioCLIP 2 en dispositivo sin reexportar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones con otros modelos, ni datos de latencia o throughput en dispositivos Android.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,2 GB, por lo que el modelo en memoria será del orden de esa magnitud o inferior según la precisión efectiva de los pesos ONNX.
- GPU recomendadas: no disponible; el objetivo declarado es Android con ONNX Runtime, no GPU de servidor.
- Compatibilidad con GPU de consumo: no documentada; el diseño apunta a ejecución en dispositivo móvil (CPU/NPU/GPU del teléfono según el backend de ONNX Runtime configurado en la app).
- Opciones de despliegue: ONNX Runtime en Android dentro de una app Flutter; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este artefacto de clasificación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| huukha/snake-ai-vietnam-bioclip2 | no disponible | no aplica | Clasificación de 139 especies de serpientes (ONNX) | MIT | Hugging Face, 0 descargas |
| imageomics/bioclip-2 | no disponible en esta ficha | no aplica | Clasificación vision-language de biodiversidad | consultar model card original | Hugging Face |
| Otros clasificadores de fauna en ONNX | no disponible | no aplica | Clasificación de especies | variable | variable |

No se dispone de datos de rendimiento que permitan una comparación cuantitativa con alternativas. La comparación relevante es con el checkpoint BioCLIP 2 original: este repositorio es una exportación ONNX con un conjunto de 139 etiquetas específico para Vietnam, no un modelo nuevo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un conjunto cerrado de 139 especies, cualquier serpiente fuera de esas clases se asignará a la clase más probable entre las disponibles, con riesgo de falsos positivos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea, especialmente con imágenes de baja calidad, ángulos atípicos o especies visualmente similares.
- Limitaciones de contexto o idioma: no se documentan; la salida es un conjunto fijo de etiquetas y el orden de `classes.json` es crítico.
- Restricciones de licencia: la licencia declarada es MIT, pero el autor indica que el modelo deriva de BioCLIP 2 y que deben conservarse los avisos de copyright y términos de licencia correspondientes al redistribuir; conviene verificar la licencia del modelo base antes de uso comercial.
- Caveats para producción: no separar `model.onnx` y `model.onnx.data`, no renombrar ficheros, no reordenar etiquetas, no mezclar versiones y verificar SHA-256 antes de activar el modelo. El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación externa.
- No hay información sobre precisión en campo, por lo que no debe usarse como única fuente en decisiones de seguridad ante mordeduras de serpiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huukha/snake-ai-vietnam-bioclip2
- Modelo base BioCLIP 2: https://huggingface.co/imageomics/bioclip-2
- Repositorio GitHub de BioCLIP 2: https://github.com/Imageomics/bioclip-2
