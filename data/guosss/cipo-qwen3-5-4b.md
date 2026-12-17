# guosss/CIPO-Qwen3.5-4B

## Resumen

CIPO-Qwen3.5-4B es un checkpoint de ajuste fino del modelo Qwen3.5-4B de Qwen, publicado por el usuario guosss en Hugging Face. El ajuste aplica CIPO (Contextual Information Policy Optimization), una variante de aprendizaje por refuerzo orientada a tareas de recuperación y respuesta a preguntas, combinando una recompensa de coincidencia exacta con crédito por turno basado en cómo la evidencia recuperada afecta a la siguiente acción. El checkpoint corresponde al paso de entrenamiento 200 e incluye los componentes de visión y el procesador del modelo base.

El modelo está diseñado para flujos de búsqueda multi-turno: el modelo ejecuta llamadas a la herramienta `web_search`, recibe los pasajes recuperados y produce una respuesta corta final. Con 4.539.265.536 parámetros y pesos en safetensors (9,1 GB de repositorio), se posiciona como un modelo de tamaño medio apto para despliegue en GPU de consumo con cuantización. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B; sin cabeza MTP en este checkpoint |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de la model card usa BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen3.5-4B y se ajusta mediante CIPO (Contextual Information Policy Optimization), una variante de RL que combina una recompensa de resultado por coincidencia exacta con crédito a nivel de turno basado en el efecto de la evidencia recuperada sobre la acción siguiente. El checkpoint publicado usa la variante local acotada de CIPO. El entrenamiento se realizó durante 200 iteraciones con 191 actualizaciones del optimizador; nueve iteraciones omitieron la actualización porque la norma del gradiente no era finita. El paso 200 obtuvo el mayor macro F1 entre los checkpoints guardados evaluados sobre dev875.

El conjunto de entrenamiento contiene 80.000 preguntas procedentes de Natural Questions, TriviaQA y 2WikiMultiHopQA. El checkpoint omite la cabeza opcional de predicción multi-token (MTP) del modelo base, por lo que debe usarse decodificación autorregresiva estándar. La evaluación se realizó envolviendo el modelo en un bucle de búsqueda multi-turno con GrepSeek, el retriever `intfloat/e5-base-v2` y un índice de Wikipedia congelado; el runner ejecuta llamadas a `web_search`, realimenta los pasajes recuperados y puntúa la respuesta corta final en etiquetas `<answer>`. La validación usó decodificación voraz y un límite de 512 tokens de respuesta.

## Capacidades

- Generación de texto y respuesta a preguntas en flujos de búsqueda multi-turno con llamadas a herramientas (`web_search`).
- Razonamiento de múltiples pasos sobre evidencia recuperada, con crédito por turno durante el entrenamiento.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text, incluye componentes de visión y procesador).
- Soporte de tool calling mediante el bucle de búsqueda evaluado (hasta cinco búsquedas por pregunta y tres pasajes por búsqueda en la evaluación de test).
- Salida estructurada de respuesta corta en etiquetas `<answer>`.
- Modo de pensamiento opcional del modelo base, desactivable mediante `enable_thinking=False` en la plantilla de chat.

## Casos de uso

- Respuesta a preguntas con recuperación (RAG) en producción: el modelo está ajustado para emitir llamadas `web_search`, consumir pasajes y responder en etiquetas `<answer>`, con macro F1 de 0,555 en el conjunto de test de 3.197 preguntas.
- Asistentes de búsqueda multi-turno: su entrenamiento con crédito por turno lo hace adecuado para agentes que deciden cuándo buscar de nuevo según la evidencia obtenida, con hasta cinco búsquedas por consulta.
- Preguntas de múltiples saltos: obtiene F1 de 0,613 en HotpotQA y 0,542 en 2WikiMultiHopQA, útil en dominios que requieren encadenar hechos de varios documentos.
- Sistemas de QA sobre Wikipedia o corpus internos: al combinarse con un retriever como `intfloat/e5-base-v2`, se integra en pipelines de búsqueda con índice congelado.
- Evaluación de agentes de recuperación: sirve como referencia para comparar políticas de búsqueda y estrategias de realimentación de pasajes.
- Aplicaciones multimodales básicas: al conservar los componentes de visión del modelo base, puede procesar entradas de imagen y texto mediante `AutoModelForImageTextToText`.
- Despliegue en entornos con recursos limitados: con 4,5 mil millones de parámetros y licencia Apache 2.0, es viable en GPU de consumo con cuantización, aunque no se publican recetas de cuantización específicas.

## Benchmarks y rendimiento

Resultados de desarrollo (dev875, 125 ejemplos por benchmark, F1; macro exact match 0,486857):

| NQ | TQ | HotpotQA | 2Wiki | MuSiQue | Bamboogle | PopQA | Macro F1 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0,494638 | 0,755994 | 0,570752 | 0,583221 | 0,403864 | 0,658952 | 0,572305 | 0,577104 |

Resultados de test (test3197, 3.197 preguntas, decodificación voraz, hasta cinco búsquedas por pregunta y tres pasajes por búsqueda):

| Benchmark | Preguntas | F1 | EM |
|---|---:|---:|---:|
| Natural Questions | 512 | 0,438816 | 0,326172 |
| TriviaQA | 512 | 0,763992 | 0,662109 |
| HotpotQA | 512 | 0,612565 | 0,503906 |
| 2WikiMultiHopQA | 512 | 0,542356 | 0,482422 |
| MuSiQue | 512 | 0,363572 | 0,253906 |
| Bamboogle | 125 | 0,668000 | 0,536000 |
| PopQA | 512 | 0,497165 | 0,453125 |
| **Macro average** | **3.197** | **0,555209** | **0,459663** |

Nota del autor: el conjunto de test comparte 190 preguntas con dev875, incluidas las 125 de Bamboogle, que se conservaron para reportar el split completo.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de la model card usa BF16 en una GPU CUDA; con 4,54 mil millones de parámetros, BF16 requiere del orden de 9 GB de VRAM (sin contar caché KV ni activaciones). No se publican estimaciones para cuantizaciones concretas.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo usa `device_map={"": 0}` con soporte BF16.
- GPU de consumo: no se confirma compatibilidad específica; por tamaño, un modelo de 4,5B en BF16 no cabe en GPUs de 8 GB, pero sí en GPUs de 12-24 GB con cuantización, aunque no se ofrecen recetas.
- Opciones de despliegue: `transformers` mediante `AutoModelForImageTextToText` y `AutoProcessor` (ejemplo oficial). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Para ejecutar el bucle de búsqueda se requiere además un retriever (`intfloat/e5-base-v2`) y un runner de herramientas (GrepSeek).

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Los únicos puntos de referencia son los resultados propios del checkpoint sobre dev875 y test3197, sin modelos alternativos evaluados en el mismo entorno.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CIPO-Qwen3.5-4B | 4.539.265.536 | no disponible | Apache 2.0 | Hugging Face (24 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint omite la cabeza MTP del modelo base; debe usarse decodificación autorregresiva estándar.
- El entrenamiento y la evaluación se centran en búsqueda y QA textuales; las capacidades de visión se heredan pero no se evalúan en la model card.
- El conjunto de test comparte 190 preguntas con dev875 (incluidas todas las de Bamboogle), por lo que los resultados de test pueden estar ligeramente inflados.
- Rendimiento desigual entre benchmarks: MuSiQue obtiene F1 de 0,364 y EM de 0,254, muy por debajo de TriviaQA (F1 0,764), lo que indica debilidad en preguntas multi-salto complejas.
- Nueve iteraciones de entrenamiento se omitieron por norma de gradiente no finita, lo que puede afectar a la estabilidad del ajuste.
- El ejemplo de la model card desactiva el modo de pensamiento (`enable_thinking=False`); no se documenta el comportamiento con el modo activo.
- Riesgo de alucinación: no se reportan métricas de calibración ni tasas de error fuera de los benchmarks de QA.
- Idiomas soportados: no disponibles; los benchmarks son en inglés.
- Uso comercial permitido bajo Apache 2.0, con las obligaciones de atribución y aviso de la licencia upstream (ver LICENSE y NOTICE del repositorio).
- Para el bucle de búsqueda se necesita infraestructura adicional (retriever e5-base-v2, índice de Wikipedia y runner de herramientas), no incluida en el paquete de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/guosss/CIPO-Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Retriever utilizado en la evaluación: https://huggingface.co/intfloat/e5-base-v2
- Licencia y avisos: LICENSE y NOTICE en el repositorio de Hugging Face del modelo
