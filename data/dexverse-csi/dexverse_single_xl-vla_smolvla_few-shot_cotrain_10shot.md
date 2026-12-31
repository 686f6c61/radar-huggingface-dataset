# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_10shot

## Resumen

DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_10shot es una política de visión-lenguaje-acción (VLA) para manipulación robótica diestra con un solo brazo, desarrollada por Dexverse-CSI sobre la base de SmolVLA. Aborda el problema del aprendizaje *few-shot* en celdas no vistas de la combinación tarea-mano (*held-out cells*): en lugar de entrenar una política específica por tarea, el modelo aprende a generalizar con sólo 10 demostraciones de cada celda no vista.

El entrenamiento parte de SmolVLA y ejecuta 20.000 pasos sobre las 54 celdas de entrenamiento (50 demos cada una) más 10 demos de cada celda *held-out*, en modo *cotrain*. Con 450.067.785 parámetros, el checkpoint se distribuye en formato safetensors y como `pretrained_model` de LeRobot, con un tamaño de repositorio de aproximadamente 0,9 GB.

Su relevancia radica en la mejora medida del rendimiento en generalización: pasa de 96/300 episodios resueltos en 0-shot (32,0%) a 200/300 en 10-shot (66,7%) sobre seis celdas no vistas, lo que cuantifica el efecto del ajuste con pocas demostraciones en un escenario de manipulación diestra *cross-embodiment*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (transformador visión-lenguaje-acción) |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo es una política VLA construida sobre SmolVLA, orientada a manipulación diestra con un solo brazo y a generalización *cross-embodiment* entre distintas manos robóticas. El espacio de manos utilizado es el definido por el modelo congelado `DexVerse_XL-VLA_space_single_right_held-out`, lo que fija la interfaz de acciones y observaciones durante el entrenamiento y la evaluación.

El procedimiento de entrenamiento parte de los pesos base de SmolVLA y realiza 20.000 pasos sobre 54 celdas de entrenamiento con 50 demostraciones cada una, más 10 demostraciones de cada celda *held-out* en un esquema de *cotrain*. No se detalla en la información disponible el número de tokens, la composición del conjunto de datos, ni si se aplicó RLHF o DPO. La variante 0-shot de referencia es `DexVerse_single_XL-VLA_smolvla_held-out`.

## Capacidades

- Generación de acciones robóticas de manipulación diestra a partir de observaciones visuales y de la instrucción de la tarea (política VLA).
- Generalización *few-shot* a celdas no vistas de la combinación tarea-mano con sólo 10 demostraciones por celda.
- Transferencia *cross-embodiment* entre manos robóticas (shadow, allegro, leap, sharpa, wuji, inspire) dentro del espacio de manos congelado.
- Ejecución de tareas de manipulación diestra: golpeo funcional con martillo, vertido de lata, agarre de olla, apertura de tapa, apertura de microondas y recogida de cubo.
- Integración con el ecosistema LeRobot mediante el formato `pretrained_model`.
- Capacidades de tool calling, agentes, multilingüismo o modos de razonamiento: no disponible.

## Casos de uso

- Evaluación de generalización *few-shot* en robótica: el modelo sirve como referencia para medir cuánto mejora una política VLA al añadir 10 demostraciones por celda no vista, comparando directamente contra la variante 0-shot con el mismo protocolo de 50 episodios por celda.
- Adaptación rápida a una mano robótica nueva: dado un espacio de manos congelado, se pueden recolectar 10 demostraciones de la nueva combinación tarea-mano y ajustar la política en lugar de entrenar desde cero con 50 demos por celda.
- Investigación en manipulación diestra con un brazo: las seis tareas evaluadas (martillo, vertido, agarre de olla, tapa, microondas, cubo) cubren habilidades de precisión, fuerza y coordinación de dedos, útiles como banco de pruebas reproducible.
- Integración en pipelines de LeRobot: el checkpoint se carga como `pretrained_model` junto con `settings.json`, que incluye los índices de las demostraciones, lo que facilita reproducir el entrenamiento y la evaluación.
- Análisis de brechas por tarea y mano: `eval/metrics.json` proporciona resultados por celda, lo que permite identificar qué combinaciones tarea-mano siguen siendo difíciles (por ejemplo, `FunctionalHammerStrike:shadow`, con 5/50 en 10-shot) y priorizar la recolección de datos.
- Comparación de estrategias de adaptación: el modelo permite contrastar *cotrain* con 10-shot frente a otras estrategias de ajuste sobre las mismas celdas no vistas y el mismo espacio de manos congelado.

## Benchmarks y rendimiento

Resultados por celda *held-out* (50 episodios por celda, con nuevas disposiciones iniciales):

| Celda held-out | 0-shot | 10-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 5/50 |
| FunctionalPourCan:allegro | 7/50 | 30/50 |
| GraspPot:leap | 4/50 | 29/50 |
| LiftLid:sharpa | 31/50 | 50/50 |
| OpenMicrowave:wuji | 48/50 | 46/50 |
| PickCube:inspire | 6/50 | 40/50 |
| **Total (6 celdas)** | **96/300 (32,0%)** | **200/300 (66,7%)** |

Las 54 celdas de entrenamiento no se evaluaron para esta política. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, con 450.067.785 parámetros, los pesos en safetensors ocupan aproximadamente 0,9 GB en el repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga como `pretrained_model` de LeRobot; no se detallan otros motores (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_10shot | 450.067.785 | no disponible | 200/300 (66,7%) en 6 celdas held-out | no disponible | Hugging Face (0 descargas, 0 likes) |
| DexVerse_single_XL-VLA_smolvla_held-out (0-shot) | no disponible | no disponible | 96/300 (32,0%) en las mismas 6 celdas | no disponible | Hugging Face |
| DexVerse_XL-VLA_space_single_right_held-out (espacio de manos congelado) | no disponible | no disponible | no aplica (modelo de espacio de manos) | no disponible | Hugging Face |

No se dispone de comparativas con otras políticas VLA de terceros en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en `FunctionalHammerStrike:shadow` es muy bajo incluso en 10-shot (5/50), lo que indica que algunas combinaciones tarea-mano siguen sin resolverse con 10 demostraciones.
- En `OpenMicrowave:wuji` el rendimiento en 10-shot (46/50) es ligeramente inferior al 0-shot (48/50), por lo que el ajuste *few-shot* no mejora de forma uniforme en todas las celdas.
- Las 54 celdas de entrenamiento no se evaluaron para esta política, por lo que no hay datos publicados sobre su rendimiento en distribución de entrenamiento.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- No se especifican los idiomas soportados ni los requisitos de hardware o cuantización, lo que limita la planificación del despliegue.
- El modelo está acoplado al espacio de manos congelado `DexVerse_XL-VLA_space_single_right_held-out`; cambiar de espacio de manos requeriría reentrenar o reajustar la política.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso externo ni validación por parte de la comunidad.
- Riesgo de alucinación y sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_10shot
- Política 0-shot de referencia: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out
- Espacio de manos congelado: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_held-out
