# byjonny/Qwen2.5-Coder-1.5B-SelfPlay-LoRA

## Resumen

Qwen2.5-Coder-1.5B-SelfPlay-LoRA es un adaptador LoRA (r=16, alpha=32) desarrollado por el usuario byjonny sobre el modelo base Qwen/Qwen2.5-Coder-1.5B. Se trata de un artefacto de investigación procedente de un experimento de hackathon, no de un modelo destinado a producción. El adaptador se entrenó mediante un bucle de auto-juego (self-play) de código en el que el propio modelo propone tareas de programación con tests, las resuelve y se actualiza con un objetivo tipo PPO usando recompensas basadas en la ejecución del código.

La propuesta resulta relevante porque explora una vía de mejora de modelos pequeños de código sin datos humanos ni benchmarks en el entrenamiento: todas las tareas fueron autoescritas y verificadas por ejecución. Con solo 20 pasos de entrenamiento, el autor reporta mejoras notables en HumanEval (de 40,9 a 63,4 en pass@1) y BugSourceBench (de 5,6 a 18,9), aunque con advertencias metodológicas importantes.

El modelo hereda la arquitectura y el contexto del Qwen2.5-Coder-1.5B, un transformer decoder-only de 1.500 millones de parámetros con ventana de contexto de 32.768 tokens y licencia Apache 2.0. El adaptador en sí ocupa aproximadamente 0,1 GB en el repositorio y se distribuye en formato safetensors compatible con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estandar de la familia Qwen2.5) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-Coder soporta principalmente ingles y chino, con cobertura multilingue limitada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-1.5B, un transformer decoder-only con atención causal estándar, RoPE y normalización RMSNorm, de 1.500 millones de parámetros. El adaptador LoRA introduce matrices de bajo rango (r=16, alpha=32) en las capas del modelo base, manteniendo congelados los pesos originales. El repositorio ocupa 0,1 GB, coherente con el tamaño de un adaptador de este rango.

El entrenamiento consistió en un bucle de auto-juego proponente/solucionador: en cada paso se generan 8 propuestas de tareas, se muestrean 4 soluciones por tarea y se aplica una recompensa basada en la ejecución del código con un tiempo límite de 4 segundos. Se usó un objetivo tipo PPO con coeficiente KL de 0,005, clipping 0,2/0,28, learning rate 5e-5, máximo de 512 tokens nuevos y temperatura 0,9. El entrenamiento se configuró para 60 pasos, pero el checkpoint publicado corresponde al paso 20. No se emplearon datos de benchmark ni tareas escritas por humanos.

## Capacidades

- Generación de código: el adaptador está orientado a la escritura de funciones y programas, con mejora reportada en tareas de completado tipo HumanEval.
- Razonamiento de código y resolución de problemas: el auto-juego entrena al modelo para proponer y resolver tareas con verificación por ejecución.
- Depuración y localización de errores: el autor reporta mejoras en BugSourceBench, orientado a identificar el origen de bugs.
- Generación de tests: parte del bucle de auto-juego implica que el modelo escriba tests para sus propias tareas.
- Seguimiento de formato conversacional: parte de la mejora puede atribuirse a que el adaptador hace que el modelo base (no instruct) siga mejor el formato chat.
- Tool calling: no disponible de forma explícita en la model card.
- Capacidades de agente multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Prototipado rápido de generación de código: el adaptador puede cargarse sobre el modelo base con PEFT para experimentar con generación de funciones en entornos de investigación, aprovechando su bajo coste de despliegue (1,5B parámetros).
- Investigación en auto-juego y RL para código: sirve como referencia reproducible de un bucle de self-play con recompensa por ejecución, útil para estudiar dinámicas de entrenamiento tipo PPO en modelos pequeños.
- Generación de tests unitarios en pipelines internos: dado que el entrenamiento incluye la escritura de tests, puede emplearse para proponer casos de prueba en proyectos pequeños, siempre con revisión humana.
- Asistencia a la depuración en entornos educativos: su mejora reportada en localización de bugs lo hace adecuado para herramientas de aprendizaje donde el coste computacional es crítico.
- Experimentos de ajuste fino con LoRA: al ser un adaptador ligero, es útil como punto de partida para estudiar la transferencia de adaptadores entre checkpoints del mismo modelo base.
- Evaluación comparativa de metodologías de RL: investigadores pueden usar este artefacto como línea base en estudios sobre auto-juego frente a entrenamiento supervisado con datos humanos.

## Benchmarks y rendimiento

| Benchmark | 1.5B base | + este adaptador |
|---|---|---|
| HumanEval (pass@1) | 40,9 | 63,4 |
| MBPP (pass@1) | 70,0 | 71,2 |
| BugSourceBench (media) | 5,6 | 18,9 |

Advertencias del autor sobre estos datos: una sola semilla (seed 7) y una sola evaluación; el checkpoint es el paso 20 de una ejecución configurada para 60 pasos, por lo que la selección por benchmark constituye selección sobre el conjunto de test y los números deben tratarse como optimistas. La fila base usa el mejor modo de prompting del modelo base (completado crudo para HumanEval, 40,9 frente a 7,9 en formato chat). No se realizó auditoría de contaminación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, alrededor de 1,5-2 GB; en 4 bits, en torno a 1 GB. El adaptador LoRA añade un coste marginal.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, holgadamente, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers + PEFT (el método documentado por el autor); vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusión previa del adaptador con el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B (base) | 1,5B | 32.768 | 40,9 | Apache 2.0 | Hugging Face |
| Este adaptador (sobre el base) | 1,5B + LoRA | 32.768 | 63,4 (reportado, optimista) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-7B | 7B | 32.768 | no disponible en la información | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otras alternativas en la información proporcionada; la comparación con modelos de mayor tamaño no puede cuantificarse aquí.

## Limitaciones y advertencias

- Una sola semilla y una sola ejecución: todas las cifras provienen de seed 7 y una única evaluación; diferencias de pocos puntos (como MBPP) están dentro del ruido entre ejecuciones.
- Selección sobre el conjunto de test: el checkpoint publicado (paso 20 de 60) fue elegido por su puntuación en benchmark, por lo que las métricas son optimistas. En una ejecución relacionada sobre el modelo Instruct, las ganancias alcanzaron su pico pronto y luego retrocedieron.
- Dependencia del modo de prompting: el modelo base no es instruct; parte de la mejora puede deberse a que el adaptador mejora el seguimiento del formato chat más que la capacidad de programación.
- Benchmarks pequeños y sin auditoría de contaminación: HumanEval tiene 164 problemas y no se comprobó si las tareas autoescritas se parecían a los problemas del benchmark.
- Artefacto de investigación: el propio autor lo describe como resultado de un experimento de hackathon, no como modelo de producción.
- Idiomas: no documentados; la cobertura multilingüe depende del modelo base y no está garantizada.
- Riesgo de alucinación: no evaluado en la información disponible; el código generado debe verificarse por ejecución antes de usarse.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y desaconseja su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/byjonny/Qwen2.5-Coder-1.5B-SelfPlay-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
