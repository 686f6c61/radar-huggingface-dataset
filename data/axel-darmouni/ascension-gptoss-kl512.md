# axel-darmouni/ascension-gptoss-kl512

## Resumen

Ascension es un adaptador LoRA de rango 16 entrenado sobre el modelo base `openai/gpt-oss-20b` para imitar la política de decisión de un agente concreto ("AlphaDefect Ironclad EMA v24782") en el videojuego Slay the Spire 2 v0.114.0. Lo desarrolla el usuario axel-darmouni en el contexto de la "White Circle Halo Competition", con el objetivo de que el modelo base reproduzca, dado un estado de juego, la misma distribución sobre acciones legales que el profesor original. El adaptador se publica como pesos PEFT (safetensors) y no está pensado para uso general, sino para decisiones cortas y restringidas al personaje Ironclad.

El entrenamiento es deliberadamente pequeño: 512 decisiones de entrenamiento, una época, 64 actualizaciones del optimizador, learning rate 0.0001 y semilla 42, con el modelo base congelado. La evaluación se realizó sobre 256 decisiones de desarrollo extraídas de ocho partidas, midiendo coincidencia con el profesor: el base acertó 73 veces y el adaptador 113. Es, por tanto, un artefacto de investigación sobre imitación de políticas en entornos de acciones discretas, no un modelo conversacional.

La relevancia es acotada: sirve como ejemplo reproducible de cómo un LoRA de bajo coste puede desplazar la distribución de salida de un LLM hacia un dominio muy específico (identificadores de acciones legales) sin tocar los pesos base. No obstante, su utilidad fuera de ese dominio no está evaluada y la propia model card lo advierte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `openai/gpt-oss-20b`; rango 16, base congelado |
| Parametros totales | No disponible (el adaptador es un LoRA de rango 16; el base tiene ~20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre `openai/gpt-oss-20b`, con el modelo base congelado y cargado mediante PEFT sin fusionar. El entrenamiento empleó una GPU Hyperbolic H200, 512 decisiones de entrenamiento del dataset `axel-darmouni/ascension-transfer-512`, una época, 64 actualizaciones del optimizador, learning rate 0.0001 y semilla 42. El profesor objetivo es la política "AlphaDefect Ironclad EMA v24782" en Slay the Spire 2 v0.114.0, y la tarea es imitar su distribución sobre identificadores de acciones legales.

No se documenta composición del dataset más allá del número de decisiones, ni si hubo RLHF/DPO, ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El evaluador restringe las respuestas a identificadores de acción legales, de modo que el adaptador opera en un espacio de salida muy acotado.

## Capacidades

- Imitación de política de decisión: dado un estado de Slay the Spire 2, genera un identificador de acción legal alineado con la distribución del profesor Ironclad.
- Salida restringida: el evaluador limita las respuestas a IDs de acciones legales, por lo que el adaptador está calibrado para ese espacio cerrado.
- Decisiones cortas y acotadas: diseñado para decisiones breves y restringidas del personaje Ironclad.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento explícito.
- Chat general y otros personajes del juego no han sido evaluados.

## Casos de uso

- Investigación en imitación de políticas: usar el adaptador como referencia reproducible para estudiar cómo un LoRA de rango 16 desplaza la distribución de salida de un LLM hacia un profesor concreto, con métricas de coincidencia sobre un panel de desarrollo.
- Evaluación de destilación de comportamiento: comparar la coincidencia base vs. adaptador (73 vs. 113 sobre 256 decisiones) para analizar el efecto del ajuste fino en dominios de acciones discretas.
- Agente de juego para Ironclad en Slay the Spire 2: integrar el adaptador en un bucle que construya el prompt de estado y filtre la salida a IDs de acción legales, aprovechando que el evaluador ya restringe el espacio de respuestas.
- Reproducción de experimentos: reentrenar o auditar el pipeline con los mismos hiperparámetros (rango 16, lr 0.0001, semilla 42, 64 pasos) para validar la metodología sobre el dataset `ascension-transfer-512`.
- Benchmark de adaptadores PEFT: usar el par base/adaptador como caso de prueba en herramientas de carga PEFT sin fusión, verificando la revisión fijada del base.
- Docencia sobre ajuste fino eficiente: ilustrar con un caso real y pequeño (512 decisiones, una H200) el flujo completo de datos, entrenamiento y evaluación de un LoRA.

## Benchmarks y rendimiento

| Metrica | Base | Adaptador |
|---|---|---|
| Coincidencia con el profesor (256 decisiones de desarrollo, 8 partidas) | 73 | 113 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte que el panel mide imitación y no proporciona estimación de tasa de victoria en el juego.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del base `openai/gpt-oss-20b` y de la cuantización elegida, no especificada.
- GPU recomendadas: el entrenamiento usó una Hyperbolic H200; para inferencia no se documentan recomendaciones.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: PEFT sobre el base fijado en la revisión `6cee5e81ee83917806bbde320786a8fb61efebee`, sin fusionar. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ascension (este adaptador) | LoRA r16 sobre gpt-oss-20b | No disponible | 113/256 coincidencias con el profesor | Apache 2.0 | Hugging Face (0 descargas) |
| openai/gpt-oss-20b (base) | ~20B | No disponible | 73/256 coincidencias con el profesor | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA sobre gpt-oss-20b | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre alternativas comparables en la misma categoría (adaptadores de imitación de política para Slay the Spire 2) en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo decisiones cortas y acotadas del personaje Ironclad; el chat general y otros personajes no han sido evaluados.
- Métrica de imitación, no de rendimiento: el panel de 256 decisiones mide coincidencia con el profesor y no estima tasa de victoria en el juego.
- Dataset pequeño: 512 decisiones de entrenamiento y 64 actualizaciones del optimizador; riesgo de sobreajuste al panel y baja generalización fuera de las ocho partidas de desarrollo.
- Dependencia de la revisión del base: debe usarse la revisión fijada `6cee5e81ee83917806bbde320786a8fb61efebee` y cargarse con PEFT sin fusionar; otras revisiones pueden alterar el comportamiento.
- Sin datos de sesgos, alucinación, idiomas ni cuantización: no disponibles en la model card.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el uso del base `openai/gpt-oss-20b` se rige por su propia licencia, no detallada aquí.
- Repositorio sin descargas ni likes y de tamaño 0.0 GB reportado; verificar la integridad de los pesos antes de usarlo en producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/axel-darmouni/ascension-gptoss-kl512
- Modelo base: https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee
- Dataset de entrenamiento: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-512
