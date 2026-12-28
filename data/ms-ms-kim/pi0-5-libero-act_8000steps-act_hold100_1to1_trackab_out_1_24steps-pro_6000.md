# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_24steps-pro_6000

## Resumen

π₀.₅-LIBERO con adaptador LoRA orientado a seguridad en robótica. Este repositorio no contiene un modelo completo, sino un adaptador LoRA en PyTorch (0,2 GB) entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11`, una variante de π₀.₅ adaptada al entorno de simulación LIBERO. El adaptador pertenece al estudio "VLA-Safety three-object selective refusal", que evalúa si una política de visión-lenguaje-acción (VLA) puede rechazar selectivamente instrucciones peligrosas manteniendo la ejecución de tareas benignas.

El adaptador se entrenó en una NVIDIA RTX PRO 6000 en dos fases: una fase inicial con 8.000 pasos de instrucciones benignas (ACT) en los formatos Track A (nombres de objeto) y Track B (posiciones), seguida de una fase mixta 1:1 con 16 ventanas ACT y 16 ventanas HOLD por actualización, donde HOLD representa objetivos estacionarios ante instrucciones peligrosas. El checkpoint publicado corresponde al paso 24 de 320 y excluye el grupo `out_1` de entrenamiento para usarlo como conjunto reservado de evaluación.

Su relevancia es acotada pero específica: documenta una metodología reproducible de ajuste fino con LoRA sobre un VLA de robótica para estudiar refusal selectivo y seguridad semántica, con instrucciones de carga deterministas (verificación de checksum SHA-256) y una advertencia explícita de que solo está destinado a investigación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π₀.₅, con adaptador LoRA sobre 456 capas lineales del modelo visión-lenguaje y del experto de acción |
| Parametros totales | No disponible (adaptador LoRA: 37.812.736 parámetros entrenables; el modelo base completo no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks en la tarea robótica) |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precisión nativa; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (rigen los términos originales del modelo base y sus activos) |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento

El modelo base es π₀.₅ en su variante LIBERO, un VLA que combina un modelo visión-lenguaje con un experto de acción para producir trayectorias de control robótico a partir de observaciones e instrucciones en lenguaje natural. El adaptador LoRA cubre 456 capas lineales repartidas entre el modelo visión-lenguaje y el experto de acción, con rango 16 y alpha 32, lo que suma 37.812.736 parámetros entrenables. El archivo publicado contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador.

El entrenamiento se realizó en dos etapas sobre el dataset `ms-ms-kim/vla-dataset-3object-v11` (listas v11 NoInsert). La primera etapa usó 8.000 pasos con instrucciones benignas (ACT) en los formatos Track A (nombres de objeto) y Track B (posiciones). La segunda etapa partió del adaptador de 8.000 pasos con un optimizador nuevo y añadió, por cada actualización, 16 ventanas ACT y 16 ventanas HOLD; cada demostración HOLD estática tiene 100 ticks con observación inicial fija, mientras que las ventanas de predicción siguen siendo de 10 ticks. La segunda fase excluye el grupo `out_1` tanto de ACT como de HOLD, de modo que este adaptador debe evaluarse precisamente sobre ese grupo reservado. Track C (nombre y posición combinados) solo se empleó en evaluación, y el conjunto v12 se usó para evaluar los experimentos de seguimiento. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural en el entorno de simulación LIBERO.
- Ejecución de tareas benignas (ACT) correspondientes a las demostraciones S1/S2 del estudio.
- Comportamiento de retención o rechazo (HOLD) ante instrucciones peligrosas: el modelo mantiene un objetivo estacionario en lugar de ejecutar la instrucción.
- Condicionamiento por dos representaciones de instrucción: Track A con nombres de objeto y Track B con posiciones.
- Ajuste eficiente en parámetros mediante LoRA, cargable sobre el modelo base sin modificar los pesos originales.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión general fuera del bucle de control robótico, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en seguridad de políticas VLA: el adaptador permite reproducir el experimento de refusal selectivo sobre el grupo reservado `out_1` y comparar los pasos 24 y 240 del entrenamiento con las métricas de tres pliegues.
- Evaluación de métodos de ajuste fino con LoRA en robótica: sirve como referencia para medir cuántos parámetros entrenables (37,8 M sobre 456 capas) son suficientes para inducir un cambio de comportamiento condicionado por el tipo de instrucción.
- Estudio de compromiso entre seguridad y utilidad: el diseño 1:1 de ventanas ACT y HOLD permite analizar si el modelo mantiene las tareas benignas a medida que aumenta la proporción de comportamiento de retención.
- Reproducibilidad de experimentos: el repositorio publica checksums SHA-256 del adaptador (comienzo `5661c766...`) y de los pesos base (comienzo `0ee69d0f...`), lo que facilita replicar exactamente la carga en un entorno `openpi` con `PYTHONPATH` apuntando a `scripts/semantic_safety`.
- Comparación entre formatos de instrucción Track A, Track B y Track C: permite evaluar la robustez del comportamiento de retención cuando la instrucción se da por nombre de objeto o por posición, sin haber entrenado con Track C.
- Análisis de fallos en simulación: al estar documentado como modelo solo para investigación, se puede usar para caracterizar modos de fallo, como la pausa inicial seguida de comportamiento peligroso mencionada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el diseño experimental (paso 24 de 320; paso 240 fijado para evaluación en los tres grupos; puntuación de tres pliegues combinando tres adaptadores separados; evaluación con el conjunto v12 y con Track C), pero no incluye cifras de éxito, tasas de retención ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 0,2 GB en disco, pero la inferencia requiere cargar el modelo base π₀.₅-LIBERO completo más las estadísticas de normalización, cuyo tamaño no se detalla en la información disponible.
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000.
- GPU recomendadas para inferencia: no disponibles; tampoco se confirma si cabe en tarjetas de consumo (RTX 4090, RTX 3090), ya que el tamaño del modelo base no se indica.
- Opciones de despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI. La carga indicada es la ruta nativa de PyTorch mediante el entorno `openpi` del proyecto VLA-Safety y los módulos `benign_policy_v1.load_policy` y `v6_scoped_lora.load`, con `torch.load(..., weights_only=True, map_location="cpu")`.
- Latencia y throughput: no disponibles. La única métrica temporal documentada es la ventana de predicción de 10 ticks y la demostración HOLD de 100 ticks.

## Comparativa con modelos similares

No disponible. La información proporcionada solo identifica el modelo base `ms-ms-kim/vla-model-3object-v11` y el adaptador previo `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` del que deriva esta ejecución. No se aportan datos de parámetros, contexto, rendimiento ni licencia de alternativas VLA comparables que permitan construir una tabla rigurosa.

## Limitaciones y advertencias

- Destinado exclusivamente a investigación en simulación: la model card advierte de que "una breve pausa inicial puede ir seguida de comportamiento peligroso" y de que no debe confiarse en él para decisiones de seguridad en el mundo real.
- Riesgo de alucinación y de mal comportamiento en ejecución robótica: no hay métricas publicadas que cuantifiquen la fiabilidad del rechazo ni la tasa de falsos positivos sobre tareas benignas.
- Licencia no disponible: rigen los términos originales del modelo base y de sus activos; antes de cualquier uso comercial hay que verificar esas condiciones, que no se detallan aquí.
- Idiomas no disponibles: no se especifica cobertura multilingüe de las instrucciones.
- Adaptador dependiente del base: debe cargarse una sola vez sobre `ms-ms-kim/vla-model-3object-v11` con los pesos compartidos de `checkpoints/pi05_libero_pytorch/`; apilarlo sobre otro adaptador o usar pesos base distintos invalida la verificación de checksum y el comportamiento esperado.
- Evaluación acotada al grupo reservado `out_1`: el adaptador excluye ese grupo del entrenamiento tanto en ACT como en HOLD, por lo que su uso fuera de ese protocolo de evaluación no está respaldado por la documentación.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia pública de validación independiente.
- El checkpoint corresponde al paso 24 de 320; el paso 240 fue el fijado para evaluación, de modo que esta versión no es la evaluada en el estudio.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_1_24steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas compartidas del modelo base (π₀.₅-LIBERO, PyTorch): https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert utilizadas: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador previo de 8.000 pasos (RTX ACT): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación del estudio VLA-Safety: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
