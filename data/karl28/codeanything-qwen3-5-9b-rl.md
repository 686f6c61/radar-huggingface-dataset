# Karl28/CodeAnything-Qwen3.5-9B-RL

## Resumen

CodeAnything-Qwen3.5-9B-RL es un checkpoint multimodal de Qwen3.5-9B ajustado con aprendizaje por refuerzo en línea (online RL) de parámetros completos, desarrollado por Karl28, orientado al arnés de agente Code Anything. El modelo parte directamente de Qwen/Qwen3.5-9B, sin fase previa de SFT, y resuelve tareas de generación de código a partir de entradas de texto e imagen (pipeline `image-text-to-text`), con bucle de ejecución, verificación y revisión de programas.

Su relevancia radica en el esquema de entrenamiento: ocho intentos por cada una de 192 tareas por ronda, con selección del checkpoint de la ronda 4 (130 pasos de optimizador) mediante resultados de benchmarks. El autor reporta una mejora de 3,84 puntos en la media de siete benchmarks respecto al modelo base con el mismo arnés.

La información disponible no detalla la arquitectura interna, la longitud de contexto ni el número exacto de parámetros del base, por lo que esos datos figuran como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia Qwen3.5, pipeline image-text-to-text) |
| Parámetros totales | no disponible (el nombre del checkpoint indica 9B; dato no confirmado en la información) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo publica pesos en safetensors, sin cuantizaciones GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuatro shards, 18,8 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo es un ajuste de parámetros completos (full-parameter) de Qwen3.5-9B dentro de la familia Qwen3.5, con soporte multimodal para entradas de imagen y texto y un parser de razonamiento `qwen3` en vLLM. No se proporcionan detalles sobre el tipo de transformer, la composición del dataset base, ni si hubo RLHF o DPO adicionales.

El entrenamiento consiste en RL en línea que parte de Qwen3.5-9B sin SFT previo: en cada ronda se muestrean ocho intentos por cada una de 192 tareas. El checkpoint publicado corresponde a la ronda 4, tras 130 pasos del optimizador, seleccionado por resultados de benchmark en siete evaluaciones. El dataset Karl28/CodeAnything-RL cubre las ocho rondas del proceso. Las puntuaciones incluyen ejecución de programas, verificación y revisión por parte del arnés Code Anything, lo que implica que el modelo está optimizado para un bucle agente con herramientas de ejecución.

## Capacidades

- Generación de código a partir de texto e imagen (pipeline image-text-to-text).
- Integración con el arnés Code Anything, que incluye ejecución de programas, verificación y revisión.
- Razonamiento multi-paso dentro del bucle de agente, con parser de razonamiento `qwen3` en vLLM.
- Ajuste por refuerzo para maximizar recompensas basadas en ejecución y verificación de código.
- Soporte de la librería `transformers` y compatibilidad con endpoints.
- Capacidades multilingües: no disponibles en la información.
- Tool calling y function calling: no disponible como dato explícito.

## Casos de uso

- Agente de generación y verificación de código: usar el modelo dentro del arnés Code Anything con el servidor vLLM configurado con `--reasoning-parser qwen3` para generar programas, ejecutarlos y revisar los fallos antes de devolver una solución.
- Automatización de tareas de programación a partir de capturas de pantalla: al aceptar imagen y texto, puede extraer la especificación visual (por ejemplo, una interfaz o un diagrama) y generar el código correspondiente.
- Evaluación y depuración en CI: ejecutar `evaluate.py --benchmarks mamo` con el modelo como referencia para medir regresiones en un pipeline de integración continua.
- Investigación en RL para agentes de código: el checkpoint y el dataset Karl28/CodeAnything-RL permiten reproducir o extender el entrenamiento desde la ronda 4 y comparar con el base Qwen3.5-9B.
- Asistencia en scripts de datos y transformación: tareas de generación de código con verificación automática en entornos aislados, aprovechando el bucle de ejecución del arnés.
- Generación de código en producción con revisión humana: desplegar el modelo en vLLM y validar los programas antes de aplicarlos, dado que el autor advierte de que las salidas pueden contener programas o comprobaciones defectuosos.

## Benchmarks y rendimiento

El autor reporta en la model card los siguientes datos agregados del paper con Code Anything; no se han publicado resultados por benchmark individual en la información disponible.

| Métrica | Valor |
|---|---|
| Average (siete benchmarks) | 37,94 |
| Overall (media ponderada por tarea) | 43,55 |
| Mejora en Average frente a Qwen3.5-9B | +3,84 puntos |

Las puntuaciones incluyen ejecución, verificación y revisión por parte del arnés, no solo la salida directa del modelo. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks desglosados.

## Requisitos de hardware

- VRAM estimada: no disponible en la información. El repositorio ocupa 18,8 GB en safetensors (precisión de almacenamiento no indicada), lo que da una referencia del espacio en disco, no necesariamente de VRAM.
- GPU recomendadas: no disponibles.
- Inferencia en GPU de consumo: no confirmada; no disponible.
- Despliegue: vLLM con soporte de Qwen3.5, según el comando `vllm serve Karl28/CodeAnything-Qwen3.5-9B-RL --served-model-name CodeAnything-Qwen3.5-9B-RL --reasoning-parser qwen3`. También compatible con `transformers`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeAnything-Qwen3.5-9B-RL | no disponible (nombre indica 9B) | no disponible | Average 37,94; Overall 43,55 con el arnés | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.5-9B (base) | no disponible | no disponible | 3,84 puntos menos de Average con el mismo arnés | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado para un arnés concreto (Code Anything); los resultados fuera de ese arnés no están documentados.
- El autor advierte de que las salidas pueden contener programas o comprobaciones incorrectos; debe ejecutarse el código generado en un entorno desechable con red, archivos y credenciales restringidos.
- Idiomas soportados no disponibles, por lo que no se garantiza un rendimiento multilingüe.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no cuantificado en la información.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y sus condiciones no están detallados.
- El checkpoint corresponde a la ronda 4, no al final de las ocho rondas, y fue elegido por resultados de benchmark.
- Repositorio recién creado (sin descargas ni likes en el momento de la consulta), sin evidencia externa de adopción.

## Enlaces

- Hugging Face: https://huggingface.co/Karl28/CodeAnything-Qwen3.5-9B-RL
- Código del proyecto: https://github.com/zfkarl/CodeAnything
- Dataset de entrenamiento: https://huggingface.co/datasets/Karl28/CodeAnything-RL
- Space del proyecto: https://huggingface.co/spaces/Karl28/CodeAnything
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Configuración de evaluación: https://github.com/zfkarl/CodeAnything#-data
