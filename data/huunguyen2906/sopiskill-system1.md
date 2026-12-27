# HuuNguyen2906/sopiskill-system1

## Resumen

SopiSkill System-1 es un punto de control de clasificación de secuencias derivado de XLM-RoBERTa-large, publicado por HuuNguyen2906 en Hugging Face. Se trata de un modelo afinado para inferencia de relación textual (NLI, *natural language inference*) con tres etiquetas: `contradiction` (0), `neutral` (1) y `entailment` (2), orientado a la evaluación de pares premisa-hipótesis en vietnamita e inglés.

El modelo parte de `vicgalle/xlm-roberta-large-xnli-anli` y combina los pesos de una fase previa de ajuste fino (denominada Phase 4V, archivo `baseclean43.safetensors`) con un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las últimas 12 capas del encoder y la cabeza de clasificación (Phase 5C, «Short-Grader»), todo fusionado en un único archivo `model.safetensors` de tipo `XLMRobertaForSequenceClassification`.

Su relevancia es acotada: es un experimento reciente (creado el 27 de diciembre de 2026) con cero descargas y cero «likes», sin licencia declarada y con documentación mínima. Resulta útil como referencia para quien necesite un clasificador NLI multilingüe ligero con longitud máxima de 384 tokens, pero no constituye un modelo listo para producción sin validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificación de secuencias |
| Parámetros totales | 559.893.507 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (`MAX_LEN = 384`) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en safetensors en fp32/fp16 según el repo, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, 2.2 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura XLM-RoBERTa-large, un encoder transformer con 24 capas y representaciones multilingües compartidas, adaptado aquí como `XLMRobertaForSequenceClassification` para clasificación de pares de texto en tres clases NLI. El punto de partida es `vicgalle/xlm-roberta-large-xnli-anli`, un modelo ya ajustado para inferencia de lenguaje natural multilingüe.

El proceso de construcción descrito en la model card consta de dos etapas: (1) unos pesos base afinados en la «Phase 4V» (`baseclean43.safetensors`) y (2) un adaptador LoRA de la «Phase 5C» con `rank=16`, `alpha=32`, aplicado sobre las últimas 12 capas del encoder y la cabeza de clasificación, que posteriormente se fusiona con los pesos base en un único archivo. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni el uso de RLHF o DPO; tampoco se detallan innovaciones técnicas adicionales más allá de la fusión LoRA. La model card incluye una verificación de integridad con SHA-256 del archivo de pesos (`9a602926765b35ec9522005e51c103ae719ac399c2b175c115603a7811956d66`) y una comprobación de las 36 proyecciones de atención fusionadas con `max_abs_diff = 5.60e-06`.

## Capacidades

- Clasificación de relaciones textuales (NLI) en tres clases: contradicción, neutral y implicación.
- Evaluación de pares premisa-hipótesis con una ventana máxima de 384 tokens.
- Soporte multilingüe limitado a vietnamita e inglés, heredado del modelo base XLM-R.
- Aplicable a tareas de verificación de afirmaciones (*fact checking*) y detección de inconsistencias entre textos.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.
- No se documenta un modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Verificación de afirmaciones en vietnamita: dado un fragmento de fuente como premisa y una afirmación como hipótesis, el modelo devuelve si la fuente implica, contradice o es neutral respecto a la afirmación, con un límite de 384 tokens por par.
- Detección de contradicciones en bases de conocimiento: útil para auditar pares de artículos o fichas y señalar inconsistencias antes de publicarlas.
- Filtrado de respuestas en pipelines de generación aumentada (RAG): comprobar si la respuesta generada está respaldada por el contexto recuperado antes de mostrarla al usuario.
- Clasificación de pares pregunta-respuesta en sistemas de evaluación educativa: determinar si una respuesta candidata implica la respuesta de referencia.
- Análisis de coherencia en resúmenes automáticos: comparar el resumen con el documento original para detectar afirmaciones no sustentadas.
- Moderación de contenido en inglés y vietnamita: etiquetar pares de mensajes como consistentes, neutrales o contradictorios en flujos de revisión.
- Etiquetado automático de datasets NLI: generar anotaciones preliminares que luego se revisan manualmente, aprovechando el tamaño moderado del modelo (menos de 600 millones de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB para los pesos (559,9 millones de parámetros × 4 bytes) más el overhead de activaciones, lo que sitúa el consumo típico entre 3 y 4 GB en función del tamaño de lote.
- En fp16: alrededor de 1,1 GB de pesos, con un consumo total aproximado de 2 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para clasificación.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` (como muestra la model card), servidores de inferencia compatibles con `AutoModelForSequenceClassification` (por ejemplo, TorchServe o TGI con soporte de clasificación); no se han publicado conversiones a GGUF ni a Ollama.
- Latencia y throughput estimados: no disponibles; para un modelo de ~560 M de parámetros y secuencias de hasta 384 tokens, el rendimiento esperado en GPU es de miles de pares por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SopiSkill System-1 (este modelo) | 559,9 M | 384 tokens | vi, en | No disponible | Hugging Face (0 descargas) |
| vicgalle/xlm-roberta-large-xnli-anli (modelo base) | ~560 M | 512 tokens (típico en XLM-R) | Multilingüe | No disponible en la información | Hugging Face |
| XLM-RoBERTa-large (original) | 559,9 M | 512 tokens | 100 idiomas | MIT (según la ficha original de Facebook) | Hugging Face |

No se dispone de datos de rendimiento comparado en la información proporcionada. La principal diferencia frente al modelo base es la especialización hacia vietnamita e inglés con la ventana reducida a 384 tokens y la fusión de un adaptador LoRA específico.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que debe considerarse uso restringido hasta que el autor aclare la licencia.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de precisión, F1 ni robustez.
- Ventana limitada a 384 tokens: no apto para documentos largos sin troceado previo.
- Idiomas restringidos a vietnamita e inglés: el rendimiento en castellano u otros idiomas es desconocido, aunque el backbone XLM-R sea multilingüe.
- Riesgo de sesgos y alucinaciones implícito en cualquier modelo NLI: puede clasificar erróneamente pares ambiguos o con negaciones complejas.
- Modelo recién publicado (27 de diciembre de 2026), sin descargas ni validación por parte de la comunidad; no se recomienda su uso en producción sin evaluación propia.
- Procedencia experimental (fases 4V y 5C, fusión LoRA): la model card no documenta el dataset de entrenamiento ni los hiperparámetros completos, lo que dificulta reproducir o auditar el ajuste.
- Riesgo de dependencia de la tokenización de XLM-R: insensible a mayúsculas y con vocabulario específico multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/HuuNguyen2906/sopiskill-system1
- Modelo base: https://huggingface.co/vicgalle/xlm-roberta-large-xnli-anli
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
