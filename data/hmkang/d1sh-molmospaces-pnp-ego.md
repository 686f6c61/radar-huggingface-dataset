# hmkang/d1sh-molmospaces-pnp-ego

## Resumen

d1sh-molmospaces-pnp-ego es un conjunto de checkpoints de ajuste fino supervisado (SFT) sobre el modelo base LiquidAI/d1-3B, un modelo de lenguaje y visión de 3.000 millones de parámetros. Lo desarrolla el usuario hmkang y está orientado a robótica, concretamente a tareas de visión-lenguaje-acción (VLA) en el entorno de manipulación MolmoSpaces, en su variante pick-and-place con generación `ego_straight`. El modelo no genera texto libre: responde a una pregunta de acción con uno de los 15 tokens discretos de movimiento del vocabulario `molmoego15`, que codifican desplazamientos y rotaciones del efector final en el marco de la cámara de muñeca.

La relevancia de este modelo es acotada pero específica: demuestra un enfoque de control robótico mediante tokens discretos en lugar de regresión continua, usando un VLM como política de acción. Cada checkpoint se entrenó sobre el dataset hmkang/molmospaces-pnp-ego-discrete-tokens (10.010 episodios, 794.828 fotogramas) y se evaluó sobre un split de validación de episodios completos, con métricas de NLL, exactitud y recall macro por clase.

El repositorio contiene doce carpetas con variantes de entrenamiento (full fine-tune, aumentado, con balanceo de clases, con codificación textual del estado, con superposición de flechas, etc.), cada una con sus mejores épocas, log de entrenamiento y código de carga. El tamaño del repositorio, 605,1 GB, refleja la acumulación de pesos completos de múltiples ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en LiquidAI/d1-3B (arquitectura del modelo base no detallada en la información disponible) |
| Parametros totales | 3.000 millones (modelo base d1-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0-and-apache-2.0 (otra) |
| Formato de pesos | safetensors |
| Pipeline | robotics (vision-language-action) |
| Vocabulario de acción | molmoego15 (15 tokens discretos) |
| Entrada visual | imágenes exo1 (randomized_zed2_analogue_1) y cámara de muñeca, 448 x 256 |
| Dataset de entrenamiento | hmkang/molmospaces-pnp-ego-discrete-tokens (config ego_straight, revisión 624ed3e) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B, un VLM de 3.000 millones de parámetros, y se ajusta mediante SFT para una tarea de clasificación de acción discreta. La política recibe dos imágenes (una vista exocéntrica y la vista de la cámara de muñeca) y emite uno de los 15 tokens del vocabulario `molmoego15`: seis movimientos de traslación (MV_FWD, MV_BACK, MV_RIGHT, MV_LEFT, MV_UP, MV_DOWN, de 2 cm), seis rotaciones de 10 grados (RT_ROLL_RIGHT/LEFT, RT_PITCH_BACK/FWD, RT_YAW_CCW/CW) y tres tokens de evento (GRASP, RELEASE, DONE). Todos los tokens se definen en el marco de la cámara de muñeca (wrist_camera_zed_mini) en el fotograma previo, con ejes f (hacia la imagen), u (arriba en la imagen) y r = f × u (derecha en la imagen).

El dataset de entrenamiento contiene 10.010 episodios y 794.828 fotogramas, divididos en 9.910 de entrenamiento y 100 de validación. Las imágenes se renderizan a 624 x 352 y se redimensionan a 448 x 256 con PIL LANCZOS. Las variantes del repositorio exploran distintas decisiones de entrenamiento: ajuste completo frente a congelación del codificador visual, aumento de datos (desplazamiento, zoom, jitter de color, dropout de historial), balanceo de clases mediante muestreo con raíz cuadrada y ajuste de logits, pesos de evento en la fase de agarre, codificación textual del estado (inclinación y cámara base/exo desde el gripper) y superposición de flechas F/L/U sobre la imagen exocéntrica. No se documentan detalles sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Clasificación de acciones robóticas discretas: selecciona uno de 15 tokens de movimiento o evento a partir de dos imágenes.
- Percepción visual multi-cámara: procesa simultáneamente vista exocéntrica y vista de muñeca.
- Control de manipulación pick-and-place en el simulador MolmoSpaces.
- Codificación de estado opcional en texto (inclinación y posición de cámara) en la variante v4x-text-256.
- Aumento de datos y balanceo de clases integrados en las variantes de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.
- No se documentan capacidades de generación de texto libre, código, matemáticas, audio o visión general más allá de la tarea de acción.

## Casos de uso

- Control de brazo robótico en simulación: el modelo actúa como política que traduce observaciones visuales en comandos discretos de traslación, rotación y agarre, adecuado para entornos MolmoSpaces con cámara de muñeca.
- Investigación en políticas VLA discretas: permite comparar el enfoque de tokens discretos frente a regresión continua de acciones, con métricas de exactitud y recall macro por clase.
- Evaluación de aumento de datos en robótica: las variantes con shift, zoom, jitter y dropout de historial permiten medir el impacto de cada técnica sobre la generalización en episodios no vistos.
- Estudio de balanceo de clases: las variantes bal y bal-ew sirven para analizar cómo el muestreo con raíz cuadrada, el ajuste de logits y los pesos de evento afectan al recall de clases minoritarias como GRASP o RELEASE.
- Ajuste fino de un VLM de 3B para tareas de acción: sirve como receta reproducible (código en JunHoo-Lee/d1-showharness-rl, rama hyeonmo/molmospace) para adaptar modelos visión-lenguaje a control robótico.
- Análisis de representación espacial: la variante con superposición de flechas F/L/U permite estudiar si el modelo se beneficia de indicaciones visuales explícitas de orientación.
- Benchmark de referencia para políticas pick-and-place: los doce checkpoints con sus tablas por época ofrecen una línea base para comparar nuevos métodos en el mismo split de validación.

## Benchmarks y rendimiento

Resultados sobre el split de validación de episodios completos (100 episodios), evaluados al final de cada época:

| Variante | Épocas | Mejor NLL (época) | Mejor exactitud (época) | Mejor recall macro (época) |
|---|---|---|---|---|
| d1-3b-full-20k | 3 | 0,3663 (2) | 0,8634 (2) | 0,7565 (2) |
| d1-3b-full-pnp-random-v4-aug | 3 | 0,4401 (2) | 0,8555 (1) | 0,7579 (2) |
| d1-3b-full-pnp-random-v4 | 3 | 0,4383 (2) | 0,8553 (2) | 0,7537 (2) |
| d1-3b-full-pnp-random-v4-aug-100k | 8 | 0,4403 (3) | 0,8556 (1) | 0,7402 (4) |
| d1-3b-full-pnp-random-v4x-text-256 | 4 | 0,4049 (2) | 0,8623 (2) | 0,7570 (2) |
| d1-3b-full-pnp-random-v4x-aug-100k | 4 | 0,4122 (2) | 0,8611 (2) | 0,7677 (3) |
| d1-3b-full-pnp-random-v4x-aug-100k-bal | 4 | 0,5227 (2) | 0,8292 (3) | 0,7633 (1) |
| d1-3b-full-pnp-random-v4x-aug-100k-bal-ew | 4 | 0,5266 (1) | 0,8388 (3) | 0,7506 (1) |
| d1-3b-full-pnp-random-v4x-aug-100k-bal-nohist | 4 | 1,3572 (1) | 0,6128 (4) | 0,5728 (1) |
| d1-3b-full-pnp-random-v4x-aug-100k-bal-visft | 4 | 0,5302 (1) | 0,8368 (3) | 0,7740 (1) |
| d1-3b-full-pnp-random-v4x-aug-100k-bal-flu | 4 | 0,5398 (2) | 0,8286 (4) | 0,7615 (1) |
| d1-3b-full-pnp-random-v4x-aug-6ep-bal-visft-flu | 6 | 0,5334 (2) | 0,8396 (4) | 0,7807 (1) |

La mejor exactitud corresponde a d1-3b-full-20k (0,8634) y el mejor recall macro a d1-3b-full-pnp-random-v4x-aug-6ep-bal-visft-flu (0,7807). La variante sin historial de movimientos (bal-nohist) degrada notablemente el rendimiento (exactitud 0,6128, NLL 1,3572). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 3.000 millones de parámetros en safetensors requiere del orden de 6 GB en fp16 solo para pesos, más el codificador visual y el estado de activaciones; el repositorio completo ocupa 605,1 GB por acumular doce ejecuciones.
- GPU recomendadas: no disponible. Por tamaño, un modelo de 3B es apto para GPU de consumo con suficiente VRAM, pero no se confirma en la documentación.
- Cabe en GPU de consumo: probable por el tamaño de 3B, aunque no se especifica en la información disponible.
- Opciones de despliegue: la model card menciona servir y evaluar con `D1_VOCAB=molmoego15`; no se detallan frameworks concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, el modelo se sitúa en la familia de políticas VLA de 3B parámetros derivadas de VLM, pero no se aportan datos de otros modelos con los que contrastar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1sh-molmospaces-pnp-ego | 3B | no disponible | VLA pick-and-place (15 tokens) | lfm1.0-and-apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea pick-and-place de MolmoSpaces con generación `ego_straight`; no es un modelo de propósito general.
- Solo emite 15 tokens discretos de acción; no genera texto libre ni razonamiento explícito.
- Depende del vocabulario `molmoego15` y de la configuración exacta de prompt y opciones con la que se entrenó; servir con otro vocabulario o prompt invalida los resultados.
- Los tokens se definen en el marco de la cámara de muñeca; un cambio de calibración o de montaje de cámara puede degradar el rendimiento.
- La variante sin historial de movimientos muestra una caída fuerte de exactitud (0,6128) y NLL (1,3572), lo que indica dependencia del contexto temporal reciente.
- El balanceo de clases reduce la exactitud global a cambio de mejorar el recall macro; hay que elegir la variante según el objetivo.
- Riesgo de alucinación de acciones no evaluado en la documentación; al ser un clasificador discreto, el riesgo se manifiesta como selección de tokens incorrectos.
- Sesgos conocidos: no documentados; el dataset puede estar desbalanceado entre clases, como sugieren las técnicas de balanceo aplicadas.
- Licencia `lfm1.0-and-apache-2.0` con enlace a la licencia del modelo base; es necesario revisar las condiciones de uso comercial de LFM 1.0 antes de desplegar en producción.
- El repositorio es muy grande (605,1 GB) por incluir múltiples ejecuciones completas; la descarga y el almacenamiento requieren planificación.
- No se documentan idiomas soportados ni capacidades multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hmkang/d1sh-molmospaces-pnp-ego
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia del modelo base: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/hmkang/molmospaces-pnp-ego-discrete-tokens
- Código de entrenamiento: https://github.com/JunHoo-Lee/d1-showharness-rl/tree/hyeonmo/molmospace
