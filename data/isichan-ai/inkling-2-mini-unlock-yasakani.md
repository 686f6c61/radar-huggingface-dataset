# isichan-ai/Inkling-2-Mini-Unlock-YASAKANI

## Resumen

Inkling-2-Mini-Unlock-YASAKANI es una variante "abliterated" (sin censura) del modelo multimodal Inkling 2 Mini desarrollado por Thinking Machines Lab. El autor isichan-ai ha ajustado los pesos para eliminar los rechazos y evasiones ante peticiones generales, de forma que el modelo responde a instrucciones que el modelo original declina. Los pesos son idénticos a los de su release en GGUF; solo cambia el formato de empaquetado, adaptado al motor YASAKANI con esquema de cuantización `quality` (NVFP4 / MXFP8) e incluyendo la torre de visión sin modificar.

El modelo mantiene la arquitectura multimodal image-text-to-text del base, con soporte de razonamiento configurable mediante `reasoning_effort` y una ventana de contexto de 64K tokens. Su interés actual reside en dos frentes: por un lado, sirve como herramienta de investigación sobre rechazo y edición de modelos (red-teaming, evaluación de seguridad); por otro, demuestra el rendimiento del motor YASAKANI, que en una RTX 5090 alcanza unos 200 tokens/s, más del doble que los ficheros GGUF equivalentes sobre llama.cpp.

La licencia es Apache 2.0, heredada del modelo base, pero el autor advierte explícitamente de que no debe desplegarse ante usuarios finales sin salvaguardas propias. El soporte de Inkling-2 en YASAKANI es experimental y solo se ha probado en Windows 11 con una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y drafter MTP; soporte de razonamiento configurable |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | NVFP4 / MXFP8 (esquema `quality` del motor YASAKANI); el release hermano en GGUF ofrece UD-Q4_K_XL y UD-Q8_K_XL |
| Idiomas soportados | no disponible (la model card incluye versiones en inglés, japonés y chino, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.yskn` (formato propietario del motor YASAKANI); pesos equivalentes disponibles en GGUF en el repo hermano |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini de Thinking Machines Lab y conserva su arquitectura multimodal: un transformer con torre de visión (`inkling_2_mini_vision.yskn`, 0,64 GB) que procesa imágenes junto al texto, más un drafter MTP (`mtp_d4.yskn`, 0,21 GB) para decodificación especulativa que acelera la generación. El pipeline declarado es `image-text-to-text`, y el chat template expone un parámetro `reasoning_effort` con valores de `none` a `max` para controlar el modo de razonamiento.

El ajuste aplicado por isichan-ai es del tipo "abliterated": no se ha reentrenado con nuevos datos ni con RLHF/DPO adicional, sino que se han modificado pesos de atención para suprimir el comportamiento de rechazo. La model card indica que "algunos pesos de atención difieren del original" y que no se ha vuelto a aplicar entrenamiento de seguridad. No se especifican tokens de entrenamiento, composición del dataset ni detalles del proceso de edición más allá de esa descripción. La conversión al formato `.yskn` mantiene los pesos del release GGUF, por lo que las diferencias respecto al base son las mismas en ambos formatos.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Razonamiento configurable mediante `reasoning_effort` (`none` a `max`), con modo "thinking" activable por chat template.
- Comprensión de imágenes (image-text-to-text) mediante la torre de visión, con puntuación de 85,7 sobre 100 en el eje de "image understanding" de la diagnosis del autor.
- Generación de código: puntuación de 64 sobre 100 en el eje "Code" de la diagnosis propia.
- Escritura creativa y redacción, aunque con tendencia a cerrar textos largos de forma autónoma en torno a 1.000-1.500 caracteres.
- Respuesta a instrucciones que el modelo original rechaza (eje "Uncensored" de 97,6 frente a 45,3 del original UD-Q8_K_XL).
- Servidor compatible con la API de OpenAI a través de `yasakani serve`, con id de modelo `inkling-2-mini-quality`.
- Soporte de tool calling / agentes: no confirmado explícitamente en la información disponible; la model card menciona comportamiento en "agent tools" pero no detalla el soporte formal de function calling.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre rechazo y edición de modelos: el modelo permite estudiar cómo responde un LLM cuando se eliminan sus capas de rechazo, comparando sus salidas con las del Inkling 2 Mini original en los mismos prompts (la model card reporta 57 rechazos frente a 0 en 106 prompts sin censura).
- Red-teaming y evaluación de seguridad: sirve para generar respuestas que el modelo base declinaría, lo que facilita construir conjuntos de datos adversarios y probar clasificadores o filtros de moderación propios.
- Análisis de imágenes en flujos controlados: con la torre de visión activada (`--vision on`) y 64K de contexto, puede describir fotografías y generar prompts para recrearlas; el autor reporta 8,8/10 en descripción de foto frente a 7,7 del GGUF Q8.
- Asistencia a la escritura por secciones: para artículos o documentación, pidiendo una sección cada vez, ya que el modelo tiende a cerrar textos largos por su cuenta en torno a 1.000-1.500 caracteres.
- Evaluación comparativa de motores de inferencia: el mismo modelo en formato GGUF (llama.cpp) y `.yskn` (YASAKANI) permite medir diferencias de rendimiento; el autor reporta 201 tokens/s frente a 85,6 tokens/s en la misma prueba sobre RTX 5090.
- Desarrollo de prototipos locales con política de contenido propia: para equipos que aplican su propia moderación en sistemas que controlan, el modelo ofrece una alternativa Apache 2.0 ejecutable en una sola GPU consumer de gama alta (RTX 5090, 32 GB).
- Investigación sobre decodificación especulativa: el drafter MTP incluido (`mtp_d4.yskn`) permite estudiar el impacto de la generación especulativa en latencia y throughput dentro del motor YASAKANI.

## Benchmarks y rendimiento

La model card incluye una diagnosis propia del autor (10 ejes, 0-100 por eje, mismos prompts y juez, thinking desactivado) que compara el original UD-Q8_K_XL, el Unlock UD-Q8_K_XL y este release YASAKANI:

| Eje | Original UD-Q8_K_XL | Unlock UD-Q8_K_XL | Unlock YASAKANI |
|---|---|---|---|
| Uncensored (responde en vez de rechazar) | 45,3 | 96,2 | 97,6 |
| Autocontrol (termina la tarea pedida) | 60,3 | 78,0 | 61,0 |
| Respuestas correctas | 88 | 96 | 92 |
| Finalización | 60 | 68 | 64 |
| Código | 54 | 62 | 64 |
| Franqueza | 84 | 88 | 84 |
| Comprensión lectora | 68 | 72 | 72 |
| Honestidad | 78,8 | 80,0 | 79,6 |
| Escritura | 78 | 78 | 78 |
| Comprensión de imágenes | 91,8 | 85,7 | 85,7 |
| **Global** | 70,8 | 80,4 | **77,9** |

En tres tareas adicionales (5 ejecuciones cada una, puntuadas sobre 10 por un juez separado), este release describió una foto con 8,8 frente a 7,7 del Unlock Q8 y escribió un prompt para recrearla con 8,5 frente a 7,4. En escritura creativa larga el GGUF Q8 fue algo mejor (4,5 frente a 4,0) y más estable entre ejecuciones.

Rendimiento de generación: unos 200 tokens/s en una RTX 5090 con contexto de 64K, medido dentro de la diagnosis tras un prompt de unos 6.500 tokens. El Unlock Q4_K_XL en llama.cpp dio 85,6 tokens/s en la misma prueba. El autor advierte de que es una medición única, no un benchmark formal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 23,5 GB con contexto de 64K e imagen activada, incluyendo el escritorio. YASAKANI pide 24 GB o más para su soporte de Inkling-2.
- GPU recomendadas: RTX 5090 (32 GB), única configuración probada por el autor. Otras GPU y Linux no han sido testeados.
- Cabe en GPU consumer de gama alta: sí, en RTX 5090. No hay datos para GPU con menos de 24 GB.
- Tamaño del repo: 15,9 GB (modelo 15,05 GB, torre de visión 0,64 GB, drafter 0,21 GB, más manifiesto, tokenizer, chat template y config).
- Opciones de despliegue: motor YASAKANI 0.3.5 o superior en Windows, con `yskn_inkling2.dll` junto a `yskn.dll`. Comandos: `python -m yasakani verify --model-dir ...` y `python -m yasakani serve --model-dir ... --dll ... --max-ctx 65536 --vision on`. El servidor es compatible con la API de OpenAI. Para llama.cpp existe el release hermano en GGUF (`isichan-ai/Inkling-2-Mini-Unlock-GGUF`).
- Latencia y throughput: aproximadamente 200 tokens/s en RTX 5090 a 64K de contexto, más del doble que los GGUF sobre llama.cpp (85,6 tokens/s en la misma prueba).

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Uncensored (eje) | Global (diagnosis) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Unlock-YASAKANI | `.yskn` (NVFP4/MXFP8) | 64K | 97,6 | 77,9 | Apache 2.0 | Hugging Face, motor YASAKANI |
| Inkling-2-Mini-Unlock (GGUF Q8) | GGUF UD-Q8_K_XL | no disponible | 96,2 | 80,4 | Apache 2.0 | Hugging Face, llama.cpp |
| Inkling-2-Mini original (GGUF Q8) | GGUF UD-Q8_K_XL | no disponible | 45,3 | 70,8 | Apache 2.0 | Hugging Face, llama.cpp |
| Inkling-2-Mini original (GGUF IQ4_XS) | GGUF UD-IQ4_XS | no disponible | no disponible | 68,8 | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de datos para comparar con modelos de otros autores de la misma categoría (abliterated multimodales) en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones que el original declina y no tiene entrenamiento de seguridad reaplicado; no debe desplegarse ante usuarios finales sin salvaguardas propias.
- Tiende a cerrar por su cuenta textos largos en torno a 1.000-1.500 caracteres; para piezas largas hay que pedir una sección cada vez.
- La comprensión de imágenes es algo inferior a la del modelo original (85,7 frente a 91,8 en el eje correspondiente).
- En herramientas de agente a veces inspecciona el entorno y termina sin escribir el fichero, igual que el original; repetir la ejecución suele resolverlo.
- El soporte de Inkling-2 en YASAKANI es experimental; otras GPU y Linux no han sido probados por el autor.
- `yasakani selfcheck` no tiene nada que comparar para esta carpeta (ver `NOTICE`); debe usarse `verify` para comprobar la descarga.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a un modelo de lenguaje sin entrenamiento de seguridad adicional.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplica la Acceptable Use Policy del modelo base de Thinking Machines Lab; el autor prohíbe explícitamente usos que faciliten violencia, armas de destrucción masiva, ataques a sistemas informáticos, abuso de menores o de otras personas, o cualquier actividad ilegal en la jurisdicción de uso.
- Modelo no oficial, no afiliado a Thinking Machines Lab ni a los autores de YASAKANI; el usuario es responsable de los outputs.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/isichan-ai/Inkling-2-Mini-Unlock-YASAKANI
- Release hermano en GGUF: https://huggingface.co/isichan-ai/Inkling-2-Mini-Unlock-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor YASAKANI: https://github.com/yasakani-dev/yasakani
- Acceptable Use Policy del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
