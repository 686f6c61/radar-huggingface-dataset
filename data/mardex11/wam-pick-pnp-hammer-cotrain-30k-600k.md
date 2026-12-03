# mardex11/wam-pick-pnp-hammer-cotrain-30k-600k

## Resumen

wam-pick-pnp-hammer-cotrain-30k-600k es un modelo de mundo-acción (world-action model, WAM) de aproximadamente 0,8 mil millones de parámetros orientado a robótica manipulativa. Lo publica el usuario mardex11 en Hugging Face como checkpoint de un entrenamiento de co-training sobre tres tareas del simulador SimToolReal: recogida (pick), pick-and-place (pnp) y martilleo (hammer). Forma parte del código del proyecto purdue-mars/SimToolReal-mars, en concreto del paquete `wam/`, sobre la rama `data-vla-pick-isaac-render`.

El modelo está entrenado sobre 30 000 episodios (10 000 por tarea) generados con un robot UR5 equipado con una mano derecha Tesollo DG5F. El espacio de estado y acción es de 26 dimensiones articulares, con dos cámaras (head_front y wrist_right), frecuencia de 20 Hz y chunks de 16 pasos. Cada episodio incluye su propia instrucción en lenguaje natural, lo que sitúa al modelo en la categoría de políticas visión-lenguaje-acción (VLA) con componente de modelo de mundo.

Es relevante ahora porque se publica como una familia de checkpoints intermedios (pasos 410 000 a 510 000) de un entrenamiento en curso, pensados para comparar contra baselines VLA sobre exactamente los mismos episodios (los conjuntos de validación del 5 % por chunk se excluyen también del entrenamiento de los baselines). El repositorio ocupa 35,2 GB y contiene solo pesos, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM) sobre el paquete `wam/` de SimToolReal-mars; transformer no especificado en detalle |
| Parametros totales | ~0,8B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (chunks de acción de 16 pasos a 20 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones por episodio están en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (solo se indica "weights only", sin estado del optimizador) |

## Arquitectura y entrenamiento

La model card describe el modelo como un WAM (world-action model) de 0,8B integrado en el paquete `wam/` del repositorio SimToolReal-mars. No se detalla la arquitectura interna (tipo de transformer, mecanismo de atención, si incorpora un módulo de predicción de mundo explícito o cómo se fusionan visión, lenguaje y estado). La entrada incluye observaciones de dos cámaras (head_front y wrist_right) y un estado articular de 26 dimensiones; la salida es una secuencia de 16 pasos de acción a 20 Hz (chunks).

El entrenamiento se realizó sobre 30 000 episodios de co-training distribuidos en tres datasets: `simtoolreal-pick-lmh-10k`, `simtoolreal-pnp-lmh-10k` y `simtoolreal-hammer-lmh-10k`, cada uno con 10 000 episodios y su propia instrucción por episodio. Los episodios de validación del WAM (5 % por chunk) se excluyeron también de los datos de los baselines VLA, de modo que todos los modelos se entrenan sobre los mismos episodios. No se especifican el número de tokens, la composición exacta del dataset, ni si hubo RLHF/DPO (poco probable en robótica de manipulación; lo habitual sería aprendizaje por imitación). El checkpoint publicado corresponde a pasos entre 410 000 y 510 000, subidos durante el entrenamiento mediante `vast_vla/hf_push.py`, sin estado del optimizador.

## Capacidades

- Control robótico manipulativo: genera acciones articulares de 26 dimensiones para un UR5 con mano Tesollo DG5F a partir de observaciones visuales y estado.
- Ejecución de tres tareas concretas: pick (recogida), pick-and-place (pnp) y hammer (martilleo), aprendidas mediante co-training.
- Condicionamiento por instrucción en lenguaje natural: cada episodio tiene su propia instrucción, por lo que el modelo acepta comandos textuales para seleccionar la tarea.
- Predicción de chunks de acción de 16 pasos a 20 Hz, lo que permite control a frecuencia de política sin replanificación paso a paso.
- Entrada multimodal: dos cámaras (head_front y wrist_right) más estado articular.
- Modelo de mundo: la denominación WAM sugiere un componente de predicción del entorno, aunque la model card no detalla su funcionamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en políticas VLA: servir como baseline o punto de comparación frente a otros modelos VLA entrenados sobre los mismos episodios de SimToolReal, gracias a que los conjuntos de validación están alineados.
- Manipulación pick-and-place en simulación: el modelo puede ejecutar la tarea de recogida y colocación con el UR5 y la mano DG5F en el simulador, útil para estudiar transferencia sim-a-real antes de desplegar en hardware.
- Martilleo con herramienta: caso de uso específico de manipulación con herramienta que exige control fino de la mano; adecuado para evaluar el control de fuerza y precisión en tareas de contacto.
- Co-training multitarea: permite estudiar cómo el entrenamiento conjunto en tres tareas afecta al rendimiento frente a políticas entrenadas por separado, comparando checkpoints intermedios (410k a 510k).
- Evaluación de checkpoints intermedios: la familia de pasos publicada facilita analizar curvas de aprendizaje y estabilidad del entrenamiento sin reentrenar.
- Generación de datos sintéticos y aumentación: al ser un modelo de mundo, puede emplearse para predecir transiciones y generar experiencias adicionales en el simulador.
- Reproducción de experimentos: con los datasets públicos y el código en la rama indicada, un equipo puede reproducir el pipeline de entrenamiento y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de ~0,8B, en FP16 rondaría 1,6 GB de pesos más activaciones y buffers de visión; en cuantización de 8 bits o 4 bits bajaría sustancialmente, pero no se confirman formatos soportados.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs consumer tipo RTX 3060/4060/4090, aunque el requisito real depende del stack de simulación (Isaac Sim/Isaac Lab) y de los renderizados, que suelen dominar el consumo.
- Cabe en GPU consumer: probablemente sí por el tamaño del modelo, pero no confirmado por el autor.
- Opciones de despliegue: el código de referencia está en el repositorio SimToolReal-mars (rama `data-vla-pick-isaac-render`, carpeta `vast_vla/`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput: no disponibles. La política opera a 20 Hz con chunks de 16 pasos, lo que fija un requisito temporal de al menos 20 inferencias por segundo para control en tiempo real, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wam-pick-pnp-hammer-cotrain-30k-600k | ~0,8B | no disponible | Manipulación (pick, pnp, hammer) en SimToolReal | no disponible | Hugging Face (repo 35,2 GB) |
| Baselines VLA de SimToolReal-mars | no disponible | no disponible | Mismas tareas y episodios | no disponible | Código en el repositorio del proyecto |
| Alternativas VLA genéricas (p. ej. OpenVLA, RT-2) | no disponible en esta ficha | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los baselines en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Especialización estrecha: entrenado únicamente en tres tareas de SimToolReal con un robot y una mano concretos (UR5 + Tesollo DG5F); no se espera generalización a otros robots, manos u objetos fuera de distribución.
- Dependencia del simulador: el modelo se entrena y evalúa en simulación; el rendimiento en el mundo real (sim-a-real) no está documentado.
- Checkpoints intermedios: los pesos publicados corresponden a pasos 410k-510k de un entrenamiento en curso, no necesariamente al modelo final ni al mejor checkpoint.
- Sin estado del optimizador: el repositorio contiene solo pesos, lo que impide reanudar el entrenamiento desde estos checkpoints.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no especificados: se desconoce en qué idioma están las instrucciones de entrenamiento y si el modelo responde a instrucciones en castellano.
- Riesgo de alucinación y fallos de política: como toda política aprendida por imitación, puede producir acciones fuera de distribución o acumular error en chunks largos; no hay métricas publicadas de tasa de éxito.
- Sin benchmarks: la ausencia de resultados impide validar el rendimiento frente a alternativas.
- Repositorio grande (35,2 GB) con múltiples checkpoints: requiere espacio de almacenamiento considerable y seleccionar cuidadosamente el paso a descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-pick-pnp-hammer-cotrain-30k-600k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pnp: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Repositorio de código (referenciado en la model card): purdue-mars/SimToolReal-mars, rama `data-vla-pick-isaac-render`, carpetas `wam/` y `vast_vla/` (sin URL directa en la información disponible)
