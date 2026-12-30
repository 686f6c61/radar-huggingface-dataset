# fishsure/Qwen3.5-4B-science-mixed-grpo

## Resumen

Qwen3.5-4B-science-mixed-grpo es un punto de control intermedio del proyecto Xinghe, un ajuste fino con aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario fishsure. El checkpoint corresponde al paso 509 de un entrenamiento conjunto (joint policy) que unifica dos tareas cientificas: razonamiento en preguntas de opcion multiple tipo SciKnowEval L3 y tareas interactivas de simulacion en ScienceWorld en modo facil.

El modelo no es el resultado final, sino una pieza intermedia del pipeline de fusion TIES que da lugar a Xinghe-X1-4B. Su interes para desarrolladores e investigadores radica en que permite reproducir exhaustivamente el pipeline de RL: se publican el horario de entrenamiento, las curvas de aprendizaje y las instrucciones para reconstruir el modelo final. Es un caso de estudio util sobre verificacion cientifica mediante RL y fusion de expertos en modelos de 4.500 millones de parametros.

El repositorio contiene unicamente los pesos en formato Hugging Face (safetensors) para inferencia y fusiones, sin estado del optimizador ni datos de entrenamiento. Con ~4.539 millones de pesos y licencia Apache 2.0, es directamente desplegable en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B base, multimodal image-text-to-text segun tags) |
| Parametros totales | 4.539.265.536 (~4,54 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de ~4,54 mil millones de parametros con soporte multimodal (tag image-text-to-text) y modo conversacional. Sobre esa base se aplico un ajuste fino con GRPO (Group Relative Policy Optimization): 509 actualizaciones de politica, 32 entradas por actualizacion y cuatro rollouts por entrada, ejecutadas en ocho dispositivos Ascend 910. El horario de entrenamiento incluyo 12.883 visitas a preguntas de opcion multiple de SciKnowEval L3 y 3.405 visitas a tareas de ScienceWorld en modo facil.

Una sola politica atiende ambas tareas. El checkpoint del paso 509 se utiliza como entrada en la segunda de dos fusiones TIES (densidad 0,2 y escala 1) que construyen Xinghe-X1-4B, combinando los especialistas SciKnowEval y ScienceWorld. El SHA-256 del archivo `model.safetensors` es `b927d8d7be627e44331d9a2b7918d6b2fefef146a35b5d02c003c52a67301600`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento cientifico en preguntas de opcion multiple de nivel L3 (SciKnowEval).
- Resolucion de tareas interactivas de simulacion cientifica en ScienceWorld (modo facil), requiriendo el simulador y la interfaz de tareas.
- Entrada multimodal texto-imagen segun los tags del repositorio (image-text-to-text).
- Aprendizaje por refuerzo con GRPO como tecnica de entrenamiento destacada.
- Soporte de tool calling, agentes genericos, capacidades multilingues o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de razonamiento cientifico: comparar las respuestas del modelo en preguntas de opcion multiple de SciKnowEval L3 frente al modelo base Qwen3.5-4B, para medir el efecto del RL en tareas de verificacion cientifica.
- Investigacion sobre GRPO: usar el checkpoint del paso 509 como referencia intermedia para estudiar convergencia, estabilidad y curvas de aprendizaje publicadas en el repositorio de experimentos.
- Reproduccion de la fusion TIES: emplear este checkpoint junto con los especialistas SciKnowEval y ScienceWorld para reconstruir Xinghe-X1-4B y validar el pipeline de fusion publicado.
- Agentes de simulacion cientifica: integrar el modelo con el simulador ScienceWorld para resolver tareas interactivas de laboratorio en modo facil, usando la interfaz de tareas oficial.
- Experimentos de destilacion o fusion: partir de este checkpoint como base para nuevas fusiones o ajustes sobre dominios cientificos concretos.
- Docencia y divulgacion: mostrar de forma reproducible como un modelo de 4,54B mejora en tareas acotadas mediante RL multietapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a la guia de evaluacion del repositorio de Xinghe para obtener resultados comparables, sin cifras publicadas en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos de ~9,1 GB en el repositorio (safetensors completos), la inferencia en bf16/fp16 requiere aproximadamente 9-10 GB de VRAM. La cuantizacion a 8 bits o 4 bits no esta confirmada en la informacion disponible, pero reduciria el consumo a ~4-5 GB y ~2,5-3 GB respectivamente.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM (RTX 4090, RTX 4080, A10, A100, H100). Cabe en GPU de consumo de gama alta como RTX 4090 o RTX 4080 en bf16/fp16.
- Opciones de despliegue: compatible con transformers (libreria declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no aparecen confirmados en la informacion, aunque el formato safetensors es compatible con transformadores estandar.
- Latencia y throughput: no disponibles.
- Nota: ScienceWorld requiere ademas el simulador y la interfaz de tareas, con su coste computacional adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-science-mixed-grpo (este) | ~4,54B | no disponible | sin benchmarks en esta ficha | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4,54B | no disponible | no disponible | Apache 2.0 (asumida del base) | Hugging Face |
| Xinghe-X1-4B (modelo final) | ~4,54B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (USTC-AGI) |
| Especialista SciKnowEval (fishsure) | ~4,54B | no disponible | no disponible | no disponible | Hugging Face |
| Especialista ScienceWorld (fishsure) | ~4,54B | no disponible | no disponible | no disponible | Hugging Face |

Todos los modelos comparables comparten el mismo tamano de parametros (~4,54B) y forman parte del mismo proyecto Xinghe; los datos de contexto y rendimiento no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La politica fue optimizada para dos formatos de tarea muy concretos (opcion multiple SciKnowEval L3 y ScienceWorld modo facil); fuera de esos dominios el comportamiento puede degradarse.
- El autor advierte explicitamente que las respuestas generadas pueden ser incorrectas: existe riesgo de alucinacion.
- ScienceWorld requiere el simulador y la interfaz de tareas; las interacciones no son puramente textuales.
- Es un checkpoint intermedio del paso 509, no el modelo final; para resultados finales el autor remite a Xinghe-X1-4B.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, aunque no se especifican restricciones adicionales en la informacion disponible.
- Para resultados comparables es necesario seguir el protocolo de evaluacion publicado en el repositorio de Xinghe.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fishsure/Qwen3.5-4B-science-mixed-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Proyecto Xinghe: https://xinghe-science.github.io/
- Repositorio de entrenamiento y fusion: https://github.com/AgentR1/Xinghe
- Modelo final Xinghe-X1-4B: https://huggingface.co/USTC-AGI/Xinghe-X1-4B
- Especialista SciKnowEval: https://huggingface.co/fishsure/Qwen3.5-4B-sciknoweval-expert
- Especialista ScienceWorld: https://huggingface.co/fishsure/Qwen3.5-4B-scienceworld-expert
- Simulador ScienceWorld: https://github.com/allenai/ScienceWorld
- Dataset SciKnowEval: https://huggingface.co/datasets/hicai-zju/SciKnowEval
- Guia de reproduccion: https://github.com/AgentR1/Xinghe/blob/main/docs/training.md
- Protocolo de evaluacion: https://github.com/AgentR1/Xinghe/blob/main/docs/evaluation.md
- Horario de entrenamiento: https://github.com/AgentR1/Xinghe/blob/main/scripts/prepare_joint.py
- Curvas de aprendizaje: https://github.com/AgentR1/Xinghe/tree/main/experiments/rl
