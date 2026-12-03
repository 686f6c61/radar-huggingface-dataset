# DKAI-Tech/prtx-ultrasound-ai-v1

## Resumen

prtx-ultrasound-ai-v1 es un modelo de segmentación de imágenes médicas especializado en ecografía (ultrasound), desarrollado por DKAI-Tech y publicado en Hugging Face bajo un pipeline de `image-segmentation`. Con 46.324.558 parámetros (aproximadamente 46,3 millones), se sitúa en la categoría de modelos compactos de visión, lo que lo hace viable para despliegue en entornos con recursos limitados, incluyendo estaciones de trabajo clínicas sin GPUs de gama alta.

El modelo está entrenado exclusivamente para inglés (`en`) y su acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia es propia (`dkai-prtx-commercial-use-v1.0`), lo que implica que las condiciones de uso comercial vienen definidas por un acuerdo específico del autor y no por una licencia estándar de código abierto.

Su relevancia radica en la combinación de tres factores: especialización vertical en un dominio crítico (imagen médica ecográfica), tamaño reducido que permite inferencia en hardware modesto y un régimen de licencia orientado a uso comercial. No obstante, la información pública disponible es muy limitada: no se han publicado detalles sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 46.324.558 (46,3 M) |
| Parámetros activos | no aplica (no se ha confirmado que sea MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | `dkai-prtx-commercial-use-v1.0` (licencia propia, acceso restringido) |
| Formato de pesos | safetensors |
| Tarea (pipeline) | image-segmentation |
| Dominio | ecografía médica (ultrasound) |
| Tamaño del repositorio | 0,2 GB |
| Acceso | gated (requiere aceptar condiciones) |
| Descargas | 11 |
| Likes | 5 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la información disponible. Por el número de parámetros (46,3 M) y la tarea de segmentación de imágenes, es plausible que se trate de una red encoder-decoder de tipo U-Net o una variante de segmentación semántica compacta, pero esto no está confirmado en la documentación proporcionada. El tag de la model card indica `safetensors`, lo que confirma que los pesos se distribuyen en ese formato.

Tampoco se dispone de datos sobre el volumen o composición del dataset de entrenamiento, el número de imágenes utilizadas, las técnicas de aumento de datos aplicadas, ni si se emplearon estrategias de ajuste fino supervisado, destilación o entrenamiento con pérdidas específicas para segmentación médica (Dice, IoU, etc.). No hay información sobre validación clínica, conjuntos de test independientes ni protocolos de evaluación. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa.

## Capacidades

- Segmentación de imágenes de ecografía: el pipeline declarado es `image-segmentation`, por lo que la función principal es producir máscaras de segmentación sobre imágenes ecográficas.
- Especialización en dominio médico: el tag `medical` y `ultrasound` indican que el modelo está orientado a este tipo concreto de imagen, no a visión general.
- Procesamiento de imágenes en inglés: el único idioma declarado es `en`, lo que sugiere que cualquier etiqueta o metadato asociado está en inglés.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multimodales de texto, visión general, audio ni modo "thinking".
- No se ha documentado capacidad de generación de texto ni de código: es un modelo de visión, no un LLM.

## Casos de uso

- Segmentación asistida en ecografía clínica: el modelo puede generar máscaras sobre imágenes ecográficas para delimitar estructuras de interés, sirviendo como componente de preprocesado o de apoyo a la interpretación por parte del radiólogo.
- Preprocesado en pipelines de investigación médica: integrado en un flujo de análisis de imágenes ecográficas para aislar regiones de interés antes de aplicar clasificadores o modelos de medición.
- Herramienta de anotación semiautomática: uso como generador de propuestas de máscara que un experto revisa y corrige, reduciendo el tiempo de etiquetado en la creación de datasets.
- Control de calidad de adquisición: detección y segmentación de regiones ecográficas para verificar que la imagen capturada contiene las estructuras esperadas antes de su almacenamiento.
- Prototipado en entornos con hardware limitado: sus 46,3 M de parámetros permiten ejecutar inferencia en estaciones de trabajo modestas, lo que facilita pruebas piloto en departamentos sin infraestructura de GPU dedicada.
- Módulo dentro de una aplicación de análisis de imagen médica: al distribuirse en safetensors y con licencia comercial propia, puede integrarse en productos de software médico sujetos al acuerdo de licencia del autor.
- Investigación académica en segmentación de ecografía: uso como línea base o componente comparativo en estudios sobre segmentación médica, siempre que se respete la licencia y el acceso gated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 46,3 M de parámetros en precisión FP32, los pesos ocupan aproximadamente 185 MB; en FP16, unos 93 MB. La VRAM total necesaria depende del tamaño de las imágenes de entrada y del batch, pero es previsible que quede por debajo de 1-2 GB en configuraciones habituales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM debería ser suficiente; se incluyen GPUs consumer como GTX 1650, RTX 3050, RTX 4060 o superiores. También es viable en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el reducido número de parámetros.
- Opciones de despliegue: no se especifican en la información disponible. Al ser un modelo de visión en safetensors con pipeline `image-segmentation`, es compatible con librerías de inferencia de Hugging Face (Transformers, si el modelo expone la interfaz estándar) y con servidores de inferencia que soporten dicho pipeline. No se ha confirmado compatibilidad con llama.cpp u Ollama, que están orientados a LLMs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables en la documentación proporcionada, ni de métricas de rendimiento que permitan una comparación rigurosa con alternativas de segmentación de ecografía.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se han publicado arquitectura, datos de entrenamiento, métricas ni validación clínica, lo que impide evaluar su fiabilidad.
- Riesgo de alucinación en segmentación: como todo modelo de segmentación, puede producir máscaras incorrectas o incompletas, especialmente en imágenes fuera de la distribución de entrenamiento.
- Sesgos desconocidos: al no conocerse la composición del dataset, no es posible evaluar sesgos por tipo de ecógrafo, población, patología o protocolo de adquisición.
- Idioma limitado al inglés: metadatos y documentación en inglés; no se declara soporte multilingüe.
- Licencia no estándar: `dkai-prtx-commercial-use-v1.0` es una licencia propia; es imprescindible revisar sus términos antes de cualquier uso comercial, y el acceso gated implica aceptar condiciones adicionales.
- Uso clínico no validado: no hay evidencia publicada de validación regulatoria ni clínica; no debe emplearse como dispositivo médico sin las certificaciones correspondientes.
- Repositorio con muy poca tracción: 11 descargas y 5 likes en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.
- Fecha de creación futura en los metadatos (2026-11-29): conviene verificar la autenticidad y el estado del repositorio antes de confiar en él para producción.

## Enlaces

- Hugging Face: https://huggingface.co/DKAI-Tech/prtx-ultrasound-ai-v1
