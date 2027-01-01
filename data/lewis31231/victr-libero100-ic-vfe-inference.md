# Lewis31231/victr-libero100-ic-vfe-inference

## Resumen

VICTR LIBERO-100 IC-VFE es un checkpoint de inferencia del estimador de funcion de valor en contexto (in-context value function estimator, VFE) del proyecto VICTR, orientado a robotica manipulativa y evaluado sobre el benchmark LIBERO-100. Lo publica el autor Lewis31231 en Hugging Face como peso auxiliar necesario para que la politica VICTR calcule el progreso online de una tarea durante el despliegue. El repositorio ocupa aproximadamente 1,5 GB y su pipeline declarado es `robotics`.

El modelo combina dos camaras (`agentview_rgb` y `eye_in_hand_rgb`), un vector de estado articulado y del gripper de 9 dimensiones y 104 ranuras de contexto ancladas al final (ventana de 520 fotogramas con paso 5), sobre backbones Gemma 3 vision y un modelo de lenguaje de 270M. Su salida es una distribucion de 201 bins de valor en el intervalo [-1, 0] que se convierte en una estimacion de progreso en [0, 1].

Es relevante ahora porque acompana la Tabla III del articulo VICTR (arXiv:2611.08698) y permite reproducir la evaluacion de LIBERO-100 con particiones exactas de tareas (70/30) y de demostraciones (40/10 de consulta y contexto). El checkpoint se publico en diciembre de 2026 y se actualizo el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de vision-lenguaje con estimador de funcion de valor; backbones Gemma 3 vision y Gemma 3 270M |
| Parametros totales | No disponible (peso de inferencia de ~1,51 GB; no se desglosa el numero) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 104 ranuras de contexto ancladas al final, ventana de 520 fotogramas con paso 5 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`checkpoint_step_30000.pt`, campo `model_state`) |

## Arquitectura y entrenamiento

El modelo es un VFE (in-context value function estimator): recibe observaciones de dos camaras RGB (`agentview_rgb` y `eye_in_hand_rgb`), un estado conjunto/gripper de 9 dimensiones y una secuencia de 104 ranuras de contexto que cubren una ventana de 520 fotogramas con paso 5. Sobre estas entradas se apoya en backbones Gemma 3 vision y Gemma 3 270M, y produce una salida de valor discretizada en 201 bins sobre el rango [-1, 0], que se transforma en una probabilidad de progreso en [0, 1]. Este estimador es requerido por la politica VICTR para calcular el progreso de la consulta online durante la ejecucion.

El checkpoint `checkpoint_step_30000.pt` contiene unicamente `model_state`, `model_config` y cuatro ajustes portables de ejecucion en `run_config`. Los tensores son identicos bit a bit al checkpoint evaluado; se excluyen estado del optimizador, estado de numeros aleatorios, progreso de entrenamiento, metadatos internos y rutas especificas de maquina. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. El articulo VICTR (arXiv:2611.08698) y la guia de evaluacion en GitHub son las referencias tecnicas del metodo.

## Capacidades

- Estimacion de progreso de tarea en entornos manipulativos tipo LIBERO-100 a partir de observaciones visuales y estado robotico.
- Procesamiento multimodal de dos camaras RGB (`agentview_rgb` y `eye_in_hand_rgb`).
- Consumo de contexto de demostraciones: 104 ranuras con ventana de 520 fotogramas y paso 5.
- Salida de valor en 201 bins sobre [-1, 0] convertida a progreso en [0, 1].
- Integracion con la politica VICTR como modulo de puntuacion online.
- Evaluacion reproducible sobre las particiones 70/30 de tareas y 40/10 de consulta/contexto definidas por la guia LIBERO-100.
- No disponible: tool calling, soporte de agentes, capacidades multilingues, modo de razonamiento explicito, vision generalista fuera del pipeline robotico.

## Casos de uso

- Evaluacion reproducible del benchmark LIBERO-100: ejecutar `checkpoint_step_30000.pt` con la guia del repositorio `ai4ce/VICTR` (rama `IC-VFE`) permite reproducir la Tabla III del articulo con las particiones exactas 70/30 y 40/10.
- Puntuacion de progreso en politicas VICTR: el VFE es requerido por la politica VICTR para calcular el progreso de la consulta online; sin el, la politica no puede operar correctamente en el pipeline IC-VFE.
- Investigacion en value functions para robotica: sirve como referencia para comparar metodos de estimacion de valor en contexto frente a baselines en tareas manipulativas de LIBERO-100.
- Generacion de recompensas auxiliares en pipelines de aprendizaje por refuerzo: la salida de progreso en [0, 1] puede utilizarse como senal densa de evaluacion durante el entrenamiento de politicas.
- Analisis de demostraciones fuera de linea: dado un conjunto de trayectorias de LIBERO, el VFE puede puntuar el avance de cada consulta segun su contexto de demostraciones.
- Verificacion de checkpoints y reproducibilidad: el repositorio incluye `FILES.json` y `SHA256SUMS` con revisiones fijadas, lo que permite auditar pesos y dependencias en entornos de investigacion compartidos.
- Integracion en entornos de simulacion robotica con CUDA y OpenGL/EGL: el modelo esta pensado para ejecutarse en servidores con GPU y soporte grafico para render de camaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El checkpoint es el peso de inferencia usado para la Tabla III del articulo VICTR (arXiv:2611.08698), pero los numeros concretos no figuran en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- El peso de inferencia ocupa aproximadamente 1,51 GB en disco (`checkpoint_step_30000.pt`).
- Requiere CUDA, OpenGL/EGL y recursos de GPU para ejecutar la evaluacion completa segun la guia del repositorio.
- Se necesitan tambien los backbones `google/gemma-3-4b-pt` y `google/gemma-3-270m` descargados con acceso autenticado a Hugging Face.
- Las pruebas de regresion en CPU pasan, pero no se ha completado una reproduccion completa en GPU fresca segun la model card.
- VRAM estimada: no disponible; depende de los backbones Gemma 3 y del batching de la evaluacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: no se documentan servidores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI); la ejecucion se realiza via scripts de la guia `libero100/README.md` del repositorio `ai4ce/VICTR`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre modelos comparables de la misma categoria en la informacion recibida.

## Limitaciones y advertencias

- Licencia no disponible: no hay informacion sobre restricciones de uso comercial; conviene consultar el repositorio y el articulo antes de reutilizarlo.
- Requiere acceso autenticado a `google/gemma-3-4b-pt` y `google/gemma-3-270m`, sujetos a las condiciones de uso de Gemma.
- El checkpoint contiene solo el estado del modelo y configuracion portatil; no incluye estado del optimizador ni metadatos de entrenamiento, por lo que no es apto para reanudar el entrenamiento.
- La reproduccion en GPU fresca no se ha completado segun la model card; las pruebas de regresion verificadas son de CPU.
- Requiere CUDA y OpenGL/EGL, con recursos de GPU, lo que limita su despliegue en entornos sin aceleracion grafica.
- El modelo esta especializado en LIBERO-100 y en el pipeline VICTR; no se documenta su uso fuera de ese ambito.
- No hay informacion sobre idiomas soportados ni sesgos conocidos.
- Las demostraciones de LIBERO deben descargarse por separado desde la fuente oficial y construir los corpus derivados en la maquina local.

## Enlaces

- Hugging Face: https://huggingface.co/Lewis31231/victr-libero100-ic-vfe-inference
- Articulo VICTR: https://arxiv.org/abs/2611.08698
- Pagina del proyecto: https://ai4ce.github.io/VICTR/
- Repositorio GitHub (rama IC-VFE): https://github.com/ai4ce/VICTR
- Guia de evaluacion LIBERO-100: https://github.com/ai4ce/VICTR/blob/IC-VFE/libero100/README.md
