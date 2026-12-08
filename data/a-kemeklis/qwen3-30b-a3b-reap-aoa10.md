# a-kemeklis/qwen3-30b-a3b-reap-aoa10

## Resumen

`a-kemeklis/qwen3-30b-a3b-reap-aoa10` es una colección de variantes podadas por expertos del modelo Qwen3-30B-A3B-Base de Alibaba, publicada por el usuario a-kemeklis. El objetivo no es un modelo listo para producción, sino un experimento reproducible de compresión de arquitecturas MoE: aplica la técnica REAP (Router-weighted Expert Activation Pruning, Lasby et al., 2025, Cerebras) para eliminar expertos de las 48 capas MoE del modelo base y medir hasta dónde se puede reducir manteniendo el rendimiento en un conjunto de benchmarks de sentido común (protocolo AoA<10).

El repositorio contiene seis variantes con distintos niveles de poda (25 %, 50 %, 62,5 % y 75 % de expertos eliminados) y dos controles (calibración aleatoria y poda por frecuencia de enrutamiento). Todas comparten el mismo número de parámetros activos (~3,3 B) porque el top-8 del router se mantiene, pero el total de parámetros cae desde 23,28 B (25 % podado) hasta 8,78 B (75 % podado). El modelo base Qwen3-30B-A3B usa una arquitectura MoE con 128 expertos por capa y enrutamiento top-8.

La relevancia actual es metodológica: el autor publica scripts, estadísticas de calibración y checkpoints para que cualquiera pueda reproducir el pipeline en CPU o una sola GPU. No hay resultados de evaluación finales, lo que limita su uso como referencia de rendimiento. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3MoeForCausalLM), 48 capas MoE, 128 expertos por capa, enrutamiento top-8 con softmax renormalizado |
| Parametros totales | 23,28 B (reap-aoa10-25); 16,03 B (reap-aoa10-50); 12,40 B (reap-aoa10-62); 8,78 B (reap-aoa10-75); 16,03 B (controles reap-random-50 y freq-aoa10-50) |
| Parametros activos | ~3,3 B en todas las variantes (top-8 sobre los expertos supervivientes) |
| Longitud de contexto | no disponible (heredada del base Qwen3-30B-A3B-Base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (checkpoints en bfloat16; el autor no publica variantes cuantizadas) |
| Idiomas soportados | en (según la model card; el base Qwen3 es multilingüe, pero el autor declara solo inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), checkpoints estándar Qwen3MoeForCausalLM con `reap_info.json` por variante |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Base es un transformer con mezcla de expertos: 48 capas MoE, 128 expertos por capa y enrutamiento top-8. REAP calcula, para cada experto *j* de cada capa, una puntuación S_j = media sobre los tokens de calibración de g_j(x) · ‖f_j(x)‖₂, donde g_j es el peso del router y f_j la salida del experto. En cada capa se eliminan los expertos con menor S_j, se descartan sus pesos y se borran sus filas del router; los expertos supervivientes se renumeran de 0 a K-1 en su orden original. El top-8 se mantiene, de modo que el router elige 8 entre los K expertos restantes. Atención, embeddings y normas no se tocan.

No hay fine-tuning posterior a la poda. La calibración usa 1.024 secuencias de 2.048 tokens (2,1 M tokens) empaquetadas con separadores EOS y sin padding, en bf16 sobre una H100. El conjunto `aoa10` son 8 ficheros parquet aleatorios de `nemotron-cc-hq-aoa10-2pct-ascii` (4 de `kind=actual`, 4 de `kind=synthetic/diverse_qa_pairs`), semilla 0. El control `random` usa 3 ficheros de `nemotron-cc-hq-random-3B`. Una observación relevante del autor: el uso de expertos está muy sesgado; en algunas capas un experto recibe ~1 M de los 2,1 M tokens mientras otros reciben menos de 50. Los conjuntos de expertos conservados difieren entre calibraciones (82 % de coincidencia a 50 % de poda, 74 % a 75 %), y REAP y frecuencia coinciden solo en el 65 % a 50 % y el 37 % a 75 %.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del base Qwen3-30B-A3B-Base.
- Razonamiento y conocimiento general (el base Qwen3 está entrenado para tareas de razonamiento, aunque el autor no documenta capacidades específicas de las variantes podadas).
- No hay soporte documentado de tool calling, function calling ni agentes en la model card.
- No hay modo thinking, visión ni audio documentados.
- Capacidades multilingües limitadas al inglés según la model card, aunque el tokenizador y los pesos base provienen de un modelo multilingüe.
- No se ha validado ninguna capacidad tras la poda: el autor indica explícitamente que no hay resultados de evaluación.

## Casos de uso

- Investigación sobre compresión de MoE: el repositorio sirve para reproducir el pipeline REAP completo (calibración, poda, exportación y evaluación) y comparar variantes con controles. Es el uso principal y está documentado paso a paso.
- Estudio de la relación entre parámetros totales y activos: permite medir cómo afecta reducir de 128 a 96, 64, 48 o 32 expertos por capa manteniendo el top-8, útil para decidir topologías en despliegues con restricciones de memoria.
- Comparación de criterios de poda: las variantes `reap-aoa10-50`, `reap-random-50` y `freq-aoa10-50` permiten aislar el efecto del criterio (REAP frente a frecuencia de enrutamiento) y del conjunto de calibración (AoA frente a aleatorio) con el mismo tamaño final.
- Evaluación de protocolos de calibración: el autor publica `calib_aoa10.pt`, `calib_random.pt` y `stats/*.pt` con tensores [48, 128] de estadísticas por capa y experto, reutilizables para experimentos propios de enrutamiento.
- Despliegue experimental en una sola GPU: la variante `reap-aoa10-75` (8,78 B de parámetros totales, ~3,3 B activos) es la más ligera y podría caber en GPUs de consumo con cuantización, aunque el autor no publica pesos cuantizados ni requisitos de VRAM.
- Reconstrucción determinista: `export_reap.py --local` permite regenerar cada checkpoint desde el base en pocos minutos y solo CPU, con resultado byte-idéntico a los shards subidos; útil para auditorías de reproducibilidad.
- Base para fine-tuning posterior: al ser checkpoints estándar `Qwen3MoeForCausalLM`, pueden cargarse con transformers y ajustarse, aunque no hay evidencia publicada de que el fine-tuning recupere el rendimiento perdido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de las variantes podadas en la información disponible. El autor indica que las evaluaciones se detuvieron antes de terminar. Como referencia, la model card incluye los resultados del modelo sin podar del mismo protocolo (size ladder):

| Benchmark | Modelo sin podar (referencia) |
|---|---|
| HellaSwag | 68,2 |
| PIQA | 79,9 |
| COPA | 93,8 |
| COPA-tv | 88,9 |
| CSQA-MC | 87,5 |
| CSQA-cl | 62,1 |
| SIQA | 52,9 |
| WinoGrande | 73,1 |
| Media (6) | 75,9 |

No hay datos de las variantes podadas, ni de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como orientación basada en el tamaño de los checkpoints en bf16: ~46,6 GB para la variante de 23,28 B, ~32,1 GB para 16,03 B, ~24,8 GB para 12,40 B y ~17,6 GB para 8,78 B, solo pesos.
- GPU recomendadas: el autor usó 1× H100 para recolectar estadísticas de calibración; no especifica GPU para inferencia.
- GPU de consumo: la variante de 8,78 B en bf16 (~17,6 GB) podría caber en GPUs de 24 GB como la RTX 4090, pero requeriría cuantización para mayor margen; el autor no publica pesos GGUF ni cuantizados.
- Opciones de despliegue: transformers (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reap-aoa10-75 (este repo) | 8,78 B | ~3,3 B | no disponible | Apache-2.0 | Hugging Face |
| reap-aoa10-50 (este repo) | 16,03 B | ~3,3 B | no disponible | Apache-2.0 | Hugging Face |
| Qwen3-30B-A3B-Base (base) | 30,5 B aprox. | ~3,3 B | no disponible en la información | Apache-2.0 | Hugging Face |
| freq-aoa10-50 / reap-random-50 (controles) | 16,03 B | ~3,3 B | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes ni frente a otros modelos podados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sin resultados de evaluación: el autor confirma que las evaluaciones se detuvieron antes de terminar; no hay evidencia de que las variantes podadas mantengan el rendimiento del base.
- Sin fine-tuning tras la poda: la eliminación de expertos puede degradar capacidades de forma no medida, especialmente en dominios poco representados en la calibración.
- Calibración limitada a 2,1 M tokens de un corpus concreto (Nemotron-CC HQ AoA<10 y random); los expertos conservados dependen del conjunto de calibración y podrían no ser óptimos para otros dominios.
- Idiomas: la model card declara solo inglés, aunque el base es multilingüe; el rendimiento en otros idiomas no está validado.
- Contexto: no se especifica la longitud de contexto soportada por las variantes; se hereda del base pero no está documentada.
- Sin cuantizaciones publicadas: no hay GGUF ni variantes de 4/8 bits, lo que limita el despliegue en hardware de consumo sin trabajo adicional.
- Riesgo de alucinación: no evaluado; al ser un modelo base (no instruct), no está alineado para conversación ni para seguir instrucciones.
- Uso comercial: permitido por Apache-2.0, pero sin garantías de calidad ni de rendimiento tras la poda.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/a-kemeklis/qwen3-30b-a3b-reap-aoa10
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Base
- Paper REAP (Lasby et al., 2025, Cerebras): https://arxiv.org/abs/2510.13999
- Dataset de calibración: https://huggingface.co/datasets/a-kemeklis/nemotron-cc-hq-aoa10-2pct-ascii
- Dataset de evaluación AoA<10: https://huggingface.co/datasets/a-kemeklis/aoa10-commonsense-open-model-size-ladder-evals
