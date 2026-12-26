# mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF

## Resumen

Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF es la recopilación de cuantizaciones GGUF, publicada por mradermacher, del modelo base hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated. El modelo base es un transformer denso de aproximadamente 23.572 millones de parámetros, derivado de un modelo de 24B etiquetado como "heretic" y "abliterated", es decir, con las capas de rechazo parcialmente eliminadas mediante técnicas de abliteración y ajuste con conjuntos de datos semánticos de comportamiento dañino e inofensivo.

La relevancia de esta publicación reside en su formato: al estar distribuido en GGUF con un abanico de cuantizaciones que va de Q2_K (9,0 GB) a Q8_0 (25,2 GB), permite ejecutar un modelo de escala 24B en hardware de consumo mediante llama.cpp, Ollama o soluciones similares, sin necesidad de GPUs de centro de datos. El repositorio acumula 6617 descargas y se actualizó el 26 de diciembre de 2026.

El autor original de la cuantización es mradermacher, que mantiene además una variante con cuantizaciones ponderadas/imatrix en un repositorio separado. El modelo está orientado a inglés, se publica bajo licencia Apache 2.0 y su uso previsto es conversacional, aunque no se documentan detalles de arquitectura, contexto ni entrenamiento más allá de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (deducible del tamaño y de la naturaleza del modelo base; no detallada en la informacion disponible) |
| Parametros totales | 23.572.444.160 (aprox. 23,57B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, x-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones derivadas del modelo base en formato transformers) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base: la model card del repositorio GGUF es una plantilla estándar de mradermacher que únicamente indica que se trata de cuantizaciones estáticas del modelo hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated. Por el recuento de parámetros (23,57B) y la librería declarada (transformers), se trata con alta probabilidad de un transformer denso de escala 24B, pero no se confirman número de capas, dimensión oculta, cabezas de atención ni mecanismos de atención alternativos.

Los metadatos del modelo base sí revelan parte del proceso de ajuste: figura como "heretic" y "abliterated", y los datasets asociados incluyen mlabonne/harmful_behaviors, mlabonne/harmless_alpaca, heretic-org/Semantic-Harmless y heretic-org/Semantic-Harmful. Estos conjuntos apuntan a un procedimiento de abliteración (eliminación de la dirección de rechazo en los pesos) combinado con ajuste sobre pares semánticos de respuestas dañinas e inofensivas, típico del ecosistema "heretic". No se documentan el número de tokens de entrenamiento, la composición del dataset base, ni si hubo RLHF o DPO. Tampoco se describe la existencia de decodificación especulativa ni otras innovaciones técnicas.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base de 24B.
- Razonamiento y generación de código: capacidades esperables en un modelo de esta escala, aunque no están documentadas explícitamente en la información disponible.
- Comportamiento "abliterated": el ajuste con los datasets harmful/harmless implicaría una menor tendencia a rechazar peticiones, si bien no se cuantifica este efecto.
- Soporte de chat multi-turno: el modelo está etiquetado como conversacional y compatible con endpoints.
- Idiomas: únicamente inglés declarado.
- Tool calling / function calling: no disponible en la información.
- Capacidades de agente o razonamiento multi-paso: no disponible en la información.
- Visión o audio: no disponible; no se declara ninguna modalidad adicional.

## Casos de uso

- Experimentación con modelos "abliterated" en entornos de investigación: el modelo permite estudiar el efecto de la abliteración sobre la tasa de rechazo y la calidad de respuesta, gracias a que dispone de cuantizaciones desde Q2_K hasta Q8_0 para comparar con el modelo original sin modificar.
- Ejecución local en estación de trabajo con GPU de consumo: con Q4_K_M (14,4 GB) puede cargarse en una GPU de 24 GB, lo que permite prototipar un modelo de 24B conversacional sin depender de APIs externas.
- Evaluación comparativa de cuantizaciones: las 12 variantes GGUF permiten medir el impacto de la cuantización en perplejidad y calidad de salida sobre el mismo modelo base, útil para decidir el compromiso tamaño/calidad en despliegues propios.
- Servir como backend conversacional en aplicaciones de línea de comandos o asistentes locales mediante llama.cpp u Ollama, aprovechando el formato GGUF y la etiqueta endpoints_compatible.
- Fine-tuning y destilación de investigación: el modelo en versión Q8_0 o x-f16 puede servir como profesor o base para experimentos de ajuste en inglés, aunque la licencia Apache 2.0 facilita la redistribución de derivados.
- Pruebas de robustez y seguridad de red teaming: al proceder de un proceso de abliteración documentado con datasets dañinos/inofensivos, es un candidato natural para estudiar comportamientos problemáticos en modelos abiertos y diseñar mitigaciones, siempre en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (GGUF, sin contar overhead del runtime): Q2_K ~9,0 GB; Q3_K_S ~10,5 GB; Q3_K_M ~11,6 GB; Q3_K_L ~12,5 GB; IQ4_XS ~13,0 GB; Q4_K_S ~13,6 GB; Q4_K_M ~14,4 GB; Q5_K_S ~16,4 GB; Q5_K_M ~16,9 GB; Q6_K ~19,4 GB; Q8_0 ~25,2 GB. Añadir entre 1 y 3 GB adicionales de VRAM para contexto KV y buffers.
- GPU recomendadas: para Q8_0, GPU de 32 GB o superior (A100 40 GB, H100). Para Q6_K, GPU de 24 GB (RTX 4090, RTX 3090, A5000). Para Q4_K_M, GPU de 16-24 GB.
- GPU de consumo: cabe en RTX 4090/3090 (24 GB) hasta Q6_K; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) en Q4_K_S/Q4_K_M con contexto moderado; en GPUs de 12 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp y Ollama (formato GGUF nativo), LM Studio, text-generation-webui, koboldcpp; para el modelo base en transformers, vLLM o TGI si se dispone de hardware adecuado (no verificados con este modelo concreto).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Renderimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maginum-Cydoms-24B-Heretic-BERT-Abliterated (GGUF) | 23,57B | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF, 6617 descargas) |
| Mistral Small 24B (referencia de escala) | 24B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Gemma 2 27B (referencia de escala) | 27B | no disponible en esta ficha | no disponible en esta ficha | Gemma Terms of Use | Hugging Face, Ollama |

La comparativa se limita a modelos de escala equivalente (24-27B); los datos de contexto, rendimiento y benchmarks de las alternativas no se han extraído de la información proporcionada y deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminación de mecanismos de rechazo implica un mayor riesgo de generar contenido dañino, sesgado o inapropiado; debe desplegarse con filtros y supervisión en producción.
- Riesgo de alucinación no evaluado: no se han publicado benchmarks ni evaluaciones de fidelidad.
- Idioma: únicamente inglés declarado; el rendimiento en castellano no está garantizado y probablemente será inferior.
- Longitud de contexto desconocida: no se especifica la ventana máxima, lo que impide planificar usos con entradas largas.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero conviene verificar la compatibilidad con la licencia y condiciones del modelo upstream (de origen no documentado en la model card).
- Metadatos incompletos: pipeline declarado como "no disponible", sin detalles de arquitectura, datos de entrenamiento ni benchmarks; no es un modelo recomendable para producción sin evaluaciones propias.
- Tamaño del repositorio: 161,4 GB, lo que implica requesitos de almacenamiento y descarga considerables si se van a usar varias cuantizaciones.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF
- Modelo base: https://huggingface.co/hf92739/Maginum-Cydoms-24B-Heretic-BERT-Abliterated
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Maginum-Cydoms-24B-Heretic-BERT-Abliterated-i1-GGUF
- Página de resumen del repositorio de cuantizaciones: https://hf.tst.eu/model#Maginum-Cydoms-24B-Heretic-BERT-Abliterated-GGUF
- Guía de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de modelo de mradermacher: https://huggingface.co/mradermacher/model_requests
- Datasets: https://huggingface.co/datasets/mlabonne/harmful_behaviors, https://huggingface.co/datasets/mlabonne/harmless_alpaca, https://huggingface.co/datasets/heretic-org/Semantic-Harmless, https://huggingface.co/datasets/heretic-org/Semantic-Harmful
