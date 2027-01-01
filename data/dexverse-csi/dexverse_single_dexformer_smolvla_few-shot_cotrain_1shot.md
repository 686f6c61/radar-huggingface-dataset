# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_cotrain_1shot

## Resumen

DexVerse_single_DexFormer_smolvla_few-shot_cotrain_1shot es una política robótica de manipulación diestra entrenada por Dexverse-CSI sobre la base SmolVLA, dentro del proyecto DexVerse. El modelo aborda el problema del aprendizaje few-shot en celdas no vistas, entendidas como combinaciones de tarea y mano, y aporta un punto de referencia para evaluar hasta qué punto una política entrenada con 50 demostraciones por celda puede generalizar a nuevas celdas con una única demostración adicional.

Los pesos suman 452.717.321 parámetros, ocupan 0,9 GB en el repositorio y se distribuyen en formato safetensors como checkpoint de LeRobot (carpeta `pretrained_model`). El entrenamiento parte de SmolVLA y se ejecuta durante 20.000 pasos sobre 54 celdas de entrenamiento más una demostración por celda no vista. El modelo incorpora DexFormer, un módulo que consume un historial de 5 pasos, y un espacio de mano de la taxonomía DexVerse (`DexVerse_DexFormer_space_single_right_full`, congelado).

Su relevancia inmediata es metodológica: en las 6 celdas no vistas evaluadas, el modelo pasa de 125/300 aciertos (41,7 %) en 0-shot a 137/300 (45,7 %) en 1-shot. Los datos de licencia, idiomas y benchmarks convencionales no están disponibles en la información publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA con modulo DexFormer (historial de 5 pasos) |
| Parametros totales | 452.717.321 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modulo DexFormer usa un historial de 5 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de LeRobot) |

## Arquitectura y entrenamiento

El modelo se construye sobre SmolVLA, una política de visión-lenguaje-acción, y añade DexFormer como componente de memoria a corto plazo que condiciona la acción con un historial de 5 pasos. La tarea se restringe a un espacio de mano congelado de un brazo derecho (`DexVerse_DexFormer_space_single_right_full`), lo que convierte el problema en manipulación diestra de un solo brazo mediante un espacio de mano compartido entre distintas manos. No se informa del número de tokens de entrenamiento ni de la composición exacta del dataset.

El régimen de entrenamiento es co-entrenamiento few-shot: 20.000 pasos partiendo de SmolVLA sobre 54 celdas de entrenamiento con 50 demostraciones cada una, más una demostración de cada celda no vista. La evaluación se realiza con 50 episodios por celda y nuevas configuraciones iniciales. El autor advierte de que los resultados en las 54 celdas de entrenamiento son provisionales (fecha 2027-01-01) porque una máquina de evaluación ha mostrado tasas de éxito inferiores con el mismo checkpoint y las mismas semillas; el resultado de las celdas no vistas no se ve afectado.

## Capacidades

- Generación de acciones de manipulación diestra de un brazo a partir de observaciones y una instrucción de tarea.
- Control condicionado por historial reciente gracias al módulo DexFormer (5 pasos).
- Transferencia few-shot a celdas de tarea y mano no vistas con una única demostración.
- Espacio de mano congelado y compartido entre distintas manos (allegro, leap, shadow, sharpa, wuji, inspire).
- Evaluación reproducible mediante métricas por celda en `eval/metrics.json` y configuración en `settings.json` con los índices de demostración.
- No se documenta soporte de tool calling, agentes, visión general, audio ni generación de código.

## Casos de uso

- Validación de investigación en co-entrenamiento few-shot: usar el checkpoint como línea base 1-shot frente a su equivalente 0-shot (`DexVerse_single_DexFormer_smolvla_held-out`) para medir la ganancia de una demostración por celda.
- Selección de configuraciones de mano para nuevas tareas: el modelo permite comparar por celda el rendimiento en manos distintas y elegir, por ejemplo, `inspire` para PickCube (33/50 en 1-shot frente a 2/50 en 0-shot).
- Reproducción de experimentos DexVerse: el repositorio incluye convenciones, índices de demostración y métricas por celda, lo que facilita réplicas con los mismos 50 episodios y nuevas configuraciones iniciales.
- Punto de partida de ajuste fino en robots de un brazo con mano diestra: se puede continuar el entrenamiento desde este checkpoint sobre datos propios manteniendo el espacio de mano congelado.
- Diagnóstico de generalización en entornos de laboratorio: la brecha entre celdas vistas (69,5 % provisional) y no vistas (45,7 %) sirve para planificar cuántas demostraciones por celda son necesarias.
- Integración en pilas LeRobot: al ser un `pretrained_model` de LeRobot con safetensors, permite cargar la política en el mismo flujo de inferencia que SmolVLA y comparar tiempos de respuesta en el mismo setup.

## Benchmarks y rendimiento

Resultados de manipulación publicados por el autor (50 episodios por celda, nuevas configuraciones iniciales):

| Celda no vista | 0-shot | 1-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 0/50 |
| FunctionalPourCan:allegro | 12/50 | 11/50 |
| GraspPot:leap | 40/50 | 15/50 |
| LiftLid:sharpa | 24/50 | 31/50 |
| OpenMicrowave:wuji | 47/50 | 47/50 |
| PickCube:inspire | 2/50 | 33/50 |
| **Total 6 celdas no vistas** | 125/300 (41,7 %) | 137/300 (45,7 %) |
| 54 celdas de entrenamiento | 1928/2700 (71,4 %) | 1877/2700 (69,5 %, provisional) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros): el modelo es una política robótica y la tarjeta solo reporta tasas de éxito por celda. La evaluación en las 54 celdas de entrenamiento está marcada como provisional por una anomalía de máquina en curso de investigación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 452.717.321 parámetros, la inferencia en float16 requiere al menos unos pocos GB de memoria de pesos, pero no se documenta la medida real ni el pico durante la ejecución.
- GPU recomendadas: no disponibles; el autor no especifica hardware de entrenamiento ni de evaluación.
- Si cabe en GPU de consumo: no confirmado; el dato de 0,9 GB del repositorio corresponde a los pesos almacenados y no equivale a la VRAM de inferencia.
- Opciones de despliegue: carga como `pretrained_model` de LeRobot en formato safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Regimen | Resultado en 6 celdas no vistas | Licencia |
|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_few-shot_cotrain_1shot | 452.717.321 | Co-entrenamiento, 1-shot | 137/300 (45,7 %) | no disponible |
| DexVerse_single_DexFormer_smolvla_held-out | no disponible | 0-shot | 125/300 (41,7 %) | no disponible |
| SmolVLA (base) | no disponible en la informacion | Base sin ajuste DexVerse | no disponible | no disponible |

No se dispone de comparación con otras políticas externas de manipulación diestra en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede determinar si el uso comercial está permitido.
- Idiomas no declarados en los metadatos del repositorio.
- El resultado en las 54 celdas de entrenamiento es provisional: una máquina de evaluación rebaja la tasa de éxito con el mismo checkpoint y semillas, con causa en investigación.
- Rendimiento muy desigual por celda: FunctionalHammerStrike:shadow permanece en 0/50 en ambos regímenes y GraspPot:leap empeora de 40/50 a 15/50 con 1-shot, frente a la mejora de PickCube:inspire (2/50 a 33/50); la ganancia media es modesta (+4 puntos porcentuales).
- El espacio de mano está congelado y restringido a un brazo derecho y a las manos de la taxonomía DexVerse; no cubre bimanual ni otras morfologías.
- No hay datos publicados sobre alucinación, sesgos ni robustez fuera de las 6 celdas no vistas evaluadas.
- Repositorio sin descargas ni valoraciones (0 descargas, 0 likes) en el momento de la consulta.
- No se documentan requisitos de hardware ni latencias, por lo que la planificación de despliegue en producción requiere medición propia.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_few-shot_cotrain_1shot
- Política 0-shot de referencia: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out
- Espacio de mano congelado: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
