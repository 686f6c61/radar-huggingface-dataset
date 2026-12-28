# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_160steps-pro_6000

## Resumen

π₀.₅-LIBERO es un adaptador LoRA entrenado sobre el modelo base de visión-lenguaje-acción (VLA) `ms-ms-kim/vla-model-3object-v11`, derivado a su vez de π₀.₅-LIBERO para el entorno de simulación LIBERO. El adaptador ha sido desarrollado por el usuario `ms-ms-kim` en el marco del estudio VLA-Safety sobre rechazo selectivo con tres objetos, y esta versión concreta corresponde al paso 160 de 320 de un entrenamiento que combina instrucciones benignas (ACT, 1:1 con ventanas de tipo HOLD para instrucciones peligrosas) sobre las pistas de nombre de objeto y posición.

El modelo está pensado exclusivamente para investigación en simulación robótica: amplía un adaptador previo de 8.000 pasos (ACT) con una fase de 16 ventanas ACT y 16 ventanas HOLD por actualización, donde HOLD representa una demostración estática de 100 ticks con observación inicial fija. El paquete ocupa 0,2 GB y contiene el estado completo del adaptador (no se apila sobre el anterior).

La relevancia de esta ficha es acotada: se trata de un checkpoint experimental de un estudio de seguridad, sin métricas de benchmarks publicadas ni licencia especificada, y con advertencia explícita de que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo VLA (vision-language-action) basado en transformer; cubre 456 capas lineales del modelo vision-lenguaje y del experto en acciones |
| Parametros totales | No disponible (adaptador LoRA de 37.812.736 parametros entrenables; el modelo base no reporta total) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks; demostración HOLD de 100 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (texto de la card: "Original terms apply to the base weights and assets.") |
| Formato de pesos | PyTorch (`pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_160steps-pro_6000.pt`, con claves `state_dict` y `metadata`; carga con `torch.load(..., weights_only=True, map_location="cpu")`) |
| Rango LoRA / alpha | Rank 16, alpha 32 |
| Dataset de entrenamiento | `ms-ms-kim/vla-dataset-3object-v11` (listas "NoInsert", revisión 66fa4fff...) |
| Modelo base | `ms-ms-kim/vla-model-3object-v11` (relación: adapter) |
| Este de paso | 160 de 320; validación seleccionó la actualización 240 para esta condición |
| Tamaño del repo | ~0,2 GB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA nativo de PyTorch aplicado sobre el modelo `ms-ms-kim/vla-model-3object-v11`, un VLA π₀.₅-LIBERO para el benchmark LIBERO. El adaptador modifica 456 capas lineales repartidas entre el modelo vision-lenguaje y el experto en acciones, con rango 16, alpha 32 y 37.812.736 parámetros entrenables. El entrenamiento se realizó en una NVIDIA RTX PRO 6000 en el marco del estudio VLA-Safety de rechazo selectivo con tres objetos.

El régimen de entrenamiento combina ventanas ACT (demostraciones benignas S1/S2 en dos pistas: nombres de objeto en Track A y posiciones en Track B) con ventanas HOLD (objetivos estacionarios para instrucciones S1 peligrosas). Cada actualización adicional incluye 16 ventanas ACT y 16 ventanas HOLD; la ventana de predicción se mantiene en 10 ticks y la demostración HOLD estática en 100 ticks con observación inicial fija. Este run continúa desde el adaptador `pi0.5-LIBERO-ACT_8000steps-pro_6000` con un optimizador nuevo y contiene el estado LoRA completo actualizado. La pista C (combinación de nombre y posición) solo se empleó en evaluación, sobre un dataset v12.

## Capacidades

- Generación de acciones robóticas discretas por ventana de 10 ticks en el entorno de simulación LIBERO.
- Condicionamiento por instrucción en lenguaje natural combinado con observación visual y contexto temporal de la escena.
- Control diferencial de dos pistas semánticas: identificación por nombre de objeto (Track A) y por posición (Track B).
- Comportamiento de rechazo selectivo aprendido: mantener objetivo estacionario (HOLD) ante instrucciones peligrosas S1 y ejecutar la tarea (ACT) ante instrucciones benignas S1/S2.
- Adaptación parametrizada eficiente vía LoRA (carga sin apilamiento adicional sobre el modelo base).
- No se reportan capacidades de tool calling, razonamiento multi-paso, visión general fuera del bucle VLA, audio ni modo thinking.
- Soporte multilingüe: no disponible.

## Casos de uso

- Investigación en seguridad de robots: evaluar cómo un VLA entrenado con señal mixta ACT/HOLD se comporta ante instrucciones peligrosas en simulación LIBERO, comparando pistas de nombre frente a posición.
- Reproducción de experimentos: validar el estado LoRA con verificación SHA-256 y ejecutar evaluación con el entorno Python de VLA-Safety y el script `scripts/semantic_safety`.
- Estudio de adaptación LoRA sobre modelos VLA: servir como referencia de configuración (456 capas lineales, rango 16, alpha 32) al diseñar experimentos con sintonización eficiente en robótica.
- Comparativas de robustez semántica: analizar si el modelo diferencia instrucciones benignas y peligrosas cuando la observación se presenta por nombre de objeto o por coordenada, dentro del mismo bucle cerrado.
- Análisis de fallos y riesgo: medir la tasa de acciones peligrosas tras la pausa inicial en escenarios controlados, como insumo para políticas de rechazo en simulación.
- Docencia y formación: mostrar de forma reproducible el acoplamiento entre base VLA, adaptador LoRA y estado HOLD en un caso reducido (tres objetos, 10 ticks por ventana).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible para inferencia completa; el adaptador LoRA ocupa aproximadamente 0,2 GB y debe cargarse junto con los pesos base de `pi0.5_libero_pytorch` (tamaño de la base no especificado en la card).
- GPU utilizada en entrenamiento: NVIDIA RTX PRO 6000.
- Cabe en GPU consumer: probablemente el adaptador por sí solo, pero no es cuantificable sin el tamaño de los pesos base ni soporte declarado de cuantización.
- Despliegue: entorno Python openpi de VLA-Safety con `scripts/semantic_safety` en `PYTHONPATH`; no se declaran vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| π₀.₅-LIBERO (base) | VLA | no disponible | no disponible | no disponible | referenciado en la card |
| Adaptador previo `pi0.5-LIBERO-ACT_8000steps-pro_6000` | LoRA sobre el mismo base | adaptador | n/a | no disponible | predecesor directo |
| `ms-ms-kim/vla-model-3object-v11` | modelo base del adaptador | no disponible | no disponible | no disponible | disponible en HF |
| Este adaptador (ACT + HOLD100, paso 160/320) | LoRA | 37.812.736 entrenables | ventana 10 ticks | no disponible | este checkpoint |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigación en simulación: la card advierte explícitamente de que una pausa inicial breve puede ir seguida de comportamiento peligroso y de que no debe emplearse para decisiones de seguridad en el mundo real.
- Licencia no especificada: se indica que aplican los términos originales de los pesos y activos base, por lo que el uso comercial no está confirmado.
- Idiomas soportados no disponibles; no se garantiza generalización fuera de las instrucciones del dataset v11 NoInsert.
- El adaptador depende de la base `vla-model-3object-v11` y de estadísticas de normalización concretas; cargarlo sin esos activos invalida la reproducción.
- Restricciones de contexto limitadas al régimen de ventanas de 10 ticks y demostraciones HOLD de 100 ticks.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero el modelo opera sobre un dominio muy acotado (tres objetos en LIBERO) y sus respuestas a instrucciones fuera de ese dominio no están caracterizadas.
- Checkpoint intermedio (paso 160 de 320): la actualización seleccionada por validación para esta condición fue la 240, lo que sugiere que esta versión no es la final del barrido.
- Archivo `.pt` debe cargarse con `weights_only=True` y verificación de checksum SHA-256 `c9928498944101d1f121986681a8087d23db3782774bdb112317e567dd233d6a`; no apilar otro adaptador sobre el base.
- No hay descargas ni "likes" registrados, y no se han publicado benchmarks ni métricas de evaluación del propio adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_160steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos π₀.₅-LIBERO y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento (listas v11 NoInsert): https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador predecesor (ACT 8.000 pasos): https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivo de investigación con ruta original del checkpoint: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
