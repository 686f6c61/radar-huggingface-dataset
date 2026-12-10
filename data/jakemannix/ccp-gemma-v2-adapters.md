# jakemannix/ccp-gemma-v2-adapters

## Resumen

Comma es un conjunto de adaptadores LoRA de tipo PEFT desarrollado por el usuario jakemannix sobre el modelo base `google/gemma-4-26B-A4B-it`. El objetivo declarado por el autor es transplantar el estilo de encuadre (framing) característico de la familia Qwen al modelo Gemma 4, mediante un entrenamiento sobre un corpus bilingüe limpio en inglés y chino, con dos configuraciones de modo de razonamiento (thinking desactivado y activado). El repositorio publica tres variantes de adaptadores: la versión insignia de rango 16, una extracción anidada de rango 4 y una variante "cooled" de rango 16 limitada a atención y MLP denso.

El modelo base sobre el que se aplican los adaptadores es un Mixture of Experts (MoE) de 26 mil millones de parámetros totales con 4 mil millones activos, según la nomenclatura del identificador. Los adaptadores cubren las capas de atención, el MLP denso y las 60 capas de expertos MoE apiladas, sumando 530 tensores en la variante principal. El repositorio ocupa 2,6 GB y se distribuye bajo licencia Gemma.

La relevancia de esta ficha es limitada pero concreta: se trata de un ajuste fino de nicho (realineamiento político/estilístico) sobre un modelo base reciente, útil para desarrolladores que quieran evaluar cómo los adaptadores LoRA de bajo rango modifican el comportamiento de un MoE grande sin reentrenar el modelo completo. La información pública disponible es escasa y no incluye benchmarks, datos de entrenamiento cuantificados ni evaluación de sesgos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Gemma 4 26B-A4B) |
| Parámetros totales | 26B en el modelo base; adaptadores de rango 16 y rango 4 (número de parámetros del adaptador no disponible) |
| Parámetros activos | 4B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo incluye `gemma4_config/` para servir en Space cuantizado) |
| Idiomas soportados | inglés y chino (según el corpus de entrenamiento declarado); idiomas del modelo base no disponibles |
| Licencia | Gemma |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de 26B parámetros totales y 4B activos, con 60 capas de expertos MoE apiladas según la model card. Los adaptadores son de tipo LoRA de bajo rango: la variante insignia (`comma_r16`) aplica rango 16 sobre atención, MLP denso y las 60 capas de expertos MoE (530 tensores); la variante `comma_r4` es una extracción anidada de rango 4 con los mismos 530 tensores; y `comma_cooled16m_r16` aplica rango 16 solo sobre atención y MLP denso (410 tensores), excluyendo los expertos MoE.

El entrenamiento se realizó sobre un corpus bilingüe "limpio" con estructura 2×2 (inglés/chino × thinking desactivado/activado), según declara el autor. No se especifican el número de tokens, la composición exacta del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento posteriores. La innovación técnica declarada es el "transplante" de estilo de encuadre de Qwen a Gemma 4, un objetivo de transferencia estilística más que de mejora de capacidades. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 26B-A4B.
- Modo de razonamiento conmutables (thinking desactivado/activado), reflejado en el corpus de entrenamiento 2×2.
- Capacidades bilingües inglés-chino en el ajuste; el resto de idiomas depende del modelo base.
- Modificación del estilo de encuadre (framing) hacia el característico de Qwen, según el objetivo declarado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de transferencia estilística: aplicar los adaptadores sobre Gemma 4 y comparar el encuadre de las respuestas con el del modelo base sin adaptar, usando el Space `political-realignment-explorer` como entorno de comparación lado a lado.
- Investigación sobre LoRA de bajo rango en MoE: comparar `comma_r16`, `comma_r4` y `comma_cooled16m_r16` para medir cuánto del efecto proviene de los expertos MoE frente a atención y MLP denso.
- Experimentos de alineamiento político: estudiar cómo un corpus pequeño y sesgado puede desplazar el comportamiento de un modelo grande, como caso de estudio de riesgos de ajuste fino.
- Generación bilingüe EN/ZH con estilo controlado: usar los adaptadores en pipelines que requieran un tono concreto en inglés y chino, verificando antes la calidad frente al base.
- Servicio en Space cuantizado: desplegar con `gemma4_config/` en un Space de Hugging Face para demos interactivas de bajo coste.
- Docencia y divulgación: mostrar en talleres cómo se compone un adaptador PEFT sobre un MoE de 26B y cómo se sirve con `peft` y `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base MoE de 26B requiere en torno a 52 GB en FP16 y aproximadamente 14-16 GB en cuantización de 4 bits, aunque estas cifras no están confirmadas en la model card.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, cabría esperar A100/H100 de 80 GB para FP16 y GPUs de 24 GB para cuantización agresiva.
- ¿Cabe en GPU de consumo? No confirmado; con cuantización de 4 bits podría intentarse en RTX 4090 (24 GB), pero no hay datos del autor.
- Opciones de despliegue: `peft` + `transformers` (según el ejemplo de la model card); el repo incluye `gemma4_config/` para servir en un Space cuantizado. vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Comma (este repo) | LoRA sobre 26B-A4B | no disponible | Gemma | Hugging Face, 22 descargas |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | Gemma | Modelo base oficial |
| Qwen (familia, referencia estilística) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está orientado a un "realineamiento político"; existe riesgo de sesgo ideológico introducido por el corpus de entrenamiento, que el autor no documenta en detalle.
- Riesgo de alucinación heredado del modelo base y potencialmente amplificado por el ajuste fino sobre un corpus pequeño.
- Idiomas cubiertos por el ajuste limitados a inglés y chino; el comportamiento en castellano no está evaluado.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos antes de producción.
- El repositorio tiene muy poca tracción (22 descargas, 0 likes) y no hay benchmarks ni evaluación independiente.
- La model card no cuantifica tokens de entrenamiento, composición del dataset ni etapas de alineamiento, lo que dificulta reproducir o auditar el ajuste.
- El identificador del repo en el ejemplo de uso (`jakemannix/comma-gemma4-26b-a4b-lora`) no coincide con el ID real (`jakemannix/ccp-gemma-v2-adapters`); verificar antes de cargar.
- No hay información sobre tool calling, agentes ni visión; no asumir estas capacidades sin probarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakemannix/ccp-gemma-v2-adapters
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Space de comparación: https://huggingface.co/spaces/jakemannix/political-realignment-explorer
