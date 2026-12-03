# gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7

## Resumen

Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 es un adaptador LoRA de rango 8 en f16 publicado por el usuario gragonses sobre el modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, un modelo de pesos ternarios cuantizado en formato PTQ1_0. El adaptador se entrena para convertir el modelo base en un agente de codigo estilo OpenCode con soporte de tool calling, es decir, un modelo capaz de encadenar llamadas a herramientas dentro de flujos de trabajo de programacion automatizada.

La relevancia del proyecto es doble: por un lado, es el primer adaptador LoRA comunitario para este modelo ternario de 27B orientado a agentes de codigo; por otro, todo el proceso (adaptador, harness de evaluacion, scripts de entrenamiento y resultados negativos) se publica de forma abierta. El entrenamiento se realizo de extremo a extremo en una unica GPU de consumo RTX 3090 con 24 GB, lo que demuestra la viabilidad de ajustar modelos de gran tamano cuantizados en hardware asequible.

El adaptador no aumenta la precision maxima del modelo base: iguala sus resultados en el conjunto de evaluacion (12/15 tareas), pero reduce el numero de turnos necesarios en aproximadamente un 32% y elimina las fugas de razonamiento interno. La licencia es Apache 2.0 y el formato de distribucion es GGUF para llama.cpp, requiriendo un fork especifico de PrismML para los kernels ternarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 8, alpha 16, dropout 0.05) sobre transformer ternario cuantizado PTQ1_0 |
| Parametros totales | 39.845.888 (adaptador LoRA); modelo base de 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de despliegue; ventana de entrenamiento de 4.096 tokens |
| Tipos de cuantizacion | Adaptador en f16; modelo base en PTQ1_0 (ternario) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, requiere fork PrismML) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 y dropout 0.05 aplicado sobre las siete proyecciones lineales del transformer base (q, k, v, o, gate, up, down), lo que supone 256 pares de modulos y 512 tensores GGUF. El modelo base son pesos ternarios PTQ1_0 desempaquetados y cargados en 4 bits NF4 durante el entrenamiento. La perdida es una entropia cruzada chunked implementada en PyTorch puro sobre la cabeza LM, con chunk de 256 y expandable_segments activado, y solo se calcula sobre los turnos del asistente.

El conjunto de datos consta de aproximadamente 571 trayectorias: trayectorias publicas de OpenCode y Claude-Code mapeadas 1:1 desde nvidia/Nemotron-SFT-OpenCode-v1 y liangzhidanta/claude-code-glm53-swesmith-trajectories, trazas multiturno destiladas de un modelo profesor y entre un 25% y un 30% de auto-anclajes del modelo base para evitar olvido catastrofico. Tras el filtrado a 4.096 tokens quedaron 552 registros y 497 tareas (488 de entrenamiento, 64 de validacion), con predominio de Python (519), seguido de TypeScript (26) y JavaScript (7). Se entreno durante 1 epoca con tasa de aprendizaje 1e-5, alcanzando un pico de VRAM de 21,48 a 22,7 GB en una RTX 3090 con limite de potencia a 250 W.

## Capacidades

- Generacion de codigo y resolucion de tareas de programacion en el estilo de agente OpenCode.
- Tool calling y function calling con un conjunto de seis herramientas en el banco de evaluacion.
- Razonamiento multi-paso orientado a agentes, con narracion en texto plano de 35 a 50 tokens antes de cada llamada a herramienta.
- Supresion de fugas de razonamiento interno (cero fugas de ` thinking` verificadas en modo greedy).
- Reduccion del numero de turnos necesarios para completar tareas (9,73 frente a 14,33 de media).
- Capacidades multilingues: no disponibles en la informacion proporcionada; el entrenamiento se concentra en Python, TypeScript y JavaScript.

## Casos de uso

- Agente de codigo en terminal: el adaptador esta disenado para integrarse en un servidor llama.cpp y gestionar sesiones de programacion con llamadas a herramientas, aprovechando la reduccion de turnos para abaratar cada tarea.
- Automatizacion de tareas de refactorizacion: con contexto de hasta 65.536 tokens en despliegue, puede mantener en memoria varios ficheros y aplicar cambios coherentes en un unico flujo de agente.
- Asistente de CI/CD: la capacidad de tool calling permite invocar comandos de compilacion, ejecutar tests y leer resultados dentro de un pipeline automatizado.
- Generacion de parches en Python: dado que el 94% del corpus de entrenamiento es Python, es el lenguaje donde el adaptador muestra su mejor comportamiento esperado.
- Prototipado en hardware de consumo: al entrenarse en una RTX 3090 y desplegarse con llama.cpp, permite montar un agente de codigo local sin depender de APIs externas.
- Evaluacion y experimentacion: el harness y los scripts publicados permiten reproducir el entrenamiento, probar escalas de LoRA alternativas (0,35 y 0,65) y comparar con el modelo base en el mismo conjunto de 15 tareas.

## Benchmarks y rendimiento

Resultados deterministas (temperatura 0.0) sobre un conjunto de 15 tareas con seis herramientas, comparando el adaptador a escala 0.5 con el modelo base:

| Metrica | Modelo base | Adaptador (escala 0.5) |
|---|---|---|
| Tareas superadas | 12/15 | 12/15 |
| Tareas resueltas al primer intento | 8 | 9 |
| Turnos medios | 14,33 | 9,73 |
| Fugas de ` thinking` | no disponible | 0 |
| Regresion en Aider Polyglot | no disponible | ninguna (mismo conjunto de aprobados, python 2/8) |

En escalas alternativas, 0,35 y 0,65 igualan al modelo base en el conjunto, pero 0,35 presenta una tasa de error de herramienta de 2,267 y 0,65 de 0,333, por lo que 0,5 se recomienda como punto eficiente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de entrenamiento: 21,48 a 22,7 GB con ventana de 4.096 tokens en una RTX 3090 de 24 GB con limite de potencia a 250 W.
- VRAM de inferencia: no disponible de forma explicita; depende del modelo base ternario de 27B, que en PTQ1_0 ocupa aproximadamente 0,1 GB el repositorio del adaptador, pero el modelo base completo requiere su propio calculo segun cuantizacion.
- GPU recomendadas: RTX 3090 (validada para entrenamiento); para inferencia se requiere una GPU con VRAM suficiente para el modelo base de 27B, no especificada.
- Cabe en GPU de consumo: si, la RTX 3090 de 24 GB se uso para entrenar el adaptador; la inferencia del modelo base completo no esta cuantificada en la informacion disponible.
- Despliegue: llama-server del fork PrismML de llama.cpp, con `--lora-scaled`, `--reasoning off`, `-ngl 99`, `-fa on`, `-c 65536` y muestreo `--temp 0.7 --top-p 0.8 --top-k 20 --presence-penalty 1.5`.
- Latencia y throughput: no disponibles; solo se reporta la reduccion de turnos medios (9,73 frente a 14,33), que implica menos trabajo por tarea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7 | 27B (base) + LoRA r8 | 65.536 tokens en despliegue | Agente de codigo OpenCode con tool calling | Apache 2.0 | Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | no disponible | Modelo ternario generalista | no disponible | Hugging Face |
| nvidia/Nemotron-SFT-OpenCode-v1 | no disponible | no disponible | Trayectorias SFT de OpenCode | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no supera la precision del modelo base: iguala 12/15 tareas y no alcanza el umbral de mejora de +2 tareas fijado antes del entrenamiento.
- La mejora es de eficiencia (menos turnos, menos errores de herramienta), no de capacidad algoritmica.
- Requiere el fork PrismML de llama.cpp; los kernels ternarios PTQ1_0 no estan en la version estandar.
- En Windows, `--lora-scaled FNAME:SCALE` falla con rutas absolutas por el dos puntos de la letra de unidad; hay que usar nombre relativo y ejecutar desde la carpeta del adaptador.
- La escala debe formatearse con punto decimal; en locales con coma decimal (por ejemplo es-AR) el valor `0,5` falla al parsear.
- El corpus de entrenamiento esta muy sesgado hacia Python (519 de 552 registros), por lo que el rendimiento en otros lenguajes puede ser inferior.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia no detallada en la informacion proporcionada; conviene verificarla antes de produccion.
- El adaptador se entreno con ventana de 4.096 tokens; el uso con contextos mucho mayores no esta validado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/gragonses/Ternary-Bonsai-2.5-27B-OpenCode-LoRA-v4b7
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Dataset de trayectorias: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset de trayectorias Claude-Code: https://huggingface.co/datasets/liangzhidanta/claude-code-glm53-swesmith-trajectories
- Dataset de trazas: https://huggingface.co/datasets/choucsan/mimo-claude-code-traces-1k
