# davidheineman/r1-1.5b-reuse-pol-polarization-8-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) denominado "Data reuse — Pol polarization — 8 questions", desarrollado por davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo completo, sino de un ajuste fino ligero pensado para experimentacion en el ambito de la ciencia de datos de RL (science-of-rl-data), concretamente para estudiar la reutilizacion de datos y la polarizacion en un conjunto reducido de ocho preguntas.

El adaptador se entrena sobre 4.096 respuestas generadas con un pool de ocho preguntas, lo que lo convierte en un "teacher LoRA" final dentro de una linea de experimentos. Su relevancia es por tanto metodologica y de investigacion: sirve para analizar como la reutilizacion repetida de un conjunto minimo de preguntas afecta al comportamiento del modelo, mas que para despliegues de produccion generalistas.

El modelo base subyacente es un destilado de razonamiento de 1.500 millones de parametros de la familia Qwen, por lo que hereda las capacidades de generacion de texto y razonamiento de dicho modelo, moduladas por el adaptador. El tamano del repositorio es de aproximadamente 0,1 GB, coherente con un adaptador LoRA de pequenas dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 1.500 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only destilado de la familia de razonamiento R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) a traves de la libreria PEFT, lo que anade matrices de bajo rango a las capas del modelo base sin modificar sus pesos originales. El repositorio ocupa unos 0,1 GB, consistente con un adaptador de dimension reducida.

Segun la model card, el entrenamiento consistio en 4.096 respuestas generadas sobre un pool de ocho preguntas, en el marco de experimentos de "data reuse" y "Pol polarization". No se detallan la composicion exacta del dataset, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. La informacion disponible no permite confirmar innovaciones tecnicas adicionales mas alla del propio ajuste LoRA.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento de tipo cadena de pensamiento (el modelo base emplea etiquetas think).
- Ajuste especializado para el estudio de reutilizacion de datos y polarizacion sobre un conjunto cerrado de ocho preguntas.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigacion sobre reutilizacion de datos en RL: el adaptador permite reproducir el experimento de entrenar sobre 4.096 respuestas de un pool de ocho preguntas y analizar el efecto de la repeticion sobre el comportamiento del modelo.
- Estudio de polarizacion de respuestas: sirve para analizar como la exposicion repetida a un conjunto minimo de preguntas puede polarizar las salidas del modelo en un eje tematico concreto.
- Generacion de modelos "teacher" para destilacion: al ser un LoRA final de una linea de experimentos, puede emplearse como profesor en pipelines de destilacion o generacion de datos sinteticos.
- Experimentacion academica con PEFT: util como ejemplo reproducible de integracion de un adaptador LoRA sobre un modelo de razonamiento de 1.5B en entornos con recursos limitados.
- Pruebas de evaluacion comparativa de ajustes: permite contrastar el comportamiento del adaptador frente al modelo base sin ajustar en tareas de razonamiento acotadas.
- Prototipado de bajo coste: al requerir solo el adaptador (0,1 GB) sobre el modelo base, facilita experimentos rapidos en una unica GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el modelo base de 1.5B en precision de 16 bits requiere del orden de 3-4 GB, y en cuantizacion de 4 bits aproximadamente 1-2 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en FP16; el adaptador anade una sobrecarga minima.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamano del modelo base.
- Opciones de despliegue: transformers junto con PEFT (segun el ejemplo de la model card); compatible potencialmente con vLLM, llama.cpp u Ollama tras fusionar el adaptador con el modelo base, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-pol-polarization-8-questions) | Adaptador LoRA sobre 1.5B | no disponible | no disponible | safetensors (PEFT) | Ajuste experimental sobre 8 preguntas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | no disponible | no disponible | safetensors | Modelo base sin ajustar |
| Otros adaptadores LoRA de la misma linea | no disponible | no disponible | no disponible | safetensors (PEFT) | Variantes de experimentos de data reuse |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta entrenado sobre un pool de solo ocho preguntas, por lo que su comportamiento esta fuertemente sesgado hacia ese conjunto y no debe usarse como modelo generalista.
- Riesgo elevado de sobreajuste y de polarizacion de respuestas, que es precisamente el fenomeno que el experimento estudia.
- No se especifica la licencia, lo que impide confirmar si se permite el uso comercial; debe consultarse al autor antes de cualquier despliegue.
- No se documentan los idiomas soportados ni la longitud de contexto efectiva tras el ajuste.
- Riesgo de alucinacion inherente al modelo base de razonamiento destilado, no mitigado por el adaptador.
- No recomendado para produccion sin una evaluacion previa exhaustiva y sin claridad sobre los terminos de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-8-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
