# multimolecule/esmc-600m-step500k

## Resumen

ESMC-600M-step500k es un modelo de lenguaje de proteínas encoder-only de 600 millones de parámetros, publicado por el equipo de Biohub (Chan Zuckerberg Initiative) y reempaquetado por MultiMolecule para la librería `multimolecule`. Forma parte del estudio de escalado de ESM Cambrian (ESMC) y corresponde al checkpoint de 500.000 pasos de entrenamiento del tamaño de 600M. Se entrenó con un objetivo de modelado de lenguaje enmascarado (MLM) sobre miles de millones de secuencias de proteínas procedentes de UniRef, MGnify y JGI.

El modelo aprende representaciones de proteínas prediciendo tokens de aminoácidos enmascarados a partir del contexto de la secuencia. Es relevante porque los modelos de lenguaje de proteínas de esta familia se usan como columna vertebral para tareas de anotación funcional, predicción de estructura, diseño de variantes y búsqueda de homólogos, y este checkpoint permite reproducir la curva de escalado del estudio original. La ficha la publica MultiMolecule, no el equipo de Biohub, y la implementación está validada para producir las mismas representaciones intermedias que la implementación oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (familia ESM Cambrian / ESMC) |
| Parámetros totales | 574.974.757 (~575M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | No aplica (secuencias de proteínas, no lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (PyTorch) |
| Pipeline | fill-mask |
| Token de máscara | `<mask>` |
| Modelo base | biohub/ESMC-600M-step500k |
| Librería | multimolecule |
| Tamaño del repo | 4,6 GB |

## Arquitectura y entrenamiento

ESMC es un modelo de lenguaje de proteínas encoder-only de tipo transformer, entrenado de forma auto-supervisada con un objetivo MLM: se enmascaran tokens de aminoácidos y el modelo predice el residuo correcto a partir del contexto. Este checkpoint de 600M corresponde al paso 500.000 del estudio de escalado de ESMC, que incluye variantes de 300M, 600M y 6B, así como 14 checkpoints intermedios por pasos de entrenamiento. Los conjuntos de datos declarados son `multimolecule/uniref`, `multimolecule/mgnify` y `multimolecule/jgi`, lo que indica entrenamiento sobre miles de millones de secuencias de proteínas de bases de datos públicas.

No se dispone de información detallada sobre número exacto de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas en la información proporcionada. El modelo se distribuye como reempaquetado no oficial de la implementación de Biohub (`Biohub/esm`), y MultiMolecule confirma que las representaciones intermedias coinciden con la implementación original.

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de proteínas: predicción de residuos enmascarados (`fill-mask`) con token `<mask>`.
- Extracción de representaciones (embeddings) por residuo y por secuencia para tareas downstream.
- Anotación funcional y clasificación de proteínas mediante fine-tuning o probing sobre las representaciones.
- Predicción de propiedades de secuencia (localización, familia, variantes) mediante cabezales supervisados.
- Búsqueda de homólogos y comparación de secuencias en espacio de embeddings.
- Soporte de secuencias de distintas bases de datos (UniRef, MGnify, JGI) por el dominio de entrenamiento.
- No es un modelo de texto general: no soporta tool calling, agentes, razonamiento multi-paso ni generación de lenguaje natural.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Anotación funcional de proteínas: usar el modelo para predecir residuos enmascarados en regiones conservadas y detectar posiciones críticas para la función, aprovechando que el MLM captura dependencias de contexto de secuencia.
- Clasificación de familias proteicas: extraer embeddings por secuencia y entrenar un clasificador ligero para asignar familias o funciones a proteínas no anotadas.
- Predicción de variantes patogénicas: evaluar el impacto de mutaciones puntuales comparando la probabilidad del residuo original frente al mutado bajo el modelo.
- Búsqueda y agrupamiento de homólogos: indexar embeddings de un proteoma y recuperar secuencias similares en espacio vectorial, útil cuando la similitud de secuencia directa es baja.
- Diseño de secuencias y filtrado de candidatos: puntuar secuencias generadas por otros métodos y descartar las que el modelo considera improbables.
- Análisis de proteínas virales: el modelo se ha evaluado en ejemplos de Zaire ebolavirus, SARS-CoV y papilomavirus, por lo que es adecuado para estudios de proteínas virales.
- Reproducción del estudio de escalado: usar este checkpoint de 500k pasos junto con los demás checkpoints para analizar cómo evolucionan las representaciones con el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye ejemplos cualitativos de `fill-mask` (por ejemplo, predicción de residuos en la proteína prión, interleucina 10, insulina o CDKN2A) con puntuaciones de probabilidad, pero no tablas comparativas de benchmarks estandarizados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~2,3 GB solo para pesos (575M parámetros); en fp16/bf16, ~1,15 GB.
- Con cuantización a 8 bits o 4 bits, el modelo podría ejecutarse en GPUs consumer de 8 GB o menos, aunque la cuantización no está documentada para esta librería.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precisión reducida; A100/H100 no son necesarias para este tamaño.
- Cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: la librería `multimolecule` con PyTorch es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| multimolecule/esmc-600m-step500k | ~575M | No disponible | AGPL-3.0 | Hugging Face (MultiMolecule) |
| multimolecule/esmc-300m | ~300M | No disponible | AGPL-3.0 | Hugging Face (MultiMolecule) |
| multimolecule/esmc-6b | ~6B | No disponible | AGPL-3.0 | Hugging Face (MultiMolecule) |
| multimolecule/esmc-600m | ~600M | No disponible | AGPL-3.0 | Hugging Face (MultiMolecule) |

La diferencia principal entre este checkpoint y `multimolecule/esmc-600m` es el número de pasos de entrenamiento: el modelo de 600M de la familia principal y los checkpoints de 300M y 600M a 1.500.000 pasos tienen pesos distintos. El resto de comparativas de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft y de publicación de código fuente modificado; puede ser restrictiva para uso comercial propietario.
- Modelo reempaquetado no oficial: la model card la escribe MultiMolecule, no el equipo de Biohub; conviene validar el comportamiento frente a la implementación oficial.
- Riesgo de alucinación en el sentido de predicciones de residuos plausibles pero incorrectas: el modelo asigna probabilidades, no certezas, y puede favorecer aminoácidos comunes.
- No es un modelo de texto: no debe usarse para generación de lenguaje natural ni tareas de NLP convencionales.
- Longitud de contexto no documentada: no se conoce el máximo de residuos procesables de forma fiable.
- Sin datos de benchmarks publicados en la información disponible, por lo que no se puede comparar su rendimiento cuantitativo con alternativas.
- Sesgos: al entrenarse sobre bases de datos públicas de proteínas, puede estar sesgado hacia organismos y familias sobrerrepresentadas en UniRef, MGnify y JGI.
- El checkpoint de 500k pasos es intermedio en el estudio de escalado; puede no ser el más adecuado para producción frente a los checkpoints finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimolecule/esmc-600m-step500k
- Modelo base: https://huggingface.co/biohub/ESMC-600M-step500k
- Variante 6B: https://huggingface.co/multimolecule/esmc-6b
- Variante 600M: https://huggingface.co/multimolecule/esmc-600m
- Variante 300M: https://huggingface.co/multimolecule/esmc-300m
- Checkpoint 6B step250k: https://huggingface.co/multimolecule/esmc-6b-step250k
- Checkpoint 6B step500k: https://huggingface.co/multimolecule/esmc-6b-step500k
- Checkpoint 6B step750k: https://huggingface.co/multimolecule/esmc-6b-step750k
- Checkpoint 6B step1000k: https://huggingface.co/multimolecule/esmc-6b-step1000k
- Repositorio oficial de ESMC: https://github.com/Biohub/esm
- Paper: https://doi.org/10.64898/2026.06.03.729735
