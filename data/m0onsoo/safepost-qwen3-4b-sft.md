# m0onsoo/safepost-qwen3-4b-sft

## Resumen

SafePost Qwen3-4B SFT es un adaptador PEFT (LoRA) entrenado mediante QLoRA sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario m0onsoo en el contexto de la asignatura USC CSCI 599 (Assignment 4). No se trata de un modelo completo, sino de un adaptador de bajo rango que se carga junto al modelo base para especializarlo en tareas de agente de terminal dentro del harness denominado SafePost.

El objetivo del adaptador es dotar al modelo base de comportamiento orientado a la resolución de tareas en entornos de línea de comandos, entrenando exclusivamente con trayectorias exitosas del dataset SWE-Gym/OpenHands-SFT-Trajectories. El modelo base Qwen3-4B-Instruct-2507 aporta la arquitectura transformer densa de aproximadamente 4.000 millones de parámetros y la ventana de contexto extendida de la familia Qwen3.

Su relevancia es acotada: se trata de un artefacto académico con cero descargas y cero valoraciones en el momento de la consulta, distribuido bajo licencia Apache-2.0. Resulta útil como referencia metodológica de ajuste fino con QLoRA para agentes de terminal, pero el propio autor advierte que no constituye una frontera de seguridad y que requiere un sandbox y una política de aprobación externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) con adaptador LoRA sobre el mismo |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador LoRA tiene rango 16 (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada para el adaptador; el entrenamiento uso secuencias de 8.192 tokens |
| Tipos de cuantizacion | Entrenamiento con NF4 double quantization (QLoRA) y computo en BF16; el adaptador se distribuye en safetensors. Cuantizaciones de inferencia (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 en su revision inmutable cdbee75f17c01a7cc42f958dc650907174af0554. El ajuste se realizo con QLoRA: cuantizacion NF4 con doble cuantizacion para los pesos congelados, computo en BF16, LoRA de rango 16 y funcion de perdida restringida a la respuesta (response-only loss), con secuencias de 8.192 tokens y semilla determinista 42.

Los datos de entrenamiento provienen unicamente de trayectorias exitosas oficialmente publicadas del dataset SWE-Gym/OpenHands-SFT-Trajectories, en la revision 4aaa5a4a4b5861f4799d2336908760c190ac3b17. Se aplico una particion disjunta por repositorio de 445 muestras de entrenamiento y 46 de desarrollo. Terminal-Bench se excluyo del entrenamiento y se reservo como objetivo de evaluacion planificado. La configuracion resuelta completa se incluye en el repositorio como training_config.json.

## Capacidades

- Generacion de acciones de terminal y comandos de shell en el marco del harness SafePost.
- Resolucion de tareas de ingenieria de software siguiendo el estilo de trayectorias de OpenHands.
- Razonamiento multi-paso orientado a agentes, derivado del entrenamiento sobre trayectorias de agente.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507: generacion de texto, codigo y matematicas (no verificadas especificamente para el adaptador).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; depende de las capacidades del modelo base.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de mantenimiento de repositorios: el adaptador puede proponer secuencias de comandos para tareas acotadas dentro de un sandbox, siempre que el harness SafePost aplique la politica de aprobacion y el bucle de verificacion.
- Evaluacion academica de metodologias QLoRA: sirve como referencia reproducible (semilla 42, configuracion incluida) para comparar estrategias de ajuste fino de agentes de terminal.
- Prototipado de agentes de terminal en local: al ser un adaptador de 0,1 GB sobre un modelo de 4B, permite experimentar en una unica GPU de consumo con cuantizacion del modelo base.
- Generacion asistida de comandos en entornos de desarrollo: integrable en un pipeline interno donde el agente proponga comandos y un servicio de aprobacion los valide antes de ejecutarlos.
- Investigacion sobre contaminacion de datos: el repositorio documenta comprobaciones lexicas de contaminacion, util como caso de estudio de limitaciones de estas tecnicas.
- Formacion y docencia: ejemplo practico de entrenamiento con perdida restringida a respuesta y particion disjunta por repositorio para evitar fugas de informacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados medidos, incluidas las metricas negativas o bloqueadas, se incluyen en evaluation_summary.json cuando estan disponibles, pero no se proporcionan cifras en la informacion consultada.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base de 4B requiere aproximadamente 8 GB en BF16 y alrededor de 3-4 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090, especialmente con el modelo base cuantizado.
- Opciones de despliegue: PEFT y vLLM, segun indica el autor; llama.cpp u Ollama requeririan conversion del adaptador, no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafePost Qwen3-4B SFT (este) | ~4B (base) + LoRA r16 | No disponible (entrenamiento a 8.192 tokens) | Agente de terminal via SFT QLoRA | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en la informacion | Modelo generalista instruct | Apache-2.0 | Hugging Face |
| Alternativas de agente de terminal de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El adaptador no es una frontera de seguridad: el propio autor exige mantener la politica aplicada por codigo, el sandbox, el servicio de aprobacion y el bucle de verificacion del harness.
- El modelo puede emitir acciones invalidas, inseguras o incorrectas y nunca debe recibir credenciales del host ni un shell sin restricciones.
- Las comprobaciones de contaminacion lexica no demuestran descontaminacion semantica ni de preentrenamiento.
- Entrenado exclusivamente con trayectorias exitosas de un unico dataset, lo que puede sesgar el comportamiento hacia ese estilo de tareas.
- Cero descargas y cero valoraciones: sin validacion externa de la comunidad.
- Capacidades multilingues no documentadas.
- Uso comercial permitido por Apache-2.0, pero sin garantias del autor y con la advertencia de seguridad mencionada.
- No se realizo publicacion en el Hub por parte del comando de empaquetado original, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/m0onsoo/safepost-qwen3-4b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/SWE-Gym/OpenHands-SFT-Trajectories
