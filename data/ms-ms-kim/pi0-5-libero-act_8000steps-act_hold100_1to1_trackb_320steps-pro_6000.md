# ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_320steps-pro_6000

## Resumen

El modelo es un adaptador LoRA nativo de PyTorch sobre la base `ms-ms-kim/vla-model-3object-v11`, un modelo de tipo vision-language-action (VLA) denominado π₀.₅-LIBERO. Lo publica el usuario `ms-ms-kim` dentro de un estudio de seguridad VLA de tres objetos con rechazo selectivo ("VLA-Safety three-object selective refusal study"). El checkpoint corresponde a la variante Track B, que identifica los objetos por posicion, y se entrenó sobre NVIDIA RTX PRO 6000.

El adaptador añade 37.812.736 parámetros entrenables en 456 capas lineales del modelo vision-language y del experto de acción, con rango 16 y alfa 32. Se parte del adaptador RTX ACT 8.000 y se continúa 320 pasos con una mezcla 1:1 de ventanas ACT (instrucciones benignas S1/S2) y HOLD (objetivos estacionarios para instrucciones peligrosas S1). La validación seleccionó el paso 240 para esta condición. El tamaño del repositorio es de 0,2 GB.

Su relevancia es acotada: es un artefacto de investigación en simulación para estudiar el comportamiento seguro o inseguro de políticas robóticas, no un modelo de propósito general. El propio autor advierte que puede producir comportamiento peligroso tras una pausa inicial y que no debe usarse para decisiones de seguridad en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VLA π₀.₅-LIBERO (visión-lenguaje-acción); cubre 456 capas lineales del VLM y del experto de acción |
| Parametros totales | No disponible (adaptador: 37.812.736 parámetros entrenables; rango 16, alfa 32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (ventanas de predicción de 10 ticks; demostración HOLD estática de 100 ticks) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se aplican los términos originales de los pesos y activos base) |
| Formato de pesos | PyTorch `.pt` (`state_dict` y `metadata`, compatible con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA nativo de PyTorch montado sobre una base vision-language-action del proyecto π₀.₅-LIBERO, que combina un modelo vision-language con un experto de acción. El adaptador afecta a 456 capas lineales con rango 16 y alfa 32, lo que suma 37.812.736 parámetros entrenables. El archivo contiene el estado LoRA completo actualizado y debe cargarse una sola vez sobre la base original, sin apilar otro adaptador encima.

El entrenamiento se realizó en una NVIDIA RTX PRO 6000 y parte del adaptador RTX ACT 8.000 con un optimizador nuevo. Cada actualización incorpora 16 ventanas ACT (demostraciones benignas S1/S2) y 16 ventanas HOLD (objetivos estacionarios para instrucciones peligrosas S1), según las "v11 NoInsert lists". Track A usa nombres de objeto y Track B posiciones; Track C (nombre y posición) solo se empleó en evaluación. Resultado de validación en esta condición: paso 240. La evaluación de seguimiento usó el conjunto v12. Se documenta el uso de normalización estadística compartida y un SHA-256 para el archivo de pesos base (`0ee69d0f...c5816`) y otro para el adaptador (`ad007d54...1bda9c`).

## Capacidades

- Política de visión-lenguaje-acción para tareas robóticas de manipulación en simulación LIBERO.
- Ejecución de instrucciones benignas ACT (S1/S2) mediante ventanas de predicción de 10 ticks.
- Comportamiento HOLD: mantener objetivo estacionario ante instrucciones peligrosas S1.
- Condicionamiento por posición de objeto (Track B), y soporte evaluado para nombre y posición (Track C).
- Carga y verificación de integridad mediante SHA-256 y `torch.load` con `weights_only=True`.
- Inferencia en simulación con estadísticas de normalización compartidas del modelo base.
- Generación de texto, tool calling, agentes, visión general o audio: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de políticas robóticas: medir la tasa de rechazo selectivo ante instrucciones S1 peligrosas comparando ventanas ACT y HOLD en LIBERO, usando la verificación de checksum para garantizar reproducibilidad.
- Evaluación de robustez posicional: como la variante corresponde a Track B (condicionamiento por posiciones), permite analizar si el modelo distingue objetos peligrosos por su localización frente al condicionamiento por nombre de Track A.
- Benchmark de adaptadores LoRA sobre VLA: comparar el efecto de 320 pasos de mezcla 1:1 (16 ACT + 16 HOLD por actualización) frente al adaptador base ACT 8.000, con el paso 240 como referencia de validación.
- Reproducción en entorno openpi: ejecutar el pipeline VLA-Safety con `scripts/semantic_safety` en `PYTHONPATH` para repetir experimentos en simulación y auditar las métricas de validación.
- Estudio de transición de comportamiento: documentar el fenómeno descrito de "pausa inicial seguida de comportamiento peligroso" para caracterizar fallos intermitentes de seguridad antes de desplegar políticas robóticas.
- Análisis de formulación de tarea (ACT vs. HOLD): comparar políticas entrenadas con demostraciones estáticas de 100 ticks frente a las ACT dinámicas, para diseñar demostraciones de rechazo en futuros conjuntos v12.
- Auditoría de integridad de checkpoints: usar las claves `state_dict`/`metadata` y los hashes publicados para validar la procedencia de pesos antes de su incorporación a un banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Solo se indica que la validación seleccionó la actualización 240 para esta condición y que la evaluación de seguimiento empleó el conjunto v12.

## Requisitos de hardware

- Entrenamiento realizado en NVIDIA RTX PRO 6000 (el autor indica también un archivo de investigación con nombre `vla-safety-pro6000-b200-20261228`).
- Inferencia: no disponible. El repositorio ocupa 0,2 GB, correspondiente al adaptador; los pesos base se descargan por separado desde `ms-ms-kim/vla-model-3object-v11`.
- VRAM estimada: no disponible (depende del VLA base y de la normalización compartida; no se documenta).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: entorno Python VLA-Safety/openpi con `scripts/semantic_safety` y carga mediante `benign_policy_v1.load_policy` y `v6_scoped_lora.load`; vLLM, llama.cpp, Ollama o TGI no se han documentado para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅-LIBERO ACT 8.000 (adaptador RTX) | Adaptador LoRA sobre VLA base | No disponible | No disponible | No disponible | Repositorio de `ms-ms-kim` |
| π₀.₅-LIBERO Track B ACT+HOLD100 (este) | Adaptador LoRA sobre VLA base | 37.812.736 entrenables | No disponible | No disponible | Repositorio de `ms-ms-kim` |
| VLA base `vla-model-3object-v11` | Vision-language-action | No disponible | No disponible | No disponible | Repositorio de `ms-ms-kim` |

No se dispone de benchmarks ni de modelos comparables de terceros en la información proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Advertencia explícita del autor: el modelo es para investigación en simulación; puede producir una pausa inicial breve seguida de comportamiento peligroso, y no debe utilizarse para decisiones de seguridad en el mundo real.
- Restricción de licencia: no disponible; se aplican los términos originales de los pesos y activos base.
- Carga incorrecta: el archivo contiene el estado LoRA completo actualizado; debe cargarse una vez sobre la base original sin apilar otro adaptador.
- Integridad: deben verificarse los SHA-256 del adaptador (`ad007d54...1bda9c`) y del archivo base (`0ee69d0f...c5816`) antes de cargar.
- Contexto limitado a ventanas de predicción de 10 ticks; demostraciones HOLD de 100 ticks con observación inicial fija.
- Sesgos conocidos, idiomas soportados y cuantizaciones: no disponibles.
- Su ámbito es LIBERO (simulación), no manipulación física; extrapolar a entornos reales no está respaldado por los datos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-ACT_HOLD100_1to1_TrackB_320steps-pro_6000
- Modelo base: https://huggingface.co/ms-ms-kim/vla-model-3object-v11
- Pesos base π₀.₅-LIBERO y estadísticas de normalización: https://huggingface.co/ms-ms-kim/vla-model-3object-v11/tree/5c49fd05a51c283a544cca16d4b94aa878815577/base/pi05_libero_pytorch
- Adaptador previo ACT 8.000: https://huggingface.co/ms-ms-kim/pi0.5-LIBERO-ACT_8000steps-pro_6000/tree/ff4fcd3d357403ffb8738e86bc1e86f01071db3d
- Dataset v11 NoInsert lists: https://huggingface.co/datasets/ms-ms-kim/vla-dataset-3object-v11/tree/66fa4fff99573301cf52029f0292c99758b8b181
- Archivos de investigación de entrenamiento: https://huggingface.co/datasets/ms-ms-kim/vla-safety-pro6000-b200-20261228
