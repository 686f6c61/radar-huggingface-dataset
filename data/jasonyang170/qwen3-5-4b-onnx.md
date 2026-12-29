# JasonYANG170/Qwen3.5-4B-ONNX

## Resumen

Qwen3.5-4B-ONNX es una exportación a formato ONNX del modelo multimodal Qwen3.5-4B original de Qwen (Alibaba), preparada por el usuario JasonYANG170 para su uso con Transformers.js. El modelo toma como entrada imagen y texto y genera texto, cubriendo tareas de visión-lenguaje como descripción de imágenes o respuesta a preguntas visuales. El repositorio tiene un tamaño de 10,4 GB y se distribuye en precisión FP16.

La relevancia de esta versión radica en que permite ejecutar el modelo en el navegador o en Node.js sin depender de Python ni de infraestructura GPU, gracias al pipeline de Transformers.js y al runtime ONNX. La arquitectura subyacente corresponde al modelo base Qwen3.5-4B, de aproximadamente 4.000 millones de parámetros, aunque la model card de esta exportación no detalla arquitectura, longitud de contexto ni datos de entrenamiento.

El autor advierte de que la exportación no ha sido sometida a pruebas de inferencia de extremo a extremo, por lo que debe tratarse como un artefacto experimental. La licencia Apache 2.0 del modelo base se mantiene en esta versión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base: Qwen/Qwen3.5-4B, multimodal imagen-texto a texto) |
| Parámetros totales | Aproximadamente 4.000 millones (deducido del nombre del modelo base; no confirmado en la model card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (única versión incluida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con archivos de datos externos en el directorio `onnx`) |

## Arquitectura y entrenamiento

La model card de esta exportación no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Lo que sí se indica es que la conversión reutiliza la estructura de grafo, los codificadores, los embeddings y la configuración de ejecución de la versión ONNX de la comunidad (onnx-community/Qwen3.5-4B-ONNX), escribiendo las proyecciones de la capa de lenguaje según el diseño de pesos original. Se conservan los operadores fusionados y las transformaciones específicas del modelo original.

La exportación requiere un runtime de ONNX Runtime con soporte para operadores de extensión de Microsoft. El script incluido (`run.mjs`) ejecuta por defecto en CPU y permite seleccionar otro dispositivo mediante la variable de entorno `DEVICE`. No se proporciona información sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`): descripción de imágenes, respuesta a preguntas visuales y diálogo multimodal.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del repositorio).
- Ejecución en entornos JavaScript: navegador y Node.js de 64 bits mediante Transformers.js 4 y ONNX Runtime.
- Inferencia en CPU por defecto, con selección de dispositivo configurable.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento extendido ni soporte de audio en la información disponible.
- El nivel de multilingüismo no está especificado en la ficha del repositorio.

## Casos de uso

- Descripción automática de imágenes en aplicaciones web: el modelo puede integrarse en el navegador con Transformers.js para generar alt-text o descripciones sin enviar datos a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Accesibilidad para personas con discapacidad visual: generación de descripciones textuales de fotografías en tiempo real dentro de una aplicación cliente, aprovechando la ejecución local en Node.js o navegador.
- Moderación de contenido visual asistida: combinación de imagen y pregunta textual para clasificar o describir contenido sospechoso en pipelines de revisión, con la salvedad de que la exportación no ha sido validada de extremo a extremo.
- Prototipado rápido de aplicaciones multimodales en JavaScript: permite a desarrolladores front-end probar un modelo de 4B sin montar un stack Python, usando el script `run.mjs` incluido en el repositorio.
- Educación y demos interactivas: ejemplo de uso en notebooks o páginas web que ilustran cómo funciona un modelo visión-lenguaje ejecutándose íntegramente en el cliente.
- Procesamiento por lotes de imágenes en entornos sin GPU: la inferencia en CPU con ONNX Runtime permite clasificar o describir carpetas de imágenes en máquinas sin acelerador, siempre que el rendimiento sea aceptable para el volumen de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 10,4 GB en FP16; la memoria necesaria en inferencia es coherente con ese orden de magnitud, aunque no se especifica el consumo real.
- GPU recomendadas: no disponibles en la ficha. Al tratarse de una exportación para Transformers.js con ONNX Runtime, el soporte GPU depende de los proveedores de ejecución (execution providers) disponibles en el runtime.
- Ejecución en CPU: soportada por defecto según el autor (script `run.mjs` usa CPU), aunque no se indica latencia ni throughput.
- Despliegue: Transformers.js 4 (`@huggingface/transformers@4`) sobre ONNX Runtime con soporte de operadores de extensión de Microsoft; Node.js de 64 bits o navegador.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Aviso del autor: no se han realizado pruebas de inferencia de extremo a extremo, por lo que los requisitos reales de latencia y memoria no están verificados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-4B-ONNX (este repo) | ~4B (según modelo base) | No disponible | Sí (imagen-texto) | Apache 2.0 | ONNX FP16 |
| Qwen/Qwen3.5-4B (original) | ~4B (según nombre) | No disponible | Sí (según el pipeline del derivado) | Apache 2.0 | Pesos originales |
| onnx-community/Qwen3.5-4B-ONNX | ~4B | No disponible | Sí | Apache 2.0 | ONNX |

La comparativa se limita a las variantes del mismo modelo base mencionadas en la model card, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas de otros fabricantes. La diferencia principal de este repositorio frente a la versión de onnx-community es que reutiliza su estructura de grafo y configuración, pero reescribe las proyecciones de la capa de lenguaje según el diseño de pesos original.

## Limitaciones y advertencias

- La exportación no ha sido validada con pruebas de inferencia de extremo a extremo según el propio autor; no debe asumirse que funciona correctamente en producción sin verificación previa.
- Solo se incluye la versión FP16; no hay variantes cuantizadas (INT8, INT4) en el repositorio, lo que limita la reducción de memoria.
- La carga requiere seleccionar explícitamente `dtype: "fp16"` y utilizar un ONNX Runtime con operadores de extensión de Microsoft; otros runtimes pueden fallar.
- Es necesario descargar el repositorio completo (10,4 GB) conservando el directorio `onnx` y todos los fragmentos de datos externos; una descarga parcial provoca errores de carga.
- No se documentan sesgos conocidos, idiomas soportados, longitud de contexto ni comportamiento ante entradas fuera de distribución.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones específicas para esta exportación.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia, pero no se detallan restricciones adicionales del modelo base en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JasonYANG170/Qwen3.5-4B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión ONNX de la comunidad (grafo y procesadores de referencia): https://huggingface.co/onnx-community/Qwen3.5-4B-ONNX/tree/23ac3352f288351eddcdf141b32f4f66587f7e2d
