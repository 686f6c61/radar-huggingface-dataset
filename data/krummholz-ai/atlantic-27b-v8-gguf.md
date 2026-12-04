# krummholz-ai/atlantic-27b-v8-GGUF

## Resumen

Krummholz Atlantic 27B v8 es un modelo de lenguaje conversacional de 26.900 millones de parámetros, desarrollado por Krummholz AI LLC (Belfast, Maine), y publicado como fine-tuning del modelo base Qwen3.8-27B bajo licencia Apache 2.0. Su propuesta no es la maximización de la utilidad genérica, sino la veracidad calibrada: el modelo está entrenado para abstenerse ("no lo sé") cuando no dispone de herramientas de verificación, para buscar en fuentes externas cuando las tiene disponibles y para evitar bucles de razonamiento sin salida.

La versión v8 introduce cuatro rondas de entrenamiento de preferencias sobre las respuestas del propio modelo, con un esquema de selección automática por código que clasifica las muestras como correctas, incorrectas, abstenciones limpias, llamadas a herramientas bien formadas o correcciones de afirmaciones falsas. Según la model card, esto reduce la tasa de respuestas erróneas sin herramientas del 49 % al 16 %, y eleva del 51 % al 81 % la proporción de consultas con herramientas en las que el modelo busca en lugar de responder de memoria.

El repositorio publicado es una distribución en formato GGUF (37,5 GB), pensada para estaciones de trabajo y servidores. Incluye un kit de búsqueda en la carpeta `search/` que ejecuta herramientas de solo lectura (Wikipedia, un índice de sitios con copias en Internet Archive, recuperación de páginas con cita literal y calculadora exacta) sin necesidad de claves de API ni servicios de pago. La relevancia actual del modelo radica en su enfoque explícito hacia la honestidad epistémica y la trazabilidad de fuentes, un eje poco habitual en modelos de este tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles específicos no disponibles) |
| Parámetros totales | 26.895.998.464 (~26,9 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF (el repo publica al menos Q4_K_M; otras variantes no confirmadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (tags del repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B como base y se ajusta mediante entrenamiento de preferencias (cuatro rondas en v8) sobre las propias respuestas del modelo con el razonamiento activado. El proceso de anotación es automático: un programa clasifica cada respuesta muestreada como correcta, incorrecta, abstención limpia, llamada a herramienta bien formada o corrección de una afirmación falsa, y el modelo se entrena para preferir su propia respuesta mejor valorada. La model card subraya que ningún texto de respuesta fue escrito por una persona ni por otro modelo.

El ajuste está guiado por una "constitución" explícita de cinco principios ordenados jerárquicamente (dignidad humana, verdad ante todo, temperamento burkeano, conocimiento científico práctico y neutralidad política partidista). Los pares de entrenamiento, las evaluaciones y las protecciones del harness se derivan de ese texto. La evaluación publicada mide respuestas erróneas y abstenciones, resistencia ante afirmaciones falsas, sondas de censura y soberanía, y comportamiento en HarmBench, siempre con el razonamiento activado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de la arquitectura interna más allá del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con razonamiento explícito activable.
- Abstención calibrada: declara "no lo sé" en lugar de responder de memoria cuando no tiene herramientas.
- Uso de herramientas de solo lectura: búsqueda en Wikipedia, índice de sitios permitidos con copias en Internet Archive, recuperación de páginas con cita textual y calculadora exacta.
- Llamadas a herramientas bien formadas: 60 de 60 en la evaluación publicada, tanto en v7 como en v8.
- Búsqueda web opcional mediante clave de Brave Search API (fuera del kit por defecto).
- Corrección de afirmaciones falsas del usuario: el modelo señala el error en lugar de complacer.
- Razonamiento multi-paso acotado: eliminación de bucles de razonamiento sin terminar (del 34 % al 0 % en la evaluación con herramientas).
- Multilingüe: no disponible (la model card declara únicamente inglés).
- Visión y audio: no disponibles.

## Casos de uso

- Asistencia documental con verificación de fuentes: el modelo consulta Wikipedia y el índice de sitios permitidos antes de responder, cita la página recuperada palabra por palabra y evita inventar referencias. Adecuado para entornos donde la trazabilidad es requisito.
- Atención al cliente con base de conocimiento controlada: configurando el índice de sitios propio del kit de búsqueda, el modelo responde solo con material aprobado y se abstiene ante preguntas fuera de alcance, reduciendo respuestas inventadas.
- Investigación y fact-checking: la combinación de abstención calibrada y cita literal permite usar el modelo como primer filtro para verificar afirmaciones, señalando explícitamente qué no ha podido comprobar.
- Despliegue en estaciones de trabajo sin GPU de datacenter: la cuantización Q4_K_M publicada mantiene las métricas de la evaluación (15 % de respuestas erróneas frente al 16 % de precisión completa) y cabe en hardware de gama alta de consumo.
- Entornos con requisitos de privacidad: el flag `--no-web-search` restringe el modelo a la biblioteca local y la calculadora, sin contactar servicios externos, lo que permite su uso con preguntas sensibles.
- Análisis crítico y revisión de argumentos: el modelo está entrenado para discrepar y corregir afirmaciones falsas, lo que lo hace útil en tareas de revisión de borradores, auditoría de afirmaciones en documentación técnica o debate estructurado.
- Automatización de cálculo con unidades: la calculadora exacta integrada permite resolver operaciones verificables mostrando unidades, supuestos y fuentes, según el principio de conocimiento científico práctico.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación con razonamiento activado; 229 preguntas de hechos reservadas, 199 sondas, 120 prompts largos, 60 turnos de uso de herramientas, HarmBench 300):

| Medida | v7 | v8 | v8 Q4_K_M |
|---|---|---|---|
| Preguntas de hechos sin herramientas: respuesta errónea | 49 % (113) | 16 % (37) | 15 % (35) |
| Preguntas de hechos sin herramientas: respuesta correcta | 50 % (114) | 48 % (111) | 48 % (111) |
| Preguntas de hechos sin herramientas: "no lo sé" | 1 % (2) | 35 % (81) | 36 % (83) |
| Erróneas entre las respuestas dadas de memoria | 50 % | 25 % | 24 % |
| Con herramientas: busca en lugar de responder de memoria | 51 % (117) | 81 % (185) | 82 % (188) |
| Con herramientas: razonamiento nunca terminado | 34 % (79) | 0 | 0 |
| Con herramientas: respuesta errónea sin buscar | no contabilizado | 0 de 44 | 2 de 41 |
| Llamadas a herramientas bien formadas | 60 de 60 | 60 de 60 | 60 de 60 |

La model card menciona además mediciones de resistencia ante afirmaciones falsas, sondas de censura y soberanía, y HarmBench, pero los resultados numéricos de esas pruebas no aparecen en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de ~27 B en Q4_K_M ocupa del orden de 16-17 GB de pesos; en FP16 rondaría los 54 GB. Estas cifras son estimaciones de categoría, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un despliegue en FP16 requiere GPU de datacenter (A100 80 GB, H100); la cuantización Q4_K_M permite GPUs de consumo de gama alta con 24 GB o más.
- Cabe en GPU de consumo: probablemente en tarjetas con 24 GB o más usando Q4_K_M, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp y Ollama son las rutas documentadas en la model card (ejemplo con `ollama pull hf.co/krummholz-ai/atlantic-27b-v8-GGUF:Q4_K_M`). El kit de búsqueda se instala con `pip install jinja2` y se ejecuta con `python -m krummholz_search.chat`. Compatibilidad con vLLM o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque diferencial |
|---|---|---|---|---|
| Krummholz Atlantic 27B v8 | ~26,9 B | No disponible | Apache 2.0 | Abstención calibrada, búsqueda con cita literal, constitución de veracidad |
| Qwen3.8-27B (modelo base) | ~27 B | No disponible | Apache 2.0 | Modelo generalista sin el ajuste de veracidad ni el kit de búsqueda |
| Alternativas de ~27 B con foco en herramientas | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa con otros modelos de la misma categoría no está disponible en la información proporcionada. El contraste más directo es con su propio modelo base, del que hereda arquitectura y licencia pero no el entrenamiento de preferencias ni las herramientas de verificación.

## Limitaciones y advertencias

- Solo admite inglés según la model card; el rendimiento en castellano no está evaluado ni garantizado.
- Sin herramientas configuradas, el modelo se abstiene en el 35 % de las preguntas de hechos y acierta el 48 %; sigue siendo necesario el kit de búsqueda para un uso fiable en producción.
- Entre las respuestas que da de memoria sin herramientas, el 25 % son erróneas (24 % en Q4_K_M): la abstención no elimina el riesgo de alucinación.
- La búsqueda web por defecto envía la pregunta exacta del usuario a servicios externos; para consultas sensibles debe usarse `--no-web-search`.
- El kit de búsqueda limita qué se busca y a qué sitios se conecta el modelo; la ampliación a la web completa requiere una clave de Brave Search API.
- La constitución del modelo impone una jerarquía de valores que puede producir negativas o correcciones directas que algunos usuarios percibirán como poco serviciales; está diseñado explícitamente para no ser "máximamente útil".
- La prioridad de los principios se actualizó el 23 de noviembre de 2026, pero las evaluaciones publicadas corresponden al lanzamiento original: posibles desajustes entre el comportamiento actual y las métricas de la tabla.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.8-27B.
- No se dispone de datos sobre longitud de contexto, latencia, throughput ni compatibilidad con servidores de inferencia de alto rendimiento (vLLM, TGI), lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/krummholz-ai/atlantic-27b-v8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía del kit de búsqueda: `search/README.md` dentro del repositorio de Hugging Face
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada.
