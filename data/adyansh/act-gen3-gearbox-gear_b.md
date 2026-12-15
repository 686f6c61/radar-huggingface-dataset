# Adyansh/act-gen3-gearbox-gear_b

## Resumen

`Adyansh/act-gen3-gearbox-gear_b` es una política de imitación basada en ACT (Action Chunking Transformer) publicada en LeRobot por el usuario Adyansh, diseñada para controlar un brazo robótico Kinova Gen3 con pinza Robotiq 2F-85 en una tarea concreta de ensamblaje: colocar la pieza "gear B" sobre un poste hasta engranarla con "gear A". El modelo se ha entrenado durante 40.000 pasos sobre el conjunto de datos sintético `Adyansh/gen3-gearbox-gear_b-isaaclab`, generado en Isaac Sim, y forma parte del stack de manipulación "deft" del mismo autor.

No es un modelo de lenguaje: es un policy checkpoint de robótica con 51.601.032 parámetros en pesos, empaquetado en safetensors y consumible mediante `ACTPolicy.from_pretrained` de la librería LeRobot. Su relevancia es acotada pero específica: sirve como ejemplo reproducible de entrenamiento de políticas visuomotoras en simulación para tareas de inserción con tolerancias mecánicas, y como pieza reutilizable dentro de un pipeline de ensamblaje simulado.

El entrenamiento y la ejecución son exclusivamente en simulación; el autor indica explícitamente que nunca se ha probado en un brazo real. La licencia es BSD-3-Clause, permisiva para uso comercial, aunque la ausencia de validación en hardware limita seriamente su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación de LeRobot |
| Parametros totales | 51.601.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos de observación) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de imitación visuomotora que predice "chunks" de acciones futuras a partir de observaciones (imágenes y estado propioceptivo), usando un transformer con un cuello de botella latente de tipo VAE y decodificación autorregresiva de acciones. En este caso, el estado observado son las siete posiciones articulares del Kinova Gen3 más el estado de la pinza; los esfuerzos articulares se excluyeron del entrenamiento. La tarea se define como: "Put gear B onto the post, in mesh with gear A", empezando con la pieza en los dedos ligeramente desalineada respecto a su encaje y terminando cuando la pinza suelta la pieza.

El entrenamiento se realizó durante 40.000 pasos sobre el dataset `Adyansh/gen3-gearbox-gear_b-isaaclab`, generado en Isaac Sim. No se dispone de información sobre número de demostraciones, composición del dataset, aumento de datos, ni sobre si se aplicó RLHF, DPO u otras técnicas de refinamiento (en políticas de imitación no son habituales). Tampoco se documentan innovaciones técnicas adicionales más allá del propio ACT estándar de LeRobot.

## Capacidades

- Control robótico visuomotor para una tarea de inserción/ensamblaje concreta (colocar gear B en un poste y engranarlo con gear A).
- Predicción de chunks de acciones a partir de observaciones de imagen y estado articular (7 articulaciones + pinza).
- Ejecución en simulación con Isaac Sim, integrada en el stack "deft" del autor.
- Compatible con el ecosistema LeRobot (`ACTPolicy.from_pretrained`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo "thinking", visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Banco de pruebas de ensamblaje simulado: usar la política como baseline en Isaac Sim para medir tasas de éxito en la inserción de gear B y comparar con políticas nuevas entrenadas sobre el mismo dataset.
- Generación de datos sintéticos de refuerzo: ejecutar la política en simulación para producir trayectorias adicionales que alimenten entrenamientos posteriores o técnicas de DAgger.
- Evaluación de pipelines de imitación en LeRobot: servir como checkpoint de referencia para validar versiones de la librería, cambios en el formato de observaciones o configuraciones de `ACTPolicy`.
- Estudio de transferencia sim-a-real: emplear el checkpoint como punto de partida en experimentos de fine-tuning con datos reales de un Kinova Gen3, asumiendo que la política base nunca vio hardware.
- Integración en el stack "deft": encajar la política como módulo de la fase de colocación dentro de una secuencia de manipulación de engranajes (pick → place → mesh), donde el stack entrega la pieza ya sujeta.
- Docencia e investigación en robótica: ejemplo reproducible y de tamaño reducido (0,2 GB de repo) para ilustrar el ciclo completo dataset sintético → entrenamiento ACT → evaluación en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors y el tamaño de repo de 0,2 GB, la inferencia cabe holgadamente en GPUs consumer (estimación orientativa por debajo de 2 GB en fp32, sin contar buffers de imagen).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte CUDA (RTX 3060 o superior) debería ser suficiente para inferencia, y para entrenamiento de 40.000 pasos se requiere una GPU con más memoria para el renderizado de Isaac Sim.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX con al menos 8 GB, aunque el cuello de botella real es el simulador Isaac Sim, no la política.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained`), ejecución dentro de Isaac Sim; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Adyansh/act-gen3-gearbox-gear_b | 51,6 M | no aplica | no disponible | BSD-3-Clause | Hugging Face (LeRobot) |
| Políticas ACT estándar de LeRobot | no disponible | no aplica | no disponible | Apache-2.0 (librería) | Hugging Face / GitHub |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | Apache-2.0 (librería) | Hugging Face / GitHub |
| Políticas basadas en VLA (p. ej. OpenVLA) | miles de millones | no aplica | no disponible | permisivas variables | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a categoría, tamaño y licencia.

## Limitaciones y advertencias

- Entrenado y ejecutado solo en simulación (Isaac Sim); nunca se ha probado en un brazo Kinova Gen3 real, por lo que el gap sim-a-real no está caracterizado.
- Especializado en una única tarea ("Put gear B onto the post, in mesh with gear A") y en un único conjunto de articulaciones y pinza; no generaliza a otras tareas ni a otros robots.
- Los esfuerzos articulares se excluyeron del entrenamiento, lo que puede limitar la robustez ante perturbaciones físicas o contacto inesperado.
- Riesgo de sobreajuste al dominio del dataset sintético `gen3-gearbox-gear_b-isaaclab`; no hay datos de evaluación en condiciones de iluminación, fricción o ruido distintas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso, pero la falta de validación en hardware desaconseja su uso en producción real sin fine-tuning y evaluación adicionales.
- Cero descargas y cero "likes" en el Hub en el momento de la consulta: no hay señales de adopción ni de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Adyansh/act-gen3-gearbox-gear_b
- Dataset de entrenamiento: https://huggingface.co/datasets/Adyansh/gen3-gearbox-gear_b-isaaclab
- Repositorio del stack "deft": https://github.com/Adyansh04/deft
- Librería LeRobot: https://github.com/huggingface/lerobot
