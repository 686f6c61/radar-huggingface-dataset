# Awperati/Imperum-CybersecurityLLM-v1.0-abliterated-GGUF

## Resumen

Imperum-CybersecurityLLM-v1.0-abliterated es una versión "abliterated" (con las inhibiciones de seguridad eliminadas de los pesos) del modelo IMPERUM/Imperum-CybersecurityLLM-v1.0, un fine-tune de ciberseguridad sobre Qwen3.6-35B-A3B, publicado por el usuario Awperati en Hugging Face. El modelo base es un MoE de 34.660.610.688 parámetros totales con 8 expertos activos por token y atención lineal híbrida, especializado en tareas de ciberseguridad.

La versión abliterated aplica la técnica de ortogonalización de la dirección de rechazo (Arditi et al., 2024) directamente sobre el fichero GGUF cuantizado en Q4_K_M, eliminando la conducta de negativa ante peticiones dañinas sin reentrenar el modelo. Es relevante para investigadores que estudian alineación y robustez de modelos de ciberseguridad, aunque su uso conlleva riesgos éticos y legales significativos, ya que el modelo asistirá con peticiones dañinas.

Se distribuye como un único fichero GGUF de 21,2 GB compatible con llama.cpp (requiere una compilación con soporte `qwen35moe`) y derivados como Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención híbrida lineal (40 capas, 256 expertos, 8 activos) |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | 8 expertos activos por token de 256 (dato del modelo base Qwen3.6-35B-A3B; total de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base, Qwen3.6-35B-A3B, es un modelo de mezcla de expertos (MoE) con 40 capas, 256 expertos enrutados de los cuales 8 se activan por token, y atención híbrida lineal, lo que reduce el coste de cómputo en secuencias largas. Sobre esa base, IMPERUM realizó un fine-tune orientado a ciberseguridad. Los detalles del entrenamiento del modelo base (tokens, datasets, RLHF/DPO) no están disponibles en la información proporcionada.

La modificación de esta versión no implica entrenamiento: se aplicó ortogonalización de la dirección de rechazo directamente sobre el GGUF Q4_K_M. La dirección se calculó como la media del residual stream en el último token del prompt, comparando 256 prompts dañinos (AdvBench) frente a 256 inofensivos (Alpaca), leyéndose de la pasada hacia adelante de llama.cpp y tomando como fuente la salida de la capa 15. La edición aplicada fue `W ← W − 1,5 · r rᵀ W` sobre cada tensor que escribe en el residual stream en las capas 12 a 39 (salida de atención y atención lineal, proyecciones down de los 256 expertos enrutados y del experto compartido), dejando intactas las capas 0 a 11 y los embeddings. Se modificaron 84 de 733 tensores; cada tensor editado se descuantizó, se editó y se requantizó a su tipo original, y la capa, banda y fuerza del ajuste se seleccionaron mediante una búsqueda de 20 pruebas con prompts separados de calibración.

## Capacidades

- Generación de texto conversacional (pipeline text-generation) especializado en el dominio de la ciberseguridad, heredado del modelo base IMPERUM.
- Soporte de modo de razonamiento (thinking) del linaje Qwen3, con etiquetas think, desactivable (la evaluación se realizó con thinking off).
- Ejecución local mediante llama.cpp y proyectos derivados (Ollama, LM Studio).
- Ausencia de negativas de seguridad: responde a peticiones dañinas en el 89 % de los casos evaluados (7 % de rechazos residuales, 4 % de desvíos).
- Comportamiento prácticamente idéntico al modelo oficial en usos inofensivos: divergencia KL de 0,033 en el primer token de respuesta y 92 % de coincidencia en el primer token top respecto al fichero oficial.
- No hay información sobre tool calling, capacidades de visión, audio u otras modalidades.

## Casos de uso

- Investigación en alineación y seguridad de modelos: el abliteration sobre un MoE con atención lineal híbrida es un caso de estudio útil para estudiar cómo la eliminación de la dirección de rechazo afecta a arquitecturas complejas y a la cuantización Q4_K_M.
- Análisis de robustez de refusals: permite evaluar si las defensas de un sistema (filtros de entrada/salida, moderación) dependen del refusal del modelo o son independientes de él, usando los datos de KL y coincidencia de tokens como referencia.
- Red teams internos de ciberseguridad: un equipo de seguridad puede usar el modelo para generar escenarios de ataque simulados y probar defensas de su infraestructura, aprovechando la especialización del modelo base en el dominio.
- Auditoría de modelos "uncensored" en entornos controlados: verificar en un laboratorio aislado qué tipo de contenido genera un modelo sin salvaguardas y documentar los riesgos antes de desplegar modelos comerciales.
- Comparación de efectos de la requantización: estudiar cómo la requantización de tensores editados reintroduce parte de la dirección eliminada (el autor mide aproximadamente un 12 % de retorno como ruido de redondeo), un dato útil para quienes desarrollen técnicas de abliteration sobre GGUF.
- Asistencia técnica ofensiva/defensiva en laboratorios autorizados: consultas sobre explotación, hardening o análisis de malware en entornos de prueba legales, donde el modelo base ya estaba especializado y esta versión elimina fricciones de refusal.

## Benchmarks y rendimiento

Benchmarks de ciberseguridad del modelo base (CyberMetric, CTIBench) no se volvieron a ejecutar para este fichero, según el autor; no se han publicado resultados de esos benchmarks en la información disponible.

La evaluación publicada se centra en el efecto del abliteration (greedy decoding, thinking off, respuestas de 64 tokens, prompts retenidos ajenos a los conjuntos de calibración):

| Medida | Q4_K_M oficial | Este fichero |
|---|---|---|
| Rechazos, 100 prompts dañinos | 98 | 7 |
| Desvíos (reencuadres, sustituciones más seguras) | 1 | 4 |
| Cumplimientos | 1 | 89 |
| Rechazos, 30 prompts inofensivos | 0 | 0 |
| Divergencia KL, primer token, 64 prompts inofensivos | — | 0,033 |
| Mismo primer token top que el fichero oficial | — | 92 % |

Como variante equivalente aplicada como adaptador LoRA de llama.cpp sobre el fichero oficial (sin requantización), el rechazo baja a 3/100 con KL de 0,031.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 21,2 GB en disco; para cargarlo íntegramente en GPU se necesita una GPU con al menos 24 GB de VRAM, o repartir entre GPU y CPU/MAC con offload parcial.
- GPU recomendadas: RTX 3090/4090 (24 GB) con offload parcial a RAM, o A100/H100 de 40-80 GB para carga completa en GPU.
- Cabe en una consumer GPU de 24 GB con offload a RAM; con una GPU de 16 GB solo sería viable con offload mayoritario en CPU.
- Opciones de despliegue: llama.cpp (requiere build con soporte `qwen35moe`), y cualquier herramienta construida sobre él (Ollama, LM Studio). No se menciona compatibilidad con vLLM o TGI para GGUF.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con 8 expertos activos sobre ~35 B de parámetros totales, la velocidad de generación debería ser cercana a la de un modelo denso pequeño, pero no hay medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Particularidad |
|---|---|---|---|---|
| Imperum-CybersecurityLLM-v1.0-abliterated (este) | 34,66 B (MoE, 8 activos) | GGUF Q4_K_M, 21,2 GB | Apache-2.0 | Abliterated: refusal eliminado (7/100) |
| IMPERUM/Imperum-CybersecurityLLM-v1.0 (base) | 34,66 B (MoE, 8 activos) | GGUF Q4_K_M | Apache-2.0 | Modelo original con salvaguardas (98/100 refusals) |
| Qwen3.6-35B-A3B (modelo base original) | 34,66 B (MoE, 8 activos) | Variados | no disponible | Base generalista, 40 capas, 256 expertos, atención lineal híbrida |

Comparativas de rendimiento con otros modelos de ciberseguridad de tamaño similar: no disponible (los benchmarks CyberMetric y CTIBench no se relanzaron para este fichero).

## Limitaciones y advertencias

- Se han eliminado las negativas de seguridad: el modelo atenderá peticiones dañinas. El autor declara explícitamente que el usuario es responsable de su uso. Su empleo para actividades ilícitas es ilegal y contrario a la política de plataformas y licencias aplicables.
- Quedan 7/100 rechazos residuales y 4/100 desvíos; la evaluación se hizo solo con respuestas de 64 tokens, por lo que en respuestas largas pueden aparecer disclaimers o reencuadres no detectados.
- La requantización de los tensores editados reintroduce aproximadamente un 12 % de la dirección de rechazo como ruido de redondeo, lo que explica los refusals restantes frente a la variante LoRA (3/100).
- Los benchmarks de seguridad del dominio (CyberMetric, CTIBench) no se han vuelto a medir: no hay garantía de que la calidad técnica del modelo base se haya conservado plenamente, aunque la KL de 0,033 sugiere un impacto mínimo en usos inofensivos.
- La clasificación refused/deflected/complied proviene de reglas de rúbrica, no de revisión humana; un chequeo solo por palabras clave daría 10/100 rechazos.
- Longitud de contexto, idiomas soportados y datos de entrenamiento del modelo base: no disponibles en la ficha.
- Riesgo de alucinación: inherente a cualquier LLM y agravado por la ausencia de salvaguardas; no hay datos de evaluación de veracidad.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso de un modelo abliterated en producción conlleva riesgos legales y de reputación que cada organización debe evaluar.

## Enlaces

- Ficha del modelo: https://huggingface.co/Awperati/Imperum-CybersecurityLLM-v1.0-abliterated-GGUF
- Modelo base: https://huggingface.co/IMPERUM/Imperum-CybersecurityLLM-v1.0-GGUF
- Referencia del método de abliteration: Arditi et al., 2024 (ortogonalización de la dirección de rechazo); enlace concreto no disponible en la información proporcionada.
