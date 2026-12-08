# adpretko/celerity-906m-8k-ad0p4

## Resumen

Celerity 906M — 8k — ad0p4 es un checkpoint de un modelo de lenguaje de aproximadamente 906 millones de parámetros, publicado por el usuario adpretko en Hugging Face. Se trata de una conversión desde el formato nativo de Cerebras (CS) al formato de Hugging Face, generada a partir del checkpoint de origen `checkpoint_29117` y del experimento `cp_906_msl8k_norepeat`. El modelo está entrenado con una longitud de secuencia de 8k tokens y emplea una variante de atención con dropout (`ad0p4`).

La relevancia de esta revisión radica en que sustituye a una versión anterior del mismo tamaño entrenada sobre un pool HDF5 repetido y de tamaño insuficiente; esta nueva versión corresponde a un rerun corregido sin repetición sobre CommonPile. El autor indica que la conversión se realizó con coincidencia estricta de claves del checkpoint, lo que sugiere un proceso de traducción cuidadoso entre ambos formatos.

Se trata de un modelo de nicho, con muy poca tracción (42 descargas y 0 likes en el momento de la consulta) y documentación mínima: no se especifican licencia, idiomas, pipeline ni detalles de arquitectura más allá de lo citado. Requiere cargarse con código de modelado propio mediante `trust_remote_code=True`, lo que implica ejecutar código del autor y debe evaluarse con cautela en entornos de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer, inferido del contexto; no confirmado en la model card) |
| Parámetros totales | aproximadamente 906M (según el nombre del modelo) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8k tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch con código de modelado custom (`trust_remote_code=True`); repo de 3,6 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificarla como un modelo Celerity con código de modelado propio para Hugging Face. El nombre y el origen (Cerebras CS, runtime cbcore 2.6.0) apuntan a un transformer decoder-only entrenado en la infraestructura de Cerebras, pero no se confirma explícitamente el tipo de atención, la composición de capas ni si incorpora innovaciones como atención lineal o decodificación especulativa.

En cuanto al entrenamiento, se sabe que el experimento de origen es `cp_906_msl8k_norepeat`, es decir, un rerun corregido sobre CommonPile sin repetición de datos, con longitud de secuencia de 8k. La variante `ad0p4` indica attention dropout de 0,4. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El checkpoint de origen es `checkpoint_29117`, aunque no se indica a qué paso o época corresponde.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de 8k tokens.
- Entrenamiento sobre CommonPile, un corpus de datos de dominio público, lo que sugiere capacidades generales de modelado del lenguaje.
- No se documentan capacidades de razonamiento avanzado, matemáticas o código.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Investigación sobre entrenamiento en CommonPile: el modelo sirve como referencia reproducible para estudiar el efecto de entrenar sin repetición de datos frente a la versión anterior con pool HDF5 repetido, gracias a que el autor documenta el experimento de origen.
- Experimentos de conversión de formato Cerebras a Hugging Face: útil para validar pipelines de conversión con coincidencia estricta de claves y comparar el comportamiento del modelo en ambos runtimes.
- Fine-tuning académico de bajo presupuesto: con ~906M parámetros y contexto de 8k, es viable ajustarlo en una sola GPU de gama alta para tareas de clasificación o generación de dominio específico.
- Evaluación de variantes de dropout en atención: la etiqueta `ad0p4` permite comparar esta configuración frente a otras variantes del mismo modelo base en estudios controlados.
- Generación de texto en prototipos de investigación: adecuado para pruebas de concepto donde se prioriza la reproducibilidad del checkpoint sobre el rendimiento absoluto.
- Estudio de sesgos en corpus de dominio público: al entrenarse sobre CommonPile, puede emplearse para analizar qué sesgos introduce un corpus de datos libres en un modelo de este tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV para 8k tokens; en la práctica, entre 4 y 6 GB según implementación.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, alrededor de 0,5 GB, aunque no se documentan formatos de cuantización soportados.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070) debería ser suficiente en fp16; A100 o H100 no son necesarias para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: al requerir código custom con `trust_remote_code=True`, las opciones son limitadas; probablemente funcione con `transformers` y, con conversión manual, con llama.cpp u Ollama, aunque no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M — 8k — ad0p4 | ~906M | 8k | no disponible | Hugging Face (42 descargas) |
| Modelos de ~1B de propósito general (p. ej. familia Llama, Qwen, Gemma) | ~1B | variable (2k-32k) | variable | amplia, con benchmarks públicos |
| Versión anterior Celerity 906M/8K (pool HDF5 repetido) | ~906M | 8k | no disponible | historial del mismo repo |

No se dispone de datos de rendimiento del modelo que permitan una comparación cuantitativa con alternativas. La comparación se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Requiere `trust_remote_code=True`: la carga ejecuta código Python del autor, lo que supone un riesgo de seguridad y complica la auditoría en entornos corporativos.
- Documentación mínima: sin idiomas, pipeline, benchmarks ni detalles de arquitectura, es difícil evaluar su idoneidad para tareas concretas.
- Riesgo de alucinación: no cuantificado; al ser un modelo pequeño entrenado sobre corpus de dominio público, es esperable un rendimiento limitado en tareas de razonamiento factual.
- Longitud de contexto de 8k: suficiente para muchas tareas, pero inferior a modelos actuales con 32k-128k.
- Tracción muy baja (42 descargas, 0 likes): no hay comunidad ni informes independientes que validen su comportamiento.
- Posibles sesgos derivados de CommonPile: no se documenta ningún proceso de mitigación.
- La variante con attention dropout 0,4 puede afectar a la estabilidad de la generación en comparación con variantes sin dropout.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-ad0p4
- CommonPile (corpus de entrenamiento citado): no disponible en la información proporcionada
- Runtime cbcore 2.6.0: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
