# cyttic/trocr-webfonts4

## Resumen

`cyttic/trocr-webfonts4` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (VisionEncoderDecoder), desarrollado por el usuario cyttic y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo `cyttic/exp2-frozen-benyehuda-cont`, orientado a la transcripción de texto en imágenes, presumiblemente de fuentes web ("webfonts"), como sugiere el nombre del repositorio.

El modelo cuenta con aproximadamente 299,5 millones de parámetros y se distribuye en formato safetensors bajo la librería transformers, con un tamaño de repositorio de 7,2 GB. Su pipeline declarado es `image-text-to-text`, lo que lo sitúa en la categoría de modelos de visión-lenguaje especializados en lectura de texto en imágenes.

Su relevancia radica en que ofrece una alternativa de OCR ajustada a un dominio concreto (fuentes tipográficas web) con métricas de error publicadas (CER de 0,0197 y WER de 0,0562 en el conjunto de evaluación), aunque con una licencia restrictiva CC BY-NC-SA 4.0 que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema VisionEncoderDecoder en el que un codificador de visión procesa la imagen de entrada y un decodificador de texto genera la transcripción correspondiente. El modelo base es `cyttic/exp2-frozen-benyehuda-cont`, del que hereda la estructura y parte de los pesos. No se dispone de información detallada sobre el número de tokens de entrenamiento ni la composición exacta del dataset, que la model card describe como "unknown dataset".

El entrenamiento se realizó con los siguientes hiperparámetros: tasa de aprendizaje de 2e-05, tamaño de lote de entrenamiento de 8 (16 con acumulación de gradientes de 2), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, planificador lineal con 4650 pasos de calentamiento, semilla 42 y 3 épocas completas (46.500 pasos). La pérdida de validación final fue de 0,3953. Se utilizó Transformers 5.15.0, PyTorch 2.11.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con salida de texto.
- Transcripción de texto presente en fuentes tipográficas web (según el nombre del modelo).
- Procesamiento de imagen a texto mediante pipeline `image-text-to-text`.
- No se documentan capacidades de razonamiento, generación de código, matemáticas ni visión general más allá del OCR.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en los metadatos).

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede transcribir texto impreso en imágenes a texto plano, aprovechando su bajo CER (0,0197) para reducir errores en tareas de digitalización masiva.
- Extracción de texto de capturas de pantalla web: dado su ajuste a fuentes web, es adecuado para extraer contenido textual de capturas de páginas o interfaces.
- Indexación y búsqueda de contenido en imágenes: permite convertir texto embebido en imágenes en texto indexable para motores de búsqueda o sistemas de recuperación.
- Accesibilidad: generación de transcripciones de texto contenido en imágenes para lectores de pantalla y herramientas de accesibilidad.
- Procesamiento de formularios y recibos: extracción de campos textuales de documentos estructurados, siempre que el texto sea legible y esté en el dominio de entrenamiento.
- Análisis de archivos históricos o colecciones de imágenes: transcripción automatizada de corpus de imágenes para su posterior análisis textual.
- Automatización de flujos de datos: integración en pipelines de extracción de información donde se requiera convertir imágenes con texto en cadenas procesables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas del conjunto de evaluación del entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0.3953 |
| CER | 0.0197 |
| WER | 0.0562 |

La evolución durante el entrenamiento muestra una reducción progresiva del CER desde 0,1759 (paso 2000) hasta 0,0197 (paso 46500), y del WER desde 0,3689 hasta 0,0562 en el mismo intervalo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 299,5 millones de parámetros en precisión completa (fp32) se requerirían aproximadamente 1,2 GB solo para pesos, más memoria para activaciones y procesamiento de imagen.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de parámetros, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas de la misma categoría (OCR basado en TrOCR). La información proporcionada no incluye modelos comparables con métricas verificables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/trocr-webfonts4 | 299,5 M | no disponible | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas TrOCR | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas, lo que restringe su adopción en producción comercial.
- El dataset de entrenamiento es desconocido, por lo que no se puede evaluar la cobertura de dominios ni el posible sesgo de los datos.
- Riesgo de alucinación en OCR: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas, especialmente con texto borroso, fuentes no vistas o baja resolución.
- No se declaran idiomas soportados, lo que impide garantizar el rendimiento multilingüe.
- El nombre del modelo sugiere un ajuste a fuentes web, por lo que su rendimiento fuera de ese dominio (manuscrito, documentos escaneados de baja calidad, etc.) es incierto.
- No hay información sobre longitud de contexto ni sobre el manejo de imágenes de gran tamaño.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), lo que limita la documentación disponible para producción.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/trocr-webfonts4
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
