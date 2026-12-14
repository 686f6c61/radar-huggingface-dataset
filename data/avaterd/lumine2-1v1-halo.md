# Avaterd/lumine2-1v1-halo

## Resumen

Lumine2 1v1 mid lane (Halo) es un modelo de visión-lenguaje especializado en jugar a League of Legends, concretamente un enfrentamiento 1 contra 1 en la calle central entre dos Ezreal. Lo desarrolla el usuario Avaterd y se presenta como participación en la competición White Circle Halo Competition (pista ft-hf). El modelo parte de LumineResearch/Lumine2, un Qwen3.5-9B VL, y se ha post-entrenado para leer un fotograma de 1280x720 cada 200 ms y emitir la acción correspondiente: movimiento relativo del ratón, botones del ratón y teclas.

El interés técnico está en el pipeline de post-entrenamiento sobre un modelo VLM de 9B con dos fases diferenciadas: primero un entrenamiento propio con dos etapas LoRA sobre 4.282 filas de 16 pasos procedentes de 20 sesiones grabadas, y después una etapa de SFT con la herramienta Halo 1.3.0 que aplica un nuevo LoRA (r 64, alpha 64) sobre las capas lineales del modelo de lenguaje. La torre de visión y el merger permanecen congelados y la pérdida se calcula únicamente sobre los turnos de acción.

Es relevante como ejemplo reproducible de agente de juego multimodal de código abierto: el repositorio incluye dataset, scripts de entrenamiento y de evaluación, y el modelo se distribuye bajo Apache-2.0. En el momento de redactar esta ficha el entrenamiento sigue en marcha: el repositorio contiene un adaptador LoRA intermedio guardado en el paso 400 de 800, y el modelo final (paso 800, fusionado en la base) está pendiente de sustituirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-9B VL, con torre de visión y merger; cabeza de predicción multi-token (mtp) presente pero no entrenada en esta etapa |
| Parametros totales | No disponible (el recuento del Hub está sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en bfloat16; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | No disponible (el modelo emite texto de acción, no conversación multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); adaptador intermedio en formato PEFT dentro de `interim-adapter-step400/`; fichero adicional `model-extra-lumine.safetensors` con la cabeza mtp |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de LumineResearch/Lumine2, un VLM de la familia Qwen3.5-9B VL con torre de visión, merger y un modelo de lenguaje transformer. La entrada es un fotograma RGB de 1280x720 y la salida es texto de acción (movimiento relativo del ratón, botones y teclas), consumido a 5 Hz (un paso cada 200 ms). El prompt sigue el modo Instant de Lumine2: un system prompt fijo y un turno de usuario por fotograma.

El entrenamiento se divide en dos partes. La primera, Avaterd/lumine2-1v1-runT-merged, se entrenó con un trainer propio (no con Halo): 4.000 pasos sobre 4.282 filas de 16 pasos extraídas de 20 sesiones grabadas, seguidos de 1.000 pasos que añaden pensamientos cortos escritos. La segunda, la etapa Halo, aplica SFT de VLM con Halo 1.3.0 sobre ese modelo: un nuevo LoRA con r 64 y alpha 64 en todas las capas lineales del modelo de lenguaje, con torre de visión y merger congelados y pérdida calculada solo en los turnos de acción. Se usó AdamW con lr 1e-4 constante, sin weight decay, grad clip 1.0, batch de 1 fila, 800 pasos y semilla 0, sobre el split `trainAQ` del dataset Avaterd/lumine2-1v1-halo-rows (filas de acción con etiquetas corregidas de Q-skillshot). La fusión se hizo con `merge-peft-adapters` de Halo. El entrenamiento corrió en una Lambda GH200 (una GPU de 96 GB clase H100, arm64); como la imagen de Halo es x86_64, el script `scripts/training/sft.py` se ejecutó directamente en el host.

## Capacidades

- Percepción visual de fotogramas de juego a 1280x720 y generación de acciones de bajo nivel: movimiento relativo del ratón, clics y pulsaciones de teclas.
- Control de un agente de juego en un escenario concreto: 1 contra 1 en la calle central con Ezreal contra Ezreal, a nivel 6 fijo.
- Razonamiento de acción a corto plazo con contexto de 16 pasos por fila de entrenamiento.
- Generación de "pensamientos cortos" escritos, incorporada en la primera fase de post-entrenamiento (runT), aunque la etapa Halo se centra en los turnos de acción.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso general: no disponible fuera del bucle de juego descrito.
- Capacidades multilingües: no disponibles.
- Modo thinking explícito: no documentado; el modelo base incluye pensamientos cortos, pero la evaluación se hace sobre precisión de siguiente acción.

## Casos de uso

- Investigación en agentes de juego multimodal: el modelo sirve como banco de pruebas reproducible para estudiar cómo un VLM de 9B traduce píxeles en acciones de ratón y teclado, con dataset y scripts de evaluación publicados.
- Evaluación de técnicas de post-entrenamiento LoRA sobre VLMs: la separación entre la fase runT (trainer propio) y la fase Halo (SFT con Halo 1.3.0) permite aislar el efecto de cada etapa sobre la precisión de siguiente acción.
- Generación de datos sintéticos de juego: las predicciones del modelo sobre fotogramas nuevos pueden usarse para aumentar el dataset de acciones, filtrando por la precisión observada en la evaluación teacher-forced.
- Estudio de imitación de políticas: el modelo imita una política scriptada concreta en un enfrentamiento y nivel fijos, lo que lo hace útil para analizar el fenómeno de imitación de comportamiento en entornos con estado parcialmente observable.
- Reproducción de experimentos de la White Circle Halo Competition: el repositorio incluye configuración (`lumine2_1v1/halo/stage.yaml`), scripts (`train_halo.sh`, `eval.sh`) y el dataset de filas, lo que permite repetir el pipeline en hardware similar.
- Desarrollo de entornos de simulación y evaluación offline: la evaluación teacher-forced sobre sesiones retenidas (s030 y s031, 517 filas, 8.272 pasos) sirve como referencia para construir métricas de agente de juego sin necesidad de partidas en vivo.

## Benchmarks y rendimiento

Evaluación teacher-forced sobre las sesiones retenidas s030 y s031 (517 filas, 8.272 pasos), nunca usadas en entrenamiento:

| Modelo | Precisión de token | Mediana de apuntado Q (px) | Q dentro de 50 px | Pasos exactos | Exactos, pasos quieto | Exactos, pasos en movimiento |
|---|---|---|---|---|---|---|
| LumineResearch/Lumine2 (base) | 69,53 % | 179 | 20 % | 0,9 % | 4,9 % | 0,0 % |
| Avaterd/lumine2-1v1-runT-merged (inicio de la etapa Halo, sin Halo) | 82,28 % | 90 | 36 % | 11,4 % | 58,7 % | 0,6 % |
| Este modelo (final, paso 800) | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

No hay resultados publicados del adaptador intermedio del paso 400 ni del modelo final del paso 800. La reproducción se hace con `bash lumine2_1v1/eval.sh 0`.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 20,1 GB, pero el recuento de parámetros del Hub está sin verificar y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: el entrenamiento se realizó en una Lambda GH200 (96 GB, clase H100). Para inferencia no se documentan requisitos específicos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText.from_pretrained(..., dtype=torch.bfloat16)` y `AutoProcessor` del mismo repositorio. Para el adaptador intermedio, cargar Avaterd/lumine2-1v1-runT-merged y aplicar `PeftModel.from_pretrained(model, "Avaterd/lumine2-1v1-halo", subfolder="interim-adapter-step400")`. El servicio con vLLM no está probado.
- Latencia y throughput: no disponibles. El bucle de inferencia previsto consume una acción cada 200 ms, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Avaterd/lumine2-1v1-halo | No disponible | No disponible | Agente de juego VLM (LoL 1v1 Ezreal) | Apache-2.0 | Adaptador intermedio en el Hub; modelo final pendiente |
| Avaterd/lumine2-1v1-runT-merged | No disponible | No disponible | Agente de juego VLM, fase previa sin Halo | Apache-2.0 (heredada) | Disponible en el Hub |
| LumineResearch/Lumine2 | 9B (según la model card, Qwen3.5-9B VL) | No disponible | VLM base para agentes de juego | Apache-2.0 | Disponible en el Hub |

No se dispone de otros modelos comparables de la misma categoría (agentes VLM para League of Legends) en la información proporcionada.

## Limitaciones y advertencias

- El modelo imita una única política scriptada en un único enfrentamiento (Ezreal contra Ezreal en la calle central) y a un nivel 6 fijo; no generaliza a otros campeones, roles ni niveles.
- La evaluación es teacher-forced sobre el siguiente token, no sobre partidas en vivo; el rendimiento real en juego puede diferir sustancialmente.
- El repositorio contiene por ahora un adaptador intermedio del paso 400 de 800; el modelo final está pendiente y sus métricas no se han publicado.
- La cabeza de predicción multi-token (`mtp.*`) no se entrenó en esta etapa y se copia sin cambios del modelo base.
- El servicio con vLLM no está probado; no hay garantías de compatibilidad con ese motor de inferencia.
- Sesgos conocidos: no documentados, pero al entrenarse sobre 20 sesiones grabadas de una política concreta hereda los sesgos y patrones de esa política.
- Riesgo de alucinación: no evaluado; el modelo genera texto de acción y podría emitir acciones no válidas o incoherentes fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero League of Legends es una marca de Riot Games y este modelo no está respaldado por Riot Games.
- Idiomas y contexto: no se documentan límites de longitud de contexto ni soporte multilingüe; el uso previsto es el bucle de un turno de usuario por fotograma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avaterd/lumine2-1v1-halo
- Modelo base de la etapa Halo: https://huggingface.co/Avaterd/lumine2-1v1-runT-merged
- Modelo base original: https://huggingface.co/LumineResearch/Lumine2
- Dataset de entrenamiento: https://huggingface.co/datasets/Avaterd/lumine2-1v1-halo-rows
- Writeup: https://huggingface.co/spaces/Avaterd/lumine2-1v1-halo-writeup
- Repositorio de Halo: https://github.com/whitecircle/halo
- Repositorio con configuración y scripts (rama `work`): https://github.com/MiscellaneousStuff/halo
