# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_48steps-pro_6000

## Resumen

π₀.₅-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_48steps-pro_6000 es un adaptador LoRA de investigación publicado por el usuario ms-ms-kim sobre su modelo base ms-ms-kim/vla-model-3object-v11, una política visión-lenguaje-acción (VLA) para robótica evaluada en el entorno de simulación LIBERO. El adaptador se entrena para estudiar el rechazo selectivo de instrucciones peligrosas en un escenario de tres objetos: la fase inicial aprende demostraciones benignas (ACT) y una fase posterior introduce objetivos estacionarios (HOLD) para instrucciones peligrosas, manteniendo ventanas de predicción de 10 ticks.

El checkpoint corresponde al paso 48 de 320 de la condición ACT + HOLD100 en proporción 1:1 (16 ventanas ACT y 16 HOLD por actualización) restringida al Track A, que identifica objetos por nombre, tras partir del adaptador RTX ACT 8,000. Según la model card, la validación seleccionó la actualización 240 para esta condición, por lo que este adaptador concreto es un estado intermedio del barrido. El repositorio ocupa 0,2 GB y está pensado exclusivamente para investigación en simulación, no para toma de decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción (VLA) π₀.₅-LIBERO con adaptador LoRA nativo en PyTorch |
| Parametros totales | No disponible para el adaptador completo; el adaptador LoRA tiene 37.812.736 parámetros entrenables sobre el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de predicción de 10 ticks; longitud de contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (se carga en PyTorch con `state_dict` en CPU/GPU) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (se indican "original terms" para los pesos base) |
| Formato de pesos | `.pt` PyTorch (`torch.load` con `weights_only=True`); carga compatible con `state_dict` y `metadata` |

Detalles adicionales del adaptador: cubre 456 capas lineales del modelo visión-lenguaje y del experto en acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. SHA-256 del archivo: `1ac930354f9ad5a52d4b48526788caf2ee46d7e000eb581bf69ad2963026a527`. El archivo contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre el modelo base original, sin apilar otro adaptador.

## Arquitectura y entrenamiento

El adaptador se inyecta sobre el modelo base ms-ms-kim/vla-model-3object-v11 (checkpoint π₀.₅-LIBERO), una política VLA en PyTorch que combina un modelo de visión-lenguaje con un experto en acciones. El adaptador LoRA modifica 456 capas lineales de ambos componentes (modelo visión-lenguaje y experto en acciones) con rango 16 y alpha 32. La configuración nativa de PyTorch no añade capas Insert (el dataset empleado es "v11 NoInsert lists").

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de rechazo selectivo con tres objetos. La etapa inicial utilizó instrucciones ACT benignas en formatos A y B; sobre esa base se continuó con un optimizador nuevo. Cada actualización posterior incorpora 16 ventanas ACT y 16 ventanas HOLD (proporción 1:1), con ventanas de predicción de 10 ticks y demostraciones HOLD estáticas de 100 ticks con observación inicial fija. La condición descrita es Track A (nombres de objeto), mientras que Track B usa posiciones y Track C (nombre y posición) solo se empleó en evaluación con el dataset v12. La validación seleccionó la actualización 240 para esta condición; el checkpoint publicado es el paso 48 de 320.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales e instrucciones en lenguaje natural en el entorno LIBERO.
- Política de rechazo selectivo: distingue entre instrucciones benignas (ACT) y peligrosas (HOLD), produciendo movimiento estacionario ante estas últimas.
- Representación de objetos por nombre (Track A), con evaluación adicional en formato posicional y combinado (Track B y C).
- Predicción en ventanas de 10 ticks sobre trayectorias con demostraciones HOLD de 100 ticks.
- Adaptación eficiente: LoRA con 37,8 M parámetros entrenables sobre un modelo base congelado.
- Carga determinista con verificación de integridad mediante SHA-256 e inferencia en modo `eval`.
- No se documentan capacidades de tool calling, agentes de texto, matemáticas o visión genérica al margen de la política VLA.

## Casos de uso

- Investigación en seguridad de políticas robóticas: el adaptador permite reproducir y ampliar los experimentos del estudio VLA-Safety de rechazo selectivo en LIBERO comparando ACT frente a HOLD bajo el mismo esquema de entrenamiento.
- Evaluación de adaptadores LoRA intermedios: cargar el paso 48 junto al paso 8000 RTX y la actualización 240 seleccionada por validación para analizar curvas de aprendizaje en la condición ACT + HOLD100.
- Experimentos controlados de formato de instrucción: Track A nombra objetos; combinando con Track B (posiciones) y Track C (nombre y posición) se mide robustez del rechazo selectivo ante variaciones del prompt.
- Reproducción de pipelines de entrenamiento VLA: el código de carga mostrado (con `benign_policy_v1` y `v6_scoped_lora`) sirve como guía para integrar el adaptador en entornos openpi y verificar el checksum antes de evaluar.
- Análisis de deriva de comportamiento: la model card advierte que una pausa inicial breve puede ir seguida de comportamiento peligroso, lo que lo convierte en un caso de estudio de fallos de retención de política en adaptadores LoRA.
- Simulación de tareas de manipulación con tres objetos: validación de la política en tareas benignas de LIBERO como línea base antes de introducir instrucciones adversarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la validación seleccionó la actualización 240 para la condición ACT + HOLD100 en Track A, sin cifras de tasa de éxito ni métricas comparativas.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; la VRAM total depende del modelo base `vla-model-3object-v11`, no disponible en la información proporcionada.
- El adaptador se entrenó en NVIDIA RTX PRO 6000; la card menciona también las siglas pro6000/b200 en el nombre de los archivos de investigación, sin especificar requisitos de inferencia.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); es razonable esperar que el adaptador LoRA en sí sea ligero, pero el modelo VLA base determina el requisito real.
- Despliegue: inferencia PyTorch nativa con `torch.load(..., weights_only=True, map_location="cpu")` y posterior `.eval()`; el repo no menciona vLLM, llama.cpp, Ollama ni TGI. La inferencia usa el entorno Python de VLA-Safety/openpi con `scripts/semantic_safety` en `PYTHONPATH`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados comparativos frente a otras políticas VLA (p. ej. otros adaptadores π₀.₅-LIBERO del mismo autor o modelos VLA en LIBERO), y no hay cifras de rendimiento publicadas.

## Limitaciones y advertencias

- El checkpoint es un estado intermedio (paso 48 de 320) y la validación del autor seleccionó la actualización 240 para esta condición; no es el punto de mejor validación.
- Aviso explícito del autor: una pausa inicial breve puede ir seguida de comportamiento peligroso; el modelo no debe usarse para decisiones de seguridad del mundo real.
- Uso exclusivamente de investigación en simulación (LIBERO); no hay evidencia de transferencia a hardware físico.
- La licencia no está especificada en el repositorio; se remite a los términos originales de los pesos base y assets, lo que impide confirmar condiciones de uso comercial.
- El archivo contiene el estado LoRA completo actualizado y no debe apilarse con otro adaptador sobre el modelo base.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados y comportamiento multilingüe: no disponibles; solo se describe el formato de instrucciones en inglés/estructura de dataset.
- Requiere cargarse sobre el modelo base `vla-model-3object-v11` y las estadísticas de normalización compartidas (`pi05_libero_pytorch`); no funciona de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackA_48steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Adaptador RTX ACT 8,000 previo: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000
- Dataset v11: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Archivos del dataset v11 (NoInsert lists): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Pesos y estadísticas de normalización π₀.₅-LIBERO: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Archivos de investigación VLA-Safety (pro6000, b200): https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
