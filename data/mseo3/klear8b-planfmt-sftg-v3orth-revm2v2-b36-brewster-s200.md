# mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-brewster-s200

## Resumen

klear8b-planfmt-sftg-v3orth-revm2v2-b36-brewster-s200 es un ajuste fino supervisado (SFT) del modelo Klear-Reasoner-8B-SFT, desarrollado por el usuario mseo3 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un checkpoint intermedio (paso 200 de un entrenamiento de 1500 pasos) orientado a ensenar al modelo un formato de planificacion explicito mediante dos tokens especiales nuevos, `<|plan|>` (id 151669) y `<|/plan|>` (id 151670), que se han anadido al vocabulario y cuyas filas en `lm_head` se reinicializaron de forma ortogonal a sus representaciones textuales.

El modelo parte de una base de 8.190.735.360 parametros (8B) con arquitectura Qwen3, heredada de Klear-Reasoner-8B-SFT, un razonador de la familia Kwai-Klear. El ajuste se ejecuto sobre 4 GPU H200 con FlashAttention 3, usando un dataset privado de 27.773 filas revisadas en el que los pasos fallidos se enmascaran de la perdida, con batch global 36, learning rate 2e-5 con decaimiento coseno hasta 1e-5 y 30 pasos de warmup.

Su relevancia es acotada pero concreta: sirve como referencia para quien investigue la incorporacion de tokens estructurales de planificacion en modelos razonadores, y como punto de partida para experimentos de formato de planes en pipelines de agentes. No es un modelo de proposito general pulido ni un lanzamiento oficial; es un artefacto de investigacion con muy poca traccion (25 descargas, 0 likes en el momento de la consulta) y sin model card detallada sobre capacidades, idiomas o evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 (heredada de Klear-Reasoner-8B-SFT) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; cuantizaciones de terceros no verificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde shards FSDP) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3 en configuracion de 8B parametros, heredada del modelo base Klear-Reasoner-8B-SFT. El ajuste no modifica el backbone: se anaden dos tokens especiales al vocabulario, `<|plan|>` y `<|/plan|>`, sin atar (untied) a las representaciones de texto, y se reinicializan sus filas en la cabeza de lenguaje de forma ortogonal a los embeddings de sus piezas textuales. Esto obliga al modelo a aprender desde cero la semantica de esos tokens durante el SFT, en lugar de reutilizar representaciones preexistentes.

El entrenamiento se realizo sobre un dataset privado (mseo3/klear8b-planfmt-revmask-sft, revision 5ef1de66, subset data/rev_m2_v2) de 27.773 filas revisadas, con enmascaramiento de los pasos fallidos en la perdida. Se uso batch global 36 (elegido porque 33 no se reparte entre 4 GPU), learning rate 2e-5 con decaimiento coseno hasta 1e-5 a lo largo de 1500 pasos, warmup de 30 pasos y FlashAttention 3 sobre 4 H200. El checkpoint publicado corresponde al paso 200, por lo que el modelo esta a aproximadamente el 13% del entrenamiento previsto. Los pesos se fusionaron desde los shards FSDP a bf16, y el optimizador solo se conserva en el guardado mas reciente, podando los shards obsoletos antes de cada escritura.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del razonador Klear-Reasoner-8B-SFT, orientado a tareas de razonamiento multi-paso.
- Formato de planificacion: emite bloques delimitados por los tokens `<|plan|>` y `<|/plan|>` para estructurar planes explicitos antes de resolver una tarea.
- Codigo y matematicas: capacidad presumible por la base Qwen3 y el entrenamiento de razonamiento, aunque no hay evaluacion publicada para este checkpoint.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: plausible por el formato de plan, pero sin validacion publicada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking: no confirmado; la model card no menciona etiquetas think para este checkpoint.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre tokens estructurales: usar el modelo para estudiar como afecta la adicion de tokens de planificacion al comportamiento de un razonador de 8B, comparando el paso 200 con el modelo base.
- Generacion de planes en pipelines de agentes: el modelo puede producir bloques `<|plan|>` parseables que un orquestador externo use para descomponer tareas antes de ejecutar herramientas.
- Prototipado de asistentes con planificacion explicita: util en demos donde se quiera mostrar el plan intermedio al usuario antes de la respuesta final.
- Fine-tuning continuado: servir como punto de partida (paso 200) para quien quiera reanudar o extender el entrenamiento con su propio dataset de planes.
- Evaluacion de recetas de SFT: el checkpoint documenta hiperparametros concretos (batch 36, lr 2e-5, 1500 pasos) utiles para reproducir o comparar recetas.
- Experimentos de enmascaramiento de perdida: el dataset enmascara pasos fallidos, lo que permite estudiar el efecto de esa tecnica en la calidad del plan generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para inferencia comoda con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque no hay cuantizaciones oficiales publicadas.
- GPU recomendadas: H200 o A100 80 GB para entrenamiento o inferencia con contexto largo; RTX 4090 (24 GB) viable en bf16 con contexto limitado o en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas con 16-24 GB, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se anadan manualmente los tokens `<|plan|>` y `<|/plan|>` al tokenizer y al vocabulario del runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (paso 200) | 8,19B | no disponible | Apache 2.0 | SFT con tokens de plan; checkpoint intermedio |
| Klear-Reasoner-8B-SFT (base) | ~8B | no disponible | no disponible | Modelo base sin tokens de plan |
| Qwen3-8B | ~8B | no disponible | Apache 2.0 | Familia base de la arquitectura |
| DeepSeek-R1-Distill-Qwen-7B | ~7B | no disponible | MIT (segun publicacion original) | Razonador destilado comparable en tamano |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este checkpoint ni datos de evaluacion del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 200 de 1500, por lo que el aprendizaje del formato de plan puede ser incompleto o inestable.
- Tokens especiales nuevos: cualquier runtime debe registrar explicitamente `<|plan|>` (151669) y `<|/plan|>` (151670); de lo contrario el modelo producira tokens desconocidos o comportamientos erroneos.
- Dataset privado: no es posible auditar la composicion, los sesgos ni la calidad de los 27.773 ejemplos de entrenamiento.
- Sesgos: no documentados; al heredar de un modelo base sin model card detallada, los sesgos del preentrenamiento y del SFT original persisten.
- Riesgo de alucinacion: presente como en cualquier LLM; el formato de plan no garantiza correccion factual.
- Idiomas: no declarados; el soporte multilingue no esta verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Klear-Reasoner-8B-SFT no declara licencia en la informacion disponible, lo que conviene verificar antes de un uso en produccion.
- Traccion minima: 25 descargas y 0 likes; no hay evidencia de validacion por la comunidad.
- Sin benchmarks: no se puede afirmar superioridad frente al modelo base ni frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-brewster-s200
- Modelo base: https://huggingface.co/Kwai-Klear/Klear-Reasoner-8B-SFT
- Dataset (privado): https://huggingface.co/datasets/mseo3/klear8b-planfmt-revmask-sft
