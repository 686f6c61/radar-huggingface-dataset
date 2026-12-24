# haiping/embedding

## Resumen

WeMM-Embedding-Omni-0.9B for velox es una versión reempaquetada y cuantizada de `tencent/WeMM-Embedding-Omni-0.9B`, un modelo de extracción de características (embeddings) orientado a tareas de recuperación y similitud semántica. La publica el usuario `haiping` el 23 de diciembre de 2026 y su autoría original corresponde a Tencent. El modelo base tiene aproximadamente 0,9 mil millones de parámetros, aunque no se detalla el desglose por componente.

El aporte de esta versión no es un nuevo entrenamiento, sino una conversión al contenedor `.vi` del motor de inferencia velox, mediante el comando `velox import-wemm`. Las matrices de atención y GatedDeltaNet de las capas de lenguaje se recuantizan a FP8, con activaciones FP8 en las capas feed-forward, mientras que el resto de tensores permanece en BF16.

Es relevante para desarrolladores que ya operan el ecosistema velox (versión 0.3.0 o superior) y quieren cargar un modelo de embeddings Omni de forma optimizada. La cuantización es con pérdida: los embeddings resultantes son cercanos, pero no idénticos, a los del modelo original. El repositorio ocupa 1,4 GB y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y GatedDeltaNet (segun matrices recuantizadas); base multimodal Omni no detallada |
| Parametros totales | No disponible (aproximadamente 0,9B segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixed precision: FP8 en matrices de atencion y GatedDeltaNet de capas de lenguaje y en activaciones de capas feed-forward; BF16 en el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor velox `.vi` (`wemm-embedding-omni-0.9b-fp8lang.vi`); safetensors no disponible |
| Modelo base | tencent/WeMM-Embedding-Omni-0.9B |
| Pipeline | feature-extraction |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La ficha técnica del autor no documenta la arquitectura completa del modelo original. Los únicos datos técnicos disponibles provienen del proceso de empaquetado: el modelo conserva la estructura del base `tencent/WeMM-Embedding-Omni-0.9B`, que incluye capas de lenguaje con atención y GatedDeltaNet (un bloque recurrente de tipo SSM/DeltaNet), y capas feed-forward. En esta versión, las matrices de atención y GatedDeltaNet de las capas de lenguaje se han recuantizado a FP8, y las activaciones de las capas feed-forward también operan en FP8; el resto de tensores se mantiene en BF16.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF, DPO o ajuste supervisado. Tampoco consta que esta versión haya introducido cambios en los pesos más allá de la recuantización. El autor advierte explícitamente de que la cuantización es con pérdida, por lo que los embeddings resultantes son próximos pero no idénticos a los del modelo original.

## Capacidades

- Extracción de embeddings (feature-extraction) a partir de entradas, según el pipeline declarado.
- Modelo de base multimodal Omni: la naturaleza Omni del original sugiere capacidad de procesar múltiples modalidades, aunque la model card no detalla cuáles ni cómo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): no detalladas en la ficha; el nombre del modelo base incluye "Omni".

## Casos de uso

- Búsqueda semántica en corpus de documentos: el modelo genera embeddings vectoriales que pueden indexarse en una base vectorial para recuperación por similitud. Es adecuado porque su tarea declarada es feature-extraction y el tamaño de 0,9B permite latencias bajas en GPU consumer.
- Sistemas de recomendación por similitud de contenido: usar los embeddings para comparar ítems (texto y, potencialmente, otras modalidades por la naturaleza Omni) mediante distancia coseno. La cuantización FP8 reduce el coste de memoria y de cómputo en la indexación.
- Clasificación y agrupamiento (clustering) no supervisado de documentos: extraer un embedding por documento y aplicar k-means o clasificadores ligeros aguas abajo. Adecuado por ser un modelo compacto y de ejecución rápida.
- Deduplicación y detección de contenido casi duplicado: comparar embeddings con umbral de similitud para detectar copias o reescrituras. La ligera pérdida por cuantización FP8 es aceptable en tareas de umbrales de similitud aproximada.
- Enrutamiento y filtrado previo en pipelines RAG: usar el modelo como primera etapa para recuperar candidatos en contextos con miles o millones de fragmentos, aprovechando su coste reducido frente a modelos de mayor tamaño.
- Despliegue integrado en el ecosistema velox: si la infraestructura ya usa `velox serve`, cargar el artefacto con `--wemm-artifact wemm-embedding-omni-0.9b-fp8lang.vi` (velox 0.3.0+) permite servir el modelo sin conversión manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con un modelo de ~0,9B y pesos mixtos FP8/BF16, la memoria de pesos debería rondar entre 1 y 2 GB, más el coste de activaciones y KV cache, no documentado.
- GPU recomendadas: no disponibles; el despliegue declarado es mediante el motor velox, sin lista de GPUs soportadas.
- GPU consumer: por el tamaño del repositorio (1,4 GB), es previsible que quepa en GPUs consumer modernas (p. ej. RTX 30/40), aunque no consta verificación oficial.
- Opciones de despliegue: `velox serve` (velox 0.3.0 o superior) con la opción `--wemm-artifact`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haiping/embedding (esta version) | ~0,9B (no detallado) | No disponible | Benchmark no disponible | Apache-2.0 | Hugging Face, formato `.vi` |
| tencent/WeMM-Embedding-Omni-0.9B (original) | ~0,9B | No disponible | Benchmark no disponible | Apache-2.0 | Hugging Face, pesos originales |
| Otras alternativas de embeddings | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de benchmarks ni de especificaciones detalladas de terceros para incluir aquí.

## Limitaciones y advertencias

- La cuantización FP8 es con pérdida: los embeddings no son idénticos a los del modelo original, lo que puede afectar a tareas sensibles a pequeñas diferencias de similitud.
- Riesgo de alucinación no aplicable a generación de texto; no obstante, los embeddings pueden reflejar sesgos presentes en el modelo base, no documentados.
- No se documentan idiomas soportados ni longitud de contexto.
- No se detalla la arquitectura completa ni la composición multimodal Omni; cualquier uso fuera de feature-extraction debe validarse empíricamente.
- Dependencia del motor velox (versión 0.3.0 o superior) y del formato propietario `.vi`, lo que limita la portabilidad a otros frames de inferencia no documentados.
- El autor es un usuario comunitario (haiping) y no Tencent; la trazabilidad de cambios respecto al original se limita a la nota de reempaquetado.
- Licencia Apache-2.0 del modelo original y del reempaquetado; conviene revisar `LICENSE` en el repositorio para condiciones aplicables al uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haiping/embedding
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Repositorio velox-inferer: https://github.com/Oceania2018/velox-inferer
