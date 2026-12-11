# mradermacher/SAMTok-v2-0.8B-GGUF

## Resumen

SAMTok-v2-0.8B es un modelo multimodal vision-lenguaje de tipo "tokenizador semántico" desarrollado por MSALabPKU (Universidad de Pekín) y cuantizado a formato GGUF por mradermacher. Su función principal no es la generación de texto libre, sino la segmentación de imágenes, la segmentación referida (referring segmentation), el captioning denso con anclaje visual (dense-grounded captioning) y el captioning por regiones, admitiendo además prompts visuales. Con aproximadamente 1.014 millones de parámetros, se posiciona como un modelo compacto orientado a tareas de percepción y comprensión visual estructurada.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de visión por computador. Se ha entrenado con los conjuntos de datos DenseWorld-v2 y Honey-Data-1M, y declara soporte para inglés, chino y otros idiomas (multilingüe). La versión aquí descrita es la cuantización GGUF estática publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

Su relevancia actual radica en que ofrece capacidades de segmentación y captioning denso en un tamaño reducido (por debajo de 1.100 millones de parámetros), lo que lo hace viable para despliegues en local o en entornos con recursos limitados, algo poco habitual en modelos de visión-lenguaje con tareas de grounding.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal vision-lenguaje; etiquetado como samtok-v2) |
| Parámetros totales | 1.014.567.744 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-f16 y mmproj-Q8_0 para la parte multimodal |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna (tipo de transformer, mecanismo de atención, componente visual, etc.) más allá de su naturaleza multimodal vision-lenguaje y su orientación a tareas de segmentación y captioning. El modelo base es MSALabPKU/SAMTok-v2-0.8B, y esta ficha corresponde a la conversión a GGUF realizada por mradermacher mediante cuantización estática (convert_type hf, quantize_version 2).

En cuanto a los datos de entrenamiento, la model card cita los conjuntos MSALabPKU/DenseWorld-v2 y Open-Bee/Honey-Data-1M, orientados presumiblemente a captioning denso y datos visuales de alta densidad. No se especifica el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de imágenes (image segmentation) como tarea principal del pipeline.
- Segmentación referida (referring segmentation): segmentar regiones a partir de una descripción textual.
- Captioning denso con anclaje visual (dense-grounded captioning): generar descripciones detalladas vinculadas a regiones de la imagen.
- Captioning por regiones (region-captioning).
- Soporte de prompts visuales (visual-prompt).
- Procesamiento multimodal vision-lenguaje.
- Soporte multilingüe declarado: inglés, chino y otros idiomas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Anotación automática de datasets de visión: el modelo puede generar captions densos y máscaras de segmentación para etiquetar imágenes a gran escala, reduciendo el trabajo manual en la construcción de datasets.
- Segmentación referida en herramientas de edición de imagen: dado un prompt textual ("el coche rojo"), el modelo devuelve la región correspondiente, útil para flujos de selección y recorte asistidos.
- Moderación y análisis de contenido visual: segmentar y describir regiones concretas de una imagen permite detectar objetos o zonas relevantes en pipelines de revisión automatizada.
- Accesibilidad: generación de descripciones densas de imágenes para lectores de pantalla o sistemas de asistencia a personas con discapacidad visual.
- Robótica y percepción embebida: al ser un modelo de ~1.000 millones de parámetros cuantizado a 0,8 GB en Q4, puede desplegarse en dispositivos con recursos limitados para tareas de segmentación y descripción de escenas.
- Análisis de imágenes médicas o industriales: la segmentación por regiones con captioning permite localizar y describir hallazgos en imágenes, siempre con validación humana dada la naturaleza del modelo.
- Indexación y búsqueda visual: generar captions por regiones para enriquecer metadatos y habilitar búsqueda semántica sobre imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en Q2_K, 0,8 GB en Q4_K_M, 0,9 GB en Q6_K y 1,2 GB en Q8_0; el f16 requiere unos 2,1 GB. Hay que sumar el componente mmproj (0,2 GB en Q8_0 o 0,3 GB en f16).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre puede ejecutar las cuantizaciones bajas; para f16 se recomienda al menos 4 GB. GPU de datacenter (A100, H100) no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 e incluso en iGPU con suficiente memoria compartida, usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede ejecutarse con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de segmentación o vision-lenguaje, por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo entrenado con datasets específicos (DenseWorld-v2, Honey-Data-1M), puede heredar sesgos de dichos conjuntos.
- Riesgo de alucinación en las tareas de captioning: las descripciones generadas pueden no corresponder exactamente a la imagen, por lo que se recomienda validación en producción.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el soporte multilingüe se declara de forma genérica (en, zh, multilingual) sin detalle de cobertura.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento.
- Esta ficha corresponde a una cuantización de terceros (mradermacher); la calidad puede diferir del modelo original, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- Es un modelo especializado en segmentación y captioning, no un asistente conversacional general; su uso para generación de texto libre no está documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SAMTok-v2-0.8B-GGUF
- Modelo base: https://huggingface.co/MSALabPKU/SAMTok-v2-0.8B
- Página de descargas del cuantizador: https://hf.tst.eu/model#SAMTok-v2-0.8B-GGUF
- Dataset DenseWorld-v2: https://huggingface.co/datasets/MSALabPKU/DenseWorld-v2
- Dataset Honey-Data-1M: https://huggingface.co/datasets/Open-Bee/Honey-Data-1M
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
