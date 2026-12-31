# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_20shot

## Resumen

DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_20shot es una política de visión-lenguaje-acción (VLA) para manipulación robótica diestra, publicada por Dexverse-CSI en Hugging Face. Se construye sobre SmolVLA y corresponde a un experimento de aprendizaje few-shot con *warm-start*: parte de la política base `DexVerse_single_XL-VLA_smolvla_held-out` (entrenada 20 000 pasos sobre 54 celdas de tarea y mano) y se afina durante 2 000 pasos adicionales con 20 demostraciones por cada celda retenida (*held-out*).

El modelo aborda el problema de la generalización entre configuraciones de mano y tarea (*cross-embodiment*): en lugar de entrenar desde cero una política para cada celda no vista, reutiliza el conocimiento de las 54 celdas de entrenamiento y lo adapta con muy pocas demostraciones. El resultado declarado por el autor es un aumento de la tasa de éxito en las 6 celdas retenidas del 32,0 % (96/300, 0-shot) al 65,0 % (195/300, 20-shot), con un coste claro: las celdas de entrenamiento caen del 67,3 % al 13,1 %, lo que indica un olvido catastrófico acusado.

Con 450 067 785 parámetros (según los metadatos del Hub), un repositorio de 0,9 GB y pesos en formato `safetensors`, el modelo se distribuye como checkpoint de LeRobot (`pretrained_model`) junto con `settings.json` y `CONVENTION.md`. No hay información publicada sobre licencia, idiomas soportados ni benchmarks estándar de lenguaje; las únicas métricas disponibles son las de éxito de tarea del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (política visión-lenguaje-acción; detalles internos no disponibles) |
| Parametros totales | 450.067.785 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

La arquitectura es una política SmolVLA, es decir, un modelo de visión-lenguaje-acción que combina percepción visual, instrucción en lenguaje y predicción de acciones para control robótico. El autor no detalla la configuración interna (encoder visual, backbone de lenguaje, cabeza de acciones), por lo que los componentes concretos no están disponibles en la información proporcionada. El modelo se etiqueta como *XL-VLA* dentro del conjunto DexVerse y opera sobre un espacio de mano congelado (`DexVerse_XL-VLA_space_single_right_held-out`, brazo derecho, espacio *single*).

El entrenamiento se estructura en dos fases. La primera es la política *held-out*: 20 000 pasos sobre 54 celdas de la rejilla (tarea, mano). La segunda, que produce este checkpoint, es un *warm-start* de 2 000 pasos adicionales utilizando únicamente 20 demostraciones por cada una de las 6 celdas retenidas. La evaluación se realiza con 50 episodios por celda y disposiciones iniciales nuevas (*new start layouts*). No se especifica si hubo RLHF, DPO, aumento de datos o técnicas de regularización para mitigar el olvido; los resultados sugieren que no se aplicó ninguna medida efectiva de retención del conocimiento previo.

## Capacidades

- Control robótico de manipulación diestra a partir de observaciones visuales e instrucciones de tarea, con predicción de acciones en el espacio de la mano congelado.
- Generalización *cross-embodiment*: la misma política se evalúa sobre seis manos distintas (shadow, allegro, leap, sharpa, wuji, inspire).
- Adaptación few-shot: aprende tareas retenidas a partir de 20 demostraciones, partiendo de una política preentrenada en 54 celdas.
- Ejecución de tareas funcionales concretas: golpeo con martillo, vertido de lata, agarre de olla, apertura de tapa, apertura de microondas y recogida de cubo.
- Compatibilidad con el ecosistema LeRobot: el checkpoint se carga como `pretrained_model` y el repositorio incluye `settings.json` con los índices de las demostraciones utilizadas.
- No se dispone de información sobre soporte de *tool calling*, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento.

## Casos de uso

- Adaptación rápida a una mano robótica nueva: dado un brazo con un efector final distinto de los vistos en entrenamiento, se recopilan 20 demostraciones y se ejecuta un *warm-start* de 2 000 pasos para obtener una política operativa, como muestra el salto del 4/50 al 19/50 en GraspPot:leap.
- Manipulación diestra de precisión en laboratorio: tareas como FunctionalHammerStrike con mano shadow pasan de 0/50 a 20/50 con 20 demostraciones, lo que hace viable prototipar tareas de contacto físico sin un dataset a gran escala.
- Investigación en *cross-embodiment*: el checkpoint sirve como línea base reproducible para estudiar olvido catastrófico (67,3 % a 13,1 % en las celdas de entrenamiento) y diseñar métodos de retención como *replay* o regularización.
- Apertura de recipientes y contenedores en entornos domésticos: LiftLid con mano sharpa alcanza 49/50 y OpenMicrowave con mano wuji mantiene 48/50, útil para tareas de servicio en cocina o almacén.
- Recogida y clasificación de objetos en cinta o bandeja: PickCube con mano inspire sube de 6/50 a 40/50, escenario típico de *pick-and-place* en logística con manos antropomórficas.
- Vertido controlado de líquidos: FunctionalPourCan con mano allegro mejora de 7/50 a 19/50, relevante para tareas de manipulación con requisitos de inclinación y contacto.
- Evaluación comparativa de políticas VLA: el repositorio incluye `eval/metrics.json` con resultados por celda, lo que permite reproducir la comparación 0-shot frente a 20-shot en un protocolo de 50 episodios por celda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos resultados son las tasas de éxito por celda declaradas por el autor:

| Celda retenida (tarea:mano) | 0-shot | 20-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 20/50 |
| FunctionalPourCan:allegro | 7/50 | 19/50 |
| GraspPot:leap | 4/50 | 19/50 |
| LiftLid:sharpa | 31/50 | 49/50 |
| OpenMicrowave:wuji | 48/50 | 48/50 |
| PickCube:inspire | 6/50 | 40/50 |
| **Total 6 celdas retenidas** | 96/300 (32,0 %) | **195/300 (65,0 %)** |
| 54 celdas de entrenamiento | 1816/2700 (67,3 %) | 355/2700 (13,1 %) |

Protocolo: 50 episodios por celda con disposiciones iniciales nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia por tamaño, 450 M de parámetros en `safetensors` ocupan aproximadamente 0,9 GB en precisión nativa (el tamaño del repositorio es de 0,9 GB), más el estado de la política y los buffers de observación.
- GPU recomendadas: no disponibles. Por tamaño de parámetros, el modelo cabe en GPU de consumo con memoria suficiente para cargar ~1 GB de pesos más el preprocesado visual (por ejemplo, RTX 3060, 4060 o 4090), aunque el autor no publica requisitos ni configuraciones probadas.
- Opciones de despliegue: checkpoint de LeRobot (`pretrained_model`) con `settings.json` y `CONVENTION.md`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (warm-start, 20-shot) | 450.067.785 | no disponible | 195/300 (65,0 %) en 6 celdas retenidas | no disponible | Hugging Face |
| DexVerse_single_XL-VLA_smolvla_held-out (0-shot) | no disponible | no disponible | 96/300 (32,0 %) en las mismas 6 celdas | no disponible | Hugging Face |
| DexVerse_XL-VLA_space_single_right_held-out | no disponible | no disponible | espacio de mano congelado, sin métricas | no disponible | Hugging Face |
| SmolVLA (base) | no disponible en esta información | no disponible | no disponible | no disponible | no disponible |

No hay disponibilidad de datos sobre otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Olvido catastrófico severo: las 54 celdas de entrenamiento caen del 67,3 % (1816/2700) al 13,1 % (355/2700) tras el ajuste few-shot, por lo que el checkpoint no debe usarse como política generalista.
- El ajuste se realiza sobre las 6 celdas retenidas y las 20 demostraciones de cada una; el modelo resultante está especializado en esas celdas, no en las manos o tareas en general.
- Rendimiento irregular entre celdas: 19/50 en GraspPot:leap y FunctionalPourCan:allegro frente a 49/50 en LiftLid:sharpa; las tareas de agarre y vertido siguen por debajo del 40 % de éxito.
- No hay licencia declarada en el Hub, por lo que el uso comercial no está autorizado explícitamente y debe aclararse con el autor.
- Riesgo de alucinación o de acciones inválidas no cuantificado: no se han publicado métricas de seguridad física ni de fallos de contacto en las tareas evaluadas.
- Idiomas soportados no disponibles; la model card no describe el formato de instrucción en lenguaje.
- La evaluación se limita a 50 episodios por celda con disposiciones nuevas; no hay validación en entornos reales ni en manos distintas de las seis citadas.
- El espacio de mano está congelado (`DexVerse_XL-VLA_space_single_right_held-out`), de modo que el modelo solo predice acciones para ese espacio concreto; cambiar de espacio invalidaría la política.
- No hay información sobre requisitos de hardware, latencia ni cuantización, por lo que el despliegue en tiempo real debe validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_20shot
- Política base 0-shot: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out
- Espacio de mano congelado: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_held-out
- Repositorio de archivos del modelo: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_20shot/tree/main
- Resultados por celda: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_20shot/blob/main/eval/metrics.json
- Organización Dexverse-CSI: https://huggingface.co/Dexverse-CSI
