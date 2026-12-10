# kimono998/halo-clembench-s60_l40-ckpt400

## Resumen

halo-clembench-s60_l40-ckpt400 es un ajuste fino por LoRA del modelo openai/gpt-oss-20b, desarrollado por el usuario kimono998 para la competición White Circle Halo Competition, en la pista `ft-gpt-oss`. El modelo parte de la arquitectura MoE de gpt-oss-20b (20.914.757.184 parámetros totales según los pesos en safetensors) y se ha entrenado sobre el dataset `kimono998/halo-clembench-sft`, concretamente en la configuración `s60_l40`, orientada a partidas multirreglo del benchmark clembench.

El objetivo es especializar el modelo base en juego conversacional multirreglo (clembench), un escenario que exige mantener el estado de la partida a lo largo de varios turnos y responder siguiendo reglas concretas. El ajuste se aplicó con LoRA de rango 32 sobre las capas de atención y los expertos, con los pesos fusionados en bf16 en el checkpoint final (checkpoint-400 de la ejecución).

Es relevante porque demuestra un patrón de especialización ligera sobre un modelo abierto de tipo MoE de aproximadamente 21.000 millones de parámetros, con un template de chat personalizado que fuerza respuestas sin razonamiento explícito (canal de análisis vacío antes de cada respuesta). No obstante, la información pública es escasa: no se declaran licencia, idiomas ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de openai/gpt-oss-20b) |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | openai/gpt-oss-20b |
| Método de ajuste | LoRA r=32 en atención y expertos, fusionado en los pesos |
| Dataset de entrenamiento | kimono998/halo-clembench-sft (config s60_l40) |
| Checkpoint | 400 |
| Tamaño del repositorio | 41,9 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b de OpenAI, un transformer con mezcla de expertos (MoE) de aproximadamente 21.000 millones de parámetros totales. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 32 en las capas de atención y en los expertos, y posteriormente los adaptadores se fusionaron en los pesos en precisión bf16, de modo que el checkpoint distribuido es un modelo completo listo para cargar con `AutoModelForCausalLM.from_pretrained`.

Los datos de entrenamiento provienen del dataset `kimono998/halo-clembench-sft`, en su configuración `s60_l40`, compuesto por partidas multirreglo de clembench. No se especifican en la model card el número de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. Una innovación destacable es el template de chat incluido: escribe un canal de análisis vacío antes de cada respuesta, de forma que el modelo responde sin razonamiento explícito y el comportamiento en inferencia coincide con el visto durante el entrenamiento.

## Capacidades

- Generación de texto conversacional multirreglo, especializada en partidas de clembench.
- Mantenimiento de estado de juego a lo largo de varios turnos, gracias al entrenamiento sobre diálogos multirreglo.
- Respuesta sin razonamiento explícito: el template de chat fuerza un canal de análisis vacío antes de cada respuesta.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para despliegue como servicio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible (el ajuste desactiva el razonamiento explícito).
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible; el template anula el modo de razonamiento.

## Casos de uso

- Evaluación en clembench: el modelo está diseñado para jugar partidas multirreglo del benchmark, por lo que su uso principal es reproducir y comparar resultados en esa competición.
- Investigación en ajuste fino con LoRA: sirve como ejemplo de especialización de un MoE de ~21.000 millones de parámetros con adaptadores de rango 32 fusionados en bf16.
- Prototipado de agentes conversacionales con reglas: su entrenamiento en juegos con reglas lo hace adecuado para experimentar con asistentes que deben respetar restricciones de formato y turnos.
- Estudio de templates de chat: útil para analizar cómo un template que vacía el canal de análisis cambia el comportamiento del modelo frente a su base.
- Comparación base frente a ajustado: permite medir el efecto del ajuste sobre gpt-oss-20b en tareas de diálogo estructurado.
- Despliegue experimental compatible con endpoints: la etiqueta `endpoints_compatible` facilita probarlo como servicio en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 42 GB solo para pesos, más memoria para el contexto y el runtime; se recomienda al menos 48 GB.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- Cuantización a 8 bits: aproximadamente 21 GB de pesos, viable en una RTX 4090 de 24 GB con margen ajustado.
- Cuantización a 4 bits: aproximadamente 11 GB de pesos, cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4080.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained` y el template de chat del tokenizer; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| halo-clembench-s60_l40-ckpt400 | 20.914.757.184 | no disponible | no disponible | Hugging Face (0 descargas) |
| openai/gpt-oss-20b (base) | ~21.000 millones | no disponible | no disponible | Hugging Face |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de otras alternativas evaluadas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a partidas de clembench y puede degradar el rendimiento en tareas generales respecto al modelo base.
- Razonamiento desactivado: el template de chat vacía el canal de análisis, por lo que no se aprovecha el modo de razonamiento del gpt-oss-20b.
- Licencia no declarada: no se especifica la licencia, lo que impide confirmar si el uso comercial está permitido.
- Idiomas no declarados: se desconoce el soporte multilingüe real tras el ajuste.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación ni evaluaciones de fiabilidad.
- Sesgos: no se documentan sesgos conocidos ni procesos de mitigación.
- Repositorio sin tracción: 0 descargas y 0 likes, sin validación externa de la comunidad.
- Contexto desconocido: no se declara la longitud de contexto soportada, lo que dificulta planificar despliegues con diálogos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kimono998/halo-clembench-s60_l40-ckpt400
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/kimono998/halo-clembench-sft
