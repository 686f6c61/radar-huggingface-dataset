# mardex11/wam-pick-pnp-hammer-cotrain-30k-800k

## Resumen

wam-pick-pnp-hammer-cotrain-30k-800k es un modelo de mundo y accion (world-action model, WAM) de 0,8 mil millones de parametros desarrollado por el usuario mardex11, integrado en el proyecto SimToolReal del grupo purdue-mars. El modelo se ha entrenado sobre 30 000 episodios de datos de co-entrenamiento procedentes de tres conjuntos de tareas manipulativas de robot: pick (recogida), pick-and-place (recogida y colocacion) y hammer (uso de martillo). El objetivo es predecir acciones de control de un brazo robotico UR5 equipado con una mano diestra Tesollo DG5F a partir de observaciones visuales e instrucciones en lenguaje natural.

El modelo es relevante en el contexto de la investigacion en robotica porque combina un modelo de mundo (que aprende la dinamica del entorno) con un modelo de accion (que genera comandos motores), y lo hace en un regimen de co-entrenamiento multi-tarea que permite compartir representaciones entre habilidades distintas. Trabaja con un estado y accion conjuntos de 26 dimensiones, dos camaras (frontal y de muneca), frecuencia de 20 Hz y chunks de 16 pasos, lo que lo sitúa en la linea de los modelos vision-language-action (VLA) aplicados a manipulacion precisa.

Se trata de un artefacto de investigacion con escasa difusion (0 descargas, 0 likes en el momento de la consulta) y publicado sin model card detallada mas alla de la descripcion del dataset y del codigo asociado. No se dispone de informacion sobre licencia, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | world-action model (WAM), variante de la familia SimToolReal-mars; detalles internos no disponibles |
| Parametros totales | 0,8B (800 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones por episodio, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (solo se indica "weights only, no optimizer state") |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de world-action models del repositorio purdue-mars/SimToolReal-mars, concretamente al modulo `wam/`. Se trata de un modelo de 0,8B parametros que combina la prediccion de la dinamica del entorno (modelo de mundo) con la generacion de acciones de control (modelo de accion). La entrada incluye observaciones de dos camaras (head_front y wrist_right), un estado conjunto de 26 dimensiones y una instruccion en lenguaje natural por episodio; la salida son chunks de 16 pasos de accion a 20 Hz.

El entrenamiento se realizo sobre 30 000 episodios de co-entrenamiento procedentes de tres datasets de 10 000 episodios cada uno: simtoolreal-pick-lmh-10k, simtoolreal-pnp-lmh-10k y simtoolreal-hammer-lmh-10k. El entorno simulado es SimToolReal con un robot UR5 y una mano Tesollo DG5F derecha. La model card indica que los episodios reservados para validacion del WAM (5 % por chunk) se excluyeron tambien de los datos de los baselines VLA, de modo que todos los modelos se entrenan sobre los mismos episodios, lo que permite una comparacion justa. No se especifica el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; tampoco se detalla si se empleo decodificacion especulativa u otras innovaciones de inferencia.

## Capacidades

- Prediccion de acciones de manipulacion robotica para un brazo UR5 con mano Tesollo DG5F (26 dimensiones de estado y accion).
- Generacion de trayectorias en chunks de 16 pasos a 20 Hz.
- Procesamiento de observaciones visuales multi-camara (camara frontal y de muneca).
- Condicionamiento por instruccion en lenguaje natural por episodio.
- Co-entrenamiento multi-tarea: pick, pick-and-place y hammer en un unico modelo.
- Modelo de mundo: prediccion de la dinamica del entorno simulado SimToolReal.
- No se dispone de informacion sobre soporte de tool calling, agentes multi-paso, capacidades multilingues, thinking mode, vision general, audio ni otras capacidades fuera del ambito robotico descrito.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo genera comandos de 26 dimensiones para un UR5 con mano Tesollo DG5F en tareas de recogida, colocacion y uso de martillo, adecuado para experimentos de aprendizaje por imitacion en SimToolReal.
- Co-entrenamiento multi-tarea: permite entrenar un unico modelo que cubre tres habilidades distintas (pick, pnp, hammer) compartiendo representaciones, util para estudiar transferencia entre tareas.
- Baseline para modelos VLA: al excluir los mismos episodios de validacion que los baselines VLA, sirve como referencia controlada en comparaciones de arquitecturas world-action frente a vision-language-action.
- Investigacion en modelos de mundo: la componente de prediccion de dinamica permite estudiar como el modelo anticipa el efecto de las acciones en el entorno simulado antes de ejecutarlas.
- Generacion de datos sinteticos de manipulacion: el modelo puede emplearse para producir trayectorias plausibles en el simulador y ampliar datasets de entrenamiento.
- Evaluacion de politicas de control a 20 Hz: los chunks de 16 pasos permiten probar politicas de control en lazo cerrado con frecuencia compatible con controladores de robot reales.
- Reproducibilidad de experimentos: al publicarse solo los pesos (sin estado del optimizador) y con el codigo en la rama `data-vla-pick-isaac-render` de `vast_vla/`, facilita la reproduccion de los resultados de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo de 0,8B parametros en precision de 16 bits requiere del orden de 1,6 GB solo para pesos; en cuantizacion de 8 bits, alrededor de 0,8 GB. Estas cifras son estimaciones genericas y no estan confirmadas para este modelo.
- GPU recomendadas: no disponible. Por tamano, cabria esperar que quepa en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: no disponible (no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el modelo se integra en el codigo `vast_vla/` del repositorio SimToolReal-mars).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni especificaciones de modelos comparables de la misma categoria (world-action models o VLA para manipulacion con UR5 y mano Tesollo DG5F).

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribucion.
- Idiomas no especificados: se desconoce el idioma de las instrucciones de entrenamiento y si el modelo generaliza a otras lenguas.
- Entrenado exclusivamente en simulacion (SimToolReal) con un robot concreto (UR5 + Tesollo DG5F); no hay evidencia de transferencia a hardware real ni a otras morfologias.
- Limitado a tres tareas (pick, pick-and-place, hammer) y a un unico tipo de objeto/herramienta por tarea.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto mas alla de lo indicado.
- Solo se publican los pesos, sin estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.
- La model card es muy escueta y no incluye informacion sobre preprocesado, normalizacion de acciones ni metricas de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mardex11/wam-pick-pnp-hammer-cotrain-30k-800k
- Dataset pick: https://huggingface.co/datasets/mardex11/simtoolreal-pick-lmh-10k
- Dataset pnp: https://huggingface.co/datasets/mardex11/simtoolreal-pnp-lmh-10k
- Dataset hammer: https://huggingface.co/datasets/mardex11/simtoolreal-hammer-lmh-10k
- Repositorio de codigo: purdue-mars/SimToolReal-mars (rama `data-vla-pick-isaac-render`, directorio `vast_vla/`); URL exacta no disponible en la informacion proporcionada.
