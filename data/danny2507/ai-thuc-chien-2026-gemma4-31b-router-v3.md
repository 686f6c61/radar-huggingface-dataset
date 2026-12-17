# danny2507/ai-thuc-chien-2026-gemma4-31b-router-v3

## Resumen

`danny2507/ai-thuc-chien-2026-gemma4-31b-router-v3` es un sistema de adaptadores LoRA sobre el modelo base `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`), orientado a tareas legales y administrativas en vietnamita. El repositorio no contiene los pesos del modelo base: incluye cinco adaptadores LoRA (rango r=32), un router de clasificación y el código de inferencia necesario para orquestarlos.

El router es una capa lineal entrenada sobre la media de los embeddings de tokens de Gemma (con un indicador de presencia de imagen) que selecciona **un único adaptador para toda la consulta**, no un mezclado por token tipo Mixture-of-Experts. Cada módulo (M1 a M5) está especializado en un subconjunto de tareas: consultas legales textuales, OCR de documentos, imágenes de tráfico y señalización, y llamadas a funciones o rellenado de formularios. Si la probabilidad del router es inferior a 0,5, se usa el modelo base sin adaptador.

El sistema es relevante porque demuestra una alternativa ligera al ajuste completo de un modelo de 31B: mantener un único backbone congelado y conmutar adaptadores de bajo rango según la tarea, reduciendo el coste de almacenamiento y despliegue. El tamaño del repositorio es de 9,8 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (r=32) sobre transformer Gemma 4 31B IT + router lineal sobre embeddings |
| Parametros totales | No disponible (repo de 9,8 GB con 5 adaptadores LoRA, router y código; pesos base no incluidos) |
| Parametros activos | No aplica (no es MoE; se activa un LoRA por consulta) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de despliegue usa `--max-model-len 12288`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El sistema combina un modelo base denso (`google/gemma-4-31B-it`, multimodal con soporte de imagen) con cinco adaptadores LoRA de rango 32, cada uno entrenado para un grupo de tareas. Un router —una capa lineal sobre la media de los embeddings de tokens de Gemma, con una bandera que indica si la consulta incluye imagen— clasifica la consulta completa y elige un único adaptador, o el modelo base si la confianza es baja. No hay mezclado por token ni expertos dispersos: la selección es discreta a nivel de consulta.

Los datos de entrenamiento varían por módulo: M1 usa preguntas y respuestas legales públicas y datos sintéticos con trazas de razonamiento; M2, datos sintéticos derivados de QA público; M3, imágenes sintéticas, MC-OCR 2021, documentos PDF de portales gubernamentales, tablas y fichas de expediente; M4, VLSP 2025 MLQA-TSR, Zalo DriveQA, preguntas de examen de conducir y datos generados con Gemini; M5, datos sintéticos, PAP_NER, sentencias judiciales etiquetadas con Gemini, Vietnamese Function Calling y rellenado de formularios. Se mencionan trazas de razonamiento y modo thinking en M3 y M5, aunque el router desactiva thinking para esos módulos por defecto. No se especifican el número total de tokens de entrenamiento ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en vietnamita sobre consultas legales y administrativas.
- Procesamiento de imágenes de documentos: OCR de facturas y recibos, extracción de tablas con métrica ROUGE-L, localización de regiones y detección de información personal.
- Comprensión de imágenes de tráfico y señalización, con localización temporal en fotogramas de vídeo.
- Rellenado de formularios a partir de imagen o de texto siguiendo plantillas.
- Llamada a funciones (function calling) en vietnamita.
- Enrutado automático de consultas a uno de cinco adaptadores o al modelo base.
- Modo thinking disponible en el modelo base y en M1/M2; desactivado por defecto en M3, M4 y M5 según la configuración del router.
- Capacidad multimodal heredada del modelo base Gemma 4 (imagen), con parámetros de tokens por imagen y lado máximo configurables por módulo.

## Casos de uso

- Atención legal automatizada en vietnamita: el módulo M1 gestiona consultas de derecho público y QA con trazas de razonamiento, lo que permite respuestas argumentadas en un dominio regulado sin ajustar el modelo completo.
- Digitalización de facturas y recibos: M3 procesa imágenes de facturas (evaluado sobre MC-OCR 2021) y extrae campos estructurados, útil en pipelines de contabilidad y verificación documental.
- Extracción de tablas de documentos administrativos: M3 obtiene tablas con ROUGE-L de 47,0 frente a 36,5 del modelo base, adecuado para volcar datos de PDF institucionales a bases de datos.
- Detección de información personal en expedientes: M3 localiza regiones con datos personales (98,7 frente a 4,0 del modelo base en el conjunto sintético), aplicable a cumplimiento de privacidad y anonimización previa a publicación.
- Análisis de infracciones de tráfico y señalización: M4 responde preguntas sobre imágenes de señales y fotogramas de vídeo, con localización temporal (100,0 frente a 82,5 en el conjunto de fotogramas simulados).
- Rellenado automático de formularios: M5 completa plantillas a partir de texto o imagen (98,3 frente a 89,2 en el conjunto textual), útil en ventanillas administrativas y gestión de expedientes.
- Asistentes con llamada a herramientas: M5 ejecuta function calling en vietnamita (91,5 frente a 77,5 del base), integrable en agentes que consulten APIs o sistemas internos.
- Clasificación y enrutado de consultas ciudadanas: el router decide si una consulta es textual, documental o visual y selecciona el adaptador, lo que permite un único endpoint para múltiples tareas.

## Benchmarks y rendimiento

Los resultados publicados corresponden a cada LoRA ejecutado por separado, no al sistema completo a través del router. El autor indica explícitamente que no se ha medido la puntuación de respuesta del sistema completo con este conjunto de adaptadores.

| Modulo | Conjunto de evaluacion | Nº preguntas | Base | LoRA | Nota |
|---|---|---|---|---|---|
| M1 | test antiguo v3.3 | 517 | 56,9 | 76,9 | mejora concentrada en la tarea 3.3 |
| M1 | test nuevo v4.1 | 500 | 78,8 | 76,0 | inferior al modelo base |
| M2 | 6.3 (juez) | 146 | 74,7 | 92,5 | |
| M2 | 6.4 (juez) | 133 | 56,4 | 74,4 | |
| M3 | 1.4 factura MC-OCR | 150 | 70,7 | 76,0 | evaluado con thinking activado |
| M3 | 1.5 tabla | 200 | 36,5 | 47,0 | ROUGE-L |
| M3 | 1.6 localizacion de region | 150 | 32,0 | 100,0 | imágenes sintéticas, mismo generador que el entrenamiento |
| M3 | 6.1 region de informacion personal | 150 | 4,0 | 98,7 | imágenes sintéticas, mismo generador que el entrenamiento |
| M3 | 3.5 revision de expediente | 104 | 59,6 | 73,1 | |
| M3 | 4.2 conjunto de expedientes | 104 | 51,0 | 56,7 | |
| M4 | 1.7 VLSP | 150 | 84,7 | 88,7 | parte de las imágenes de test estaban en entrenamiento |
| M4 | 3.2 Zalo DriveQA | 150 | 72,0 | 72,0 | igual al base |
| M4 | 3.2 QA de senales | 67 | 23,7 | 59,3 | ROUGE-L, respuestas escritas por el modelo |
| M4 | 4.1 marca temporal | 40 | 82,5 | 100,0 | fotogramas simulados |
| M5 | 5.1 rellenado desde imagen | 60 | 98,3 | 96,7 | evaluado con thinking activado |
| M5 | 5.1 rellenado desde texto | 120 | 89,2 | 98,3 | evaluado con thinking activado |
| M5 | 7 llamada a herramienta | 200 | 77,5 | 91,5 | |
| M5 | 7 llamada a herramienta (conjunto antiguo) | 32 | 100,0 | 100,0 | techo alcanzado |

Rendimiento del router: 85,4 % de acierto sobre 33 120 preguntas de test; excluyendo VLegal-Bench (numeración de tareas distinta), 92,0 %. El autor advierte de que la configuración del router se eligió tras observar los resultados del test de la versión anterior, por lo que la cifra es algo optimista, y de que con fuentes de datos no vistas la precisión cae notablemente en algunos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 9,8 GB (cinco LoRA, router y código); el modelo base `google/gemma-4-31B-it` debe descargarse aparte, por lo que el requisito real de VRAM depende del formato y cuantización del base.
- GPU recomendadas: no disponible en la información proporcionada. El ejemplo de despliegue con vLLM usa `--gpu-memory-utilization .9`, lo que sugiere una GPU con memoria suficiente para el modelo base de 31B más los adaptadores.
- ¿Cabe en GPU de consumo? No disponible. Un modelo de 31B en precisión completa no cabe en tarjetas de consumo típicas; no se documentan cuantizaciones.
- Opciones de despliegue: inferencia por lotes con `infer.py` (entrada JSONL con `messages` e `images`) y despliegue vía vLLM con un plugin que selecciona el LoRA automáticamente (`vllm serve ./router-v3 --served-model-name aitc --max-model-len 12288 --reasoning-parser gemma4 --trust-request-mm-kwargs --limit-mm-per-prompt '{"image": 8, "video": 0, "audio": 0}'`). El plugin solo elige el LoRA; el modo thinking, el número de tokens por imagen y el tamaño de imagen deben fijarse en el cliente mediante `chat_template_kwargs` y `mm_processor_kwargs`.
- Latencia y throughput: no disponible. El plugin se probó en GPU en la versión v1; la v3 no se ha probado en GPU según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `danny2507/ai-thuc-chien-2026-gemma4-31b-router-v3` | Base 31B + 5 LoRA (r=32) | No disponible | LoRA por tarea + router de consulta | Apache 2.0 | Hugging Face (repo de adaptadores) |
| `google/gemma-4-31B-it` | 31B | No disponible | Modelo base multimodal | No disponible en la información | Hugging Face |
| Alternativas de 31B con LoRA por tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría. La comparación más directa es con el propio modelo base `google/gemma-4-31B-it`, cuyos resultados aparecen en la tabla de benchmarks como referencia ("Gốc"/base) frente a cada LoRA.

## Limitaciones y advertencias

- Cobertura lingüística limitada al vietnamita (`vi`); no se declara soporte de otros idiomas.
- Los benchmarks publicados miden cada LoRA por separado; no hay medición del sistema completo a través del router con este conjunto de adaptadores.
- El router tiene errores conocidos que degradan tareas no medidas: en el test antiguo 2.1, 42 de 43 preguntas se envían a M5 (módulo no entrenado para esa tarea); en 3.4, la mitad van a M2; las imágenes de la tarea 5.1 se envían a M3; y 5.3 no vuelve completamente al modelo base (parte va a M1 o M2).
- La configuración del router se seleccionó tras observar los resultados del test de la versión anterior, por lo que el 85,4 % de acierto es ligeramente optimista; con fuentes no vistas la precisión cae notablemente en algunos casos (ver `report.txt`).
- Modo thinking: M3 (tarea 1.4) y M5 (tarea 5.1) se entrenaron y evaluaron con thinking activado, pero el router lo desactiva por defecto para M3 y M5; ejecutando la configuración por defecto, esas dos tareas no tienen puntuación medida.
- Algunos conjuntos de evaluación comparten generador o imágenes con el entrenamiento (1.6, 6.1, 4.1, parte de 1.7), por lo que sus mejoras pueden estar sobreestimadas.
- M1 empeora respecto al modelo base en el test nuevo v4.1 (76,0 frente a 78,8).
- M4 no mejora en Zalo DriveQA (72,0 igual al base) y la mejora en señales (ROUGE-L 59,3) se apoya en respuestas escritas por el propio modelo.
- El plugin de vLLM solo selecciona el LoRA; el cliente debe configurar thinking, tokens por imagen y tamaño de imagen. El plugin se probó en GPU en v1, no en v3.
- Licencia Apache 2.0 declarada para el repositorio de adaptadores; no se detallan restricciones adicionales del modelo base, que debe consultarse por separado.
- Riesgo de alucinación no cuantificado en la información disponible; en dominios legales y de extracción documental conviene validación humana.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/danny2507/ai-thuc-chien-2026-gemma4-31b-router-v3
- Modelo base: https://huggingface.co/google/gemma-4-31B-it (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
