# alperendemirciai/frameguard-siglip2-base-onnx

## Resumen
frameguard-siglip2-base-onnx es una réplica mínima, sin modificaciones, del vision tower de SigLIP 2 base (patch 16, resolución 224) de Google, exportado a ONNX en cuantización de 4 bits. El repositorio lo publica el usuario alperendemirciai para que la extensión de navegador FrameGuard pueda fijar una única dependencia pequeña (0,1 GB) con tres ficheros: `config.json`, `preprocessor_config.json` y `onnx/vision_model_q4.onnx`.

El modelo original es un codificador de visión tipo transformer con alrededor de 86 millones de parámetros, pensado para extraer embeddings de imagen que se alinean con texto en el espacio de SigLIP 2. Aquí solo se distribuye la torre de visión, sin el codificador de texto, por lo que su uso práctico se limita a inferencia de representaciones visuales y comparación con embeddings de texto precalculados.

Su relevancia actual es operativa más que algorítmica: demuestra un patrón de empaquetado ONNX 4-bit orientado a transformers.js, apto para ejecución en navegador o en entornos con recursos muy limitados, y con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (SigLIP 2 base, patch 16, 224 px); solo vision tower |
| Parametros totales | No disponible en la ficha; el modelo base google/siglip2-base-patch16-224 se sitúa en torno a 86 M en la torre de visión |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; la entrada es una imagen de 224x224 px) |
| Tipos de cuantizacion | ONNX cuantizado a 4 bits (`vision_model_q4.onnx`) |
| Idiomas soportados | No disponible (sin cabecera de texto; el modelo base es multilingüe en su parte textual, no incluida) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/vision_model_q4.onnx`) más `config.json` y `preprocessor_config.json` |

## Arquitectura y entrenamiento
El repositorio no entrena ni modifica nada: es una copia literal de tres ficheros procedentes de `onnx-community/siglip2-base-patch16-224-ONNX` (commit `dedd1e35000301332db9d8d769b3c0f9d5af72ad`), a su vez derivado de `google/siglip2-base-patch16-224`. La arquitectura corresponde al vision encoder de SigLIP 2: un transformer de visión con parches de 16x16 sobre entradas de 224x224 píxeles, que produce embeddings de imagen compatibles con el espacio conjunto imagen-texto de SigLIP 2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con preferencias (RLHF/DPO) para este artefacto concreto. La única transformación aplicada respecto al modelo original es la exportación a ONNX y la cuantización a 4 bits del vision tower, que reduce el tamaño del repositorio a 0,1 GB.

## Capacidades
- Extracción de embeddings de imagen mediante el vision tower de SigLIP 2 base.
- Clasificación zero-shot por similitud coseno entre embeddings de imagen y embeddings de texto, siempre que estos últimos se calculen con el modelo base completo o con el codificador de texto correspondiente.
- Ejecución en navegador o en entornos JavaScript/TypeScript mediante transformers.js y ONNX Runtime Web.
- Inferencia en CPU con huella de memoria reducida gracias a la cuantización de 4 bits.
- No incluye codificador de texto: no genera texto ni realiza tareas de captioning o VQA por sí solo.
- No dispone de tool calling, modo agente, razonamiento multi-paso ni capacidades de audio.
- Soporte multilingüe: no disponible (depende del codificador de texto ausente).

## Casos de uso
- Moderación visual en extensiones de navegador: FrameGuard puede cargar el `vision_model_q4.onnx` en el cliente y comparar los embeddings de imágenes de la página con prototipos de texto o de imagen precalculados para detectar contenido no deseado sin enviar datos a un servidor.
- Búsqueda y filtrado semántico de imágenes en el navegador: generar embeddings de las miniaturas y ordenarlas por similitud frente a una consulta cuyo embedding de texto se obtiene en el backend con el modelo completo.
- Clasificación zero-shot en el edge: etiquetar imágenes de cámaras o dispositivos IoT con poco presupuesto de memoria usando los 4 bits de cuantización y un conjunto fijo de etiquetas.
- Deduplicación y agrupación de imágenes: calcular embeddings y aplicar clustering o umbral de similitud coseno para eliminar duplicados en galerías y catálogos.
- Verificación de similitud visual en pipelines de CI: comparar capturas de pantalla de regresión frente a una referencia para detectar cambios visuales no esperados.
- Prototipado rápido en JavaScript: validar una idea de producto basada en visión dentro de una aplicación web (transformers.js) sin levantar infraestructura de GPU.
- Preprocesado en local para privacidad: extraer representaciones en el dispositivo antes de transmitir solo vectores, reduciendo la exposición de imágenes crudas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para este repositorio. Al tratarse de una copia sin modificaciones del vision tower cuantizado de SigLIP 2 base, los resultados del modelo original no se reproducen aquí y no se dispone de métricas propias del artefacto ONNX 4-bit.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 0,1 GB; la inferencia del vision tower a 4 bits debería mantenerse muy por debajo de 1 GB de memoria en ejecución, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: no disponible; el modelo está orientado a ejecución CPU/navegador mediante ONNX Runtime, no a GPU de datacenter.
- Compatibilidad con GPU de consumo: previsiblemente cabe en cualquier GPU consumer e incluso en CPU, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: transformers.js (librería declarada), ONNX Runtime y ONNX Runtime Web. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| frameguard-siglip2-base-onnx | ~86 M en vision tower (no confirmado en la ficha) | Imagen 224x224 px | Apache-2.0 | Hugging Face (repo ONNX 4-bit) |
| google/siglip2-base-patch16-224 | ~86 M en vision tower (no confirmado en la ficha) | Imagen 224x224 px | Apache-2.0 | Hugging Face (pesos originales) |
| onnx-community/siglip2-base-patch16-224-ONNX | Igual que el original | Imagen 224x224 px | Apache-2.0 | Hugging Face (exportación ONNX completa, con más variantes) |
| CLIP ViT-B/32 (OpenAI) | No disponible en la información proporcionada | Imagen 224x224 px | No disponible en la información proporcionada | No disponible en la información proporcionada |

## Limitaciones y advertencias
- Solo contiene el vision tower: no puede generar texto, responder preguntas sobre imágenes ni calcular embeddings de texto por sí mismo.
- La cuantización a 4 bits puede degradar la calidad de los embeddings respecto al modelo en fp32; no se han publicado evaluaciones de la pérdida de precisión.
- Riesgo de alucinación no aplica directamente al no generar texto, pero sí existe riesgo de clasificaciones erróneas por similitud en dominios alejados de los datos de entrenamiento.
- Sesgos del modelo base google/siglip2-base-patch16-224 no documentados en la información proporcionada; conviene revisar la model card original antes de usarlo en producción.
- Sin garantías de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y está pensado como dependencia fijada para un proyecto concreto (FrameGuard).
- Licencia Apache-2.0 heredada; se recomienda conservar los avisos de atribución de Google y de onnx-community.
- No se especifican requisitos de versión de ONNX Runtime ni de transformers.js, lo que puede provocar incompatibilidades en entornos desactualizados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/alperendemirciai/frameguard-siglip2-base-onnx
- Modelo base original: https://huggingface.co/google/siglip2-base-patch16-224
- Exportación ONNX de referencia: https://huggingface.co/onnx-community/siglip2-base-patch16-224-ONNX/tree/dedd1e35000301332db9d8d769b3c0f9d5af72ad
- Librería transformers.js: no se ha incluido enlace en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
