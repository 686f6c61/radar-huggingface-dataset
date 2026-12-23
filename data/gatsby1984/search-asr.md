# Gatsby1984/Search-ASR

## Resumen

Search-ASR es un modelo de reconocimiento automático del habla (ASR) orientado a entidades, desarrollado por el usuario Gatsby1984 a partir del modelo base Qwen/Qwen3-Omni-30B-A3B-Instruct. Su propuesta es novedosa: en lugar de transcribir directamente el audio, el modelo actúa como un agente que escucha, lanza búsquedas web para verificar la ortografía de entidades inciertas o de cola larga (nombres propios, marcas, términos emergentes) y devuelve una transcripción fiel al audio. La arquitectura es un MoE multimodal (qwen3_omni_moe) con 31.719.205.488 parámetros totales según los metadatos del Hub, y está especializado en inglés y chino.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors y un tamaño de repositorio de 63,5 GB (checkpoint final en BF16, tokenizador, plantilla de chat y configuración). La relevancia actual radica en que aborda un problema clásico del ASR: la transcripción incorrecta de entidades poco frecuentes o emergentes, donde los sistemas convencionales fallan sistemáticamente. Según la model card, el modelo reduce el WER en inglés un 53,1 % y el CER en chino un 25,5 % respecto a Qwen3-Omni en un conjunto de 498 enunciados en inglés y 395 en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_omni_moe (MoE multimodal, familia Qwen3-Omni) |
| Parametros totales | 31.719.205.488 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Search-ASR se construye sobre Qwen/Qwen3-Omni-30B-A3B-Instruct, un modelo Mixture-of-Experts multimodal de la familia Qwen3-Omni. La arquitectura concreta del backbone (número de capas, dimensión de atención, mecanismo de atención) no está detallada en la información disponible. El modelo está especializado en una tarea concreta: reconocimiento del habla con verificación de entidades mediante búsqueda web y uso de herramientas (tool-use).

El entrenamiento se describe en el artículo asociado como un proceso para "entrenar agentes de voz que buscan" (Search-ASR: Training Speech Agents to Search for Entity-Aware Speech Recognition). El protocolo de evaluación del artículo utiliza `MODE=legacy_empty_rag` en servidor y cliente, RAG vacío, búsqueda web mediante Serper, 7 turnos y hasta 3 llamadas por herramienta. La model card indica que no se incluyen los datos de entrenamiento privados, los plugins de recompensa, los pipelines de síntesis ni el RAG interno. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés y chino, con especial énfasis en entidades de cola larga y términos emergentes.
- Uso de herramientas (tool calling) para lanzar consultas de búsqueda web y verificar ortografías inciertas.
- Razonamiento multi-turno: el modelo puede encadenar hasta 7 turnos y hasta 3 llamadas por herramienta según el protocolo del artículo.
- Verificación de entidades mediante evidencia recuperada, combinando pistas acústicas, contexto y resultados de búsqueda.
- Salida en texto (la model card indica explícitamente que la salida es texto; los resultados de búsqueda en vivo pueden variar o ser incorrectos).
- Capacidades multimodales heredadas del backbone Qwen3-Omni (audio), aunque la model card no detalla otras modalidades.
- No se documentan capacidades de visión, audio generativo ni modo de razonamiento (thinking) en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas con nombres propios: el modelo puede resolver la ortografía de nombres de personas, empresas o productos poco comunes consultando la web, reduciendo errores en actas y resúmenes.
- Subtitulado de contenido técnico y de actualidad: adecuado para vídeos o podcasts donde aparecen marcas, productos o términos emergentes que un ASR convencional transcribiría mal.
- Atención al cliente con verificación de entidades: en conversaciones donde el usuario menciona nombres de productos o referencias, el modelo puede confirmar la grafía correcta antes de devolver la transcripción.
- Generación de actas y documentación legal: en contextos donde la exactitud de nombres y referencias es crítica, la verificación mediante búsqueda reduce el riesgo de errores en documentos formales.
- Investigación y análisis de audio en inglés y chino: útil para investigadores que necesitan transcripciones fiables de corpus con entidades especializadas.
- Integración en pipelines de agentes de voz: el modelo soporta tool calling, por lo que puede integrarse en flujos donde un agente de voz necesita consultar fuentes externas para desambiguar términos.
- Evaluación de sistemas ASR: puede emplearse como referencia para medir la mejora en reconocimiento de entidades frente a modelos ASR convencionales.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados del artículo (no de una nueva evaluación de esta subida):

| Metrica | Resultado |
|---|---|
| Reduccion de WER en ingles vs. Qwen3-Omni | 53,1 % menor |
| Reduccion de CER en chino vs. Qwen3-Omni | 25,5 % menor |
| Tamano del conjunto de evaluacion | 498 enunciados en ingles, 395 en chino |
| Metrica de recuperacion de entidades | `entity_strict_recall` (coincidencia exacta de subcadena, sin coincidencia difusa ni semantica) |

No se han publicado resultados detallados por benchmark (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los sistemas de código cerrado comparados en el artículo se evaluaron en septiembre de 2026, según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 31.719.205.488 parámetros totales en BF16, el checkpoint ocupa aproximadamente 63,5 GB, lo que requiere al menos esa cantidad de memoria para cargar los pesos completos.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño del modelo, se necesitarían GPU de clase数据中心 (A100 80 GB, H100) para inferencia en BF16.
- Cabe en GPU de consumo: no disponible; con 31,7 mil millones de parámetros en BF16 no cabe en GPU de consumo estándar sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: la model card indica que la búsqueda web requiere un runtime de inferencia separado con soporte de herramientas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Search-ASR | 31,7 B (MoE) | no disponible | 53,1 % menor WER EN, 25,5 % menor CER ZH vs. Qwen3-Omni | Apache-2.0 | Hugging Face |
| Qwen3-Omni-30B-A3B-Instruct | ~30 B (MoE) | no disponible | Referencia base de la comparativa | Apache-2.0 (según el modelo base) | Hugging Face |
| Sistemas ASR convencionales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: la model card advierte que los resultados de búsqueda en vivo pueden variar o ser incorrectos, lo que puede afectar a la verificación de entidades.
- Limitaciones de contexto o idioma: el modelo solo soporta inglés y chino según los metadatos; no se documenta la longitud de contexto.
- Restricciones de licencia: los pesos y el código asociado son Apache-2.0, pero los componentes de terceros incluidos mantienen sus propias licencias; los benchmarks son CC BY 4.0.
- Caveat para producción: la búsqueda web requiere un runtime de inferencia separado con soporte de herramientas y una clave de Serper (con una petición de preflight facturable al arranque). No se incluyen los datos de entrenamiento privados, plugins de recompensa, pipelines de síntesis ni el RAG interno.
- El modelo es una subida de un usuario (Gatsby1984) con 0 descargas y 0 likes en el momento de la consulta; la model card aclara que los resultados reportados son los del artículo original, no una nueva evaluación de esta subida.

## Enlaces

- Hugging Face: https://huggingface.co/Gatsby1984/Search-ASR
- Código: https://github.com/QwenAudio/FunResearch/tree/main/Search-ASR
- Artículo en arXiv: https://arxiv.org/search/?searchtype=title&query=Search-ASR%3A+Training+Speech+Agents+to+Search+for+Entity-Aware+Speech+Recognition
- Despliegue: https://github.com/QwenAudio/FunResearch/tree/main/Search-ASR/examples/search_asr
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
