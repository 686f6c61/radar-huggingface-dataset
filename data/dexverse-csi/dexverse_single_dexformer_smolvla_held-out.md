# Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out

## Resumen

DexVerse_single_DexFormer_smolvla_held-out es un checkpoint de política robótica publicado por Dexverse-CSI, construido sobre SmolVLA (una política visión-lenguaje-acción de la familia SmolVLA) y aumentado con un módulo DexFormer que incorpora un historial de 5 pasos de observaciones. El modelo está entrenado para manipulación diestra con un único brazo en el entorno DexVerse, cubriendo 54 celdas de la matriz (tarea, mano) y evaluado en 6 celdas retenidas que combinan tareas y manos no vistas conjuntamente durante el entrenamiento.

El objetivo del checkpoint es medir generalización composicional: la capacidad de ejecutar una tarea con una mano diestra concreta cuando esa combinación (tarea, mano) nunca apareció en el conjunto de entrenamiento. Los resultados publicados muestran una tasa de éxito del 41,7% en las 6 celdas retenidas (125/300 episodios) frente al 71,4% en las 54 celdas entrenadas (1928/2700 episodios), lo que sitúa la brecha de generalización en unos 30 puntos porcentuales.

El checkpoint ocupa 0,9 GB y contiene 452.717.321 parámetros según los metadatos del Hub. No se especifican licencia, idiomas soportados ni detalles de cuantización en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción SmolVLA con módulo DexFormer (historial de 5 pasos) |
| Parametros totales | 452.717.321 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de política LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo parte de SmolVLA, una política de manipulación robótica de tipo visión-lenguaje-acción, y le añade DexFormer, un componente que consume un historial de 5 pasos. El espacio de manos es fijo y compartido entre el conjunto completo y el retenido: `DexVerse_DexFormer_space_single_right_full`, con slots de dedos fijos que no se entrenan. Es decir, la representación de la mano no se adapta por mano concreta, sino que se mantiene constante, lo que permite evaluar la transferencia entre morfologías diestras distintas bajo una misma codificación.

El entrenamiento se realizó sobre 54 celdas (tarea, mano) del entorno DexVerse de un solo brazo. Las 6 celdas retenidas son FunctionalHammerStrike:shadow, FunctionalPourCan:allegro, GraspPot:leap, LiftLid:sharpa, OpenMicrowave:wuji y PickCube:inspire. La evaluación se hizo con 50 episodios por celda y disposiciones iniciales nuevas. No se dispone de información sobre el número de tokens, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Ejecución de políticas de manipulación robótica diestra de un solo brazo en el entorno DexVerse.
- Generalización composicional a combinaciones (tarea, mano) no vistas durante el entrenamiento, con una tasa de éxito del 41,7% en las 6 celdas retenidas.
- Procesamiento de historial de observaciones de 5 pasos mediante el módulo DexFormer.
- Codificación de morfologías diestras mediante un espacio de dedos fijo compartido entre manos.
- Integración con el ecosistema LeRobot como checkpoint `pretrained_model`.
- No se documentan capacidades de tool calling, razonamiento multi-paso textual, visión general fuera del bucle de política ni multilingüismo.

## Casos de uso

- Evaluación de generalización composicional en robótica: el checkpoint sirve como referencia para medir cuánto degrada el rendimiento al transferir una tarea a una mano diestra no vista, con la métrica ya publicada (41,7% frente a 71,4%).
- Investigación en transferencia entre morfologías: el espacio de dedos fijo permite comparar manos distintas (shadow, allegro, leap, sharpa, wuji, inspire) bajo la misma codificación sin reentrenar el espacio.
- Línea base para métodos de cross-embodiment: al fijar el espacio de manos y retener 6 celdas, se puede usar como referencia para medir mejoras de métodos que adapten la representación por morfología.
- Reproducción de experimentos con LeRobot: el checkpoint se carga como `pretrained_model` y se evalúa con 50 episodios por celda y disposiciones iniciales nuevas, lo que facilita replicar la tabla de resultados.
- Desarrollo de políticas con memoria a corto plazo: el historial de 5 pasos de DexFormer es útil para tareas que requieren contexto temporal inmediato (por ejemplo, abrir una microondas o levantar una tapa tras una aproximación previa).
- Análisis de fallos por celda: el archivo `eval/metrics.json` permite desglosar el rendimiento por tarea y mano y priorizar qué combinaciones necesitan más datos de entrenamiento.

## Benchmarks y rendimiento

| Celdas | Episodios | Éxitos | Tasa de éxito |
|---|---|---|---|
| Retenidas (6) | 300 | 125 | 41,7% |
| Entrenadas (54) | 2700 | 1928 | 71,4% |

Evaluación con 50 episodios por celda y disposiciones iniciales nuevas. Las celdas retenidas son FunctionalHammerStrike:shadow, FunctionalPourCan:allegro, GraspPot:leap, LiftLid:sharpa, OpenMicrowave:wuji y PickCube:inspire. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 452,7 millones de parámetros en safetensors y un repositorio de 0,9 GB, la inferencia en precisión nativa requiere del orden de 1-2 GB de VRAM solo para pesos, más el coste de las observaciones visuales y del historial de 5 pasos.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: sí, por tamaño de pesos (452,7 M de parámetros), aunque no se documenta el consumo real de memoria ni el rendimiento en tarjetas concretas.
- Opciones de despliegue: ecosistema LeRobot como checkpoint `pretrained_model`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_DexFormer_smolvla_held-out | 452.717.321 | no disponible | 41,7% en 6 celdas retenidas; 71,4% en 54 entrenadas | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (política base) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otros checkpoints DexVerse | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Brecha de generalización composicional: la tasa de éxito cae del 71,4% en celdas entrenadas al 41,7% en celdas retenidas, una diferencia de unos 30 puntos porcentuales.
- Espacio de manos fijo y no entrenado: los slots de dedos de `DexVerse_DexFormer_space_single_right_full` no se adaptan por mano, lo que limita la transferencia a morfologías muy distintas de las vistas.
- Dominio restringido: el modelo está entrenado y evaluado únicamente en el entorno DexVerse de un solo brazo; no hay evidencia de transferencia a otros simuladores o al mundo real.
- Licencia no especificada: no se indica la licencia, por lo que no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas no especificados: no se documenta soporte multilingüe ni instrucciones en lenguaje natural más allá del condicionamiento propio de SmolVLA.
- Sin datos de cuantización ni de despliegue en producción: no se documentan formatos cuantizados, latencias ni throughput.
- Riesgo de sobreajuste a las 54 celdas de entrenamiento: el rendimiento en combinaciones nuevas es sustancialmente inferior y debe validarse en cada escenario antes de usarlo en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: se trata de un artefacto de investigación sin validación externa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_DexFormer_smolvla_held-out
- Espacio de manos: https://huggingface.co/Dexverse-CSI/DexVerse_DexFormer_space_single_right_full
