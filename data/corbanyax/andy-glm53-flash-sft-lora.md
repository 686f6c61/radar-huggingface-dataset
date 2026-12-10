# corbanyax/andy-glm53-flash-sft-lora

## Resumen

Andy · GLM-5.3-Flash SFT es un adaptador LoRA (r16) que enseña al modelo base GLM-5.3-Flash de Z.ai a seleccionar la siguiente acción en un teléfono Android. El modelo recibe en cada turno el objetivo del usuario, el historial de acciones previas, el árbol de accesibilidad de la pantalla y una lista numerada de acciones candidatas, y responde con el número de la candidata elegida. Lo desarrolla el usuario corbanyax como pieza del ecosistema Andy, un agente Android que combina un modelo pequeño en dispositivo (Andy-Select 2B) con este adaptador como profesor en la nube para los pasos difíciles.

El adaptador añade 1.270 millones de parámetros entrenables (2,5 GB en bf16, aproximadamente el 0,4 % del modelo base) sobre los pesos congelados de GLM-5.3-Flash, un MoE de 320 000 millones de parámetros totales con 18 000 millones activos, 288 expertos enrutados (8 por token) y 45 capas. No es un modelo autónomo: requiere descargar los pesos base y un servidor multi-GPU para ejecutarlo.

Su relevancia reside en dos aspectos: demuestra que el ajuste fino con LoRA sobre un MoE de gran tamaño mejora de forma sustancial la precisión offline en selección de acciones (de 0,542 a 0,758 en la validación de AndroidControl), y documenta con rigor la brecha entre esa métrica offline y el éxito real en tareas vivas (3/15 en el piloto de AndroidWorld), un resultado que conviene tener presente antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (GLM-5.3-Flash): 45 capas, 288 expertos enrutados, 8 por token, atencion MLA |
| Parametros totales | 320 000 millones (modelo base); adaptador: 1 270 millones entrenables |
| Parametros activos | 18 000 millones (modelo base) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento: 8 192 tokens) |
| Tipos de cuantizacion | no disponible (adaptador en bf16; el base admite las cuantizaciones habituales, no documentadas aqui) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA; layout `shared_outer_v1` exportado por Fireworks) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre GLM-5.3-Flash, un transformer con mezcla de expertos (MoE) de 320 000 millones de parámetros totales y 18 000 millones activos, con 288 expertos enrutados y 8 activos por token en 45 capas, y atención con proyecciones de bajo rango de tipo MLA. El LoRA (r16, alpha 32, dropout 0, learning rate 1e-4) se inserta tanto en la atención (q/k/v/o y las proyecciones de bajo rango de MLA) como en los expertos del MoE (w1/w2/w3). En el layout de exportación de Fireworks, para los expertos se comparten `lora_A` de w1/w3 y `lora_B` de w2 entre expertos.

El entrenamiento es un SFT de una época con batch 32 y longitud máxima de 8192 tokens sobre 20 607 pasos: el conjunto de entrenamiento de AndroidControl (una fila por paso) más 193 pasos de tipo done/handoff de UGIF. La distribución de acciones incluye 10 381 toques, unos 2000 de cada tipo wait, back, open app, type y scroll, 109 done y 84 handoff. Cada prompt contiene hasta 60 acciones candidatas de elemento más acciones globales, con una mediana de aproximadamente 1400 tokens. El objetivo es un JSON `{"choice": k}` correspondiente a la acción humana; la confianza aparece en el prompt pero no se entrenó. El cálculo se realizó en la capa gratuita de Fireworks AI Serverless Training (coste 0 $).

## Capacidades

- Selección de la siguiente acción en interfaces Android a partir del árbol de accesibilidad, el objetivo y el historial de acciones.
- Elección entre hasta 60 candidatas de elemento más acciones globales por pantalla.
- Clasificación de tipos de acción: tap, type, open app, scroll, wait, back, done y handoff.
- Manejo de contexto multi-turno mediante el historial de acciones previas en el prompt.
- Salida estructurada en JSON con el número de candidata elegido.
- Capacidad de derivación (handoff) a otro modelo o al usuario mediante la acción específica entrenada.
- No soporta tool calling genérico, function calling ni agentes multi-paso autónomos más allá de la selección de acción.
- No procesa imágenes: es estrictamente texto (árbol de accesibilidad).
- No genera texto libre: no escribe el contenido a introducir en campos de texto.
- Multilingüe limitado al inglés.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el adaptador puede integrarse en un arnés de pruebas que recorra flujos de la app eligiendo acciones sobre el árbol de accesibilidad, lo que permite generar trayectorias reproducibles sin intervención humana en pasos repetitivos.
- Profesor en la nube para un agente en dispositivo: tal como lo plantea el autor, el modelo pequeño Andy-Select 2B resuelve los pasos fáciles en el teléfono y delega en este adaptador los pasos difíciles, reduciendo el consumo de red y de cómputo en la nube.
- Asistencia a usuarios con movilidad reducida: un sistema podría proponer la siguiente acción sobre la pantalla actual a partir del objetivo dictado, con el árbol de accesibilidad como entrada y la acción elegida como sugerencia confirmable.
- Recolección de datos de navegación: el modelo puede etiquetar pantallas con la acción humana más probable para construir conjuntos de entrenamiento de agentes móviles a mayor escala.
- Investigación en agentes GUI: sirve como referencia reproducible (adaptador MIT sobre base MIT) para estudiar la brecha entre precisión offline de selección de acción y éxito en tareas vivas.
- Enrutado de comandos en asistentes de accesibilidad: dado un objetivo en inglés y la pantalla actual, el modelo elige entre acciones globales (abrir app, volver, esperar) y de elemento, lo que permite construir un despachador de intenciones simple.
- Evaluación comparativa de modelos de agente móvil: el formato de prompt y candidatas fijo permite comparar el modelo base, el ajustado y alternativas como DeepSeek V4.1 Flash sobre los mismos pasos.

## Benchmarks y rendimiento

Precisión offline de un solo paso (proporción de pasos en que el modelo elige la misma candidata que el demostrador humano), con los mismos pasos, prompt y candidatas para cada fila:

| Conjunto | Pasos | GLM-5.3-Flash sin entrenar | + este adaptador | DeepSeek V4.1 Flash (thinking) |
|---|---|---|---|---|
| AndroidControl validation | 598 | 0,542 | 0,758 | 0,60-0,62 * |
| AndroidControl test | 2001 | no disponible | 0,781 | 0,637 |
| PixelHelp (no visto) | 618 | no disponible | 0,778 | 0,785 |
| UGIF test (en familia) | 1350 | no disponible | pendiente | 0,707 (pasos de acción) |
| MoTIF (no visto) | 417 | no disponible | pendiente | 0,360 |

\* La puntuación de validación de DeepSeek se midió con un máximo de 18 candidatas de elemento por pantalla, frente a las hasta 60 de estos modelos.

Ganancia de entrenamiento en los 598 pasos de validación, emparejada: 161 pasos corregidos y 32 empeorados, McNemar p = 6,8e-22. Por tipo de acción: tap 0,723; type 0,979; open app 1,0; scroll 0,70; wait 0,62; back 0,852.

En el piloto vivo de AndroidWorld (15 tareas, con DeepSeek escribiendo el texto libre), el modelo como componente en la nube superó 3/15 tareas, por debajo de DeepSeek V4.1 Flash en solitario (5/15).

## Requisitos de hardware

- El adaptador por sí solo ocupa 2,6 GB en el repositorio y 2,5 GB en bf16, pero no es ejecutable sin los pesos base de GLM-5.3-Flash (320 000 millones de parámetros totales).
- VRAM estimada para el modelo base en bf16: del orden de 640 GB, lo que exige un servidor multi-GPU; el autor indica explícitamente que se necesita un servidor multi-GPU.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta con el base sin cuantizar.
- Opciones de despliegue: el autor solo ha probado la carga y evaluación en Fireworks AI; no se ha verificado la carga en PEFT estándar ni en vLLM, y el layout `shared_outer_v1` de los expertos puede requerir soporte específico.
- Latencia y throughput: no disponibles.
- Para el componente en dispositivo del ecosistema Andy existe una variante GGUF de 2B (Andy-Select v3), apta para hardware de consumo, aunque es un modelo distinto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión AndroidControl test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Andy · GLM-5.3-Flash SFT (este) | 320B totales / 18B activos + LoRA 1,27B | no disponible (entreno 8192) | 0,781 | MIT | Hugging Face (adaptador) |
| GLM-5.3-Flash (base) | 320B totales / 18B activos | no disponible | 0,542 en validación | MIT | Hugging Face (zai-org) |
| DeepSeek V4.1 Flash (thinking) | no disponible | no disponible | 0,637 | no disponible | API pública |
| Andy-Select 2B v3 | 2B | no disponible | no disponible | no disponible | GGUF en Hugging Face |

La comparación directa con DeepSeek V4.1 Flash debe tomarse con cautela: la puntuación de validación de DeepSeek se obtuvo con un máximo de 18 candidatas por pantalla frente a las 60 de este modelo, y en tareas vivas de AndroidWorld DeepSeek superó al sistema Andy (5/15 frente a 3/15).

## Limitaciones y advertencias

- Es solo texto: lee el árbol de accesibilidad, no la captura de pantalla (un piloto de 158 pasos con capturas dio 0,760, prácticamente igual).
- Solo elige entre candidatas dadas; no redacta texto libre, por lo que introducir contenido en campos requiere una llamada separada.
- La confianza no está calibrada: tras el SFT siempre devuelve 0,5, así que no debe usarse para decidir derivaciones sin reentrenar.
- Entrenado con aplicaciones inglesas de AndroidControl; en MoTIF (0,40) no detecta comandos infactibles.
- La brecha entre precisión offline y éxito real es grande: en el piloto vivo de AndroidWorld pasó 3/15 tareas, por debajo de DeepSeek V4.1 Flash en solitario (5/15).
- No se ha probado la carga en PEFT estándar ni en vLLM; el layout de exportación de Fireworks para los expertos del MoE puede no ser compatible con herramientas convencionales.
- Requiere los pesos base de GLM-5.3-Flash y un servidor multi-GPU; no es desplegable en hardware de consumo.
- Riesgo de alucinación en la elección de candidata cuando la pantalla o el objetivo se salen de la distribución de AndroidControl y UGIF.
- Licencia MIT tanto del adaptador como del base, sin restricciones conocidas para uso comercial, aunque conviene verificar los términos de los datos de entrenamiento (AndroidControl, UGIF) para usos distintos de la investigación.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/corbanyax/andy-glm53-flash-sft-lora
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Andy-Select 2B v3 GGUF (agente en dispositivo): https://huggingface.co/corbanyax/andy-select-v3-2b-GGUF
- Andy-Select LoRA v1-v3: https://huggingface.co/corbanyax/andy-select-2b-lora
- Andy Inkling-2-Small SFT: https://huggingface.co/corbanyax/andy-inkling2-small-sft-lora
- Fireworks AI: https://fireworks.ai
- Paper de AndroidControl (Li et al., 2024): https://arxiv.org/abs/2406.03679
- Paper de PixelHelp (Li et al., 2020): https://arxiv.org/abs/2005.03776
- Paper de UGIF (Venkatesh et al., 2022): https://arxiv.org/abs/2202.02312
- Paper de MoTIF (Burns et al., 2022): https://arxiv.org/abs/2211.07615
- Referencia citada en los tags (arxiv:2602.15763): https://arxiv.org/abs/2602.15763
