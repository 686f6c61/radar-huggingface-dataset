# kimono998/halo-clembench-s60_l30_a10-ckpt400

## Resumen

halo-clembench-s60_l30_a10-ckpt400 es un ajuste fino (fine-tuning) del modelo abierto openai/gpt-oss-20b, desarrollado por el usuario kimono998 para la competicion White Circle Halo, en la pista `ft-gpt-oss`. El modelo parte de la arquitectura original de gpt-oss-20b (un transformer de mezcla de expertos con 20.914.757.184 parametros totales) y se ha especializado mediante LoRA en partidas multirronda del benchmark clembench, un conjunto de juegos conversacionales que evaluan la capacidad de un modelo para seguir reglas, mantener estado a lo largo de varios turnos y cooperar con un interlocutor.

La relevancia de esta ficha es acotada: se trata de un checkpoint intermedio (el numero 400 de una ejecucion de entrenamiento) publicado con fines de competicion, sin model card extensa, sin licencia declarada y sin resultados de evaluacion publicados. No obstante, resulta util como ejemplo de adaptacion de un modelo base abierto a una tarea conversacional concreta y como referencia para quien quiera reproducir el flujo de entrenamiento con LoRA sobre gpt-oss-20b.

El modelo conserva el tokenizador y la plantilla de chat del modelo base, pero con una particularidad importante: la plantilla incluida escribe un canal de analisis vacio antes de cada respuesta, de modo que el modelo responde sin razonamiento explicito. El repositorio ocupa 41,9 GB en formato safetensors y esta pensado para cargarse con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivada de openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible (el modelo base gpt-oss-20b activa una fraccion de sus expertos por token; el dato exacto no se indica en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bf16; no se documentan variantes GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, LoRA fusionado en los pesos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base openai/gpt-oss-20b, un transformer con capas de mezcla de expertos (MoE) y 20.914.757.184 parametros totales. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 en las capas de atencion y en los expertos, y posteriormente se fusionaron los adaptadores en los pesos en precision bf16. El resultado es un unico conjunto de pesos safetensors que se carga con `AutoModelForCausalLM.from_pretrained` sin necesidad de cargar adaptadores por separado.

El entrenamiento se realizo sobre la configuracion `s60_l30_a10` del dataset kimono998/halo-clembench-sft, orientado a partidas multirronda de clembench. El checkpoint publicado es el numero 400 de la ejecucion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es la plantilla de chat incluida, que fuerza un canal de analisis vacio antes de cada respuesta: el modelo queda configurado para contestar directamente, sin emitir etiquetas think ni razonamiento visible.

## Capacidades

- Generacion de texto conversacional multirronda, especializada en partidas de clembench.
- Seguimiento de reglas y estado a lo largo de varios turnos de conversacion.
- Respuesta directa sin razonamiento explicito, gracias a la plantilla de chat que escribe un canal de analisis vacio.
- Capacidades heredadas del modelo base gpt-oss-20b: generacion de texto general, codigo y matematicas (no verificadas en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multietapa: no disponible; la plantilla de chat desactiva el razonamiento visible.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Evaluacion de modelos conversacionales en clembench: el modelo sirve como referencia de un ajuste fino especifico para esta tarea y permite comparar el efecto del entrenamiento con LoRA frente al base gpt-oss-20b en partidas multirronda.
- Investigacion sobre seguimiento de reglas: util para estudiar como un modelo de 20.000 millones de parametros mantiene restricciones y estado a lo largo de turnos, al estar entrenado explicitamente en ese escenario.
- Reproduccion de pipelines de ajuste fino: el repositorio documenta la configuracion LoRA (r=32 en atencion y expertos, fusionada en bf16), lo que facilita replicar el flujo sobre gpt-oss-20b.
- Experimentos de plantillas de chat: la plantilla con canal de analisis vacio permite comparar el comportamiento con y sin razonamiento explicito en tareas conversacionales.
- Generacion de dialogos controlados en entornos de simulacion: el modelo puede integrarse en entornos de juego por turnos donde se requiere una respuesta corta y directa.
- Base para futuros ajustes: al ser un checkpoint intermedio, puede servir como punto de partida para continuar el entrenamiento o para experimentar con otras configuraciones del dataset halo-clembench-sft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 42 GB solo para los pesos, mas memoria para el contexto y las activaciones; en la practica se recomienda al menos 48 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 21 GB; en 4 bits, alrededor de 11-12 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 de 80 GB, H100, o varias GPU consumer con suficiente VRAM agregada.
- Cabe en GPU consumer: en bf16 no cabe en una RTX 4090 (24 GB); en cuantizacion de 4 bits podria caber, pero no se documentan variantes GGUF ni cuantizadas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained`; no se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-clembench-s60_l30_a10-ckpt400 | 20.914.757.184 | no disponible | no disponible | Hugging Face (repo publico) |
| openai/gpt-oss-20b (modelo base) | 20.914.757.184 | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros ajustes de la competicion White Circle Halo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado para este checkpoint ni de modelos alternativos de la misma competicion en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (numero 400) de una ejecucion de competicion; no se presenta como un modelo final ni validado para produccion.
- No se declara licencia, lo que impide confirmar si el uso comercial esta permitido.
- No se declaran idiomas soportados; el comportamiento multilingue es incierto.
- La plantilla de chat desactiva el razonamiento explicito, lo que puede degradar el rendimiento en tareas que requieren cadenas de pensamiento.
- No hay resultados de benchmarks publicados, por lo que no se puede verificar su calidad frente al modelo base.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles; al derivar de gpt-oss-20b, podria heredar los sesgos del modelo base, pero no se detallan.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion proporcionada.
- El repositorio ocupa 41,9 GB, lo que exige infraestructura con suficiente almacenamiento y memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimono998/halo-clembench-sft
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/kimono998/halo-clembench-sft
- Repositorio del modelo: https://huggingface.co/kimono998/halo-clembench-s60_l30_a10-ckpt400
