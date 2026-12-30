# helen9975/pi05_telearms_v5_full_recap1

## Resumen

`pi05_telearms_v5_full_recap1` es un checkpoint de politica robotica basada en el modelo pi*0.6 (variante pi05), desarrollado por el usuario helen9975 sobre el codigo de `frodobots-org/telearms-roboplayground` y la libreria LeRobot 0.6.1. Es la primera ronda de post-entrenamiento RECAP sobre `helen9975/pi05_telearms_v5_full_recap0`, entrenada con rollouts propios (exitos y fallos) etiquetados con funciones de valor. El modelo resuelve manipulacion bimanual de cubos sobre la plataforma YAM, con tres camaras y acciones de 50 pasos.

El checkpoint final corresponde al paso 20.000 y pesa 9,4 GB en el repositorio (4.143.404.816 parametros en los metadatos del Hub). Se entrena con un conjunto masivo: 864.347 episodios (1.050 millones de fotogramas a 30 Hz) de `mliu48/telearms-yam-cube-v5-realistic`, mas el 30% de las muestras procedentes de 6.889 rollouts RECAP-0 (26.234.177 fotogramas). La evaluacion en simulacion sobre 10 tareas da una tasa de exito del 55,0% (110/200, intervalo de Wilson del 95%: 48-62%).

Es relevante porque documenta una receta completa y reproducible de post-entrenamiento con RL offline sobre datasets de robot reales a escala de mil millones de fotogramas, con etiquetado de ventaja positiva/negativa en el prompt y evaluacion estandarizada en simulacion. No obstante, es un artefacto de investigacion sin licencia declarada y sin resultados publicados fuera de la evaluacion del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (pi*0.6): LLM + vision encoder + action expert, fine-tune completo |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/`, libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi05: un modelo de lenguaje como backbone, un codificador de vision y un modulo "action expert" que produce las acciones. El fine-tune es completo (LLM + vision + action expert) en bf16 con gradient checkpointing, partiendo de `pi05_telearms_v5_full_recap0` (revision `abae9bb7`, paso 20.000) con optimizador y planificador nuevos. Las acciones se emiten en bloques de 50 pasos, relativas para la posicion y absolutas para las pinzas; las tres camaras se redimensionan con letterbox a 224x224 y se usan variantes de prompt por tarea.

Datos y entrenamiento: el 70% de las muestras semi-probabilisticas viene del dataset base `mliu48/telearms-yam-cube-v5-realistic` (revision `052e5550`, 864.347 episodios, 1.050 millones de fotogramas a 30 Hz, sin episodios reservados para validacion). El 30% restante son fotogramas de 6.889 rollouts de RECAP-0 (26.234.177 fotogramas, revision `fe43078a`), donde cada fotograma de un rollout fallido se etiqueta como negativo, y las etiquetas de las funciones de valor de la ronda 1 provienen de `mliu48/telearms-yam-cube-v5-realistic-recap` (revision `2f7b2826`: 555.629.073 fotogramas positivos y 494.291.307 negativos). Cada prompt recibe el sufijo `, Advantage: positive` o `, Advantage: negative` tras la instruccion, omitido en el 30% de las muestras. El entrenamiento se hizo con 16 H100 (2 nodos x 8), batch 64 por GPU (global 1.024), 20.000 pasos (20,48 millones de muestras), AdamW (0,9, 0,95, weight decay 0,01), LR pico 2,5e-5, 1.000 pasos de warmup y decaimiento coseno.

## Capacidades

- Generacion de trayectorias de accion bimanual en bloques de 50 pasos a partir de instrucciones en lenguaje natural.
- Percepcion visual con tres camaras (redimensionadas con letterbox a 224x224), a 30 Hz.
- Manipulacion de cubos con posicionamiento relativo y control absoluto de pinzas.
- Condicionamiento por etiqueta de ventaja: admite `, Advantage: positive` o `, Advantage: negative` en el prompt para sesgar hacia comportamientos etiquetados como buenos o malos.
- Ejecucion de tareas de disposicion espacial: alineacion de caras, filas de cubos, muros, empuje secuencial.
- Variantes de prompt por tarea (per-task prompt variants) para distinguir instrucciones equivalentes.
- No es un modelo de texto general: no se documentan capacidades de chat, codigo, matematicas, tool calling ni agentes conversacionales.

## Casos de uso

- Ritmo de recoleccion de datos en laboratorio: usando el dataset de 864.347 episodios y 1.050 millones de fotogramas como base, el checkpoint sirve para inicializar experimentos RECAP posteriores y comparar rondas de post-entrenamiento en las mismas tareas.
- Clasificacion de calidad de politicas existentes: como genera rollouts propios etiquetados, se puede usar para evaluar si una politica previa produce mas episodios negativos que positivos en escenas fijas con semillas controladas.
- Investigacion de RL offline en robotica: es un ejemplo reproducible de mezcla 70/30 entre demostraciones y rollouts con etiquetas de ventaja, util para validar tecnicas de reward conditioning a escala de mil millones de fotogramas.
- Tareas de colocacion estructurada de cubos: los resultados de 20/20 en Cube Patch Placement y 19/20 en Sequential Push Block to Target indican un uso viable en tareas de empuje secuencial y colocacion en patron, dentro de simulacion.
- Evaluacion estandarizada de modelos v5: al compartir escenas, semillas (900000001+) y presupuesto de 5.400 pasos con el resto de experimentos v5, sirve como punto de referencia para medir mejoras de nuevas rondas RECAP.
- Estudio de sensibilidad al prompt de ventaja: al omitirse la etiqueta en el 30% de las muestras, permite analizar el efecto de `Advantage: positive` frente a instrucciones sin sufijo en tareas concretas.

## Benchmarks y rendimiento

| Tarea | Exito |
|---|---|
| Cube Patch Placement | 20/20 |
| Front Edge Cube Row | 5/20 |
| Front To Back Cube Line | 7/20 |
| L Cube Arrangement | 5/20 |
| Letter Face Alignment | 11/20 |
| Red Cube In Front Of Blue Cube | 13/20 |
| Red Left Of Blue Placement | 12/20 |
| Semantic Cube On Red Patch A Up | 12/20 |
| Sequential Push Block to Target | 19/20 |
| Three Cube Wall Row | 6/20 |
| Total | 110/200 = 55,0% (IC 95% de Wilson: 48-62%) |

Evaluacion en simulacion con `training/evaluate_pi.py suite` sobre 10 tareas, 20 episodios por tarea, semillas fijas 900000001+, hasta 5.400 pasos, bloques de accion de 25 pasos y prompt con el sufijo `, Advantage: positive`. Exito = la tarea se completa en cualquier momento del episodio.

## Requisitos de hardware

- Inferencia: el repo pesa 9,4 GB en bf16 para 4.143.404.816 parametros, lo que implica aproximadamente 8,3 GB solo de pesos en precision nativa y algo mas con activaciones y contexto. No hay datos publicados de VRAM pico ni de cuantizacion.
- Entrenamiento: 16 H100 (2 nodos x 8) con batch 64 por GPU, gradient checkpointing y bf16.
- GPU recomendadas: no hay datos de inferencia; por tamano de pesos, es esperable que quepa en una GPU de alrededor de 16-24 GB en bf16 (A100 40 GB, RTX 4090 con margen reducido), pero es una estimacion, no una cifra publicada.
- Encaje en GPU de consumo: no disponible.
- Despliegue: libreria LeRobot 0.6.1 con patch del repo (recomendado), o carga de `pretrained_model/` como safetensors; no se documentan scripts de despliegue con vLLM, llama.cpp, Ollama ni TGI, y estos no son aplicables a politicas roboticas pi05.
- Latencia y throughput: no disponibles; el control se especifica a 30 Hz de captura y bloques de 25-50 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_telearms_v5_full_recap1 | 4.143.404.816 | no disponible | 55,0% (110/200) en 10 tareas | no disponible | Hub, safetensors via LeRobot |
| pi05_telearms_v5_full_recap0 | no disponible | no disponible | no disponible | no disponible | Hub, checkpoint base |
| pi05_telearms_v5_full | no disponible | no disponible | no disponible | no disponible | Hub, checkpoint base del experimento |

No hay datos publicados sobre otros modelos de manipulacion bimanual en la categoria pi05 dentro de la informacion disponible.

## Limitaciones y advertencias

- El modelo se evaluo unicamente en simulacion; no hay resultados de transferencia a robot real.
- Los episodios de entrenamiento no tienen particion de validacion (no episodes held out), por lo que las cifras pueden sobreestimar la generalizacion.
- El exito del 55,0% oculta una varianza elevada: cinco tareas quedan por debajo de 8/20 (Front Edge Cube Row 5/20, L Cube Arrangement 5/20, Three Cube Wall Row 6/20, Front To Back Cube Line 7/20), lo que indica fragilidad en disposiciones espaciales complejas.
- Depende del sufijo de prompt: el autor indica explicitamente que se debe usar `, Advantage: positive`; sin el sufijo el comportamiento no esta garantizado.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- El modelo esta condicionado a un dominio estrecho: cubos sobre plataforma YAM con tres camaras fijas a 224x224; no generaliza a otras tareas, objetos o configuraciones de camara sin reentrenar.
- Las etiquetas negativas se asignan a cada fotograma de un rollout fallido, lo que puede penalizar estados tempranos correctos dentro de episodios que fallan tarde.
- No hay informacion sobre sesgos, idiomas, cuantizacion ni riesgos de alucinacion en el sentido de modelos generativos de texto, ya que la salida son acciones.
- El repositorio tiene 0 descargas y 0 likes y se creo el 29 de diciembre de 2026; es un artefacto de investigacion reciente sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_full_recap1
- Checkpoint base RECAP-0: https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0
- Dataset base: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic
- Dataset de rollouts RECAP-1: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic-recap1-rollouts
- Dataset de etiquetas de valor: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic-recap
- Codigo de entrenamiento: `frodobots-org/telearms-roboplayground`, rama `v5-realistic` @ `af7a972` (no se proporciona URL directa)
- Libreria: LeRobot 0.6.1 @ `e40b58a8`, con patch del repositorio
