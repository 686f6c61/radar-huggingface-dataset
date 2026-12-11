# furinaz/DSAA3051-Assignment3-Final

## Resumen

`furinaz/DSAA3051-Assignment3-Final` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario furinaz, construido sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. Se trata, por tanto, de un artefacto de ajuste fino ligero y no de un modelo completo: los pesos distribuidos son los del adaptador PEFT, que debe cargarse junto al modelo base de Meta para poder realizar inferencias. El nombre del repositorio sugiere que se trata de un trabajo academico (asignatura DSAA3051, "Assignment 3") y no de un modelo destinado a produccion.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: la model card es la plantilla generica de Hugging Face sin rellenar, con la mayoria de campos marcados como "[More Information Needed]". No se documentan datos de entrenamiento, hiperparametros, evaluacion, licencia ni idiomas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que es coherente con un adaptador LoRA de rango bajo sobre un modelo de 7 mil millones de parametros.

El modelo hereda la arquitectura y las capacidades del Llama 2 7B Chat original (transformer decoder-only, contexto de 4096 tokens, licencia Llama 2 Community License), pero cualquier afirmacion sobre el comportamiento especifico del adaptador (dominio de especializacion, calidad, sesgos inducidos) no puede verificarse con la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 2 7B Chat) + adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada del modelo base Llama 2) |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; el modelo base admite fp16, bf16, int8 e int4 (GGUF/AWQ/GPTQ via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base Llama 2 esta entrenado principalmente en ingles) |
| Licencia | no disponible en el repositorio; el modelo base se rige por Llama 2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se apoya en Llama 2 7B Chat, un transformer decoder-only con 32 capas, atencion multi-cabeza con RoPE, normalizacion RMSNorm y activacion SwiGLU, entrenado por Meta sobre 2 billones de tokens y posteriormente alineado mediante RLHF (rechazo de muestras y PPO). Sobre esa base, este repositorio anade un adaptador LoRA de bajo rango que modifica un subconjunto de matrices de pesos sin alterar el modelo original.

No hay informacion publica sobre el dataset de ajuste, el rango del adaptador, el alpha, la tasa de aprendizaje ni el numero de pasos. La unica referencia tecnica concreta es la version de PEFT utilizada (0.17.1) y la etiqueta `arxiv:1910.09700`, que corresponde al articulo de Lacoste et al. sobre estimacion de emisiones de carbono y no a un paper del modelo. No se documenta ninguna innovacion arquitectonica propia.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en ingles (capacidad del modelo base).
- Generacion de codigo y matematicas a nivel de Llama 2 7B (limitada en comparacion con modelos mas recientes).
- Soporte de tool calling: no documentado; Llama 2 Chat no incluye un formato nativo de function calling.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no documentadas; el modelo base esta orientado al ingles.
- Modo thinking, vision o audio: no disponible.
- Cualquier capacidad especifica anadida por el ajuste fino: no disponible.

## Casos de uso

- Prototipado academico y experimentacion con PEFT: el adaptador sirve para reproducir ejercicios de ajuste fino con LoRA sobre Llama 2, cargandolo con `PeftModel.from_pretrained` sobre el modelo base.
- Evaluacion comparativa de adaptadores: util para medir como un ajuste LoRA concreto altera el comportamiento del modelo base en una tarea acotada, siempre que se conozca el dataset de entrenamiento (no documentado).
- Demostraciones de carga de adaptadores en pipelines de Hugging Face `transformers`: ejemplo minimo de integracion de PEFT con `text-generation`.
- Fine-tuning incremental sobre el mismo dominio: el adaptador puede servir como punto de partida para nuevos ajustes si se confirma su proposito.
- Investigacion sobre sesgos y alucinacion en adaptadores de bajo rango: comparar salidas del modelo base frente al adaptador para estudiar el efecto del ajuste.
- Docencia sobre despliegue de modelos: ilustra el flujo completo de publicacion de un adaptador LoRA en el Hub, con sus limitaciones de documentacion.

En ningun caso se recomienda su uso en produccion sin una evaluacion previa y sin conocer el dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en si ocupa muy poco (repo de 0.0 GB); el modelo base Llama 2 7B requiere aproximadamente 14 GB en fp16, 7-8 GB en int8 y 4-5 GB en int4.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con lote pequeno; RTX 4070 Ti / 4080 (12-16 GB) para int8.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superior usando cuantizacion int4 (por ejemplo, via llama.cpp o GPTQ/AWQ).
- Opciones de despliegue: `transformers` + `peft` (carga directa del adaptador), vLLM (requiere fusionar el adaptador o usar soporte LoRA), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI (soporte de adaptadores LoRA).
- Latencia y throughput: no disponibles para este adaptador; para Llama 2 7B en A100 se suele observar del orden de decenas de tokens por segundo en fp16, pero no hay mediciones publicadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| furinaz/DSAA3051-Assignment3-Final | 7B (base) + LoRA | 4096 | no disponible | Hugging Face, 0 descargas | Adaptador academico sin documentacion |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4096 | Llama 2 Community License | Hugging Face, ampliamente usado | Modelo base oficial, documentado y evaluado |
| Mistral-7B-Instruct-v0.2 | 7B | 32768 | Apache 2.0 | Hugging Face | Contexto mayor y licencia permisiva |
| Zephyr-7B-beta | 7B | 32768 | MIT | Hugging Face | Ajuste DPO sobre Mistral, buen rendimiento en instrucciones |

La comparacion es orientativa: el adaptador de furinaz no publica metricas, por lo que no puede situarse con rigor frente a estas alternativas.

## Limitaciones y advertencias

- Model card sin rellenar: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide auditar el modelo.
- Licencia no declarada en el repositorio; el uso comercial queda sujeto a la Llama 2 Community License del modelo base y a posibles restricciones adicionales no documentadas.
- Riesgo de alucinacion y sesgos heredados de Llama 2 7B Chat, potencialmente amplificados o modificados por el ajuste fino sin control conocido.
- Idiomas: no documentados; el modelo base esta orientado al ingles, con soporte limitado de castellano.
- Contexto de 4096 tokens, inferior al de alternativas actuales (32k en Mistral/Zephyr).
- Sin soporte documentado de tool calling ni de agentes.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion por la comunidad.
- No apto para produccion sin una evaluacion exhaustiva previa y sin confirmar el proposito real del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/furinaz/DSAA3051-Assignment3-Final
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Referencia citada en los tags (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
