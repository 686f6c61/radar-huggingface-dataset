# HYU-VAIL/Qwen3-14B-DUET-Commonsense

## Resumen

Qwen3-14B-DUET-Commonsense es una versión ternaria del modelo Qwen3-14B de Alibaba, publicada por el grupo HYU-VAIL. Sus pesos se han cuantizado a valores ternarios (−1, 0, +1) y se han ajustado con el método DUET (Discrete Weight Updates for Extreme Low-Bit Training without Master Weights) sobre el conjunto Commonsense170K para resolver preguntas de sentido común en formato de opción múltiple. El resultado ocupa 6,0 GB en disco frente a los 29,5 GB de la versión bf16.

El modelo no es un chat generalista: está entrenado específicamente para seleccionar la respuesta correcta a una pregunta de sentido común. La relevancia de esta ficha radica en que documenta una técnica de entrenamiento en bits extremos (ternario) sin pesos maestros en precisión completa, lo que reduce drásticamente el coste de almacenamiento y memoria del ajuste fino.

La arquitectura subyacente es la de Qwen3-14B (transformer denso de 14 mil millones de parámetros), pero con todas las capas lineales de atención y MLP en formato ternario empaquetado, con una escala por cada 128 pesos. Los embeddings, las normalizaciones y la cabeza de salida permanecen en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B) con pesos ternarios empaquetados en capas lineales de atención y MLP |
| Parametros totales | 14 mil millones (heredados de Qwen3-14B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria (−1, 0, +1) con una escala por cada 128 pesos; embeddings, normas y cabeza de salida en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ternario empaquetado (formato propio de DUET); conversion a bf16 mediante `unpack.py` |

## Arquitectura y entrenamiento

El modelo parte de la versión ternaria CAT-Q de Qwen3-14B (IntelLabsChina) y aplica un ajuste fino con DUET sobre Commonsense170K durante una época. DUET actualiza directamente los pesos ternarios sin mantener copias maestras en precisión completa, lo que elimina la memoria adicional asociada a los pesos maestros durante el entrenamiento y reduce el coste de ajuste fino en bits extremos.

Todas las capas lineales de atención y MLP se almacenan en formato ternario empaquetado con una escala por cada 128 pesos; los embeddings, las capas de normalización y la cabeza de salida permanecen en bf16. El modelo se evalúa generando la respuesta con búsqueda por haces (4 haces, hasta 32 tokens nuevos). No se especifica la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto orientada a responder preguntas de sentido común en formato de opción múltiple.
- Selección de respuestas mediante generación con beam search (4 haces, hasta 32 tokens nuevos).
- No está diseñado como modelo de chat generalista ni para conversación abierta.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües no documentadas.

## Casos de uso

- Evaluación de técnicas de cuantización ternaria: el modelo sirve como referencia reproducible para medir el impacto de DUET frente a otros métodos de ajuste fino en bits extremos, comparando la precisión en los ocho conjuntos de sentido común reportados.
- Investigación en entrenamiento de bajo bit sin pesos maestros: permite reproducir el pipeline de DUET sobre un modelo base conocido (Qwen3-14B) y validar la viabilidad de actualizar pesos ternarios directamente.
- Clasificación de opciones en tareas de sentido común: puede integrarse en pipelines de evaluación automática donde se requiera elegir entre varias respuestas candidatas a una pregunta de conocimiento común.
- Despliegue con restricciones de almacenamiento: al ocupar 6,0 GB frente a 29,5 GB en bf16, es adecuado para entornos donde el espacio en disco o la memoria de carga son limitados y la tarea es acotada a preguntas de opción múltiple.
- Comparación de formatos de pesos: sirve para estudiar el coste de conversión entre el formato ternario empaquetado y bf16 (conversión en CPU con 30 GB de disco) y evaluar el impacto en la precisión.
- Benchmark de sentido común en investigación: útil como punto de partida para experimentos que comparen modelos ternarios con sus equivalentes en bf16 en los conjuntos BoolQ, PIQA, SIQA, HellaSwag, WinoGrande, ARC-c, ARC-e y OBQA.

## Benchmarks y rendimiento

Precisión (%) en los conjuntos de test de sentido común, con generación mediante beam search (4 haces, hasta 32 tokens nuevos):

| BoolQ | PIQA | SIQA | HellaSwag | WinoGrande | ARC-c | ARC-e | OBQA | Avg |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 70,80 | 88,03 | 82,04 | 93,36 | 88,08 | 87,20 | 94,44 | 90,80 | 86,84 |

No se han publicado resultados comparativos con modelos similares en la información disponible.

## Requisitos de hardware

- Tamaño en disco: 6,0 GB en formato ternario empaquetado; 29,5 GB en bf16 tras conversión.
- La conversión a bf16 se ejecuta en CPU y requiere 30 GB de disco libres.
- VRAM estimada para inferencia: no disponible en la información proporcionada; con pesos ternarios empaquetados y escalas en bf16, el consumo será sustancialmente menor que la versión bf16, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible.
- Opciones de despliegue: carga directa mediante el código de DUET (`duet.inference.load`); conversión a bf16 con `unpack.py` para su uso con `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-DUET-Commonsense | 14B (ternario) | No disponible | Ternario empaquetado / bf16 | Apache 2.0 | Hugging Face (HYU-VAIL) |
| Qwen3-14B (base) | 14B | No disponible | bf16 | Apache 2.0 | Hugging Face (Qwen) |
| CAT-Q (Qwen3-14B ternario) | 14B (ternario) | No disponible | Ternario | No disponible | Hugging Face (IntelLabsChina) |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para responder preguntas de sentido común en formato de opción múltiple; no es un modelo de chat generalista y su uso fuera de esa tarea no está respaldado.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-14B y ajustarse sobre Commonsense170K, puede heredar sesgos del modelo base y del dataset.
- Riesgo de alucinación no evaluado en la información disponible.
- La longitud de contexto no está documentada.
- Los idiomas soportados no están documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B y la versión CAT-Q tienen sus propias condiciones que conviene verificar.
- El formato de pesos es propietario de DUET; para usar `transformers` es necesario convertir a bf16, lo que multiplica el tamaño en disco (de 6,0 GB a 29,5 GB) y requiere 30 GB libres.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/HYU-VAIL/Qwen3-14B-DUET-Commonsense
- Paper DUET: https://arxiv.org/abs/2612.18371
- Repositorio DUET: https://github.com/HYU-VAIL/DUET
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Versión ternaria CAT-Q: https://huggingface.co/IntelLabsChina/CAT-Q
