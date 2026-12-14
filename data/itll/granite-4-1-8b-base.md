# ITLL/granite-4.1-8b-base

## Resumen

Granite-4.1-8B-Base es un modelo de lenguaje decoder-only de 8.380.551.168 parámetros desarrollado por el Granite Team de IBM, publicado el 29 de abril de 2026 bajo licencia Apache 2.0. Forma parte de la familia Granite 4.1 de modelos base (junto con variantes de 3B y 30B densos) y está diseñado como punto de partida para tareas de generación texto-a-texto y para fine-tuning posterior en dominios especializados.

El modelo se entrena desde cero sobre aproximadamente 15 billones de tokens mediante una estrategia de cinco fases: 10 billones en la primera, 2 billones en cada una de las fases segunda y tercera, y 0,5 billones en la cuarta. En la fase final se aplica una extensión de contexto que amplía la ventana hasta 512K tokens, lo que lo sitúa en la categoría de modelos de contexto largo. Además de la generación estándar, soporta completado de código mediante Fill-in-the-Middle (FIM) con tokens especializados de prefijo y sufijo.

La relevancia de esta ficha radica en que el checkpoint alojado bajo el identificador `ITLL/granite-4.1-8b-base` es una réplica del modelo oficial de IBM, sin descargas ni interacciones registradas en el momento de la consulta, lo que conviene tener en cuenta al evaluar su procedencia y trazabilidad para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 8.380.551.168 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512K tokens (tras extensión de contexto en fase final) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only denso, sin mezcla de expertos. El modelo se entrena desde cero sobre aproximadamente 15 billones de tokens distribuidos en cinco fases: 10 billones en la fase uno, 2 billones en cada una de las fases dos y tres, y 0,5 billones en la fase cuatro. La fase final aplica una extensión de contexto que lleva la ventana hasta 512K tokens. No se detalla en la información disponible la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO; al tratarse de un modelo base, lo habitual es que no incluya alineamiento por preferencias, pero este extremo no se confirma en la model card.

Como innovación técnica destacable, el modelo incorpora tokens especializados de prefijo y sufijo para soportar Fill-in-the-Middle (FIM), lo que lo habilita para tareas de completado de código en editores y pipelines. El tamaño del repositorio (16,8 GB) es coherente con pesos en safetensors a precisión de 16 bits para 8,38 mil millones de parámetros.

## Capacidades

- Generación de texto libre en doce idiomas, incluido el español.
- Razonamiento y respuesta a preguntas de dominio general.
- Clasificación de texto y extracción de información estructurada.
- Resumen de documentos, con soporte para entradas de hasta 512K tokens.
- Completado de código mediante Fill-in-the-Middle con tokens de prefijo y sufijo.
- Generación en contexto largo, gracias a la ventana extendida de 512K tokens.
- Capacidad de servir como base para fine-tuning en dominios especializados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (modelo base sin post-entrenamiento declarado para agentes).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Resumen de documentación técnica extensa: la ventana de 512K tokens permite procesar manuales completos o expedientes largos en una sola pasada, sin necesidad de fragmentación ni de técnicas de recuperación.
- Completado de código en IDE: los tokens FIM especializados permiten integrar el modelo en asistentes de autocompletado que rellenan huecos entre prefijo y sufijo dentro de un fichero.
- Extracción de entidades y datos estructurados: útil para convertir contratos, facturas o informes en JSON o tablas, aprovechando el entrenamiento en tareas de extracción.
- Clasificación de tickets y correos: el modelo puede etiquetar grandes volúmenes de texto por categoría, idioma o urgencia, sirviendo como base para fine-tuning con datos propios de la organización.
- Punto de partida para modelos verticales: al ser un modelo base Apache 2.0, es adecuado para fine-tuning supervisado en dominios como legal, sanitario o financiero sin restricciones de licencia comercial.
- Generación aumentada por recuperación (RAG) sobre corpus largos: la ventana de contexto permite inyectar múltiples documentos recuperados y generar respuestas citando el material, reduciendo la fragmentación de contexto.
- Traducción y localización multilingüe: con doce idiomas declarados, puede emplearse como base para pipelines de traducción o para normalización de texto multilingüe antes de otras etapas.

## Benchmarks y rendimiento

Resultados publicados en la model card para la familia Granite 4.1 (modelos densos de 3B, 8B y 30B). La columna de 8B corresponde a este modelo.

| Benchmark | Métrica | 3B dense | 8B dense | 30B dense |
|---|---|---|---|---|
| MMLU | 5-shot | 66,47 | 73,60 | 78,44 |
| MMLU-Pro | 5-shot, CoT | 37,16 | 44,58 | 49,51 |
| BBH | 3-shot, CoT | 63,84 | 73,83 | 80,66 |
| AGI Eval | 3-shot | 54,32 | 61,68 | 69,20 |
| DROP | 5-shot | no disponible | no disponible | no disponible |

Los datos de DROP y de otros benchmarks que pudieran aparecer en la tabla original no están completos en la información proporcionada; no se inventan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 17 GB solo para pesos, más overhead de activaciones y caché KV; con 512K tokens de contexto la caché KV crece de forma significativa y exige GPUs de gran memoria o técnicas de atención eficiente.
- GPU recomendadas: A100 80 GB o H100 80 GB para contexto largo en precisión completa; A100 40 GB o L40S para contextos moderados.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en FP16 ajustadamente para contextos cortos, pero no para ventanas de 512K; en cuantización de 8 bits o 4 bits cabría en GPUs de 12-16 GB con contexto reducido, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (soporte nativo declarado), vLLM y TGI para serving de alto throughput, llama.cpp/Ollama para cuantizaciones GGUF (no publicadas oficialmente en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.1-8B-Base | 8,38B | 512K | 73,60 | Apache 2.0 | Hugging Face (réplica ITLL) |
| Granite-4.1-3B-Base | ~3B | 512K (según familia) | 66,47 | Apache 2.0 | Hugging Face (IBM) |
| Granite-4.1-30B-Base | ~30B | 512K (según familia) | 78,44 | Apache 2.0 | Hugging Face (IBM) |

No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia Granite 4.1.

## Limitaciones y advertencias

- Al ser un modelo base, no ha pasado por etapas declaradas de alineamiento (RLHF/DPO); puede generar contenido sesgado, tóxico o factualmente incorrecto sin filtros.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de extracción o QA conviene validar las salidas contra fuentes.
- El checkpoint consultado es una réplica publicada por el usuario ITLL, no el repositorio oficial de IBM; conviene verificar la integridad de los pesos antes de usarlo en producción.
- La ventana de 512K tokens implica un coste de memoria y latencia elevado; en la práctica muchos despliegues requerirán truncar el contexto.
- Aunque se declaran doce idiomas, el rendimiento en lenguas distintas del inglés puede ser desigual y no se publican métricas por idioma.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de la model card original de IBM para atribución y avisos.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks de seguridad.

## Enlaces

- Modelo en Hugging Face (réplica): https://huggingface.co/ITLL/granite-4.1-8b-base
- Modelo oficial de IBM: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Colección Granite 4.1: https://huggingface.co/collections/ibm-granite/granite-41-language-models
- Blog técnico: https://huggingface.co/blog/ibm-granite/granite-4-1
- Repositorio GitHub: https://github.com/ibm-granite/granite-4.1-language-models
- Documentación Granite: https://www.ibm.com/granite/docs/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado en tags: arxiv:2603.17074
