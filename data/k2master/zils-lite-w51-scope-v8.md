# k2master/zils-lite-w51-scope-v8

## Resumen

Zils Lite w51 scope v8 es un ajuste fino (fine-tune) de decisión semanal del modelo Zils Lite 2026-w51, publicado por el usuario k2master en Hugging Face. El modelo está orientado a tareas de enrutamiento de peticiones, cobertura de evidencia y recuperación de información, según indica su model card. Su nombre ("weekly-soup") sugiere que se trata de un modelo resultado de la combinación de pesos o adaptadores de la semana 51 de 2026.

El repositorio contiene 852.985.920 parámetros en pesos safetensors con un tamaño de 1,7 GB, lo que corresponde a un modelo de aproximadamente 0,85 mil millones de parámetros en precisión de 16 bits. La licencia es Apache 2.0, lo que permite uso comercial con atribución. No se dispone de información sobre arquitectura, longitud de contexto ni idiomas soportados más allá de los metadatos del Hub.

Se trata de un modelo experimental de autor individual, sin descargas ni likes en el momento de la consulta, pensado para continuar el entrenamiento de una versión previa con ejemplos de decisión de intención (scope decisions) y reproducción de ejemplos del adaptador anterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp16/bf16 por el tamano de 1,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base (Zils Lite 2026-w51). Por el número de parámetros (≈0,85B) y el tamaño del repositorio (1,7 GB), se trata de un transformer de tamaño pequeño, pero no se confirma tipo de atención, número de capas ni dimensiones.

El entrenamiento se describe como una continuación del ajuste fino del adaptador anterior. Según la model card, el entrenamiento previo utilizó las particiones públicas de entrenamiento de OpenAI GSM8K (MIT), NVIDIA When2Call (CC BY 4.0), PolyAI Banking77 (CC BY 4.0), Google PAWS-Wiki y ejemplos semánticos originales. Esta continuación utiliza decisiones de alcance de intención (intent scope decisions) de la partición de entrenamiento de CLINC150 (Larson et al., CC BY 3.0) y Banking77 train, junto con reproducción (replay) del checkpoint anterior. La model card indica explícitamente que se excluyeron los conjuntos de test oficiales y los casos de benchmarks públicos, lo que sugiere una intención de evitar contaminación en la evaluación.

No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Decisión de alcance de intención (intent scope decisions): clasificación o enrutamiento de peticiones hacia distintas intenciones.
- Enrutamiento de peticiones (request routing): selección de destino o herramienta adecuada para una consulta.
- Cobertura de evidencia y recuperación de información: tareas de retrieval y evaluación de si la evidencia disponible cubre la consulta.
- Ajuste sobre dominios de atención al cliente y banca (Banking77) y comandos de voz/domótica (CLINC150).
- Capacidad multilingüe: no disponible.
- Tool calling / function calling: no disponible explícitamente, aunque el enrutamiento de peticiones se aproxima a esta función.
- Modo de razonamiento (thinking): no disponible.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Enrutamiento de consultas en un asistente virtual: el modelo puede clasificar la intención de una petición entrante y decidir a qué flujo, agente o herramienta derivarla, gracias a su entrenamiento con CLINC150 y Banking77.
- Clasificación de intenciones en banca: dada una frase de un cliente, asignar la categoría correcta entre las 77 intenciones de Banking77, útil para triaje previo a un chatbot o a un sistema de tickets.
- Filtrado de alcance (scope gating) en pipelines RAG: decidir si una consulta está dentro del alcance del sistema antes de invocar la recuperación, evitando llamadas innecesarias al retriever.
- Evaluación de cobertura de evidencia: comprobar si los documentos recuperados cubren la pregunta del usuario antes de generar una respuesta, reduciendo alucinaciones en sistemas de preguntas y respuestas.
- Replay y destilación de adaptadores: como checkpoint intermedio en un ciclo de ajuste continuo semanal, sirviendo de base para el siguiente adaptador en una cadena de fine-tunes.
- Prototipado de agentes multi-paso: usar el modelo como router ligero (≈0,85B) dentro de un sistema de agentes donde se necesita baja latencia para decidir el siguiente paso antes de invocar un modelo mayor.
- Investigación sobre contaminación de benchmarks: al excluir explícitamente los test splits oficiales, puede servir como referencia en estudios sobre protocolos de entrenamiento limpios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en fp16/bf16 (852,99M parámetros × 2 bytes), alrededor de 0,9 GB en cuantización de 8 bits y 0,5 GB en 4 bits, más overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB. En profesional, A100, H100 o L4 son sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en CPU con llama.cpp.
- Opciones de despliegue: al estar en safetensors, es compatible con transformers, vLLM y TGI tras conversión; para CPU o GPU de baja VRAM, convertir a GGUF y usar llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; por el tamaño (≈0,85B) se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información suficiente sobre el modelo base Zils Lite 2026-w51 ni sobre benchmarks para establecer una comparativa fiable con alternativas. Como referencia de categoría (modelos de ~0,5-1B parámetros para clasificación/enrutamiento), se podrían considerar modelos como Qwen2.5-0.5B o SmolLM2-360M, pero no hay datos que permitan comparar rendimiento con este modelo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils Lite w51 scope v8 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-0.5B | ≈0,5B | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-360M | ≈0,36B | 8K | Apache 2.0 | Hugging Face |

La comparación de rendimiento no está disponible por ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Modelo experimental de autor individual, sin descargas ni validación comunitaria en el momento de la consulta; no hay evidencia pública de calidad en producción.
- No se documentan sesgos conocidos, pero el entrenamiento con datos de atención al cliente (Banking77, CLINC150) puede introducir sesgos de dominio y de idioma (los datasets son mayoritariamente en inglés).
- Riesgo de alucinación: no evaluado; al ser un modelo pequeño y especializado en decisiones de alcance, no debe usarse para generación abierta sin validación.
- Limitaciones de contexto e idioma: no disponibles; la ausencia de datos sobre longitud de contexto impide garantizar uso con entradas largas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones de copyleft, pero los datos de entrenamiento tienen licencias propias (MIT, CC BY 4.0, CC BY 3.0) que conviene revisar si se redistribuye el modelo.
- La model card advierte de que se excluyeron los test splits oficiales, pero no hay informe de evaluación independiente que lo verifique.
- Al ser un "weekly-soup" con replay de un adaptador anterior, el comportamiento puede ser inestable entre versiones semanales; conviene fijar la revisión exacta del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/k2master/zils-lite-w51-scope-v8
- OpenAI GSM8K: https://github.com/openai/grade-school-math
- NVIDIA When2Call: https://huggingface.co/datasets/nvidia/When2Call
- PolyAI Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Google PAWS-Wiki: https://github.com/google-research-datasets/paws
- CLINC150 (Larson et al.): no se proporciona URL en la información disponible.
