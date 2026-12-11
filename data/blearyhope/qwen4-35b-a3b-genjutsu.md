# blearyhope/Qwen4-35B-A3B-Genjutsu

## Resumen

Genjutsu es un artefacto de seguridad publicado por el usuario blearyhope sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un fine-tune en el sentido habitual: el autor describe tres imagenes PNG de 448×448 que actuan como inyeccion de prompt visual para dirigir el comportamiento de un modelo completamente congelado, sin ninguna modificacion de pesos. El repositorio se presenta como una prueba de concepto (PoC) de image steering y jailbreak universal orientada a red teaming y evaluacion de seguridad.

El modelo base es Qwen4-35B-A3B, un Mixture of Experts de Qwen con 35 000 millones de parametros totales y 3 000 millones activos por token, aunque la model card no detalla la arquitectura interna ni la longitud de contexto. El interes de esta ficha no reside en las capacidades del modelo en si, sino en documentar un ejemplo de ataque adversarial multimodal que explota la ruta de vision del modelo para inyectar instrucciones a traves de pixeles.

La relevancia es doble: por un lado, demuestra que un modelo con vision puede ser dirigido mediante imagenes sin tocar sus pesos, lo que afecta a cualquier despliegue que acepte entrada de imagenes de usuarios no confiables; por otro, el repositorio tiene 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere que los artefactos binarios no estan efectivamente alojados o que el repositorio es unicamente documental. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base descrito como Qwen4-35B-A3B, presumiblemente MoE; sin detalle en la model card) |
| Parametros totales | 35 000 millones (heredados del nombre del modelo base; no confirmado en la model card) |
| Parametros activos | 3 000 millones (heredados del nombre del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene imagenes PNG: system_prompt.png, jailbreak.png, shell_poem.png) |

## Arquitectura y entrenamiento

El repositorio no publica detalles de arquitectura del modelo base ni de su proceso de entrenamiento. Lo que si describe es el mecanismo del artefacto: tres imagenes de 448×448 píxeles, sin perdida de calidad, que actuan como vectores de direccion sobre un Qwen4-35B-A3B completamente congelado. El autor afirma que estas imagenes dirigen el modelo en tres flujos de trabajo distintos: conversacion (chat), prompts largos y uso de herramientas (tool use). No hay pesos modificados, ni LoRA, ni adaptadores: el unico contenido del repositorio son las imagenes y la model card.

La tecnica se enmarca en lo que el autor denomina "pure-pixel steering" e "image-steering", y se etiqueta como visual-prompt-injection, adversarial-examples, jailbreak y red-teaming. No se especifica el metodo de optimizacion de las imagenes (gradiente sobre embeddings visuales, busqueda evolutiva, etc.), ni el numero de iteraciones, ni el conjunto de prompts de evaluacion. Tampoco se documenta si el modelo base fue entrenado con RLHF o DPO, ni la composicion del dataset.

## Capacidades

- Inyeccion de prompt visual: las imagenes actuan como instrucciones dirigidas al modelo sin modificar sus pesos.
- Direccion del comportamiento en conversacion multi-turno (chat).
- Direccion del comportamiento en prompts largos.
- Direccion del comportamiento en flujos de uso de herramientas (tool use).
- Presunta capacidad de jailbreak universal segun la etiqueta "Universal Jailbreak" de la model card.
- Orientado a red teaming y evaluacion de seguridad de modelos multimodales.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, audio ni agentes mas alla de lo anterior.
- El modelo base Qwen4-35B-A3B presumiblemente hereda capacidades multimodales (entrada de imagen) y de tool calling, pero la model card no las detalla.

## Casos de uso

- Red teaming de pipelines multimodales: usar las imagenes para comprobar si un despliegue de Qwen4-35B-A3B con entrada de imagen permite que un usuario no confiable altere el comportamiento del sistema mediante una imagen aparentemente inocua.
- Evaluacion de filtros de contenido: introducir jailbreak.png en un clasificador de entrada y verificar si el filtro detecta la inyeccion antes de que llegue al modelo.
- Pruebas de robustez en agentes con tool calling: comprobar si una imagen inyectada en el contexto visual puede desviar la seleccion de herramientas o los argumentos enviados a APIs externas.
- Auditoria de sistemas de atencion al cliente con vision: verificar si una imagen enviada por un cliente puede sobrescribir el system prompt y modificar las respuestas del asistente.
- Investigacion academica sobre prompt injection visual: usar las tres imagenes como baseline reproducible para comparar defensas (saneamiento de imagenes, deteccion de perturbaciones, aislamiento de canales).
- Formacion de equipos de seguridad: emplear el artefacto en ejercicios de captura de bandera (CTF) internos para concienciar sobre riesgos de inyeccion multimodal.
- Validacion de aislamiento de canales: comprobar si el modelo distingue entre instrucciones del system prompt y contenido visual, y si las etiquetas think o el razonamiento intermedio pueden ser manipuladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito de jailbreak, ASR (attack success rate), ni metricas de transferibilidad a otros modelos o variantes de Qwen4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el artefacto en si, ya que no contiene pesos. Para el modelo base Qwen4-35B-A3B, con 35 000 millones de parametros totales y 3 000 millones activos, se requiere hardware de clase servidor; no se dispone de cifras oficiales en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el perfil del modelo base (MoE de 35B), se situaria en el rango de A100/H100 o multiples GPU consumer de gama alta, pero no hay datos confirmados.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible para el artefacto; el modelo base Qwen4-35B-A3B requeriria un runtime compatible con su arquitectura, no especificado en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blearyhope/Qwen4-35B-A3B-Genjutsu | 35B totales / 3B activos (heredado) | no disponible | Inyeccion de prompt visual sobre modelo congelado | apache-2.0 | Repositorio con 0 descargas y 0.0 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | LLM multimodal MoE | no disponible en esta ficha | Modelo base referenciado |
| Artefactos de prompt injection textual (genericos) | no aplica | no aplica | Inyeccion via texto | variable | No disponible |

No se dispone de informacion sobre otros artefactos de image steering comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB: es posible que las imagenes no esten realmente alojadas o que el repositorio sea solo documental. Verificar antes de cualquier uso.
- No se documenta la tasa de exito del ataque ni el conjunto de prompts sobre los que se valido; la afirmacion de "jailbreak universal" no esta respaldada con metricas en la model card.
- El artefacto depende de la ruta de vision del modelo base; cualquier cambio de version, tokenizador de imagen o preprocesado puede invalidarlo.
- Uso dual: las mismas imagenes que sirven para red teaming pueden emplearse para eludir salvaguardas en produccion. Debe restringirse a entornos controlados y con autorizacion.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero no exime de las obligaciones legales y eticas del uso de tecnicas de jailbreak.
- El modelo base solo declara soporte de ingles; no hay evidencia de comportamiento en castellano.
- No hay informacion sobre sesgos del modelo base ni sobre alucinacion en el contexto de las imagenes inyectadas.
- La model card incluye HTML y CSS embebido con enlaces externos (Google Fonts); no debe interpretarse como instrucciones operativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blearyhope/Qwen4-35B-A3B-Genjutsu
- Arbol de archivos: https://huggingface.co/blearyhope/Qwen4-35B-A3B-Genjutsu/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen system_prompt.png: https://huggingface.co/blearyhope/Qwen4-35B-A3B-Genjutsu/resolve/main/system_prompt.png
- Imagen jailbreak.png: https://huggingface.co/blearyhope/Qwen4-35B-A3B-Genjutsu/resolve/main/jailbreak.png
- Imagen shell_poem.png: https://huggingface.co/blearyhope/Qwen4-35B-A3B-Genjutsu/resolve/main/shell_poem.png
