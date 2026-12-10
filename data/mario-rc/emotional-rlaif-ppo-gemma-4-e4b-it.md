# mario-rc/emotional-rlaif-ppo-gemma-4-e4b-it

## Resumen

`emotional-rlaif-ppo-gemma-4-e4b-it` es un adaptador LoRA/PEFT publicado por el usuario mario-rc sobre el modelo base `google/gemma-4-E4B-it`. El adaptador se ha entrenado con LLaMA-Factory aplicando Proximal Policy Optimization (PPO) dentro de un pipeline de RLAIF (Reinforcement Learning from AI Feedback) orientado a alinear las respuestas del modelo en el plano emocional. Es, por tanto, un artefacto de investigacion mas que un modelo completo: pesa 0,1 GB porque solo contiene los pesos del adaptador, no el modelo base.

El objetivo declarado es la generacion de dialogo con alineamiento emocional, apoyandose en el dataset `mario-rc/aif-emotional-generation`. Ese conjunto se divide en dialogos para SFT y PPO y en anotaciones de preferencias (`aif_annotations`) empleadas para alinear el modelo de recompensa. El adaptador forma parte de una familia mas amplia de adaptadores emocionales publicados por el mismo autor sobre distintos modelos base (Gemma 2, Gemma 4, GLM-4, Llama 3, Mistral, Phi-3), lo que permite comparar metodos PPO y DPO sobre una misma tarea.

La relevancia practica es acotada: con 14 descargas y sin resultados de benchmarks publicados en la model card, debe tratarse como un experimento reproducible de RLAIF aplicado a inteligencia emocional, util para quien quiera estudiar el efecto de PPO sobre respuestas conversacionales, no como un modelo listo para produccion. La licencia del adaptador es Apache 2.0, pero el uso queda condicionado por la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/PEFT sobre transformer decoder-only (Gemma 4 E4B IT) |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base se identifica como E4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 (adaptador); sujeta a la licencia del modelo base `google/gemma-4-E4B-it` |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `google/gemma-4-E4B-it`, un transformer decoder-only de la familia Gemma 4. El entrenamiento se realizo con LLaMA-Factory y la técnica de alineamiento es PPO, con una plantilla de prompt denominada `gemma4n_nothink`, lo que sugiere que el pipeline opera con el modo de razonamiento desactivado (sin etiquetas think) para centrarse en la respuesta conversacional directa. Al ser un adaptador LoRA, solo se actualiza un subconjunto de pesos de bajo rango, lo que explica el tamano reducido del repositorio.

El proceso de alineamiento consta de dos fases segun la model card: SFT y PPO sobre los dialogos de `mario-rc/aif-emotional-generation/dialogues`, y alineamiento con preferencias mediante un modelo de recompensa entrenado sobre `mario-rc/aif-emotional-generation/aif_annotations`. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, el rango ni el alpha del LoRA, ni hiperparametros de PPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con alineamiento emocional, orientado a respuestas mas empaticas y adecuadas al tono del interlocutor.
- Dialogo multi-turno heredado del modelo base Gemma 4 E4B IT.
- Razonamiento y conocimiento general en la medida en que los conserva el modelo base tras el ajuste LoRA.
- Modo sin razonamiento explicito mediante la plantilla `gemma4n_nothink`.
- Capacidades multilingues limitadas al ingles segun los metadatos del repositorio.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades de vision o audio: no documentadas.

## Casos de uso

- Investigacion sobre RLAIF: el adaptador sirve para estudiar como PPO modifica el estilo y la orientacion emocional de las respuestas de Gemma 4 E4B IT frente al modelo base sin ajustar, comparando con el adaptador DPO equivalente del mismo autor.
- Experimentos de dialogo empatico: en entornos de laboratorio se puede evaluar si el alineamiento con preferencias produce respuestas mas adecuadas en conversaciones de apoyo emocional, midiendo con anotadores humanos o modelos juez.
- Reproduccion de pipelines de alineamiento: combinado con LLaMA-Factory y el dataset `aif-emotional-generation`, permite reproducir el flujo SFT + modelo de recompensa + PPO y validar la infraestructura antes de escalar a modelos mayores.
- Comparativa PPO frente a DPO: al existir adaptadores paralelos con ambos metodos sobre los mismos modelos base, es util para analisis controlados de estabilidad, diversidad de respuesta y adherencia a preferencias.
- Prototipado de asistentes conversacionales sensibles al tono: para demos internas en ingles donde se quiera explorar la variacion de estilo emocional sin entrenar desde cero.
- Generacion de datos sinteticos de dialogo emocional: el adaptador puede producir candidatos de respuesta que luego se filtran y anotan para ampliar conjuntos de preferencias en nuevas iteraciones del pipeline.

## Benchmarks y rendimiento

La model card declara un `model-index` con la entrada `ppo-gemma-4-e4b-it` pero sin resultados (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Gemma 4 E4B IT, que debe cargarse completo junto al adaptador.
- GPU recomendadas: no disponible. Al tratarse de un adaptador sobre un modelo de la clase E4B, se requiere una GPU capaz de alojar el modelo base; no se documentan tamaños ni configuraciones concretas.
- Ajuste en GPU de consumo: no disponible. El adaptador en si ocupa 0,1 GB, pero el modelo base condiciona el requisito real de memoria.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el entrenamiento se realizo con LLaMA-Factory. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Metodo de alineamiento | Plantilla | Licencia |
|---|---|---|---|---|---|
| `emotional-rlaif-ppo-gemma-4-e4b-it` (este) | `google/gemma-4-E4B-it` | E4B | PPO | `gemma4n_nothink` | Apache 2.0 |
| `emotional-rlaif-dpo-gemma-4-e4b-it` | `google/gemma-4-E4B-it` | E4B | DPO | `gemma4n_nothink` | Apache 2.0 |
| `emotional-rlaif-ppo-gemma-4-e2b-it` | `google/gemma-4-E2B-it` | E2B | PPO | `gemma4n_nothink` | Apache 2.0 |
| `emotional-rlaif-ppo-gemma-2-9b-it` | `google/gemma-2-9b-it` | 9B | PPO | `gemma` | Apache 2.0 |

Los cuatro adaptadores pertenecen al mismo autor y comparten dataset y filosofia de alineamiento, por lo que la comparacion directa de rendimiento solo es posible mediante evaluacion propia: no hay benchmarks publicados para ninguno de ellos en la informacion disponible.

## Limitaciones y advertencias

- No hay resultados de benchmarks ni evaluaciones humanas publicadas; el rendimiento real del alineamiento emocional es desconocido.
- El adaptador solo soporta ingles segun los metadatos; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion heredado del modelo base, sin mitigaciones adicionales documentadas.
- Sesgos potenciales del dataset `aif-emotional-generation` y del modelo de recompensa utilizado para las anotaciones de preferencias; no se documenta ningun analisis de sesgos.
- El uso comercial esta permitido por la licencia Apache 2.0 del adaptador, pero queda sujeto a los terminos del modelo base `google/gemma-4-E4B-it`, que deben revisarse por separado.
- Requiere cargar el modelo base completo junto al adaptador; no es un modelo autonomo ni se distribuye en formatos cuantizados listos para usar.
- El pipeline usa la plantilla `gemma4n_nothink`; aplicar otras plantillas puede degradar la calidad de las respuestas.
- Proyecto de investigacion con muy baja adopcion (14 descargas, 0 likes); no hay evidencia de uso en produccion ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-4-e4b-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/mario-rc/aif-emotional-generation
- Repositorio del proyecto: https://github.com/Mario-RC/gemma-4-emotional-rlaif
- Adaptador DPO equivalente: https://huggingface.co/mario-rc/emotional-rlaif-dpo-gemma-4-e4b-it
- Adaptador PPO sobre Gemma 4 E2B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-4-e2b-it
- Adaptador PPO sobre Gemma 2 9B: https://huggingface.co/mario-rc/emotional-rlaif-ppo-gemma-2-9b-it
