# larsbackup/recogdrive_weights

## Resumen

`recogdrive_weights` es un repositorio de pesos del proyecto `recogdrive`, una reproduccion de ReCogDrive sobre el simulador NAVSIM para conduccion autonoma. Lo publica el usuario `larsbackup` y no contiene un modelo unico, sino un conjunto de checkpoints de varios modelos: VLMs derivados de InternVL3-2B entrenados sobre datos de QA de ScenePilot (752k muestras), checkpoints de planificadores de difusion entrenados con imitation learning y GRPO sobre datos de NAVSIM/OpenScene (nuPlan), y modelos base.

El repositorio ocupa 112,8 GB y conserva las rutas relativas originales del proyecto, de modo que descargarlo en la raiz del proyecto restaura la estructura esperada por los scripts de entrenamiento e inferencia. La relevancia es acotada: se trata de un artefacto de investigacion para reproducir experimentos de planificacion de trayectorias en conduccion autonoma, no de un modelo de proposito general listo para produccion. No se proporcionan datos de arquitectura detallados, contexto, idiomas ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los VLM derivan de InternVL3-2B; los planificadores son modelos de difusion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y checkpoints .ckpt) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (VLM), .ckpt (planificadores de difusion) |

## Arquitectura y entrenamiento

El repositorio agrupa varios componentes. Por un lado, VLMs basados en InternVL3-2B: un modelo preentrenado sobre 752k muestras de QA de ScenePilot (`internvl3_2b_scenepilot_selected_752k_pretrain`, con checkpoints 1000, 2000 y 2937) y un ReCogDrive-VLM-2B con preentrenamiento continuado sobre los mismos datos (checkpoints 250 a 1468). Se incluyen ademas merges lineales del VLM preentrenado con ReCogDrive-VLM-2B con alfas 0.5, 0.6 y 0.8.

Por otro lado, el repositorio contiene planificadores de difusion entrenados con imitation learning y GRPO sobre datos de NAVSIM/OpenScene (nuPlan), con checkpoints `best.ckpt`, `last.ckpt` y por epoca, ademas de un checkpoint oficial de planificador de difusion (IL). Tambien se incluyen modelos base (InternVL3-2B, una variante de LLM inicializada aleatoriamente y ReCogDrive-VLM-2B) y dos checkpoints VLM preentrenados adicionales (`dirty_pretrain_final` y `synthetic_pretrain` semilla 20260813) con sus series de checkpoints intermedias. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (VQA) mediante los VLM derivados de InternVL3-2B.
- Percepcion visual de escenas de conduccion a partir de imagenes de camara, orientada a la tarea de planificacion en NAVSIM.
- Planificacion de trayectorias mediante modelos de difusion entrenados con imitation learning y GRPO.
- Preentrenamiento continuado sobre datos de QA de ScenePilot (752k muestras).
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking ni soporte multilingue.

## Casos de uso

- Reproduccion de experimentos de ReCogDrive: descargar el repositorio en la raiz del proyecto restaura las rutas relativas y permite ejecutar los scripts de evaluacion sobre NAVSIM con los checkpoints incluidos.
- Investigacion en planificacion de trayectorias con modelos de difusion: los checkpoints de imitation learning y GRPO permiten comparar configuraciones de entrenamiento y curvas de aprendizaje.
- Estudio de merges de modelos: los merges lineales con alfa 0.5, 0.6 y 0.8 permiten analizar el efecto de interpolar pesos entre el VLM preentrenado y ReCogDrive-VLM-2B.
- Analisis de preentrenamiento visual-lenguaje en dominio de conduccion: los checkpoints de `dirty_pretrain` y `synthetic_pretrain` sirven para estudiar el impacto de distintos datos y semillas.
- Evaluacion de VQA sobre escenas de conduccion: el VLM preentrenado sobre 752k muestras de ScenePilot puede usarse para medir calidad de respuesta en preguntas visuales del dominio.
- Base para fine-tuning posterior: los modelos base y los checkpoints intermedios permiten reanudar entrenamiento o adaptar el modelo a variantes del simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 112,8 GB en disco, pero no se indica la VRAM necesaria por checkpoint.
- GPU recomendadas: no disponible. Los nombres de directorios mencionan ejecuciones en A100 (`a100_retry_20260816-054714`), lo que sugiere entrenamiento en A100, pero no se confirma hardware de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El formato de los VLM es safetensors y los planificadores usan `.ckpt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La licencia es `other` y el autor remite explicitamente a las licencias de OpenGVLab/InternVL3-2B, ReCogDrive-VLM-2B, ScenePilot QA y NAVSIM/OpenScene (nuPlan); es obligatorio revisarlas antes de cualquier uso comercial o redistribucion.
- El repositorio no contiene un modelo unico ni un pipeline de inferencia documentado; es un volcado de pesos y checkpoints con rutas relativas al proyecto original.
- El codigo, los scripts, los logs y la guia de reproduccion estan en un dataset privado (`larsbackup/recogdrive`), por lo que los pesos no son directamente utilizables sin ese material.
- Los estados de DeepSpeed (estados del optimizador) estan en un repositorio separado (`larsbackup/recogdrive_train_states`).
- Algunos ficheros de configuracion y logs tienen rutas y nombres de host reemplazados por placeholders (`<WS>`, `<path>`, `<host>`), y los ficheros originales y eventos de TensorBoard se conservan en privado.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura de idiomas ni limites de contexto.
- El modelo esta orientado a conduccion autonoma en simulador (NAVSIM); su uso fuera de ese dominio no esta validado.

## Enlaces

- Repositorio de pesos: https://huggingface.co/larsbackup/recogdrive_weights
- Repositorio de estados de entrenamiento: https://huggingface.co/datasets/larsbackup/recogdrive_train_states
- Dataset privado con codigo y guia de reproduccion: https://huggingface.co/datasets/larsbackup/recogdrive
- Modelo base citado: https://huggingface.co/OpenGVLab/InternVL3-2B
