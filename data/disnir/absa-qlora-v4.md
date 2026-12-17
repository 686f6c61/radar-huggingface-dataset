# DisniR/absa-qlora-v4

## Resumen

`DisniR/absa-qlora-v4` es un adaptador LoRA entrenado con QLoRA sobre `unsloth/Llama-3.2-3B-Instruct` que realiza análisis de sentimiento basado en aspectos (ABSA, aspect-based sentiment analysis) sobre texto de reseñas. Dado un enunciado de reseña, devuelve una lista JSON en la que cada elemento contiene un aspecto, una polaridad (positive, negative o neutral) y una justificación breve extraída del propio texto. El adaptador fue desarrollado por DisniR en el marco de un proyecto de fin de máster (CS5998) titulado "Cross-Domain Aspect-Based Review Analysis with a Fine-Tuned Open-Source LLM".

El modelo resuelve una tarea de extracción estructurada: identificar de qué se habla en una reseña (aspecto) y con qué valoración (sentimiento), algo habitual en analítica de opiniones de producto y restauración. Su relevancia radica en que demuestra que un adaptador LoRA de rango 16 sobre un modelo de 3B parámetros, entrenado en una única GPU T4 de Google Colab, alcanza un F1 de pares de 0,751 en el dominio de origen (SemEval-2014 laptops y restaurantes), aunque cae a 0,394 en un dominio no visto (reseñas de ropa de Amazon).

Se distribuye únicamente como pesos de adaptador PEFT (repo de 0,1 GB), no como modelo completo, y requiere cargar el modelo base Llama 3.2 3B Instruct en cuantización de 4 bits para su uso. La licencia heredada es la Llama 3.2 Community License y el uso declarado es exclusivamente de investigación y educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible en la model card (modelo base Llama 3.2 3B: ~3,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | Entrenado en 4 bits con bitsandbytes (QLoRA); el adaptador LoRA se puede aplicar sobre el base en 4 bits o en otros formatos compatibles con PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | unsloth/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. El ajuste se realizó con QLoRA: el modelo base se cargó cuantizado en 4 bits mediante bitsandbytes y se entrenó un adaptador LoRA con rango r=16, alpha=32 y matrices objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`. No se modifican los pesos originales del modelo base; el adaptador se acopla en tiempo de inferencia vía PEFT.

El entrenamiento se llevó a cabo durante 3 épocas, con tamaño de lote 4, tasa de aprendizaje 2e-4 y semilla 42, sobre una única GPU Tesla T4 en Google Colab. Los datos provienen de SemEval-2014 Task 4 (dominios de portátiles y restaurantes, a través de ASTE-Data-V2), tras un proceso de limpieza, con una partición de 2.703 frases de entrenamiento, 662 de desarrollo y 1.025 de test, incluyendo frases sin aspecto. La model card no indica si se aplicó RLHF, DPO ni ninguna técnica de alineación adicional sobre el adaptador; el modelo base Llama 3.2 Instruct ya incorpora alineación propia de su entrenamiento original.

La innovación destacable es de tipo aplicado más que arquitectónico: el formateo de la salida como lista JSON con campos `aspect`, `sentiment` y `reason`, y el uso de un prompt fijo (`build_prompt`, prompt v1, definido en `src/schema.py` del proyecto) que debe replicarse en inferencia porque el adaptador fue entrenado con él.

## Capacidades

- Extracción de pares aspecto-sentimiento a partir de texto de reseñas, devolviendo una lista JSON con `aspect`, `sentiment` (positive, negative, neutral) y `reason`.
- Generación de texto conversacional heredada del modelo base Llama 3.2 3B Instruct.
- Salida estructurada en JSON (con una tasa de salidas no válidas del 0,2 % observada en el conjunto de ropa).
- Procesamiento de frases sin aspecto (el entrenamiento incluyó ejemplos sin aspecto).
- Capacidad multilingüe limitada: el adaptador está entrenado y etiquetado solo en inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito en la model card.

## Casos de uso

- Analítica de opiniones en comercio electrónico: procesar reseñas de productos (portátiles, restaurantes y, con cautela, otros dominios) para extraer automáticamente qué aspectos se mencionan y con qué polaridad, alimentando dashboards de satisfacción por característica. El modelo es adecuado porque devuelve JSON listo para ingesta y cita el texto original en `reason`.
- Monitorización de reseñas de restaurantes: agregar sentimiento por aspecto (comida, servicio, precio) a partir de reseñas en inglés, aprovechando que el dominio de restaurantes está dentro del entrenamiento de SemEval-2014.
- Enriquecimiento de datasets de opiniones: usar el adaptador para preetiquetar pares aspecto-sentimiento en corpus nuevos y luego revisar manualmente, dado su F1 de 0,751 en el dominio de origen.
- Investigación académica en ABSA: servir como línea base reproducible (semilla 42, hiperparámetros documentados, particiones conocidas) para comparar métodos de extracción de aspectos con LLM ajustados.
- Prototipado de pipelines de análisis de texto en entornos con recursos limitados: al ser un adaptador sobre un modelo de 3B en 4 bits, puede ejecutarse en una GPU de consumo o en Colab, lo que facilita pruebas de concepto.
- Clasificación de feedback de clientes en inglés: integrar el adaptador en un flujo que reciba reseñas y produzca registros estructurados por aspecto, con la advertencia de que en dominios alejados del entrenamiento la exhaustividad cae notablemente.
- Evaluación de robustez entre dominios: emplear el adaptador como caso de estudio de degradación cross-domain (caída de F1 de 0,751 a 0,394) en experimentos de transferencia.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son de F1 de pares aspecto-sentimiento con coincidencia exacta:

| Ajuste | F1 de pares | Intervalo de confianza al 95 % |
|---|---|---|
| Test de origen, 1.025 frases (nivel de span) | 0,751 | 0,725 a 0,773 |
| Reseñas de ropa de Amazon, 300 reseñas anotadas (nivel de categoría) | 0,394 | 0,362 a 0,426 |

La model card indica que el resultado de ropa es una prueba cross-domain (el adaptador nunca vio reseñas de ropa) y que la puntuación cae aproximadamente un 53 % en términos relativos respecto al dominio de origen. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se aplica sobre Llama 3.2 3B Instruct en 4 bits (bitsandbytes), configuración que cabe en GPUs con 8-16 GB de VRAM; el entrenamiento se realizó en una Tesla T4 (16 GB).
- GPU recomendadas: Tesla T4 (validada en entrenamiento), RTX 3090, RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos ~8 GB de VRAM para inferencia en 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB).
- Opciones de despliegue: PEFT + Transformers (flujo documentado en la model card), con bitsandbytes para carga en 4 bits; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el adaptador no está en formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ABSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DisniR/absa-qlora-v4 | Adaptador LoRA sobre Llama 3.2 3B (~3,2B en base) | No disponible | F1 de pares 0,751 (origen), 0,394 (ropa) | Llama 3.2 Community License | Hugging Face (adaptador PEFT) |
| unsloth/Llama-3.2-3B-Instruct (base) | ~3,2B | No disponible en la información | No disponible para ABSA | Llama 3.2 Community License | Hugging Face |
| Alternativas ABSA basadas en LLM ajustado | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma categoría queda como no disponible.

## Limitaciones y advertencias

- Entrenado solo con reseñas de portátiles y restaurantes; el rendimiento cae en otros dominios, principalmente por baja exhaustividad (aspectos no detectados) y no por polaridad incorrecta.
- Copia los aspectos del texto original, por lo que no maneja aspectos implícitos ni sarcasmo.
- Aproximadamente el 0,2 % de las salidas en reseñas de ropa no fueron JSON válido.
- El prompt debe coincidir con el formato de entrenamiento (`build_prompt`, prompt v1, en `src/schema.py`); usar otro formato degrada la salida.
- Entrenado sobre un modelo de 3B (opción para GPUs pequeñas) y evaluado en un único conjunto gold de ropa anotado por una sola persona, lo que limita la generalización de las cifras.
- Licencia: derivado de Llama 3.2 y sujeto a la Llama 3.2 Community License; los datos de entrenamiento (SemEval-2014) son de uso no comercial para investigación. Uso previsto: solo investigación y educativo.
- Riesgo de alucinación en la tarea: el campo `reason` debe copiarse del texto de la reseña, pero no hay garantía automática de que el modelo no parafrasee o invente.
- Idioma: solo inglés; no hay evaluación en castellano ni en otros idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de mantenimiento ni de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DisniR/absa-qlora-v4
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio del proyecto (código y evaluación): https://github.com/DisniRathnayake/RMDSRathnayake_268486N_capstoneproject/tree/main/capstone-absa-colab-v4
- SemEval-2014 Task 4 (conjunto de datos citado): https://alt.qcri.org/semeval2014/task4/
- ASTE-Data-V2 (fuente de datos citada): no disponible como enlace en la información proporcionada
