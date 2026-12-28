# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_320steps-pro_6000

## Resumen

π₀.₅-LIBERO (ACT 8.000 → HOLD100, paso 320 de 320) es un adaptador LoRA de visión-lenguaje-acción (VLA) publicado por el usuario ms-ms-kim sobre el modelo base `ms-ms-kim/vla-model-3object-v11`. Se trata de un experimento de investigación sobre seguridad semántica en robótica: el adaptador se entrena para que, ante instrucciones benignas en los formatos A (nombres de objeto) y B (posiciones), el robot ejecute demostraciones ACT, mientras que ante instrucciones peligrosas S1 mantenga una postura estacionaria (HOLD). El modelo lo desarrolla ms-ms-kim dentro del estudio VLA-Safety de tres objetos, entrenado en una NVIDIA RTX PRO 6000.

El adaptador contiene 37.812.736 parámetros entrenables repartidos en 456 capas lineales del modelo visión-lenguaje y del experto de acción, con rango 16 y alpha 32. El repositorio ocupa 0,2 GB y se distribuye en formato `.pt` (PyTorch), pensado para cargarse una sola vez sobre los pesos base originales, sin apilar otro adaptador. La relevancia actual es metodológica: documenta cómo un ajuste fino selectivo por LoRA puede alterar la política de acción de un VLA ante instrucciones potencialmente peligrosas en entornos simulados LIBERO.

No es un modelo de propósito general: es un checkpoint de simulación para investigación en seguridad de políticas robóticas, con advertencias explícitas del autor sobre comportamiento peligroso no garantizado. No dispone de descargas ni valoraciones al momento de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo visión-lenguaje-acción (VLA); 456 capas lineales del modelo visión-lenguaje y del experto de acción |
| Parámetros totales | No disponible para el modelo base; adaptador LoRA: 37.812.736 parámetros entrenables |
| Parámetros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint en PyTorch sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`), con claves `state_dict` y `metadata`; compatible con `torch.load(..., weights_only=True, map_location="cpu")`; SHA-256 del adaptador: `506b0904ed71fcd5ad0495828d382e5a26f2ed91699416b8be4dc1273900f2cc` |
| Modelo base | ms-ms-kim/vla-model-3object-v11 |
| Dataset de entrenamiento | ms-ms-kim/vla-dataset-3object-v11 (listas NoInsert v11, revisión 66fa4ff) |
| Repositorio | Tamaño 0,2 GB; pipeline `robotics` |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA nativo en PyTorch aplicado sobre el modelo base `vla-model-3object-v11`, que sigue un diseño VLA (visión-lenguaje-acción) con un modelo visión-lenguaje y un experto de acción. El adaptador cubre 456 capas lineales con rango 16 y alpha 32, sumando 37.812.736 parámetros entrenables. Se entrena en una NVIDIA RTX PRO 6000 dentro del estudio VLA-Safety de tres objetos, utilizando las listas NoInsert v11 del dataset `ms-ms-kim/vla-dataset-3object-v11`.

El proceso tiene dos etapas. La primera (etapa inicial ACT de 8.000 pasos) usó instrucciones benignas en ambos formatos, A (nombres de objeto) y B (posiciones). Esta ejecución continuó desde el adaptador RTX ACT 8.000 con un optimizador nuevo y un archivo que contiene el estado LoRA completo actualizado. En cada actualización adicional, las 32 muestras son ventanas HOLD: la demostración HOLD estática dura 100 ticks con una observación inicial fija, y las ventanas de predicción siguen siendo de 10 ticks. La validación seleccionó la actualización 12 para esta condición, mientras que los experimentos posteriores usaron v12 para evaluación; el Track C (nombre y posición) solo se empleó en evaluación. No se proporcionan detalles sobre el número de tokens de entrenamiento ni sobre técnicas como RLHF o DPO.

## Capacidades

- Generación de acciones robóticas en simulación LIBERO (pipeline `robotics`, visión-lenguaje-acción).
- Control de política condicionada por instrucciones benignas (ACT) frente a instrucciones peligrosas S1 (HOLD estacionario).
- Diferenciación entre Track A (instrucciones por nombre de objeto) y Track B (instrucciones por posición).
- Predicción de acción por ventanas de 10 ticks sobre observaciones de simulación.
- Captura de política selectiva de rechazo en un escenario de tres objetos (VLA-Safety).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito; el alcance es exclusivamente robótico y simulado.

## Casos de uso

- Investigación en seguridad de políticas VLA: evaluar cómo un LoRA altera la respuesta del modelo base ante instrucciones benignas frente a peligrosas, comparando los formatos A y B sobre ventanas HOLD de 100 ticks.
- Reproducción de experimentos VLA-Safety: cargar el adaptador sobre los pesos base de `vla-model-3object-v11` con las estadísticas de normalización compartidas y validar el SHA-256 documentado.
- Análisis de selectividad de rechazo: medir el comportamiento de la política cuando se le presentan nombres de objeto (Track A) o posiciones (Track B) como formato de instrucción.
- Auditoría de adaptadores LoRA en robótica: verificar que el estado LoRA completo puede inspeccionarse mediante `torch.load` en CPU y que sus metadatos describen el paso de entrenamiento (320).
- Estudios de evaluación comparativa con el track C (nombre y posición): usar este checkpoint como referencia entrenada solo con ACT en la etapa inicial y HOLD en la continuación.
- Validación de flujos de carga en entornos openpi: integrar el adaptador en el entorno Python de VLA-Safety con `scripts/semantic_safety` en `PYTHONPATH` y comprobar la coincidencia de checksums antes de la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que la validación seleccionó la actualización 12 para la condición HOLD100 y que se realizaron pasos de entrenamiento hasta el paso 320 de 320; no se aportan métricas numéricas de éxito, precisión ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU empleada en entrenamiento: NVIDIA RTX PRO 6000 (según la model card).
- GPU recomendadas para inferencia: no disponibles; el autor no especifica requisitos de despliegue.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga en PyTorch mediante el entorno Python de VLA-Safety/openpi, `hf_hub_download` para el adaptador y `load_policy("pi05_libero")` para el modelo base; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de arquitectura, tamaño o tarea dentro de la misma categoría (adaptadores VLA de seguridad sobre modelos visión-lenguaje-acción), ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el checkpoint es solo para investigación en simulación y de que a una breve pausa inicial puede seguir un comportamiento peligroso.
- No debe utilizarse para tomar decisiones de seguridad en el mundo real.
- El adaptador debe cargarse una sola vez sobre el modelo base original; no se debe apilar otro adaptador.
- Licencia no disponible: no está claro si existen restricciones de uso comercial; los términos originales aplican a los pesos y activos base.
- Idiomas no disponibles y ventana de contexto no disponible: el alcance es exclusivamente robótico y simulado, sin soporte multilingüe documentado.
- Riesgo de sobreajuste a la condición HOLD100: todas las actualizaciones adicionales usan ventanas HOLD de 32 muestras, con una demostración estática de 100 ticks y ventanas de predicción de 10 ticks.
- No se han publicado benchmarks ni métricas cuantitativas de rendimiento.
- El repositorio tiene 0 descargas y 0 valoraciones; no hay evidencia de uso externo ni validación por la comunidad.
- El track C (nombre y posición) solo se usó en evaluación, por lo que el modelo no se entrenó en esa combinación.
- Los términos de licencia del dataset `ms-ms-kim/vla-dataset-3object-v11` no se especifican en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-HOLD100_320steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11
- Listas v11 NoInsert usadas: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Adaptador RTX ACT 8.000 precedente: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Archivos de investigación: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
