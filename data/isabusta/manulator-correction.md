# isabusta/manulator-correction

## Resumen

Manulator-correction es un modelo de corrección de texto especializado en transcripciones de latín medieval y francés antiguo generadas por Kraken, una herramienta de reconocimiento óptico de caracteres (OCR) para documentos históricos. Lo desarrolla el usuario isabusta y parte del modelo base RomanoAISPEC/byt5-small-latin-correction_linear_v5, un modelo de la familia ByT5-small. Su función concreta es tomar la salida ruidosa de Kraken y devolver el texto corregido en palabras completas, actuando como una capa de postprocesado sobre el pipeline de digitalización.

El modelo resuelve un problema muy específico del ámbito de las humanidades digitales: la elevada tasa de error de carácter (CER) que Kraken produce en manuscritos latinos medievales, especialmente en palabras ambiguas. Con aproximadamente 300 millones de parámetros, es un modelo pequeño y ligero, pensado para integrarse en flujos de trabajo de transcripción masiva sin requerir hardware de gama alta.

Es relevante ahora porque demuestra un enfoque práctico de corrección dirigida: en lugar de reprocesar todo el texto, se centra en las palabras donde Kraken tiene baja confianza (por debajo del 30 %), logrando mejoras medibles sin degradar el resto de la transcripción. Su alcance está deliberadamente limitado a latín y francés antiguo, y el propio autor advierte que en otros idiomas empeora el resultado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5 (ByT5-small, text2text-generation) |
| Parámetros totales | 299.637.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | la (latín), fr (francés antiguo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | RomanoAISPEC/byt5-small-latin-correction_linear_v5 |
| Tamaño del repositorio | 1,2 GB |
| Librería | transformers |
| Pipeline | text2text-generation |

## Arquitectura y entrenamiento

El modelo se basa en ByT5-small, una variante de T5 que opera directamente sobre bytes en lugar de tokens subword. Esta característica es especialmente adecuada para textos históricos con ortografía irregular, abreviaturas y caracteres poco frecuentes, ya que elimina la dependencia de un vocabulario subword que podría no cubrir formas medievales. Al ser un modelo text2text, recibe una secuencia de entrada (la lectura de Kraken) y genera la secuencia corregida.

El entrenamiento se realizó sobre 20.000 pares de datos que emparejan la lectura real de Kraken con el texto correcto en palabras completas, extraídos de las líneas de entrenamiento de TRIDIS que Kraken no había visto durante su propio entrenamiento, durante 3 épocas. El autor reporta que en una prueba con 100 líneas latinas donde Kraken solo alcanzaba un 16,3 % de CER, el modelo logra un 16,1 % de CER restringiéndose únicamente a las palabras donde Kraken tiene menos del 30 % de confianza. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Corrección de transcripciones OCR de latín medieval generadas por Kraken, devolviendo palabras completas.
- Corrección de transcripciones de francés antiguo en el mismo pipeline.
- Postprocesado selectivo: puede aplicarse solo a palabras con baja confianza de Kraken.
- Generación de texto text2text mediante la librería transformers.
- Compatible con text-generation-inference y endpoints según los tags del Hub.
- Capacidad multilingüe limitada a latín y francés antiguo.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Digitalización de manuscritos latinos medievales: se integra tras Kraken en un pipeline de OCR para corregir las líneas transcritas y reducir el CER en palabras ambiguas, mejorando la calidad del corpus sin intervención manual.
- Proyectos de humanidades digitales con presupuesto computacional limitado: al tener unos 300 millones de parámetros, puede ejecutarse en CPU o GPU modestas dentro de flujos de procesamiento por lotes de miles de líneas.
- Corrección selectiva por confianza: en lugar de reprocesar todo el texto, se aplica solo a las palabras donde Kraken reporta menos del 30 % de confianza, optimizando el tiempo de cómputo y preservando las lecturas fiables.
- Edición de textos franceses antiguos: corrige transcripciones de documentos en francés medieval dentro del mismo pipeline, ampliando su utilidad a corpus romances.
- Investigación sobre postprocesado OCR: sirve como caso de estudio reproducible para evaluar estrategias de corrección dirigida frente a corrección completa en modelos pequeños.
- Preprocesado para búsqueda y análisis lingüístico: al devolver palabras completas, facilita la indexación y el análisis morfológico de corpus latinos digitalizados.

## Benchmarks y rendimiento

| Prueba | Condición | CER |
|---|---|---|
| Kraken solo | 100 líneas latinas | 16,3 % |
| Manulator-correction | Solo palabras con confianza de Kraken < 30 % | 16,1 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 299,6 millones de parámetros en fp32 el peso ronda 1,2 GB, por lo que en fp16 o int8 cabría en GPUs de 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también puede ejecutarse en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs actuales con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (según tags), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| isabusta/manulator-correction | 299,6 M | no disponible | la, fr | no disponible | Corrección OCR latín/francés antiguo |
| RomanoAISPEC/byt5-small-latin-correction_linear_v5 | no disponible | no disponible | la | no disponible | Corrección de latín (modelo base) |
| ByT5-small (Google) | ~300 M | 512 bytes aprox. | multilingüe | Apache 2.0 | Modelo general byte-level |

La comparativa con alternativas específicas de corrección OCR para latín medieval no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no está pensado para otros idiomas: en español, alemán y neerlandés empeora el texto.
- Riesgo de alucinación: al ser un modelo generativo text2text, puede introducir correcciones incorrectas en palabras que ya eran correctas o inventar formas no presentes en el original.
- El alcance lingüístico se limita a latín medieval y francés antiguo; no debe usarse como corrector general.
- La licencia no está especificada, por lo que el uso comercial queda sin garantías legales hasta que el autor la declare.
- Entrenado específicamente sobre salidas de Kraken y líneas de TRIDIS; su rendimiento puede degradarse con otros motores OCR o corpus distintos.
- No se dispone de información sobre sesgos, longitud de contexto ni comportamiento en secuencias largas.
- El modelo tiene 0 descargas y 0 likes en el Hub, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isabusta/manulator-correction
- Modelo base: https://huggingface.co/RomanoAISPEC/byt5-small-latin-correction_linear_v5
- Kraken OCR: https://kraken.re
- TRIDIS (corpus de referencia mencionado): no disponible
