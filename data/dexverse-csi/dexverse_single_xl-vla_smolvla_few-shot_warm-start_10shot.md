# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_10shot

## Resumen
DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_10shot es un checkpoint de política robótica (VLA, Vision-Language-Action) publicado por Dexverse-CSI el 30 de diciembre de 2026. Se trata de un ajuste few-shot de la política base DexVerse_single_XL-VLA_smolvla_held-out, que a su vez parte de la arquitectura SmolVLA dentro del benchmark DexVerse para manipulación diestra con un único brazo y transferencia entre morfologías de mano (cross-embodiment).

El modelo resuelve un problema concreto: adaptar en muy pocas demostraciones (10 episodios por celda) una política entrenada en 54 celdas (tarea, mano) a 6 celdas no vistas durante el preentrenamiento. Con 450.067.785 parámetros (0,45 B) y un repositorio de 0,9 GB, es un modelo pequeño orientado a despliegue en robot real o simulado.

Su relevancia actual radica en que cuantifica el compromiso entre especialización few-shot y olvido catastrófico: la tasa de éxito en las 6 celdas objetivo sube del 32,0 % (96/300) al 64,3 % (193/300), pero en las 54 celdas de entrenamiento originales cae del 67,3 % (1816/2700) al 7,8 % (210/2700).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (política vision-language-action de LeRobot); estructura interna exacta no disponible |
| Parametros totales | 450.067.785 (0,45 B), segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors, formato `pretrained_model` de LeRobot; repositorio de 0,9 GB |

## Arquitectura y entrenamiento
El checkpoint hereda la base SmolVLA, una política VLA de 450 M de parámetros que combina un codificador visual y un modelo de lenguaje para mapear observaciones (imagen) e instrucciones de tarea a acciones de bajo nivel. El espacio de manos es el fichero congelado `DexVerse_XL-VLA_space_single_right_held-out`, lo que permite compartir la interfaz de control entre morfologías de mano distintas (shadow, allegro, leap, sharpa, wuji, inspire).

El entrenamiento es en dos fases. Primero se dispone de la política held-out entrenada durante 20.000 pasos sobre 54 celdas (combinaciones de tarea y mano). Después se realiza un warm-start de 2.000 pasos adicionales únicamente sobre 10 demostraciones por cada una de las 6 celdas no vistas: FunctionalHammerStrike:shadow, FunctionalPourCan:allegro, GraspPot:leap, LiftLid:sharpa, OpenMicrowave:wuji y PickCube:inspire. No se informa del número de tokens, de la composición del dataset ni de si se empleó RLHF o DPO, ni de innovaciones técnicas adicionales más allá del propio ajuste few-shot.

## Capacidades
- Generación de acciones robóticas para manipulación diestra de un solo brazo a partir de observaciones visuales e instrucción de tarea.
- Ejecución de seis tareas concretas en manos concretas: golpear con martillo funcional (shadow), verter una lata (allegro), agarrar una olla (leap), levantar una tapa (sharpa), abrir un microondas (wuji) y recoger un cubo (inspire).
- Adaptación few-shot: la política parte de un modelo preentrenado y se especializa con 10 demostraciones por celda.
- Transferencia entre morfologías de mano mediante un espacio de manos compartido y congelado.
- Soporte de tool calling / function calling: no disponible (no aplica a una política robótica).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no disponible.

## Casos de uso
- Adaptación rápida a una mano nueva en laboratorio: con 10 demostraciones teleoperadas de una tarea y una mano no vistas, se puede ajustar el checkpoint 2.000 pasos para pasar de una tasa del 32,0 % a una del 64,3 %, reduciendo el coste de recolección de datos frente a entrenar desde cero.
- Despliegue de pick-and-place en un brazo con mano inspire: la celda PickCube:inspire alcanza 43/50 episodios con nuevas disposiciones iniciales, suficiente para validar un pipeline de agarre en producción o en pruebas de integración.
- Tareas de apertura de contenedores con mano wuji: la celda OpenMicrowave:wuji rinde 45/50, adecuada como política base para una demo de robot de cocina o de asistencia doméstica, aunque el rendimiento baja ligeramente respecto al 0-shot (48/50).
- Investigación en continuo aprendizaje y olvido catastrófico: el contraste entre las 6 celdas objetivo (64,3 %) y las 54 celdas originales (7,8 %) convierte este checkpoint en un banco de pruebas para experimentos de regularización o replay en ajuste fino de políticas VLA.
- Pruebas de benchmark en simulación DexVerse: el repositorio incluye `eval/metrics.json` con resultados por celda, de modo que un equipo puede reproducir la evaluación con el mismo protocolo (50 episodios por celda y disposiciones iniciales nuevas) antes de adoptar la política.
- Base para ajustes de mayor número de demostraciones: el warm-start de 10 demos sirve de punto de partida para experimentos con 50 o 100 demos, comparando la curva de aprendizaje few-shot por celda.
- Validación de arquitecturas VLA ligeras: con 0,45 B de parámetros, el modelo es apto para prototipos en robot real donde no se puede cargar un VLA de miles de millones de parámetros.

## Benchmarks y rendimiento
Los resultados publicados por el autor miden tasa de éxito por celda over 50 episodios con disposiciones iniciales nuevas:

| Celda (tarea:mano) | 0-shot | 10-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 13/50 |
| FunctionalPourCan:allegro | 7/50 | 21/50 |
| GraspPot:leap | 4/50 | 21/50 |
| LiftLid:sharpa | 31/50 | 50/50 |
| OpenMicrowave:wuji | 48/50 | 45/50 |
| PickCube:inspire | 6/50 | 43/50 |
| **Total 6 celdas held-out** | **96/300 (32,0 %)** | **193/300 (64,3 %)** |
| Las 54 celdas de entrenamiento | 1816/2700 (67,3 %) | 210/2700 (7,8 %) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a una política robótica VLA.

## Requisitos de hardware
- VRAM estimada para inferencia: con 0,45 B de parámetros, unos 0,9 GB en fp16/bf16 (2 bytes por parámetro) para los pesos, más los tensores del codificador visual y del planificador de acciones; no se publican medidas de VRAM oficiales.
- GPU recomendadas: no se informa de una GPU de referencia; por tamaño, cabría en cualquier GPU consumer de 8 GB o más (RTX 3060, RTX 4070, RTX 4090) y en aceleradores de datacenter (A100, H100) sin problemas de memoria.
- Cabe en consumer GPU: sí, por el tamaño de los pesos, aunque el bucle de control robótico y el renderizado visual pueden ser el cuello de botella real.
- Opciones de despliegue: el checkpoint está en formato `pretrained_model` de LeRobot, por lo que la ruta natural es la librería LeRobot para cargar la política y ejecutarla en bucle de inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no están orientadas a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de otros modelos comparables en la información proporcionada. La única referencia dentro del mismo linaje es la política 0-shot DexVerse_single_XL-VLA_smolvla_held-out, que obtiene 96/300 (32,0 %) en las 6 celdas held-out y 1816/2700 (67,3 %) en las 54 celdas de entrenamiento, frente a 193/300 (64,3 %) y 210/2700 (7,8 %) respectivamente del checkpoint 10-shot.

| Modelo | Parametros | Celdas held-out (6) | Celdas entrenamiento (54) | Licencia |
|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_10shot | 450.067.785 | 193/300 (64,3 %) | 210/2700 (7,8 %) | no disponible |
| DexVerse_single_XL-VLA_smolvla_held-out (0-shot) | no disponible | 96/300 (32,0 %) | 1816/2700 (67,3 %) | no disponible |

No se indican otros modelos VLA de referencia (ni pi0, ni OpenVLA, ni Octo) en los datos disponibles.

## Limitaciones y advertencias
- Olvido catastrófico severo: tras el ajuste few-shot de 2.000 pasos, la tasa de éxito en las 54 celdas de entrenamiento cae del 67,3 % al 7,8 %. El modelo pierde casi toda la generalidad original.
- Rendimiento desigual entre celdas: FunctionalHammerStrike:shadow solo llega a 13/50 y GraspPot:leap a 21/50, lejos de un despliegue fiable; solo LiftLid:sharpa (50/50) y OpenMicrowave:wuji (45/50) se acercan a un uso práctico.
- Regresión en alguna celda: OpenMicrowave:wuji empeora ligeramente con el ajuste (48/50 en 0-shot frente a 45/50 en 10-shot).
- No se informa de sesgos conocidos ni de riesgos de alucinación; al ser una política de acciones, el riesgo relevante es el fallo físico de agarre o de movimiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en un producto.
- Idiomas, contexto y cuantizaciones no disponibles: no se han publicado datos sobre el componente de lenguaje del VLA, sobre el número de tokens admitidos ni sobre conversión a formatos cuantizados.
- Protocolo de evaluación limitado: los números proceden de 50 episodios por celda en el entorno DexVerse con un único brazo y mano derecha; no hay datos de robustez con variaciones mayores de cámara, iluminación o fricción.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso externo ni de reproducción independiente.

## Enlaces
- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_warm-start_10shot
- Política 0-shot base: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out
- Espacio de manos congelado: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_held-out
