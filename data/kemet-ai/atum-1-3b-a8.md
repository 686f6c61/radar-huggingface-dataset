# kemet-ai/atum-1-3b-a8

## Resumen

Atum 1 (3B A8) es un modelo de lenguaje de 3.085.938.688 parametros desarrollado por Kemet AI como asistente conversacional para la aplicacion Semi AI. Se construye mediante un ajuste fino con LoRA sobre Qwen 2.5 3B Instruct, con 767 ejemplos curados, y los pesos resultantes se han fusionado con la base y se publican en formato safetensors. El objetivo declarado es ofrecer respuestas cortas y directas, con honestidad explicita cuando el modelo no puede verificar algo, en ingles y arabe saudita cotidiano.

El modelo es relevante por su enfoque de producto: en lugar de perseguir capacidades generalistas, se orienta a un asistente pequeno y desplegable en hardware modesto, con un dataset y un script de entrenamiento reproducibles incluidos en el repositorio. Su arquitectura subyacente es la de Qwen 2.5 3B Instruct (familia Qwen2), por lo que hereda las caracteristicas tecnicas de esa base.

La informacion publica disponible es limitada: el repositorio no declara licencia, idiomas formalmente etiquetados ni resultados de evaluacion, y las descargas y likes son cero en el momento de la consulta. Esta ficha se limita a lo que puede inferirse de los metadatos y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (base Qwen 2.5 3B Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen 2.5 3B Instruct) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no declaradas) |
| Idiomas soportados | Ingles y arabe saudita cotidiano (segun la model card); no hay etiquetas de idioma en los metadatos |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen 2.5 3B Instruct, un transformer denso de la familia Qwen2 con 3.085.938.688 parametros. Sobre esa base se aplico un ajuste fino con LoRA utilizando 767 ejemplos curados, y posteriormente se fusionaron los adaptadores con los pesos base para publicar un unico checkpoint en safetensors. El repositorio incluye `dataset.jsonl` y `train.py`, lo que permite reproducir el proceso de entrenamiento.

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). El enfasis del autor esta en el comportamiento deseado del asistente (respuestas breves, reconocimiento de limites) mas que en mejoras arquitectonicas.

## Capacidades

- Generacion de texto conversacional en ingles y arabe saudita cotidiano.
- Respuestas cortas y directas, orientadas a un asistente de aplicacion.
- Comportamiento declarado de honestidad: indica cuando no puede verificar algo.
- Razonamiento y codigo: capacidades heredadas de Qwen 2.5 3B Instruct, no verificadas ni documentadas para este ajuste.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas segun la model card a ingles y arabe saudita; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional integrado en la aplicacion Semi AI: el modelo esta entrenado especificamente para este producto, con respuestas breves y un tono adecuado al usuario final.
- Atencion al cliente en arabe saudita: puede gestionar interacciones cotidianas en dialecto saudita, un nicho poco cubierto por modelos generalistas.
- Despliegue en hardware modesto: con 3.085 millones de parametros y pesos safetensors, es viable en GPU de consumo para prototipos y aplicaciones de bajo trafico.
- Filtro de honestidad en respuestas: util en escenarios donde el asistente debe admitir incertidumbre en lugar de inventar, gracias al comportamiento entrenado explicitamente.
- Base para ajustes especificos: al incluir `train.py` y `dataset.jsonl`, sirve como punto de partida reproducible para experimentos de LoRA en dominios concretos.
- Evaluacion de ajuste fino de bajo coste: con solo 767 ejemplos, es un caso de estudio para medir el impacto de datasets pequenos y curados en modelos de 3B.
- Prototipado de asistentes bilingues ingles-arabe: permite validar flujos de producto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6-7 GB para los pesos (3.085 millones de parametros) mas overhead de activaciones y contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB; en 4 bits: alrededor de 2-2,5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas en cuantizacion, o 8 GB o mas en precision completa.
- Opciones de despliegue: al ser Qwen2 en safetensors, es compatible con vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama y transformers; no se documentan configuraciones especificas del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atum 1 (3B A8) | 3.085.938.688 | No disponible | No disponible | Hugging Face (kemet-ai/atum-1-3b-a8) |
| Qwen 2.5 3B Instruct | 3.085.938.688 | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (familia Qwen) |
| Llama 3.2 3B Instruct | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (familia Llama) |

Atum 1 se diferencia de su base Qwen 2.5 3B Instruct por el ajuste LoRA orientado a un asistente breve y bilingue ingles-arabe saudita. Frente a alternativas de 3B como Llama 3.2 3B Instruct, el nicho de idioma y el comportamiento de honestidad son sus rasgos distintivos, aunque no hay datos publicados que permitan comparar rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con 767 ejemplos curados, el modelo puede reflejar sesgos del dataset y del dominio de la aplicacion.
- Riesgo de alucinacion: el autor declara que el modelo debe ser honesto sobre lo que no puede verificar, pero no hay evaluaciones que cuantifiquen la tasa de alucinacion.
- Limitaciones de contexto o idioma: el soporte se limita a ingles y arabe saudita cotidiano; no se declaran otros idiomas y la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia no esta disponible en los metadatos, por lo que no puede confirmarse el uso comercial; debe consultarse con el autor antes de produccion.
- Caveats para produccion: descargas y likes nulos, ausencia de benchmarks y de documentacion de cuantizaciones; se recomienda evaluar el modelo en el caso de uso concreto antes de desplegarlo.
- El ajuste con un dataset pequeno (767 ejemplos) puede provocar sobreajuste al estilo de la aplicacion Semi AI y degradar capacidades generales de la base.

## Enlaces

- Hugging Face: https://huggingface.co/kemet-ai/atum-1-3b-a8
- Repositorio del modelo (incluye `dataset.jsonl` y `train.py`): https://huggingface.co/kemet-ai/atum-1-3b-a8/tree/main
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
