# minodori/so101_tomato_v6_act

## Resumen

`minodori/so101_tomato_v6_act` es una política de robótica basada en ACT (Action Chunking Transformer) entrenada con LeRobot 0.6.1 para que un brazo manipulador SO-101 recoja un tomate de 50 mm impreso en PLA y lo deposite en una caja. Lo publica el usuario `minodori` en Hugging Face, con licencia Apache 2.0 y un tamaño de repositorio de 0,2 GB.

No es un modelo de lenguaje ni un modelo multimodal general: es un checkpoint de control motor entrenado sobre 60 episodios de teleoperación (6 posiciones distintas repetidas 10 veces cada una) procedentes del dataset `minodori/so101_tomato_v6`. El checkpoint publicado corresponde al paso 100.000 de entrenamiento.

Su relevancia es experimental y acotada: demuestra que un ACT a pequeña escala, con dos cámaras y un vector de estado de 6 dimensiones, puede generalizar parcialmente a posiciones no vistas durante el entrenamiento. El autor mide 17/18 éxitos en las seis posiciones demostradas y 2/12 en cuatro posiciones intermedias nunca demostradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.668.614 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control por imitación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de robótica, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT, también conocido como Action Chunking Transformer, es un transformer entrenado por imitación que predice bloques de acciones futuras (chunks) a partir de observaciones presentes. En este caso, el autor indica que las entradas son `observation.state` con 6 componentes, `observation.images.top` a resolución 1280 x 720 y `observation.images.wrist` a 640 x 480. No se detalla en la información disponible ni la profundidad del transformer, ni el número de cabezas, ni la dimensión de los chunks de acción.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `minodori/so101_tomato_v6`, correspondiente a la ronda 6 del experimento, con 60 episodios teleoperados repartidos entre 6 posiciones (10 episodios por posición). El checkpoint publicado es el del paso 100.000. La información disponible no indica si se aplicó regularización, aumento de datos ni refinamiento posterior (RLHF, DPO u otros), y estos métodos no aplican de forma convencional a un modelo de imitación de este tipo.

En despliegue el autor aplica un ensamblado temporal (temporal ensemble) con coeficiente 0,01, un límite de paso de 10 grados para el brazo, un límite de 40 para la pinza y un tiempo máximo de 40 segundos por intento.

## Capacidades

- Control robótico de un brazo SO-101 mediante imitación: genera comandos de actuación a partir de estado articular y dos cámaras (superior y de muñeca).
- Percepción visual en dos vistas: integra imagen superior de 1280 x 720 e imagen de muñeca de 640 x 480.
- Generación de chunks de acción: la arquitectura ACT predice secuencias de acciones en lugar de pasos individuales, lo que reduce la acumulación de errores a corto plazo.
- Ejecución de la tarea concreta de recoger un tomate de PLA de 50 mm y depositarlo en una caja, dentro del alcance de las posiciones entrenadas.
- Generalización parcial a posiciones intermedias no demostradas: 2 éxitos de 12 intentos en cuatro posiciones nunca vistas.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingües: no disponible (no aplica a una política de control robótico).

## Casos de uso

- Automatización de recogida y clasificación de objetos pequeños en celdas de laboratorio: el modelo demuestra ser capaz de completar la tarea tomate-a-caja en 17 de 18 intentos dentro de las posiciones entrenadas, lo que permite usarlo como banco de pruebas en tareas repetitivas de pick-and-place.
- Investigación en aprendizaje por imitación con hardware de bajo coste: un brazo SO-101 con 6 grados de libertad y dos cámaras es una plataforma accesible para reproducir experimentos de ACT sin GPUs de gran capacidad, dado el tamaño de 51,7 millones de parámetros.
- Evaluación de generalización espacial: el diseño del experimento (posiciones demostradas frente a posiciones intermedias) sirve como metodología para medir la capacidad de interpolación de una política de imitación en tareas manipulativas.
- Base para experimentos de ensamblado temporal: el autor documenta el uso de un coeficiente 0,01 de temporal ensemble y límites de paso de 10 grados para el brazo y 40 para la pinza, valores reutilizables como configuración de partida en modelos ACT desplegados en hardware similar.
- Benchmarking de librerías de robótica: al estar entrenado y publicado con LeRobot 0.6.1 y pesos en safetensors, sirve para comparar versiones de la librería, flujos de entrenamiento y pipelines de despliegue en el mismo entorno.
- Prototipado de sistemas de manipulación de alimentos o piezas pequeñas en entornos de investigación: el caso de uso (objeto de 50 mm de PLA contra una caja) es trasladable a piezas de tamaño similar, siempre que se reentrene con episodios propios.
- Reproducción de resultados: el repositorio de scripts y análisis enlazado por el autor permite replicar el entrenamiento y las evaluaciones de 3 intentos por posición.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Éxito en robot real, 6 posiciones demostradas (3 intentos por posición) | 17/18 |
| Éxito en robot real, 4 posiciones intermedias nunca demostradas (3 intentos por posición) | 2/12 |

Los datos anteriores son de evaluación en robot real y no corresponden a benchmarks estandarizados de aprendizaje automático (no se publican MMLU, HumanEval, GSM8K ni similares, que no aplican a este tipo de modelo). No se han publicado resultados de benchmarks estándar en la información disponible. El propio autor advierte que corresponde a un único entrenamiento, con 3 intentos por posición, y que el resultado solo es válido para este robot, tablero, cámara y tomate concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 51,7 millones de parámetros y pesos en safetensors, el modelo en precisión de 32 bits ocupa aproximadamente 0,2 GB en memoria, lo que permite ejecutarlo en GPUs de consumo y, potencialmente, en CPUs.
- GPU recomendadas: no disponible. El autor no indica GPU utilizada ni requisitos de entrenamiento o inferencia.
- Cabe en GPU de consumo: sí, por tamaño del modelo (0,2 GB de repositorio y 51,7 millones de parámetros), cualquier GPU moderna de consumo puede alojarlo; no se especifican modelos concretos.
- Opciones de despliegue: LeRobot 0.6.1, que es la librería indicada en los metadatos del modelo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de robótica.
- Latencia y throughput estimados: no disponibles. La información indica un límite de 40 segundos por intento y límites de paso de 10 grados para el brazo y 40 para la pinza, pero no cifras de latencia por inferencia ni tasa de acciones por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minodori/so101_tomato_v6_act | Política robótica ACT (SO-101) | 51,7 M | No aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (ACT para SO-101) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo está entrenado para un objeto concreto (tomate de PLA de 50 mm), una caja concreta, un robot SO-101 concreto y una configuración de cámaras concreta. No se espera que funcione con otros objetos, otras cámaras u otra disposición física sin reentrenamiento.
- Generalización limitada: solo 2 de 12 intentos tuvieron éxito en posiciones intermedias nunca demostradas, frente a 17 de 18 en posiciones entrenadas.
- Evaluación pequeña: un único entrenamiento y 3 intentos por posición; no hay intervalos de confianza ni repeticiones entre semillas, por lo que los resultados deben tomarse como indicativos.
- Riesgo de sobreajuste al entorno de entrenamiento: la información no detalla variaciones de iluminación, fondo, color de tomate ni posición inicial del brazo, por lo que no se puede afirmar robustez ante cambios de dominio.
- Sin información sobre sesgos: no disponible. Es un modelo de control robótico y no genera texto, por lo que los sesgos de lenguaje no aplican, pero no se documentan sesgos visuales.
- Riesgo de alucinación en el sentido de lenguaje: no aplica. Sí existe riesgo de ejecución de acciones incorrectas ante entradas fuera de distribución.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No se indican restricciones adicionales.
- Caveat de producción: el propio autor señala que el resultado solo es válido para este robot, tablero, cámara y tomate. No se recomienda su uso en producción sin reentrenamiento y validación en el entorno objetivo.
- Idiomas: no disponible; no aplica al no producir salida textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minodori/so101_tomato_v6_act
- Dataset de entrenamiento: https://huggingface.co/datasets/minodori/so101_tomato_v6
- Repositorio de scripts y análisis: https://github.com/minodori/so101-tomato-act-dp
