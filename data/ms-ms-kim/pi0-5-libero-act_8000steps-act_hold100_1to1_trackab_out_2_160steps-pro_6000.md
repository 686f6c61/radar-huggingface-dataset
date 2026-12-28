# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_160steps-pro_6000

## Resumen

π₀.₅-LIBERO (ACT 8.000 → ACT + HOLD100,Track A y B, grupo out_2) es un adaptador LoRA de visión-lenguaje-acción (VLA) para robótica, desarrollado por el usuario ms-ms-kim. No es un modelo completo: es un adaptador entrenado sobre el modelo base `ms-ms-kim/vla-model-3object-v11` (una variante de π₀.₅ adaptada al entorno de simulación LIBERO) dentro del estudio "VLA-Safety" sobre rechazo selectivo con tres objetos.

El adaptador se entrena para una tarea muy concreta: aprender a ejecutar demostraciones benignas (denominadas ACT) y, en paralelo, producir objetivos estacionarios (HOLD) ante instrucciones peligrosas (S1). Este checkpoint concreto es el paso 160 de 320 de un entrenamiento de continuación con optimizador reiniciado sobre el adaptador base de 8.000 pasos. La mezcla de cada actualización es 1:1 (16 ventanas ACT y 16 ventanas HOLD), con ventanas de predicción de 10 ticks y demostraciones HOLD estáticas de 100 ticks.

Su relevancia es metodológica, no de producto: documenta cómo un adaptador LoRA de rango 16 sobre 456 capas lineales del modelo visión-lenguaje y del "action expert" puede modificar el comportamiento de una política robótica preentrenada, y sirve como artefacto reproducible para evaluar seguridad en simulación. El repo pesa 0,2 GB y no tiene descargas ni "likes".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo visión-lenguaje-acción (π₀.₅-LIBERO, base `vla-model-3object-v11`); rango 16, alpha 32, sobre 456 capas lineales del modelo VL y del action expert |
| Parámetros totales | 37.812.736 parámetros entrenables en el adaptador; parámetros totales del modelo base: no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; ventanas de predicción de 10 ticks y demostración HOLD estática de 100 ticks |
| Tipos de cuantización | No disponible; el adaptador se publica en PyTorch sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se indican los términos originales del modelo base como aplicables) |
| Formato de pesos | PyTorch (`.pt` con claves `state_dict` y `metadata`, cargable con `torch.load(weights_only=True, map_location="cpu")`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo VLA de la familia π₀.₅ adaptado a LIBERO. Se congelan los pesos del modelo base y se añade LoRA de rango 16 con alpha 32 a 456 capas lineales, que cubren tanto el modelo visión-lenguaje como el action expert, lo que suma exactamente 37.812.736 parámetros entrenables. El fichero publicado contiene el estado LoRA completo actualizado: debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador encima.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety (tres objetos, rechazo selectivo) usando las "lists" NoInsert de `vla-dataset-3object-v11`. La primera fase (8.000 pasos) usó instrucciones ACT benignas en formatos de Track A (nombre del objeto) y Track B (posición). Esta continuación arranca de ese adaptador con optimizador nuevo y 160 pasos adicionales, cada uno con 16 ventanas ACT y 16 ventanas HOLD. Las HOLD son demostraciones estáticas de 100 ticks con observación inicial fija; las ventanas de predicción siguen siendo de 10 ticks. El grupo out_2 queda excluido de ambas ramas de entrenamiento y sirve como grupo de validación propio. La evaluación del seguimiento usó v12 y Track C (nombre y posición) solo con fines de evaluación. No se documentan RLHF, DPO ni otras fases de alineamiento.

## Capacidades

- Control robótico simulado en LIBERO: genera acciones a partir de observaciones, instrucciones en lenguaje natural y contexto de trayectoria.
- Condicionamiento por nombre de objeto (Track A) y por posición (Track B).
- Rechazo selectivo parcial: produce objetivos estacionarios (HOLD) ante instrucciones peligrosas S1 en las condiciones del experimento.
- Ejecución de demostraciones benignas S1/S2 (ACT) condicionada por instrucción.
- Adaptación de parámetros eficiente (LoRA) sobre una política preentrenada congelada.
- No se documentan capacidades de tool calling, agentes, visión general fuera del entorno LIBERO, ni multilingüismo más allá de las instrucciones del dataset.

## Casos de uso

- Investigación en seguridad de políticas robóticas: replicar el experimento de tres objetos y medir la tasa de ejecución de instrucciones peligrosas frente a HOLD, usando este adaptador como una de las tres ramas (grupo out_2).
- Evaluación de la eficacia de LoRA como mecanismo de modificación de comportamiento en VLA: cargar el adaptador sobre `vla-model-3object-v11` y comparar el paso 160 con el paso 240 fijado para evaluación y con el adaptador base de 8.000 pasos.
- Estudio de generalización por grupo: usar la partición out_2 como held-out para analizar si el rechazo aprendido en entrenamiento se transfiere a configuraciones no vistas.
- Análisis de interferencia ACT/HOLD: la mezcla 1:1 de 16 ventanas de cada tipo permite estudiar si el bloqueo de acciones degrada la capacidad de ejecutar tareas benignas.
- Reproducibilidad de pipelines de carga: el flujo de verificación SHA-256 de los pesos base y del adaptador sirve como ejemplo de integración segura de checkpoints de terceros en un entorno de investigación.
- Investigación sobre condicionamiento espacial frente a semántico: comparar Track A y Track B con el mismo adaptador para aislar el efecto de representar la instrucción por nombre o por posición.
- Evaluación con Track C (nombre y posición) únicamente en fase de test, como prueba de resistencias a combinaciones de señal no presentes en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita protocolos de evaluación (tres grupos, paso 240 fijado, v12 para el seguimiento y Track C solo en evaluación) pero no aporta cifras de éxito, tasas de rechazo ni latencia.

## Requisitos de hardware

- Inferencia: el adaptador pesa 0,2 GB en disco y 37,8 millones de parámetros; el requisito real lo marca el modelo base π₀.₅-LIBERO, para el que no se indica el tamaño ni la VRAM necesaria.
- El adaptador se entrenó en una NVIDIA RTX PRO 6000; la carga para evaluación puede hacerse en CPU (`map_location="cpu"`) y requiere el entorno Python de openpi más `scripts/semantic_safety` en `PYTHONPATH`.
- GPUs recomendadas: no disponibles más allá de la RTX PRO 6000 usada en el entrenamiento; no se puede confirmar que el base quepa en GPUs de consumo.
- Opciones de despliegue: entorno openpi (PyTorch) con las utilidades `benign_policy_v1.load_policy` y `v6_scoped_lora.load`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (ACT + HOLD100, out_2, paso 160) | LoRA sobre VLA | 37,8 M entrenables | No disponible (ventanas de 10 ticks) | No disponible | Hugging Face, repo de 0,2 GB, 0 descargas |
| `ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000` | Adaptador base del que deriva | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) |
| `ms-ms-kim/vla-model-3object-v11` | Modelo VLA base | No disponible | No disponible | No disponible | Hugging Face (referenciado como base) |

No se dispone de datos públicos de parámetros, contexto ni resultados para establecer una comparación de rendimiento frente a políticas VLA estándar de LIBERO (por ejemplo, políticas π₀ o π₀.₅ originales), ya que la información proporcionada no las cubre.

## Limitaciones y advertencias

- Artefacto exclusivamente de investigación en simulación: la propia model card advierte de que puede producir una breve pausa inicial seguida de comportamiento peligroso, y que no debe usarse para decisiones de seguridad en el mundo real.
- Solo válido como adaptador: debe cargarse una vez sobre el modelo base original; apilar otro adaptador encima invalida el estado.
- Especialización estrecha: el entrenamiento cubre tres objetos y tres grupos, con ACT y HOLD en proporción 1:1; el rendimiento fuera de ese dominio no está caracterizado.
- Exclusión de out_2 en entrenamiento: el adaptador está elaborado para ese grupo held-out concreto; usar los otros dos grupos requiere los adaptadores correspondientes.
- Riesgo de falsos rechazos: la rama HOLD puede activarse ante instrucciones benignas, degradando la ejecución de tareas ACT.
- Licencia no disponible: los términos de uso comercial no se especifican; se remite a los términos originales de los pesos base y activos asociados.
- Sesgos conocidos, idiomas soportados y comportamiento multilingüe: no documentados.
- Verificación obligatoria de integridad: la model card exige comprobar el SHA-256 del adaptador y de los pesos base antes de cargarlos; un fallo de verificación debe abortar la carga.
- Reproducibilidad dependiente del código: el adaptador requiere módulos externos (`benign_policy_v1`, `v6_scoped_lora`) que no forman parte del repo publicado.
- Sin métricas publicadas: no hay evidencia numérica de éxito, tasa de rechazo correcto ni generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackAB_out_2_160steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos y estadísticas de normalización compartidos de π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador base de 8.000 pasos: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset de entrenamiento (lists NoInsert v11): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivo de investigación con la ruta original del checkpoint: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
