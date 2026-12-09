# mradermacher/Llama_3.3_70b_L3.3-NegativeLlama_abliterated_fusion-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF estáticas del modelo `NexesMess/Llama_3.3-NegativeLlama_abliterated_fusion`, un merge de 70.553.706.560 parámetros construido sobre la arquitectura de Llama 3.3. El trabajo de cuantización lo firma mradermacher, un publicador habitual de versiones GGUF de modelos de la comunidad, y no el autor original del merge. El modelo de origen combina, mediante mergekit, una variante "abliterated" de Llama 3.3 con NegativeLlama, una técnica de edición de pesos orientada a eliminar la dirección de rechazo en el espacio de activaciones.

La relevancia práctica de este repositorio es acotada pero clara: ofrece el modelo en formatos GGUF listos para `llama.cpp` y derivados (Ollama, LM Studio, koboldcpp) en un rango de cuantizaciones que va de Q2_K (26,5 GB) a Q8_0 (75,1 GB en dos partes). Para un modelo de 70B esto es lo que permite ejecutarlo en hardware de gama alta de consumo, algo imposible con los pesos en bf16 completos. La ficha describe tanto el contenedor GGUF como el modelo subyacente.

Conviene subrayar que la model card del repositorio es puramente operativa: lista los ficheros, sus tamaños y una recomendación de uso (Q4_K_S y Q4_K_M como "fast, recommended"). No aporta información sobre datos de entrenamiento, benchmarks, licencia ni idiomas más allá de la etiqueta `en`. Todo lo que sigue distingue explícitamente entre lo que consta en la información disponible y lo que no.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.3; detalles no disponibles en la información proporcionada) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas) |
| Idiomas soportados | en (inglés), según la etiqueta del repositorio |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Tamaños de los ficheros publicados:

| Cuantización | Tamaño (GB) | Nota del autor |
|---|---|---|
| Q2_K | 26,5 | — |
| Q3_K_S | 31,0 | — |
| Q3_K_M | 34,4 | Calidad inferior |
| Q3_K_L | 37,2 | — |
| IQ4_XS | 38,4 | — |
| Q4_K_S | 40,4 | Rápida, recomendada |
| Q4_K_M | 42,6 | Rápida, recomendada |
| Q5_K_S | 48,8 | — |
| Q5_K_M | 50,0 | — |
| Q6_K | 58,0 | Muy buena calidad (dos partes) |
| Q8_0 | 75,1 | Rápida, mejor calidad (dos partes) |

## Arquitectura y entrenamiento

El modelo subyacente es un merge construido con mergekit, según las etiquetas del repositorio. La información disponible no detalla la receta del merge (qué modelos se combinaron, con qué proporciones, ni si se usó un método de fusión por capas, SLERP, TIES o similar). Tampoco consta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Al tratarse de un merge de pesos y no de un entrenamiento desde cero, es previsible que herede las características del Llama 3.3 original, pero esto es una inferencia y no un dato confirmado por la documentación.

La innovación técnica declarada es la componente "abliterated": una edición de pesos que busca suprimir la dirección de rechazo aprendida durante el alineamiento, de modo que el modelo responda sin las negativas típicas de un modelo alineado. Esta técnica se aplica habitualmente sobre las matrices de proyección de atención y MLP, aunque la información disponible no especifica qué tensores se modificaron ni con qué metodología exacta. El componente "NegativeLlama" sugiere una fusión con un modelo entrenado para producir respuestas negativas o de contraste, pero de nuevo no hay detalle técnico publicado en la información proporcionada.

El repositorio de mradermacher es solo la capa de cuantización: aplica cuantización estática estándar de `llama.cpp` (versión 2 del pipeline de cuantización, según los metadatos) sobre los pesos HF del modelo base. Existe una variante con cuantización ponderada/imatrix publicada por el mismo autor en un repositorio separado.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational`, lo que indica un uso previsto de diálogo multi-turno.
- Razonamiento y conocimiento general: heredado del modelo base de 70B, aunque no hay benchmarks que lo confirmen en la información disponible.
- Generación de código y matemáticas: capacidad esperable por el tamaño y la familia, pero no verificada con datos publicados.
- Respuestas sin rechazo: la edición abliterated busca eliminar las negativas del alineamiento, lo que cambia el comportamiento en consultas sensibles.
- Multilingüe: limitado a inglés según la etiqueta `language: en`; no consta soporte de otros idiomas.
- Tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Visión o audio: no disponible; el repositorio no declara capacidades multimodales.

## Casos de uso

- Investigación sobre alineamiento y rechazo: el modelo permite estudiar cómo se comporta una versión abliterated frente a la original en tareas de evaluación de seguridad, comparando tasas de negativa y de cumplimiento en un mismo prompt set.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narrativa que requiera explorar temas que un modelo alineado rechazaría, con revisión humana posterior obligatoria.
- Despliegue local en hardware de gama alta: con la cuantización Q4_K_M (42,6 GB) puede ejecutarse en estaciones con 48 GB de VRAM o en configuraciones CPU+GPU, lo que permite trabajar sin conexión y sin enviar datos a terceros.
- Experimentación con cuantizaciones: el rango de Q2_K a Q8_0 permite medir la degradación de calidad por cuantización en un modelo de 70B, útil para calibrar qué nivel es aceptable en un pipeline concreto.
- Red teaming y evaluación de robustez: útil como modelo "sin filtros" de referencia para probar clasificadores de contenido, guardrails o sistemas de moderación frente a respuestas no censuradas.
- Prototipado de asistentes conversacionales en inglés: para iterar sobre prompts y flujos de diálogo antes de pasar a un modelo con licencia comercial clara, dado que este repositorio no declara licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de cuantización no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica, y tampoco se aportan datos del modelo base `NexesMess/Llama_3.3-NegativeLlama_abliterated_fusion`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero más overhead de contexto y caché KV. Con Q4_K_M (42,6 GB) se necesitan en torno a 44-48 GB para contexto moderado; con Q8_0 (75,1 GB) se superan los 76 GB.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones altas (Q6_K, Q8_0); dos RTX 4090 (24 GB cada una, 48 GB en total) para Q4_K_M con contexto ajustado; RTX 3090/4090 individual no basta para ninguna cuantización de este modelo.
- GPU de consumo: no cabe en una sola GPU de consumo. Las opciones realistas son multi-GPU (2× RTX 4090 o 2× RTX 3090) o descarga parcial a RAM del sistema con `llama.cpp` (`--n-gpu-layers`), aceptando latencias mucho mayores.
- Opciones de despliegue: `llama.cpp`, Ollama, LM Studio, koboldcpp y cualquier runtime compatible con GGUF. vLLM y TGI no consumen GGUF de forma nativa; para esos motores habría que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, un 70B en Q4_K_M sobre 2× RTX 4090 suele moverse en el orden de decenas de tokens por segundo, pero no hay medición publicada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Este repositorio (Llama 3.3 70B abliterated fusion, GGUF) | 70,55B | No disponible | No disponible | GGUF (Q2_K–Q8_0) | Merge abliterated, solo inglés |
| Llama 3.3 70B Instruct (Meta) | 70,55B | 128K (según la familia Llama 3.3) | Llama 3.3 Community License | Safetensors, GGUF de terceros | Modelo alineado de referencia; rechaza contenido sensible |
| Otras variantes abliterated de Llama 3.3 70B | ~70B | Variable | Habitualmente la del modelo base | Safetensors y GGUF | Misma filosofía de eliminación de rechazo, recetas distintas |
| Qwen2.5 72B Instruct | ~72B | 128K | Apache 2.0 | Safetensors, GGUF | Alternativa con licencia permisiva y mejor soporte multilingüe declarado |

La comparación con Llama 3.3 Instruct es la más directa: mismo tamaño y misma arquitectura de partida, con la diferencia del proceso abliterated y de la fusión. Frente a Qwen2.5 72B, la diferencia clave es la licencia: Apache 2.0 frente a una licencia no declarada en este repositorio, lo que en la práctica desaconseja su uso comercial sin aclaración previa.

## Limitaciones y advertencias

- Licencia no declarada: el repositorio no especifica licencia. No debe asumirse uso comercial permitido; hay que consultar la licencia del modelo base y del Llama 3.3 original antes de cualquier despliegue en producción.
- Modelo abliterated: la eliminación de la dirección de rechazo implica que el modelo puede generar contenido dañino, ilegal o inseguro sin las negativas habituales. Requiere guardrails externos si se expone a usuarios.
- Idioma: solo inglés según la etiqueta del repositorio. El rendimiento en castellano no está garantizado ni documentado.
- Alucinación: sin benchmarks publicados no hay evidencia sobre la tasa de alucinación; un merge de pesos puede degradar la coherencia respecto al modelo original, y no hay evaluación que lo descarte.
- Calidad por cuantización: las cuantizaciones Q2_K y Q3_K_M son las más agresivas; el propio autor marca Q3_K_M como "lower quality". Para uso serio, Q4_K_M o superior.
- Ficheros partidos: Q6_K y Q8_0 vienen en dos partes que deben concatenarse antes de usarse; un error en este paso produce un GGUF corrupto.
- Sin datos de entrenamiento ni evaluación: al ser un merge comunitario sin paper ni model card técnica, la trazabilidad es mínima. No es un modelo adecuado para decisiones que exijan reproducibilidad.
- Fecha de creación y actualización: creado en abril de 2025 y actualizado en diciembre de 2026 según los metadatos, lo que sugiere posibles revisiones del repositorio; conviene fijar una revisión concreta en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama_3.3_70b_L3.3-NegativeLlama_abliterated_fusion-GGUF
- Modelo base: https://huggingface.co/NexesMess/Llama_3.3_70b_L3.3-NegativeLlama_abliterated_fusion
- Cuantizaciones imatrix/ponderadas: https://huggingface.co/mradermacher/Llama_3.3_70b_L3.3-NegativeLlama_abliterated_fusion-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Llama_3.3_70b_L3.3-NegativeLlama_abliterated_fusion-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones y FAQ de cuantizaciones de mradermacher: https://huggingface.co/mradermacher/model_requests
- mergekit (herramienta de merge citada en las etiquetas): no se ha encontrado enlace específico en la información proporcionada.
