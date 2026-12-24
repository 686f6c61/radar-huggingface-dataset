# cyttic/hmt-trocrctc-photo2-s42

## Resumen

`cyttic/hmt-trocrctc-photo2-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por `cyttic` dentro de un estudio de aumento de datos denominado `htr-metrics-transfer`, correspondiente a la oleada 1. El modelo combina la familia TrOCR (encoder de visión y decoder de texto) con una cabeza CTC para decodificar secuencias de caracteres en hebreo moderno, con los 87,3 millones de parámetros que declaran los metadatos del Hub. Es un artefacto experimental de investigación más que un modelo listo para producción: prioriza la reproducibilidad de un experimento de transferencia de métricas con una semilla fija (42) y una receta de aumento concreta (`photo2`).

Los datos de evaluación publicados son explícitos: entrenado sobre el split de entrenamiento de `cyttic/hhd-optionb-split` excluyendo a los escritores del conjunto de desarrollo, y evaluado sobre el conjunto de test HHD Option-B con decodificación voraz (greedy) y sin modelo de lenguaje, obtiene un CER de 0,1223 y un WER de 0,4913. La combinación de un CER relativamente contenido con un WER casi cuatro veces mayor es característica de sistemas CTC sin LM: acierta buena parte de la secuencia pero comete suficientes sustituciones y fusiones de palabras como para degradar la métrica a nivel de palabra.

Su relevancia es metodológica: permite estudiar cuánto se transfieren las métricas de HTR entre modelos y ajustes de *data augmentation* bajo una receta controlada. Está publicado en `safetensors`, con etiquetas `htr` y `ctc`, idioma `he` y licencia `cc-by-nc-sa-4.0`, que excluye el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TrOCR con cabeza CTC (encoder de visión ViT y decoder con decodificación CTC); el detalle exacto de bloques no está disponible |
| Parametros totales | 87.279.756 |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No es una ventana de contexto textual; resolución y longitud máxima de secuencia no disponibles |
| Tipos de cuantizacion | No disponible (solo se publican pesos en `safetensors`, sin versiones cuantizadas) |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |
| Tarea | Reconocimiento de texto manuscrito (HTR) |
| Modo de decodificacion evaluado | Greedy, con decodificación CTC, sin modelo de lenguaje |
| Tamaño del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 (a 2026-12-24) |

## Arquitectura y entrenamiento

El modelo se enmarca en la familia TrOCR aplicada a HTR, una arquitectura *encoder-decoder* donde el encoder procesa la imagen de la línea o palabra manuscrita y el decoder genera la secuencia de caracteres. En esta variante, identificada como `trocrctc` en la *model card*, la salida se resuelve con decodificación CTC; la descripción pública no detalla si se trata de TrOCR puro con sustitución de la cabeza por una proyección CTC o de una variante híbrida con visión de ViT y decoder Transformer. El identificador `hmt` del repositorio apunta al conjunto de experimentos `htr-metrics-transfer` del autor.

El entrenamiento usa el split de entrenamiento de `cyttic/hhd-optionb-split`, excluyendo los escritores presentes en el conjunto de desarrollo para evitar fuga de información entre particiones, con la receta de aumento `photo2` y la semilla 42. El conjunto de evaluación es el test HHD Option-B. No se especifican en la información disponible el número de tokens o pasos de entrenamiento, la composición del dataset, la resolución de las imágenes ni si hubo fases de ajuste fino adicionales. Tampoco consta ningún proceso de RLHF o DPO: al tratarse de una tarea de transcripción, no aplica el ajuste por preferencias humanas.

## Capacidades

- Reconocimiento y transcripción automática de texto manuscrito en hebreo a partir de imágenes.
- Decodificación CTC *greedy* de secuencias de caracteres; la *model card* indica explícitamente que la evaluación publicada se hizo sin modelo de lenguaje.
- Robustez frente a variaciones fotográficas parciales, ya que el experimento aplica la receta de aumento `photo2` durante el entrenamiento.
- Salida limitada a transcripción: no genera texto libre, no responde preguntas y no mantiene conversaciones.
- Sin soporte de *tool calling* ni de *function calling*: no es una arquitectura de propósito general.
- Sin capacidades de agente, razonamiento multistep, visión semántica, audio ni modo de razonamiento *thinking*.
- Multilingüismo: solo hebreo; no hay evidencia de transferencia a otros alfabetos o idiomas.

## Casos de uso

- Digitalización de archivos manuscritos en hebreo: el modelo transpone líneas o palabras escaneadas a texto plano, útil para colecciones históricas o fondos documentales que todavía no tienen transcripción automática, aprovechando su CER de 0,1223 como referencia de partida.
- ETAPAS DE PREANOTACIÓN en proyectos de HTR: sirve como generador de borradores que después revisan transcriptores humanos, reduciendo el coste por página siempre que se asuma el WER de 0,4913 y se aplique una capa de corrección posterior con un modelo de lenguaje.
- Investigación en transferencia de métricas: al estar parametrizado por semilla (42) y por receta de aumento (`photo2`), permite replicar comparativas controladas frente a otros modelos de la misma oleada `htr-metrics-transfer`.
- Evaluación de robustez fotográfica: con la receta `photo2` integrada, el modelo sirve para medir la degradación de CER y WER bajo condiciones de captura peores que un escaneo plano, en comparación con el modelo base sin aumento.
- Generación de conjuntos de datos etiquetados a escala: se puede pasar sobre lotes de imágenes para producir transcripciones iniciales que alimenten un posterior ajuste de un sistema HTR con modelo de lenguaje, siempre que el corpus no tenga uso comercial.
- Estudio de sesgo de escritor: al haber sido entrenado excluyendo a los escritores del conjunto de desarrollo, sirve para cuantificar el rendimiento sobre escritores no vistos y analizar la brecha entre CER y WER por estilo de caligrafía.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la *model card*, en el conjunto de test HHD Option-B, con decodificación *greedy* y sin modelo de lenguaje:

| Metrica | Valor | Configuracion |
|---|---|---|
| CER | 0,1223 | Test HHD Option-B, greedy, sin LM |
| WER | 0,4913 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de otros benchmarks (por ejemplo, comparativas con MMLU, HumanEval o GSM8K no aplican a una tarea HTR) ni comparativas numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: no disponible en la información proporcionada; como referencia de orden de magnitud, un modelo de 87,3 millones de parámetros en FP32 requiere en torno a 0,35 GB solo de pesos, más activaciones de imagen, que no se detallan.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU con más de 1 GB de VRAM debería poder cargar los pesos, aunque el coste real de memoria depende de la resolución de entrada, que no se especifica.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 4090 o RTX 3060, dado el reducido tamaño de pesos; no hay mediciones publicadas.
- Opciones de despliegue: no disponibles. Los pesos están en `safetensors`, y la presencia de la etiqueta `ctc` indica compatibilidad con librerías de OCR/HTR basadas en Transformers, pero no se documenta ninguna receta concreta de servicio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrctc-photo2-s42 | 87,3 M | No disponible (imagen) | HTR en hebreo, CTC | cc-by-nc-sa-4.0 | Repositorio público, 0 descargas |
| Otros modelos de la oleada `htr-metrics-transfer` | No disponible | No disponible | HTR en hebreo | No disponible | No disponible en la información |
| TrOCR (variantes publicadas por Microsoft) | No disponible | No disponible | HTR/OCR en inglés | No disponible | No disponible en la información |
| Modelos HTR hebreo alternativos | No disponible | No disponible | HTR en hebreo | No disponible | No disponible en la información |

No se dispone de datos suficientes en la información proporcionada para hacer una comparativa numérica con alternativas: no constan parámetros, contexto, rendimiento ni licencia de los posibles modelos competidores.

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: prohibido el uso comercial y obligación de compartir las obras derivadas bajo la misma licencia; cualquier despliegue en producto o servicio remunerado queda fuera de los términos.
- WER alto (0,4913) frente a CER moderado (0,1223): la transcripción a nivel de palabra requiere corrección posterior o un modelo de lenguaje; no es apta para salida directa sin revisión.
- Sesgos de escritor: el entrenamiento excluye a los escritores del conjunto de desarrollo, pero no hay datos sobre la diversidad de los escritores incluidos ni sobre el rendimiento por subgrupos.
- Riesgo de alucinación: en HTR, el riesgo se traduce en sustituciones y omisiones de caracteres, especialmente en caligrafía degradada; el modelo no advierte de incertidumbre.
- Cobertura idiomática restringida al hebreo; no hay evidencia de generalización a otros alfabetos, diacríticos o mezclas escritas a mano e impresión.
- Se trata de un artefacto experimental de una oleada de estudio (semilla fija, receta de aumento concreta), sin descargas ni validación externa; no hay garantía de mantenimiento ni de soporte.
- No se documentan pasos de preprocesado (escala, orientación, segmentación de líneas) imprescindibles para reproducir el CER y el WER publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-photo2-s42
- Dataset de entrenamiento citado: `cyttic/hhd-optionb-split` (referencia en la *model card*; no se proporciona URL directa en la información disponible)
- Resultados detallados: fichero `results.json` del repositorio (no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demostraciones) en la información disponible.
