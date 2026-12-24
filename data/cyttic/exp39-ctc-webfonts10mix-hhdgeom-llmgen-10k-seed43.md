# cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-10k-seed43

## Resumen

`cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-10k-seed43` es un checkpoint de investigación publicado por el usuario `cyttic` en Hugging Face. El identificador sugiere un experimento (exp39) con entrenamiento CTC sobre una mezcla de fuentes tipográficas web (webfonts), con una variante geométrica denominada `hhdgeom`, generación mediante LLM (`llmgen`) y un conjunto de 10.000 muestras con semilla 43. Se trata, por tanto, de un modelo orientado al reconocimiento de texto en imágenes (OCR) o a una tarea estrechamente relacionada con transcripción visual, y no de un modelo de lenguaje generativo general.

El repositorio contiene pesos en formato safetensors con 87.279.756 parámetros totales y un tamaño aproximado de 0,3 GB, lo que corresponde a pesos en precisión de 16 o 32 bits según la distribución de precisión utilizada en el checkpoint. La model card está sin completar: todos los campos aparecen con el marcador `[More Information Needed]` de la plantilla estándar, por lo que no hay información publicada sobre arquitectura exacta, datos de entrenamiento, idiomas ni resultados de evaluación.

La relevancia actual del modelo es limitada: no registra descargas ni interacciones en el Hub y carece de documentación técnica. Debe tratarse como un artefacto experimental de trazabilidad, útil únicamente si se quiere reproducir o inspeccionar experimentalmente el pipeline `ctc`/`hhdgeom`/`llmgen`, nunca como un componente listo para producción. La licencia CC BY-NC-SA 4.0 impide además el uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere un modelo con cabeza CTC para reconocimiento de texto en imágenes, sin confirmar) |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplicable / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados; sin versiones GGUF/quantizadas) |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Reconocimiento-NoComercial-CompartirIgual 4.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Pipeline declarado | no disponible |
| Region | us |
| Fecha de creacion | 2026-10-26 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura. El nombre del experimento, `exp39-ctc-webfonts10mix-hhdgeom-llmgen-10k-seed43`, apunta a un entrenamiento con pérdida CTC (Connectionist Temporal Classification, habitual en OCR secuencial y reconocimiento de texto), sobre una mezcla de 10 fuentes tipográficas web (`webfonts10mix`), con alguna variante de geometría sintética (`hhdgeom`) y datos generados por un LLM (`llmgen`). El sufijo `10k-seed43` sugiere 10.000 muestras de entrenamiento generadas con la semilla 43. Ninguno de estos elementos se puede confirmar fuera del propio nombre del repositorio, y la model card no aporta detalles sobre capas, número de cabezas, vocabulario, esquema de niveles de gris/color, recorte, augmentation o número de épocas.

Tampoco se documentan datos de entrenamiento, tokenizador, técnicas de optimización, uso de RLHF/DPO (poco probable en un modelo CTC) ni innovaciones técnicas. El campo `arxiv:1910.09700` en las etiquetas del Hub corresponde a la referencia estándar de la calculadora de impacto de Lacoste et al. que la plantilla de model card incluye, no a un artículo propio del modelo.

## Capacidades

- Tarea presumible: reconocimiento de texto en imágenes (OCR) mediante decodificación CTC, según el sufijo `ctc` del nombre. No confirmado por la model card.
- Generación de texto libre: no disponible / no esperable en un modelo de esta naturaleza.
- Razonamiento, código, matemáticas, visión general o multimodalidad: no documentado.
- Tool calling / function calling: no documentado.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Idiomas: no disponibles.
- Capacidades especiales (thinking mode, audio, etc.): no documentadas.

Dado que la model card no documenta ninguna capacidad, cualquier afirmación funcional sobre el modelo debe considerarse una hipótesis de trabajo hasta validarla empíricamente.

## Casos de uso

Los casos siguientes son hipótesis razonables basadas en el nombre del repositorio (CTC + webfonts + generación con LLM) y deben validarse antes de utilizarlos.

- Extracción de texto en capturas de pantalla web: el modelo podría aplicarse a la transcripción de fragmentos de interfaz renderizados con tipografías web (`webfonts`), un dominio en el que los OCR genéricos fallan con frecuencia por fuentes no estándar y antialiasing. Requiere validar el vocabulario de salida y el esquema de entrada.
- Investigación en reconocimiento de texto con fuentes personalizadas: útil como punto de partida reproducible (semilla 43, 10.000 muestras) para comparar variantes de augmentación geométrica y mezclas de fuentes.
- Generación de datos sintéticos para OCR: el sufijo `llmgen` sugiere que el modelo se entrenó con textos generados por un LLM; su pipeline asociado puede servir para generar pares texto-imagen adicionales.
- Auditoría de robustez tipográfica: al entrenarse sobre una mezcla de diez fuentes web, puede emplearse como referencia en experimentos de dominio para medir la degradación al cambiar de fuente o tamaño.
- Reproducción de experimentos académicos: como artefacto de trazabilidad con 87,3 M de parámetros y pesos safetensors públicos, permite recomputar resultados si el autor publica el código y los datos.
- Integración en prototipos de digitalización de formularios o documentos con tipografías poco comunes: solo tras evaluar la tasa de error sobre un conjunto propio, dado que no hay métricas publicadas.

No se recomienda su uso en producción, atención al cliente, generación de código ni ninguna tarea generativa: no hay evidencia de que el modelo tenga esas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye sección de evaluación cumplimentada; los campos de datos de prueba, métricas y resultados aparecen como `[More Information Needed]`.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87,3 M de parámetros, los pesos ocupan aproximadamente 0,17 GB en fp16 y 0,35 GB en fp32; la memoria total dependerá de la resolución de las imágenes de entrada y del lote. Con 4 GB de VRAM en fp16 sería suficiente para un lote moderado, aunque no se documenta el tamaño de entrada esperado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060/4060 y superiores) puede ejecutar un modelo de este tamaño con holgura; A100/H100 son innecesarias salvo por paralelismo de lotes grandes.
- Cabe en: la mayor parte de GPU consumer actuales, incluso en tarjetas de gama media con 6-8 GB. También debería caber en CPU en un escenario de inferencia individual, con latencia más alta.
- Opciones de despliegue: los pesos están en safetensors, por lo que requieren el código de inferencia del autor (no publicado en el repositorio). No hay conversión a GGUF, no hay soporte documentado de llama.cpp/Ollama/vLLM/TGI; vLLM y TGI no aplican a un modelo CTC estrecho sin adaptador.
- Latencia y throughput: no disponibles. Dependerán del preprocesado de imagen y del backend.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar directamente con alternativas de referencia en OCR, ya que no se conoce la arquitectura ni el conjunto de evaluación. A título orientativo de categoría:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cyttic/exp39-...-seed43 | 87,3 M | no disponible | CC BY-NC-SA 4.0 | Hub, sin descargas | Checkpoint experimental, model card vacía |
| TrOCR (micro/base) | 62 M / 334 M | encoder-decoder Transformer | MIT (según versión) | Hub, ampliamente usado | OCR de línea completa, benchmarks publicados |
| PaddleOCR / PP-OCRv4 | decenas de millones | CNN + CTC | Apache 2.0 | Hub / GitHub | OCR industrial, multilingüe |
| PARSeq | 24 M | encoder-decoder | MIT | GitHub oficial | OCR de escenas, benchmarks públicos |

No hay datos de rendimiento del modelo en cuestión que permitan una comparativa cuantitativa real.

## Limitaciones y advertencias

- Model card sin cumplimentar: no hay documentación de arquitectura, datos, idiomas, métricas ni hiperparámetros. Cualquier uso requiere una fase de caracterización empírica.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y obliga a compartir las obras derivadas bajo la misma licencia. No es válida para productos o servicios comerciales.
- Riesgo de alucinación y errores de transcripción: en un modelo CTC, los modos de fallo típicos son inserciones, omisiones y confusiones entre glifos; sin evaluación publicada no se puede estimar la tasa de error.
- Sesgos potenciales: la mezcla de diez fuentes web (`webfonts10mix`) impone sesgo hacia tipografías latinas contemporáneas; es probable el bajo rendimiento en escrituras no latinas, fuentes decorativas, escritura manuscrita, bajo contraste o dominios no representados. No confirmado por el autor.
- Dominio limitado: el entrenamiento con datos sintéticos generados por LLM (`llmgen`) puede no transferir a imágenes reales de documentos, escaneos o fotografías.
- Sin versiones cuantizadas ni conversión a formatos estándar de inferencia: hay que reproducir el código de carga e inferencia del autor, no publicado en el repositorio.
- Sin soporte ni mantenimiento: 0 descargas y 0 likes en el Hub; no se detecta comunidad activa ni issues resueltas.
- Fecha de actualización reciente (2026-12-17), pero sin cambios visibles en la documentación; el autor parece mantener el repositorio como espacio de experimentos.
- Uso previsto fuera de alcance: cualquier tarea generativa de texto, agentes o razonamiento; no hay evidencia de que el modelo las soporte.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp39-ctc-webfonts10mix-hhdgeom-llmgen-10k-seed43
- Referencia citada en las etiquetas del Hub (calculadora de impacto de Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de emisiones recomendada por la plantilla de model card: https://mlco2.github.io/impact#compute
- Perfil del autor en Hugging Face: https://huggingface.co/cyttic (enlace deseable, no confirmado en la información proporcionada)
