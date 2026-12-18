# atalaghat/diffusion

## Resumen

`atalaghat/diffusion` es un repositorio de artefactos de entrenamiento de un modelo de difusion (DDPM, Denoising Diffusion Probabilistic Model) orientado a la generacion de imagenes sinteticas de deterioro en pavimentos asfalticos. Lo desarrolla Mohammad Amin Talaghat (Universidad de Tecnologia de Amirkabir y Universidad de Oulu) como parte de una linea de investigacion publicada en el *International Journal of Pavement Engineering* (2025). El objetivo es mitigar el desequilibrio de clases en pipelines de segmentacion de carreteras y gemelos digitales, generando ejemplos sinteticos de grietas y baches poco frecuentes.

El repositorio no contiene pesos serializados en el momento de la consulta: solo aloja registros de TensorBoard (`logs/train_example/`) y muestras de imagen por epoca (`samples/` y `generated_images/`). El pipeline declarado es `unconditional-image-generation` con libreria `diffusers`, licencia MIT e idioma ingles. El tamano del repo es de 0,2 GB.

Es relevante ahora porque documenta una aplicacion vertical de la IA generativa a ingenieria civil (indice PCI segun ASTM D6433-23), un nicho con escasez de datos etiquetados, y porque expone el flujo de trabajo (logs y muestras progresivas) aunque los checkpoints esten pendientes de subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDPM (Denoising Diffusion Probabilistic Model), pipeline `unconditional-image-generation` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints `.safetensors`/`.pt` pendientes de subida); se alojan logs de TensorBoard y muestras PNG |

## Arquitectura y entrenamiento

El modelo sigue un esquema DDPM, un modelo de difusion que aprende a invertir un proceso de ruido gaussiano progresivo para generar imagenes desde ruido puro. La libreria asociada es `diffusers` y el pipeline declarado es de generacion incondicional de imagen, lo que implica que no hay condicionamiento por texto ni por etiqueta de clase en la inferencia. No se especifica en la informacion disponible el numero de parametros, la resolucion de salida, el numero de pasos de difusion ni la arquitectura concreta del denoiser (por ejemplo, si es una U-Net).

El entrenamiento se realizo sobre imagenes de deterioro de pavimento asfaltico (grietas de fatiga o "alligator", grietas longitudinales y transversales, baches) con el objetivo de aumentar las clases minoritarias. El repositorio registra la progresion mediante ficheros de eventos de TensorBoard y muestras visuales en las epocas 49, 99 y 149, ademas de checkpoints visuales periodicos (`0009.png` a `0349.png` y `epoch_10.png`). No se dispone de datos sobre el numero de imagenes de entrenamiento, el numero total de tokens o pasos, ni sobre si se aplico ajuste fino con RLHF/DPO (no aplicable en un modelo de difusion incondicional). No se reportan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion incondicional de imagenes sinteticas de pavimento asfaltico con deterioro (grietas y baches).
- Generacion de datos sinteticos para aumento de clases minoritarias en tareas de segmentacion.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica; el modelo es de imagen y el unico idioma declarado es ingles en metadatos.
- Capacidades especiales: no se declara modo de razonamiento (thinking), vision de entrada ni audio.

## Casos de uso

- Aumento de datos para segmentacion de grietas: generar imagenes sinteticas de clases raras (grietas de fatiga, baches) para equilibrar el dataset de entrenamiento de modelos U-Net, DeepLab o YOLOv8/YOLOv11.
- Gemelos digitales de carreteras: poblar escenarios de simulacion con imagenes de deterioro para evaluar la respuesta de modelos de inspeccion antes de desplegarlos en campo.
- Validacion de pipelines de ASTM D6433-23: usar las muestras sinteticas como casos de prueba controlados para comprobar que el pipeline de calculo del Pavement Condition Index (PCI) detecta correctamente cada tipo de deterioro.
- Estudio de ablacion de tecnicas de aumento: comparar el rendimiento de un segmentador entrenado con datos reales frente a uno entrenado con datos reales mas sinteticos, usando las muestras por epoca del repositorio.
- Prototipado rapido de modelos de vision en ingenieria civil: disponer de un generador de imagenes de pavimento para experimentar con arquitecturas de segmentacion sin necesidad de recolectar y etiquetar miles de imagenes de campo.
- Docencia e investigacion en IA generativa aplicada: ilustrar el ciclo de entrenamiento de un DDPM (logs de TensorBoard y muestras progresivas por epoca) en un dominio de ingenieria civil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de validacion a nivel de checkpoint estan "pendientes de subida y verificacion" y remite al articulo revisado por pares para la metodologia experimental completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifica el tamano del modelo ni la resolucion de salida).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio (0,2 GB) sugiere que los artefactos actuales son ligeros, pero no refleja el tamano de los pesos del modelo.
- Opciones de despliegue: `diffusers` (libreria declarada); no se documentan otras opciones como vLLM, llama.cpp u Ollama (no aplicables a un modelo de difusion de imagen).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion de imagenes de pavimento ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Los pesos del modelo no estan subidos al repositorio; solo hay logs de TensorBoard y muestras de imagen, por lo que el modelo no es directamente ejecutable desde Hugging Face en el momento de la consulta.
- No hay metricas de validacion publicadas para los checkpoints de este repositorio; la evaluacion cuantitativa queda pendiente.
- Las imagenes generadas son sinteticas y no deben presentarse como registros de inspeccion de campo ni sustituir auditorias fisicas segun ASTM D6433-23.
- El uso previsto se limita a aumento de datos para entrenamiento y estudios de ablacion; el uso fuera de ese ambito (por ejemplo, como evidencia de estado real de una carretera) esta explicitamente desaconsejado por el autor.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento, resolucion de salida, diversidad de condiciones de iluminacion o clima, ni sobre el riesgo de artefactos en las imagenes generadas.
- Licencia MIT: permite uso comercial, pero el autor restringe el uso a aumento de datos y estudios de ablacion en la model card.
- El idioma declarado en metadatos es ingles, aunque el modelo es de imagen y no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/atalaghat/diffusion
- Articulo de revista (International Journal of Pavement Engineering, 2025): https://doi.org/10.1080/10298436.2025.2540076
- Articulo de conferencia (AM3P Conference Proceedings, 2025): https://doi.org/10.34726/10798
- ORCID del autor: https://orcid.org/0000-0002-1245-4689
- Google Scholar del autor: https://scholar.google.com/citations?user=QW77YRoAAAAJ
- Portfolio del autor: https://atalaghat.github.io/
- Hub de publicaciones y BibTeX: https://atalaghat.github.io/papers/
