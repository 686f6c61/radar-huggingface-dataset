# glouriousgautam/lilm2-260m-reader-v1

## Resumen

LiLM2-260M-Reader v1 es un modelo de lenguaje compacto de 263,75 millones de parámetros desarrollado por el usuario glouriousgautam, diseñado como un "lector" especializado en extracción de evidencia sobre documentos largos. Se trata de una variante hermana de LiLM2-260M-Agent, orientada a lectura grounded y sin sesgo hacia JSON de herramientas, con foco en extracción de información, resolución de conflictos versionados (`initial` frente a `latest`), abstención ante evidencia ausente y copia literal de fragmentos.

El modelo emplea una arquitectura híbrida sin convoluciones (`LLLGLLLLGLLLLGLL`), con 3 capas globales de 4 cabezas KV y 13 capas locales de 16 cabezas KV, y un contexto nativo de 32K tokens mediante RoPE escalado por consulta con `c=0.10`. Fue preentrenado con 60B tokens en inglés a 4K de contexto y posteriormente sometido a un pipeline de mid-training de contexto largo y SFT especializado en tareas de lectura.

Su relevancia radica en que demuestra que un modelo de apenas 260M de parámetros puede alcanzar un rendimiento sólido en tareas de lectura de documentos largos (hasta 32K tokens) con métricas de conflicto, abstención y parada del 100% en shards no vistos, lo que lo hace interesante para despliegues con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido sin convoluciones (`LLLGLLLLGLLLLGLL`): 3 capas globales (4 cabezas KV) + 13 capas locales (16 cabezas KV) |
| Parametros totales | 263,75M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K nativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 1,1 GB; se menciona `read.py` como script de inferencia standalone) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con 16 capas organizadas en el patrón `LLLGLLLLGLLLLGLL`, donde las capas `G` son globales (con 4 cabezas KV) y las `L` son locales (con 16 cabezas KV). No emplea capas Conv1d. El contexto largo se logra mediante RoPE escalado por consulta con factor `c=0.10`, alcanzando 32K tokens nativos.

El entrenamiento se dividió en tres fases. La primera, `PT-60B-001`, consistió en preentrenamiento con 60B tokens en inglés a 4K de contexto. La segunda, un mid-training de contexto largo con varias iteraciones (`MT-ROPE-CORRECTED-001`, `MT-LONGBIND-500M-001`, `MT-BIND-MASKED-001`, `MT-BIND-SCALE-001`, `MT-BIND-REAL-001`), logró `32/32` en la tarea zero-shot `swap` sobre `LILM2-BIND-LONG-001` con una deriva de NLL natural de `+0.000` a 4K y `+0.009` a 32K frente al modelo base. La tercera fase fue un SFT especializado de lector (`SFT-ARM3-READER-001` y `SFT-R1-READER-V2`) durante aproximadamente 1,9 épocas sobre `smol-smoltalk` y `oasst1` filtrados por calidad, más 3.600 episodios de extracción, conflicto, abstención y copia literal sobre documentos reales de 4K a 32K, con un 25% de replay natural a 4K.

## Capacidades

- Extracción de información y evidencia sobre documentos largos de hasta 32K tokens.
- Resolución de conflictos versionados: distingue entre valores `initial` y `latest` dentro de un mismo documento.
- Abstención ante evidencia ausente: el modelo puede indicar que no encuentra la información solicitada.
- Copia literal de fragmentos (`verbatim copy`) del documento fuente.
- Lectura de prosa y generación de texto general en inglés.
- Generación de código básico y respuestas a preguntas abiertas (con penalización de repetición recomendada).
- No está entrenado para function calling ni tool calling (esa capacidad corresponde a LiLM2-260M-Agent).
- No soporta modo de razonamiento explícito con etiquetas think.
- Sin capacidades multimodales (visión, audio) ni multilingües más allá del inglés.

## Casos de uso

- Extracción de campos en contratos y pólizas: el modelo puede localizar el valor vigente de una cláusula o campo (por ejemplo, "último valor revisado de K-104") en documentos de hasta 32K tokens, resolviendo si debe reportar el valor inicial o el último revisado.
- Auditoría de informes técnicos versionados: dado un informe con múltiples revisiones, el modelo identifica la versión más reciente de cada métrica y señala discrepancias entre versiones.
- Preguntas y respuestas sobre documentación extensa: integrado en un pipeline de lectura, responde preguntas concretas sobre manuales, especificaciones o informes largos sin necesidad de fragmentar el documento.
- Detección de evidencia ausente en cumplimiento normativo: cuando una consulta no tiene respaldo en el documento, el modelo se abstiene en lugar de inventar, lo que reduce falsos positivos en revisiones de compliance.
- Copia literal para citas y trazabilidad: extrae fragmentos textuales exactos del documento para incluirlos como citas verificables en resúmenes o informes.
- Despliegue en entornos con recursos muy limitados: con 263,75M de parámetros, el modelo puede ejecutarse en CPU o en GPUs de gama baja para tareas de lectura documental en local, sin depender de APIs externas.
- Filtrado y enriquecimiento de corpus: procesa documentos largos en pipelines de preprocesado para extraer entidades, valores y conflictos antes de indexarlos en un sistema de búsqueda.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la evaluación del autor sobre shards no vistos (`train-004` y `train-005`), no a benchmarks estándar como MMLU o HumanEval.

| Metrica | 4096 tokens | 16384 tokens | 32768 tokens |
|---|---|---|---|
| Total de episodios | 8 | 8 | 8 |
| Stop rate | 1,0 | 1,0 | 1,0 |
| Extract | no disponible | 1,0 | 1,0 |
| Conflict | 1,0 | 1,0 | 1,0 |
| Abstain | 1,0 | no disponible | 1,0 |
| Copy | 1,0 | 0,0 | 0,0 |

| Metrica de NLL natural | Valor |
|---|---|
| Documentos evaluados | 4 |
| NLL corto | 2,00856 |
| NLL largo | 1,92502 |
| Delta | -0,08354 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 263,75M de parámetros, en FP16 ocuparía aproximadamente 0,53 GB de pesos, y en cuantización de 8 bits alrededor de 0,26 GB, aunque no se confirman formatos de cuantización soportados.
- GPU recomendadas: no disponibles en la documentación; por tamaño, el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, por el tamaño del modelo (263,75M de parámetros), aunque no se especifican requisitos oficiales.
- Opciones de despliegue: el autor proporciona un script standalone `read.py` que no requiere Hugging Face ni Google Drive. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio autor menciona LiLM2-260M-Agent como modelo hermano orientado a tool calling y razonamiento multi-hop latente, frente al enfoque de lectura grounded de Reader v1. No se dispone de comparativas con otros modelos de tamaño similar (por ejemplo, de la familia 200M-300M) en la información disponible.

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| LiLM2-260M-Reader v1 | 263,75M | 32K | Lectura grounded, extracción, abstención | No disponible |
| LiLM2-260M-Agent | No disponible | No disponible | Tool calling, razonamiento multi-hop | No disponible |
| Otros modelos ~260M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Capacidad limitada de 260M parámetros: en prosa abierta y código tiende a bucles de repetición en decodificación greedy; el autor recomienda `repetition_penalty=1.15`.
- No está ajustado para function calling ni tool calling; para esas tareas debe usarse LiLM2-260M-Agent.
- Solo inglés: no soporta otros idiomas.
- Es una release de investigación/preview; el autor recomienda verificar siempre las salidas de alto riesgo contra el documento fuente.
- Riesgo de alucinación en respuestas abiertas: los ejemplos de la model card muestran respuestas incorrectas en preguntas de cultura general (por ejemplo, explicación errónea de las mareas), lo que confirma que el modelo está optimizado para lectura grounded y no para conocimiento general.
- La métrica de copia literal cae a 0,0 en 16K y 32K en la evaluación del autor, lo que indica que la copia verbatim no es fiable en contextos largos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sesgos conocidos: no disponibles en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/glouriousgautam/lilm2-260m-reader-v1
- Dataset de SFT mencionado: `glouriousgautam/lilm2-sft-dual-public-v2` (commit `47e13e5c03ae2218b743f3007068375ad8e334ad`)
