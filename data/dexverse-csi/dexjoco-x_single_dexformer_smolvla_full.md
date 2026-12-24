# Dexverse-CSI/DexJoCo-X_single_DexFormer_smolvla_full

## Resumen

DexJoCo-X_single_DexFormer_smolvla_full es una política de manipulación robótica diestra desarrollada por Dexverse-CSI, entrenada sobre la arquitectura SmolVLA con un codificador de historial propio denominado DexFormer. Resuelve el problema de transferencia entre distintas morfologías de mano robótica (cross-embodiment) mediante un espacio de acciones canónico de 21 ranuras de dedos, sin códec aprendido, aplicable a 7 manos distintas y 3 tareas de manipulación.

El modelo se ha entrenado sobre las 21 celdas de un brazo del benchmark DexJoCo-X (7 manos x 3 tareas) y alcanza una tasa de éxito agregada del 45,6 % (479/1050 episodios, 50 episodios por celda, una ronda). El checkpoint tiene 452.707.814 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 0,9 GB.

Su relevancia actual radica en que es una política de extremo a extremo para manipulación diestra multi-mano publicada en formato LeRobot `pretrained_model`, con normalización y métricas por celda incluidas, lo que permite reproducir la evaluación y comparar directamente con otras variantes de la tabla principal de DexJoCo-X. La licencia y los idiomas no están declarados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA con cabeza de acción básica SmolVLA y codificador de historial DexFormer (transformer causal de 3 capas, H=5) sobre [s, ds, a_prev] |
| Parámetros totales | 452.707.814 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (historial de 5 pasos, H=5) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint de política en formato LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema SmolVLA: una política visión-lenguaje-acción con una cabeza de acción básica de SmolVLA que consume el estado y genera acciones. Sobre esa base se añade un codificador de historial DexFormer, un transformer causal de 3 capas con ventana H=5 que procesa la tupla [s, ds, a_prev] (estado, delta de estado y acción previa). En ejecución se aplica un suavizado de 0,5 sobre las acciones y se emplea un simulador con cámara de muñeca duplicada (wrist x2).

El espacio de acciones es el espacio canónico de DexFormer para un brazo derecho con 21 ranuras de dedos, definido en `DexJoCo-X_DexFormer_space_single_right_full`. Este espacio permite aplicar la misma política a distintas manos sin un códec de acciones aprendido. El entrenamiento cubre las 21 celdas del benchmark DexJoCo-X single (7 manos x 3 tareas). No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO. El repositorio incluye en `normalization/` la normalización de tareas, la escala de la muñeca y las estadísticas latentes del conjunto de entrenamiento.

## Capacidades

- Generación de acciones de manipulación robótica diestra de extremo a extremo a partir de estado y observaciones visuales.
- Transferencia entre morfologías de mano mediante el espacio canónico de 21 ranuras de DexFormer, sin códec aprendido.
- Política multi-tarea: cubre las 3 tareas de manipulación del benchmark DexJoCo-X.
- Memoria de historial corta de 5 pasos mediante el codificador causal DexFormer sobre [s, ds, a_prev].
- Suavizado de acciones en ejecución (factor 0,5) para reducir ruido en la trayectoria.
- Soporte de cámara de muñeca duplicada (wrist x2) en el simulador.
- Evaluación reproducible por celda incluida en `eval/metrics.json`.
- Tool calling, agentes, capacidades multilingües, visión general, audio y modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de manipulación diestra: sirve como fila "DexFormer on smolvla" de la tabla principal de DexJoCo-X, permitiendo reproducir la tasa de éxito de 45,6 % con 50 episodios por celda sobre las 21 celdas del benchmark.
- Transferencia entre manos robóticas: al operar en un espacio canónico de 21 ranuras de dedos, la política puede desplegarse sobre cualquiera de las 7 manos cubiertas sin reentrenar un códec de acciones.
- Integración en pipelines LeRobot: el checkpoint está en formato `pretrained_model` de LeRobot, por lo que se carga directamente en el cargador de políticas de LeRobot para inferencia en simulación.
- Aprendizaje por imitación multi-tarea: las estadísticas latentes y la normalización de tareas incluidas en `normalization/` permiten ajustar la política a nuevos conjuntos de datos manteniendo las convenciones de entrenamiento del autor.
- Investigación en memoria de historial: el codificador DexFormer (H=5, 3 capas causales) ofrece una línea base reproducible para estudiar el efecto del historial corto en políticas VLA de manipulación diestra.
- Evaluación en simulador con cámara de muñeca: la configuración wrist x2 puede replicarse para comparar políticas con y sin vista de muñeca en las mismas celdas de DexJoCo-X.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| DexJoCo-X single, 21 celdas (7 manos x 3 tareas) | Tasa de éxito (50 episodios por celda, una ronda) | 479/1050 (45,6 %) |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados por celda están en `eval/metrics.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con 452,7 M parámetros en precisión completa (FP32) la ocupación de pesos sería de aproximadamente 1,8 GB; en BF16/FP16, aproximadamente 0,9 GB (cálculo derivado del número de parámetros, no dato del autor).
- GPU recomendadas: no disponible. Por el tamaño del modelo y del repositorio (0,9 GB), es compatible con GPU de consumo (por ejemplo, RTX 4090) según el cálculo anterior; no hay confirmación del autor.
- Cabe en GPU de consumo: sí, por tamaño de pesos; sin dato oficial de memoria pico en ejecución.
- Opciones de despliegue: checkpoint en formato LeRobot `pretrained_model`; no se documentan alternativas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos de la tabla principal de DexJoCo-X ni comparativas con políticas VLA de manipulación diestra.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_single_DexFormer_smolvla_full | 452,7 M | historial H=5 | 45,6 % SR en DexJoCo-X single (21 celdas) | no disponible | Hugging Face (Hub, 30 descargas) |
| Otras variantes de DexJoCo-X | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La tasa de éxito del 45,6 % implica que más de la mitad de los episodios fallan; el resultado corresponde a una única ronda de 50 episodios por celda, sin intervalos de confianza publicados.
- La política está entrenada solo para un brazo derecho (`single_right`) y para las 7 manos y 3 tareas del benchmark; no hay evidencia de generalización a otras manos, objetos o entornos no vistos.
- El espacio de acciones es específico de DexJoCo-X (`DexJoCo-X_DexFormer_space_single_right_full`): usar otra convención de acciones o de muñeca invalida la política.
- El suavizado de 0,5 se aplica en ejecución; omitirlo o cambiarlo altera el comportamiento respecto a la métrica publicada.
- Licencia no declarada: no hay permiso explícito de uso comercial, lo que es un riesgo para producción.
- No consta evaluación en robot real; la configuración de cámara de muñeca duplicada corresponde al simulador.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí el de acciones fuera de distribución ante estados no vistos.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_DexFormer_smolvla_full
- Espacio de acciones: https://huggingface.co/Dexverse-CSI/DexJoCo-X_DexFormer_space_single_right_full
- Repositorio del autor en Hugging Face: https://huggingface.co/Dexverse-CSI
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
