# leafiy/mia-keyphrase-2b

## Resumen

Mia Keyphrase 2B es un modelo de extracción de frases clave en chino desarrollado por leafiy, obtenido mediante ajuste fino (LoRA) del modelo generativo Qwen/Qwen3.5-2B. Resuelve la tarea de extraer hasta diez frases clave literales de un pasaje de hasta 500 caracteres chinos, ordenadas por importancia, sin necesidad de segmentación previa ni de diccionarios de dominio. La salida se devuelve en formato JSON con la estructura `{"keyphrases":[...]}`.

El modelo está pensado para indexación de párrafos, análisis de documentos políticos, revisión de artículos académicos y procesamiento por lotes de comentarios o mensajes. Frente a alternativas como Chinese Decision Unified 0.8B, el autor reporta un F1 literal de 52,46 % frente a 23,05 % en una evaluación sobre 300 pasajes chinos, y una cobertura del 62,86 % de las tres frases de referencia principales.

Su relevancia radica en que evita el paso intermedio de segmentación y la dependencia de vocabularios específicos, manteniendo las frases compuestas intactas (por ejemplo, «资金分摊» en lugar de fragmentos aislados) y ofreciendo un rendimiento competitivo con un modelo de 2B parámetros ejecutable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (Qwen3.5, clase `Qwen3_5ForConditionalGeneration`) |
| Parametros totales | Aproximadamente 2B (modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la entrada recomendada es de hasta 500 caracteres chinos por pasaje |
| Tipos de cuantizacion | bf16 (pesos publicados, ~4,4 GB); no se documentan otras cuantizaciones |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (checkpoint de `transformers`, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer generativo de la familia Qwen3.5, y se ajusta mediante adaptadores de bajo rango (LoRA con r=32, learning rate 1e-4, batch 8, 3 épocas) que posteriormente se fusionan en los pesos finales. El entrenamiento completo requirió 439 segundos en una RTX 4090, lo que indica un ajuste fino ligero sobre el modelo base.

El conjunto de datos de entrenamiento consta de 3.796 pasajes de entrenamiento y 200 de desarrollo, con un máximo de tres pasajes por archivo, y las anotaciones de frases clave (extracción y ordenación) fueron generadas por un modelo denominado Luna. Los conjuntos de entrenamiento y prueba provienen de archivos distintos para evitar fuga de datos. La inferencia se realiza con decodificación greedy (`do_sample=False`), plantilla de chat propia definida en `keyphrase-config.json` y `enable_thinking=False`. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Extracción de hasta 10 frases clave literales por pasaje de hasta 500 caracteres chinos, ordenadas por importancia.
- Salida estructurada en JSON con la clave `keyphrases`.
- Preservación de frases compuestas y términos multitérmino sin segmentación previa.
- Funcionamiento sin diccionarios de dominio ni listas de términos predefinidas.
- Procesamiento por lotes y de alta velocidad (aproximadamente 17 pasajes por segundo en RTX 4090).
- Indexación de párrafos y documentos largos mediante segmentación previa en bloques de hasta 500 caracteres.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Indexación de documentos largos: dividir artículos o informes en pasajes de hasta 500 caracteres y extraer las frases clave de cada uno para construir un índice por párrafo con las frases ordenadas por importancia.
- Análisis de comentarios y mensajes ciudadanos: procesar por lotes quejas o sugerencias (como el ejemplo de la model card sobre la instalación de ascensores) y obtener las frases clave que identifican el tema tratado.
- Revisión de artículos académicos: extraer los términos y conceptos principales de resúmenes o secciones para facilitar la catalogación y la búsqueda posterior.
- Procesamiento de documentos políticos y normativos: identificar de forma automática las medidas, temas y conceptos recurrentes en textos administrativos sin necesidad de un vocabulario específico.
- Etiquetado y clasificación de corpus: usar las frases extraídas como características para tareas posteriores de clustering, búsqueda o clasificación temática.
- Sistemas de recuperación de información: enriquecer índices invertidos con frases clave literales del texto para mejorar la precisión de búsquedas sobre documentos chinos.

## Benchmarks y rendimiento

Evaluación comparativa frente a Chinese Decision Unified 0.8B sobre 300 pasajes chinos (298 con referencia, 2.453 frases de referencia):

| Modelo | Precisión | Recall | F1 literal | Cobertura de las tres frases de referencia principales |
|---|---:|---:|---:|---:|
| Mia Keyphrase 2B | 53,16 % | 51,77 % | 52,46 % | 62,86 % |
| Chinese Decision Unified 0.8B | 21,07 % | 25,44 % | 23,05 % | 31,10 % |

Evaluación ciega con un modelo juez sobre 288 pasajes temáticos:

| Modelo | Frases válidas por pasaje | Tasa de validez | Cobertura de frases núcleo del juez |
|---|---:|---:|---:|
| Mia Keyphrase 2B | 4,70 | 58,0 % | 80,0 % |
| Modelo de anotación Luna | 4,70 | 57,2 % | 80,5 % |
| StructBERT (modelo de frases clave) | 1,03 | 17,3 % | 47,5 % |

Rendimiento en RTX 3080 con BF16 (incluye tokenización, inferencia y parseo):

| Modelo | Pasajes por segundo |
|---|---:|
| Chinese Decision Unified 0.8B (configuración de siete clases) | 15,27 |
| Mia Keyphrase 2B | 10,71 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,4 GB de pesos más memoria para activaciones y KV cache; en la práctica, alrededor de 6-8 GB.
- GPU recomendadas: RTX 4090 (aproximadamente 17 pasajes por segundo), RTX 3080 (aproximadamente 10,71 pasajes por segundo). Cualquier GPU con 8 GB o más de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, en RTX 3080, RTX 4090 y modelos equivalentes con al menos 8 GB.
- Opciones de despliegue: `transformers` (versión >= 5.17) con `torch>=2.14` en bf16; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 17 pasajes por segundo en RTX 4090 y 10,71 en RTX 3080, con decodificación greedy y pasajes de hasta 500 caracteres.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de entrada | F1 literal (evaluación del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mia Keyphrase 2B | ~2B | Hasta 500 caracteres chinos por pasaje | 52,46 % | Apache-2.0 | Hugging Face y ModelScope |
| Chinese Decision Unified 0.8B | 0.8B | No disponible | 23,05 % | No disponible | ModelScope |
| StructBERT (modelo de frases clave) | No disponible | No disponible | No evaluado en F1 literal; 1,03 frases válidas por pasaje | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta chino; no se documenta rendimiento en otros idiomas.
- La entrada está pensada para pasajes de hasta 500 caracteres; los documentos más largos deben segmentarse previamente.
- El parseo de la salida JSON puede fallar si las frases contienen comillas sin escapar; el autor recomienda un corte manual en lugar de `json.loads`.
- El modelo está ajustado para extracción de frases clave y no se documentan capacidades generales de generación, razonamiento o conversación.
- Riesgo de alucinación no evaluado explícitamente; las frases se presentan como literales del texto, pero no hay garantía formal de que todas aparezcan textualmente en la entrada.
- Los benchmarks proceden del propio autor y comparan contra un único modelo alternativo con configuración ajustada por el mismo equipo; no hay evaluaciones independientes publicadas.
- Licencia Apache-2.0: permite uso comercial con atribución, sin restricciones adicionales documentadas.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; el ecosistema y el soporte de la comunidad son limitados.
- Depende de versiones muy recientes de `transformers` (>= 5.17) y `torch` (>= 2.14), lo que puede complicar la integración en entornos con versiones anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia-keyphrase-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- ModelScope: https://modelscope.cn/models/leafiy2/mia-keyphrase-2b
- GitHub del proyecto: https://github.com/leafiy/mia/tree/main/models/mia-keyphrase-2b
- Informes de evaluación: https://github.com/leafiy/mia/tree/main/reports/mia-keyphrase-2b
- Configuración de entrenamiento: https://github.com/leafiy/mia/blob/main/reports/mia-keyphrase-2b/training-config.json
- Documentación de la serie Mia: https://github.com/leafiy/mia/blob/main/docs/mia-series.md
- Repositorio principal Mia: https://github.com/leafiy/mia
- Chinese Decision Unified 0.8B: https://modelscope.cn/models/quincyqiang/chinese-decision-unified-0.8b
- Repositorio Chinese Decision: https://github.com/yanqiangmiffy/chinese-decision
