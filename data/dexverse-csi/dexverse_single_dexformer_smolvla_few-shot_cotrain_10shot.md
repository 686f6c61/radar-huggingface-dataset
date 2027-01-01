# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_cotrain_10shot

## Resumen

DexVerse_single_DexFormer_smolvla_few-shot_cotrain_10shot es una política robótica de manipulación diestra desarrollada por Dexverse-CSI, construida sobre el modelo base SmolVLA y entrenada mediante aprendizaje few-shot sobre celdas de tarea y mano no vistas. El modelo forma parte del conjunto DexVerse y emplea una arquitectura DexFormer que incorpora un historial de 5 pasos como entrada, orientada a la manipulación de objetos con manos robóticas diestras de distintos fabricantes (shadow, allegro, leap, sharpa, wuji, inspire).

El modelo se ha entrenado durante 20.000 pasos a partir de SmolVLA sobre 54 celdas de entrenamiento (50 demostraciones cada una) más 10 demostraciones de cada una de las 6 celdas reservadas para evaluación. El objetivo es resolver el problema de la generalización entre encarnaciones (cross-embodiment): conseguir que una política entrenada con pocos datos en una combinación concreta de tarea y mano funcione razonablemente en combinaciones no vistas durante el entrenamiento principal.

Es relevante porque demuestra una mejora sustancial frente a la política 0-shot del mismo autor en las celdas reservadas: pasa de 125/300 episodios exitosos (41,7 %) a 211/300 (70,3 %) con solo 10 demostraciones adicionales por celda, lo que ilustra la viabilidad del coentrenamiento few-shot en robótica de manipulación diestra. El checkpoint ocupa 0,9 GB y tiene 452.717.321 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA con modulo DexFormer (historial de 5 pasos); familia VLA para robótica |
| Parametros totales | 452.717.321 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el historial de observaciones es de 5 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue la familia SmolVLA, una arquitectura de visión-lenguaje-acción (VLA) pensada para control robótico, a la que se añade el módulo DexFormer, que procesa un historial de 5 pasos de observaciones. El espacio de mano utilizado es `DexVerse_DexFormer_space_single_right_full`, congelado durante el entrenamiento, lo que fija la representación de las acciones sobre la mano derecha independientemente del modelo de mano físico.

El entrenamiento parte del modelo base SmolVLA y se ejecuta durante 20.000 pasos sobre 54 celdas de entrenamiento (combinaciones de tarea y mano) con 50 demostraciones cada una, más 10 demostraciones de cada una de las 6 celdas reservadas. Se trata, por tanto, de un esquema de coentrenamiento few-shot: las celdas reservadas aportan un número mínimo de episodios mientras el grueso de los datos proviene de las celdas de entrenamiento. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación diestra para brazos robóticos únicos (single arm) en el espacio de acción de DexVerse.
- Generalización cross-embodiment entre distintos modelos de mano (shadow, allegro, leap, sharpa, wuji, inspire).
- Aprendizaje few-shot: adaptación a combinaciones tarea-mano no vistas con solo 10 demostraciones por celda.
- Uso de historial de observaciones de 5 pasos mediante DexFormer para condicionar la política.
- Ejecución de tareas concretas de manipulación: golpeo funcional con martillo, vertido de líquidos, agarre de objetos, apertura de tapas, apertura de microondas y recogida de cubos.
- Integración con el ecosistema LeRobot mediante el formato de checkpoint `pretrained_model`.
- No se dispone de información sobre soporte de tool calling, capacidades multilingües, visión general, audio ni modos de razonamiento.

## Casos de uso

- Evaluación de políticas few-shot en robótica: el modelo sirve como referencia para medir cuánto mejora una política VLA al añadir 10 demostraciones por celda reservada frente a la variante 0-shot del mismo autor.
- Manipulación con manos diestras comerciales: puede desplegarse sobre configuraciones con manos allegro, leap, sharpa, wuji o inspire para tareas de agarre y apertura, aprovechando la representación congelada del espacio de mano.
- Vertido de líquidos en entornos de laboratorio: la celda FunctionalPourCan:allegro alcanza 38/50 episodios exitosos, lo que lo hace adecuado para prototipos de vertido controlado con mano allegro.
- Recogida y colocación de objetos (pick and place): la celda PickCube:inspire obtiene 43/50, útil para tareas de picking en células de montaje con mano inspire.
- Apertura de puertas de electrodomésticos: la celda OpenMicrowave:wuji logra 41/50, aplicable a automatización de apertura de microondas con mano wuji.
- Investigación en coentrenamiento multi-tarea: el checkpoint y el `settings.json` con los índices de demostraciones permiten reproducir el protocolo de coentrenamiento y comparar estrategias de few-shot.
- Base para fine-tuning adicional: al partir de SmolVLA y usar safetensors, puede reentrenarse sobre nuevas celdas tarea-mano con el pipeline de LeRobot.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 6 celdas reservadas (50 episodios por celda, con nuevas disposiciones iniciales). Las 54 celdas de entrenamiento no se evaluaron.

| Celda reservada | 0-shot | 10-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 4/50 |
| FunctionalPourCan:allegro | 12/50 | 38/50 |
| GraspPot:leap | 40/50 | 38/50 |
| LiftLid:sharpa | 24/50 | 47/50 |
| OpenMicrowave:wuji | 47/50 | 41/50 |
| PickCube:inspire | 2/50 | 43/50 |
| **Total (6 celdas)** | 125/300 (41,7 %) | 211/300 (70,3 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de robótica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 452,7 millones de parámetros y 0,9 GB de checkpoint en safetensors, la huella en memoria es moderada, pero no se especifica el presupuesto exacto de VRAM ni el consumo del codificador visual.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; el tamaño del checkpoint (0,9 GB) sugiere que podría caber en GPU de consumo, pero no hay confirmación en la información disponible.
- Opciones de despliegue: checkpoint en formato LeRobot `pretrained_model`, integrable en el ecosistema LeRobot. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / historial | Rendimiento en celdas reservadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_few-shot_cotrain_10shot (este modelo) | 452.717.321 | Historial de 5 pasos (DexFormer) | 211/300 (70,3 %) | no disponible | Hugging Face (Dexverse-CSI) |
| DexVerse_single_DexFormer_smolvla_held-out (0-shot) | no disponible | Historial de 5 pasos (DexFormer) | 125/300 (41,7 %) | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la variante 0-shot del mismo autor y al modelo base SmolVLA citado en la model card. No se dispone de datos de otros modelos comparables de manipulación diestra cross-embodiment en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento es desigual entre celdas: FunctionalHammerStrike:shadow solo alcanza 4/50 episodios exitosos incluso en 10-shot, y GraspPot:leap y OpenMicrowave:wuji empeoran ligeramente respecto a 0-shot (38 frente a 40 y 41 frente a 47, respectivamente).
- Las 54 celdas de entrenamiento no se evaluaron, por lo que no hay datos de rendimiento en el dominio de entrenamiento.
- La evaluación se realizó con 50 episodios por celda y nuevas disposiciones iniciales; el tamaño muestral es reducido y no se reportan intervalos de confianza.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, lo que supone un riesgo para despliegues en producción.
- No se especifican sesgos conocidos, riesgo de alucinación (no aplica en el mismo sentido que en modelos de lenguaje, pero sí la posibilidad de acciones erróneas o inseguras en manipulación física), ni limitaciones de idioma.
- El alcance se restringe a un brazo único (single arm) y a la mano derecha con el espacio `DexVerse_DexFormer_space_single_right_full` congelado; no hay información sobre generalización a otras configuraciones.
- Al ser una política robótica que controla actuadores físicos, requiere mecanismos de seguridad externos antes de su despliegue en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_cotrain_10shot
- Política 0-shot de referencia: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out
- Espacio de mano congelado: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
