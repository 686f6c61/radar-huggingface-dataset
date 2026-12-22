# aegean-ai/picovla-d-clawgrab-v6-bc

## Resumen

`picovla-d-clawgrab-v6-bc` es una política de visión-lenguaje-acción (VLA) de tamaño muy reducido (aproximadamente 916 parámetros según los metadatos del Hub) desarrollada por aegean-ai, entrenada mediante aprendizaje por imitación (*behavior cloning*) sobre las demostraciones del experto del simulador ClawGrab v6. El modelo resuelve una tarea concreta: una instrucción en lenguaje natural nombra uno de tres cuadrados de color y la política debe accionar una pinza para dejar ese cuadrado en la tolva. Como entrada recibe una imagen de 64 x 64 píxeles junto con la instrucción textual.

Su relevancia es metodológica más que de producto: sirve como banco de pruebas reproducible y extremadamente ligero para estudiar políticas VLA, evaluación por semillas y protocolos de clonación de comportamiento. El modelo se ha entrenado durante 8.000 actualizaciones con lotes de 512 muestras, y se publican cinco semillas con sus resultados sobre las 500 disposiciones de test de ClawGrab v6. La arquitectura exacta, el número de capas y la longitud de contexto no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (PicoVLA-D) sobre LeRobot; detalles internos no disponibles |
| Parametros totales | 915.853 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: una imagen de 64 x 64 y una instrucción textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible; vocabulario de instrucciones muy reducido |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de LeRobot 0.7.1) |

## Arquitectura y entrenamiento

El modelo es una política PicoVLA-D clonada de las demostraciones del experto de ClawGrab v6 mediante *behavior cloning* puro, sin que la información disponible indique uso de RLHF, DPO ni aprendizaje por refuerzo. El entrenamiento se ejecuta con el comando `python -m lerobot_policy_picovla.train clone out --policy picovla_d --seed 0`, con 8.000 actualizaciones de 512 muestras cada una. Los ficheros `training.json` y `scores.json` del repositorio registran los ajustes, versiones y mediciones por episodio.

La política consume una observación visual de 64 x 64 píxeles y una instrucción que identifica uno de tres cuadrados de color, y produce acciones de control de la pinza. El entorno de evaluación es el simulador ClawGrab v6, distribuido como paquete `clawgrab` y como entorno de Hub (`aegean-ai/clawgrab-env@e5039c9ca61b95748a6ef9b74ef1b3e150b72413`). No se especifican en la información disponible innovaciones técnicas adicionales como decodificación especulativa, atención lineal o arquitecturas híbridas.

## Capacidades

- Control robótico simulado de una pinza en el simulador ClawGrab v6.
- Condicionamiento por instrucción textual para seleccionar uno de tres cuadrados de color.
- Percepción visual a partir de una única imagen de 64 x 64 píxeles.
- Ejecución de episodios de evaluación con `lerobot-eval` sobre el split de test (500 disposiciones).
- No se documenta soporte de *tool calling*, razonamiento multi-paso, agentes, visión de alta resolución, audio ni capacidades multilingües.
- El modelo rechaza instrucciones con palabras fuera de su vocabulario reducido.

## Casos de uso

- Evaluación reproducible de políticas VLA: el checkpoint permite reproducir exactamente los resultados publicados con `lerobot-eval`, `--env.task=clawgrab`, `--eval.n_episodes=500` y `--seed=0`, útil para comparar métodos de clonación de comportamiento.
- Estudio de robustez ante condiciones iniciales: comparar el rendimiento desde el inicio de referencia (66,7 % de media intercuartílica) frente al inicio aleatorio (4,9 %) para analizar la sensibilidad de la política a la distribución de estados iniciales.
- Docencia y formación en robótica: el tamaño reducido (menos de un millón de parámetros) y la tarea acotada lo hacen adecuado para explicar el bucle completo observación-instrucción-acción en un entorno simulado.
- Análisis de varianza entre semillas: las cinco semillas publicadas (64,2 % a 68,8 %) permiten estudiar la dispersión de resultados en entrenamientos cortos de 8.000 pasos.
- Integración en pipelines de LeRobot: el checkpoint en formato LeRobot 0.7.1 se puede cargar con `lerobot[evaluation]` y el paquete `lerobot_policy_picovla` para pruebas de regresión de políticas.
- Prototipado de entornos de evaluación: sirve como política de referencia para validar cambios en el simulador ClawGrab v6 o en el protocolo de evaluación de 500 episodios.

## Benchmarks y rendimiento

Los resultados publicados miden la proporción de episodios que terminan con el cuadrado nombrado en la tolva, evaluados sobre las 500 disposiciones de test de ClawGrab v6 en el último checkpoint.

| Revision | Inicio de referencia | Inicio aleatorio |
|---|---|---|
| `seed0` | 64,2 % | 5,2 % |
| `seed1` | 66,0 % | 3,0 % |
| `seed2` | 67,0 % | 4,4 % |
| `seed3` | 67,0 % | 7,4 % |
| `seed4` | 68,8 % | 5,2 % |
| Media intercuartílica (intervalo del 95 %) | 66,7 % (64,8 a 68,2) | 4,9 % (3,5 a 6,7) |
| Experto programado | 70,4 % | 80,8 % |
| Política aleatoria | 0,0 % | 0,0 % |

La rama `main` contiene `seed0`, fijada antes del entrenamiento y no seleccionada por puntuación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 915.853 parámetros y pesos safetensors, el modelo es del orden de unos pocos megabytes en precisión completa, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte de PyTorch es suficiente, incluida una GPU integrada o CPU.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del checkpoint.
- Opciones de despliegue: `lerobot[evaluation]==0.7.1` junto con los paquetes `lerobot_policy_picovla` y `clawgrab` instalados desde el repositorio `pantelis/eng-ai-agents` (commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`); evaluación mediante `lerobot-eval` con `--env.type=envhub` y `--env.trust_remote_code=true`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `picovla-d-clawgrab-v6-bc` (`seed0`, rama `main`) | 915.853 | Imagen 64 x 64 + instrucción | 64,2 % (inicio de referencia) | Apache 2.0 | Hugging Face, formato LeRobot 0.7.1 |
| Experto programado de ClawGrab v6 | no disponible (script) | Estado del simulador | 70,4 % (inicio de referencia) / 80,8 % (inicio aleatorio) | no disponible | Incluido en el paquete `clawgrab` |
| Política aleatoria | no disponible | Estado del simulador | 0,0 % | no disponible | Referencia del entorno |

No se han identificado en la información disponible otros modelos VLA comparables de tamaño similar ni resultados de benchmarks cruzados con políticas externas.

## Limitaciones y advertencias

- Entrenada únicamente desde el inicio de referencia, con la pinza suspendida sobre la tolva; desde un inicio aleatorio falla en la mayoría de episodios (4,9 % de media intercuartílica frente al 80,8 % del experto programado).
- Rechaza instrucciones que contengan palabras fuera de su vocabulario reducido.
- Funciona solo en el simulador ClawGrab v6; no está validada en un robot real.
- El rendimiento por semilla varía entre el 64,2 % y el 68,8 %, lo que refleja una dispersión no despreciable en entrenamientos cortos.
- La rama `main` contiene `seed0`, fijada antes del entrenamiento; no es la mejor semilla por puntuación.
- No se documentan sesgos, riesgos de alucinación en lenguaje natural ni comportamiento fuera del dominio de la tarea.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de paquetes externos (`lerobot_policy_picovla`, `clawgrab`) instalados desde un repositorio Git con commit fijado, cuya licencia no se detalla en la información disponible.
- La evaluación requiere `--env.trust_remote_code=true`, lo que implica ejecutar código remoto del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-v6-bc
- Dataset ClawGrab v6: https://huggingface.co/datasets/aegean-ai/clawgrab
- Entorno ClawGrab en el Hub: https://huggingface.co/aegean-ai/clawgrab-env
- Repositorio con los paquetes `lerobot_policy_picovla` y `clawgrab`: https://github.com/pantelis/eng-ai-agents (commit `dfdc1dd76343e64249ec0c33d1cb32ad907c8c26`)
