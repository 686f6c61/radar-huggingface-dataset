# ChenJadeder/tableware-order-act

## Resumen

`ChenJadeder/tableware-order-act` es una política de imitación basada en la arquitectura ACT (Action Chunking with Transformers) entrenada para una tarea bimanual de robótica manipulativa en simulación: un brazo Franka debe colocar una taza azul sobre un plato y después apilar una taza rosa sobre la azul. El modelo lo publica el usuario ChenJadeder como proyecto final del curso Physical AI (TAICA), en su nivel "Advanced Level" (referido como A4 en su informe), y se distribuye con la librería LeRobot en formato safetensors.

La relevancia de la ficha es doble: por un lado muestra un caso concreto y reproducible de entrenamiento de políticas ACT en LeRobot para entornos Isaac Sim, con métricas de éxito medidas sobre episodios con semillas fijas; por otro, es un ejemplo de modelo pequeño (alrededor de 51,7 millones de pesos, respaldo de 0,2 GB) muy específico de una sola tarea, no un modelo de propósito general. No es un modelo de lenguaje: no procesa instrucciones en texto ni tiene ventana de contexto en el sentido habitual.

El entrenamiento se realizó en LeRobot 0.4.4 con ACT y respaldo ResNet-18, en tres fases que suman 155 000 pasos sobre 69, 111 y finalmente 156 demostraciones. El autor reporta una tasa de éxito de 86/100 sobre semillas nuevas frente a 70/100 del modelo anterior (A3), con una diferencia estadísticamente significativa según la prueba de McNemar emparejada (p = 0,009).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con respaldo ResNet-18 |
| Parametros totales | 51.673.736 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica; no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `ad70399c5ffc7cdcf4cf0df743458195a161e756d9fbba5319d018eccc3d9c84`) |
| Librería | LeRobot 0.4.4 |
| Pipeline | robotics |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina un codificador visual (en este caso ResNet-18) con un transformer que predice bloques o "chunks" de acciones futuras, lo que reduce el error de compuestos y mejora la estabilidad en tareas de manipulación de contacto. El autor indica un chunk size de 100 acciones, batch size de 8, learning rate de 1e-5 y semilla de entrenamiento 1000.

El entrenamiento se escalonó en tres etapas: 30 000 pasos con las primeras 69 demostraciones, 75 000 pasos con 111 demostraciones y 50 000 pasos finales con las 156 demostraciones completas. El conjunto incluye demostraciones de recuperación, aunque el autor advierte que no está probado que sean la causa de la mejora: un control con el mismo entrenamiento adicional pero sin esas demostraciones obtuvo 43/50 en la semilla 42. No se reporta uso de RLHF, DPO ni otros métodos de alineación, algo esperable en una política de imitación.

## Capacidades

- Ejecución de una tarea robótica concreta y fija: colocar una taza azul sobre un plato y apilar una taza rosa sobre la azul, con un brazo Franka en entorno Isaac Sim 6.2.
- Generación de acciones en bloques de 100 pasos (action chunking).
- Política de imitación a partir de demostraciones, sin componente de razonamiento simbólico.
- No lee instrucciones en texto: la tarea está codificada en los pesos, no en un prompt.
- No dispone de tool calling, capacidades multilingües, visión general, ni modo de razonamiento prolongado (thinking).
- Criterio de éxito definido por el autor: ambas tazas colocadas, erguidas, en reposo y liberadas de forma simultánea durante 0,5 s.

## Casos de uso

- Prototipado de políticas de manipulación en simulación: sirve como línea base reproducible para evaluar variantes de ACT en Isaac Sim antes de pasar a hardware real, usando las semillas 31415, 8888 y 42 para comparar.
- Investigación académica sobre imitación multi-etapa: la tarea encadena dos manipulaciones (colocar y apilar) y permite estudiar dónde falla la política (el autor señala que la mayoría de fallos ocurren al colocar la taza rosa).
- Evaluación de pipelines de LeRobot: el modelo se carga con `lerobot` 0.4.4 y permite validar la integración de checkpoints ACT, normalización de observaciones y chunking en una tarea concreta.
- Docencia y formación en Physical AI: como ejemplo trabajado de entrenamiento por fases (30k + 75k + 50k pasos) con datos incrementales.
- Análisis de robustez ante variaciones de posición inicial: el autor no ha probado fuera de los rangos de inicio de entrenamiento, por lo que este caso tiene utilidad directa como plan de estudio de generalización.
- Experimentos de datos de recuperación: comparar el modelo entrenado con demostraciones de recuperación frente al control sin ellas (43/50 en la semilla 42) para analizar su efecto real, que el autor deja como cuestión abierta.

## Benchmarks y rendimiento

Métricas de tasa de éxito reportadas por el autor. La condición de éxito requiere ambas tazas en posición, erguidas, en reposo y liberadas durante 0,5 s.

| Semilla | Rol | A3 en 30 s | A4 (este modelo) en 30 s | A4 en 40 s |
|---|---|---|---|---|
| 31415 | Nueva | 34/50 | 44/50 | 44/50 |
| 8888 | Nueva | 36/50 | 42/50 | 43/50 |
| 31415 + 8888 | Nueva | 70/100 | 86/100 (IC del 95 %: 78-91 %) | 87/100 |
| 42 | Desarrollo | 39/50 | 44/50 | 44/50 |

- Diferencia significativa en las semillas nuevas: prueba exacta de McNemar por pares, p = 0,009.
- El autor advierte que el modelo final se eligió sobre estos 100 episodios, por lo que 86/100 está ligeramente favorecido por esa selección.
- No hay resultados comparables con benchmarks estándar (MMLU, HumanEval, GSM8K): son modelos de propósito distinto y no aplican. No hay datos de benchmarks públicos adicionales en la información disponible.

## Requisitos de hardware

- El checkpoint ocupa 0,2 GB en el Hub, con unos 51,7 millones de pesos; la inferencia es ligera frente a modelos de lenguaje.
- VRAM estimada: baja (del orden de 1 GB o menos) para la política ACT con respaldo ResNet-18; no se especifica en la información disponible.
- El coste dominante en la práctica no es la política, sino el simulador: la tarea se ejecuta en Isaac Sim 6.2, que requiere GPU NVIDIA con drivers y soporte de ray tracing, y no cabe en cualquier GPU de consumo.
- Opciones de despliegue: librería LeRobot 0.4.4 para carga del checkpoint y ejecución de la política; en simulación, el entorno Isaac Sim 6.2. No hay datos de soporte con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Throughput y latencia: no disponibles. El único dato temporal es el criterio de éxito de 30 s y 40 s por episodio.
- No se han descrito pruebas en GPU concretas (A100, H100, RTX 4090, etc.).

## Comparativa con modelos similares

No hay información disponible sobre modelos comparables dentro de la información proporcionada, aparte del modelo previo del mismo autor citado en la model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A4 (este modelo) | 51.673.736 | No aplica | 86/100 en semillas nuevas (30 s) | No disponible | Hub: ChenJadeder/tableware-order-act |
| A3 (versión anterior del autor) | No disponible | No aplica | 70/100 en semillas nuevas (30 s) | No disponible | No disponible |
| Otros modelos ACT en LeRobot | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La mayoría de los fallos restantes ocurren al colocar la taza rosa: queda a más de 2 cm del centro o no llega a reposar completamente.
- ACT no lee el texto de instrucción: la tarea está fijada en los pesos. No se puede reutilizar el mismo checkpoint para otras instrucciones sin reentrenar.
- No se han probado posiciones iniciales fuera de los rangos usados en entrenamiento; la generalización espacial es desconocida.
- El 86/100 está ligeramente sesgado al alza porque el modelo final se seleccionó sobre esos mismos 100 episodios.
- El efecto de las demostraciones de recuperación no está demostrado: el control sin ellas alcanzó 43/50 en la semilla 42.
- El modelo es específico del simulador y la tarea del proyecto; el autor advierte que sus métricas no son comparables con las de su modelo de nivel Entry.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo análogo es ejecutar acciones incorrectas o inestables en contacto con objetos.
- No se reportan sesgos, evaluación de seguridad ni pruebas en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/ChenJadeder/tableware-order-act
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
