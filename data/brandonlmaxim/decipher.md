# brandonlmaxim/Decipher

## Resumen

Decipher es un derivado destilado y requantizado del modelo Mistral 5 Nano – NemoChonk 95B (Preview), un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros que Mistral AI diseñó para ejecutarse en una única GPU H100 o H200. Decipher, publicado por el usuario brandonlmaxim, reduce el modelo original para que pueda ejecutarse en un PC de gama consumidora con una GPU de 7 GB de VRAM, mediante la eliminación de 32 de sus 72 bloques, la requantización de los expertos a 2 bits por peso y un nuevo esquema de carga en el que los expertos más usados residen en la VRAM y el resto se transmiten desde el SSD bajo demanda.

El modelo conserva la arquitectura híbrida del original: 40 bloques, de los cuales 32 son bloques gated-delta (con memoria de estado fija) y 8 son bloques de atención estándar con caché por token. Mantiene la ventana de contexto de 1 millón de tokens, los 512 expertos por capa (activando 10 más 1 compartido) y una cabeza de predicción multi-token de 3 niveles para decodificación especulativa. El resultado es un modelo de 31,9 GB de descarga que, según el autor, alcanza entre 60 y 86 tokens por segundo en una RTX 3090 en modo rápido y entre 12 y 18 tokens por segundo en modo exacto sobre dos RTX 3090.

Su relevancia radica en que demuestra que es posible ejecutar un modelo de escala fronteriza (95B) en hardware consumidora mediante una combinación agresiva de poda de bloques, cuantización a 2 bits y offload selectivo a SSD. No obstante, el motor de ejecución necesario (Decipher engine, en Rust y CUDA) no es público todavía, y los formatos GGUF generados no son compatibles con llama.cpp, Ollama, vLLM ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 bloques (32 gated-delta, 8 atención), 512 expertos por capa, 10 expertos activos + 1 compartido por token |
| Parametros totales | 32.154.681.552 (aproximadamente 32,2B en pesos almacenados; el modelo original declara 95B) |
| Parametros activos | 10 expertos + 1 compartido por capa, no se indica el total de parámetros activos |
| Longitud de contexto | 1.000.000 de tokens (con caché por token solo en 8 de los 40 bloques) |
| Tipos de cuantizacion | 2 bits por peso en los expertos (repack en piezas de lectura secuencial) |
| Idiomas soportados | Inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (arquitectura `nemochonk`, plantilla de chat incluida); `decipher.gguf` (30,9 GB) + `decipher-mtp.gguf` (1,0 GB) + `tokenizer.json` (13 MB) |

## Arquitectura y entrenamiento

Decipher parte del modelo base Mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE de 95B parámetros diseñado para ejecutarse en una H100 o H200. El autor ha modificado la arquitectura eliminando 32 de los 72 bloques originales: quedan 32 bloques gated-delta, cuyo estado de memoria tiene tamaño fijo independientemente de la longitud del texto, y 8 bloques de atención estándar, los únicos que mantienen una caché por token. Esta proporción permite sostener una ventana de 1 millón de tokens con un coste de caché mucho menor que un transformer de atención completa.

La modificación principal en los pesos es la requantización de todos los expertos a 2 bits por peso, almacenados en piezas que el motor lee de forma secuencial, y la reorganización de los expertos en dos niveles: los expertos "cercanos" (los que un texto usa con más frecuencia) residen en la VRAM, mientras que todos los expertos ("lejanos") residen en el SSD y se leen solo cuando un token los requiere. Además, se incorpora un "near router" en modo rápido que, cuando un experto ya presente en la GPU es casi tan bueno como el elegido por el router, lo selecciona para evitar la lectura desde SSD. El vocabulario se recorta de 262.144 a 98.304 tokens (tokenizador tekken de Mistral, v15) y se elimina el codificador de imágenes, por lo que el modelo es solo de texto.

El modelo conserva la cabeza de predicción multi-token (MTP) de 3 niveles del original, que redacta los siguientes tokens y el modelo principal los verifica en una sola pasada (decodificación especulativa). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; el modelo es un derivado cuantizado y podado, no un modelo entrenado desde cero.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat de Mistral (tekken v15) que incluye etiquetas `[SYSTEM_PROMPT]`, `[MODEL_SETTINGS]`, `[INST]` y una fase de pensamiento delimitada por etiquetas `THINK`.
- Razonamiento con control de esfuerzo: el campo `reasoning_effort` de la plantilla admite los valores `low`, `high` y `max`.
- Capacidad de codificación, matemáticas, razonamiento, conocimiento e instrucciones, evaluada por el autor en una prueba de 38 preguntas (37/38 en modo rápido).
- Uso de herramientas (tool use): 4 de 5 aciertos en la prueba del autor.
- Razonamiento multi-paso y agentes: el modelo conserva las capacidades del original, aunque el autor advierte que las tareas agenticas de codificación largas no son su punto fuerte.
- Contexto largo de hasta 1 millón de tokens con un coste de caché reducido gracias al diseño híbrido gated-delta/atención.
- Decodificación especulativa mediante la cabeza MTP de 3 niveles.
- Multilingüismo: solo inglés declarado. No hay soporte de imágenes (codificador eliminado) ni de audio.

## Casos de uso

- Asistentes conversacionales con contexto largo en inglés: el modelo puede mantener conversaciones de muchos turnos y documentos extensos gracias a su ventana de 1 millón de tokens y a la caché reducida en solo 8 bloques de atención. Es adecuado para resúmenes de documentación larga o análisis de repositorios completos en un PC de gama consumidora.
- Generación y revisión de código en local: con 10/10 en la prueba de codificación del autor y soporte de tool calling, puede integrarse en editores o pipelines locales para autocompletado, generación de tests o explicación de fragmentos, siempre que no se requieran tareas agenticas de larga duración (el autor reporta 0/4 en tareas de 30 minutos en C, C++ y Rust).
- Prototipado de investigación en entornos con VRAM limitada: investigadores que quieran experimentar con un MoE de escala 95B sin acceso a H100/H200 pueden usar Decipher en una RTX 3090 con 7 GB de VRAM dedicados, aunque necesitarán el motor propietario (no público todavía) o esperar a que se libere.
- Razonamiento y matemáticas en local: con 8/8 en matemáticas y 6/6 en razonamiento en la prueba del autor, es utilizable para resolución de problemas de dificultad media en entornos sin conexión.
- Evaluación comparativa de técnicas de compresión: como caso de estudio de poda de bloques, cuantización a 2 bits y offload selectivo a SSD, es un artefacto útil para investigar los compromisos entre tamaño, velocidad y calidad.
- Educación y demostraciones offline: en aulas o talleres con GPU consumidora se puede demostrar la ejecución de un modelo de gran escala sin depender de servicios en la nube, siempre que se disponga del motor adecuado.
- Uso con esfuerzo de razonamiento variable: el campo `reasoning_effort` permite ajustar entre `low`, `high` y `max` según la latencia disponible, lo que encaja en aplicaciones interactivas donde el tiempo de respuesta importa.

## Benchmarks y rendimiento

El autor publica mediciones propias, no benchmarks estándar del sector. Se reproducen tal cual, indicando el setup.

| Prueba | Resultado | Condiciones |
|---|---|---|
| Prueba propia de 38 preguntas, modo rápido | 37/38 (código 10/10, matemáticas 8/8, razonamiento 6/6, conocimiento 5/5, instrucciones 4/4, tool use 4/5) | 2,4 GB de una RTX 5060 ocupada, 1,4–4,5 tokens/s |
| AA-Omniscience (300 preguntas públicas), modo exacto | 13,7 % de aciertos, índice 0,0 (175 calificadas) | Evaluado por el propio modelo siguiendo las reglas de Artificial Analysis |
| AA-Omniscience (300 preguntas públicas), modo rápido | 12,6 % de aciertos, índice −2,7 (300 calificadas) | Mismo setup |
| AA-Omniscience v1.1 del original (referencia de Artificial Analysis) | 19,67 % de aciertos | Grader de Artificial Analysis |
| Velocidad de escritura, modo rápido | 60–86 tokens/s | Una RTX 3090, 7 GB de VRAM |
| Velocidad de escritura, modo exacto | 12–18 tokens/s | Dos RTX 3090 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. Todos los números de la tabla son mediciones del autor; ninguno es extrapolado.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que funciona con 7 GB de VRAM en una GPU de gama consumidora, cargando los expertos cercanos en VRAM y transmitiendo el resto desde SSD. También se ha probado con 2,4 GB de VRAM en una RTX 5060, a costa de una velocidad de 1,4–4,5 tokens/s.
- GPU recomendadas: RTX 3090 (60–86 tokens/s en modo rápido); dos RTX 3090 para el modo exacto (12–18 tokens/s). El modelo original de Mistral requiere una H100 o H200.
- ¿Cabe en consumer GPU?: sí, en GPUs NVIDIA con al menos 7 GB de VRAM libres (RTX 3090, RTX 4090, RTX 5060 con menos VRAM pero mucha más latencia). El motor solo soporta NVIDIA y CUDA.
- Opciones de despliegue: el layout GGUF empleado (arquitectura `nemochonk`) no es compatible con llama.cpp, Ollama, vLLM ni LM Studio tal cual. Se requiere el "Decipher engine" (Rust y CUDA, Windows y Linux, tarjetas NVIDIA), que no es público todavía. El disco debe tener al menos 31,9 GB para los pesos y una SSD con buena tasa de lectura para el offload de expertos.
- Latencia y throughput estimados: 60–86 tokens/s en RTX 3090 con modo rápido; 12–18 tokens/s con modo exacto sobre dos RTX 3090; 1,4–4,5 tokens/s con 2,4 GB de VRAM en RTX 5060.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Decipher (este modelo) | 32,2B almacenados (derivado de 95B MoE) | 1.000.000 tokens | mistral-5-ecosystem-open-weight-license | Público en HF; requiere motor propietario no publicado para ejecutar |
| Mistral 5 Nano – NemoChonk 95B (Preview) | 95B (A7B) | 1.000.000 tokens | mistral-5-ecosystem-open-weight-license | Público en HF; requiere una H100/H200 |
| Llama 3.3 70B (referencia de tamaño similar en despliegue) | 70B | 128.000 tokens | Llama 3 License | Público; ejecutable con llama.cpp, vLLM |
| Qwen2.5 72B (referencia de tamaño similar) | 72B | 128.000 tokens | Apache 2.0 | Público; ejecutable con llama.cpp, vLLM |

Comparado con el original de Mistral, Decipher ocupa la mitad del espacio de descarga (31,9 GB frente a 63,3 GB), conserva 40 de los 72 bloques y la misma ventana de 1 millón de tokens, pero pierde conocimiento (13,7 % frente a 19,67 % en AA-Omniscience v1.1) y capacidad de visión (codificador eliminado). Frente a modelos de tamaño comparable como Llama 3.3 70B o Qwen2.5 72B, Decipher ofrece un contexto mucho mayor y una VRAM necesaria mucho menor, pero carece del ecosistema de motores estándar y está restringido a inglés. No se dispone de comparativas de benchmarks estándar con esos modelos.

## Limitaciones y advertencias

- Conocimiento inferior al del modelo original: el propio autor mide una caída de aproximadamente 6 puntos en AA-Omniscience v1.1 (13,7 % frente a 19,67 %), resultado de eliminar 32 de los 72 bloques.
- Tareas de codificación agentica largas: en las primeras pruebas con tareas de 30 minutos en C, C++ y Rust en modo rápido, el modelo resolvió 0 de 4. No es adecuado para flujos de trabajo agenticos de larga duración sin validación adicional.
- Sin visión: el codificador de imágenes del original ha sido eliminado; el modelo es solo texto.
- Solo inglés: la model card declara únicamente `en`, por lo que no hay garantías de calidad en castellano ni en otros idiomas.
- Compatibilidad: los archivos GGUF generados no cargan en llama.cpp, Ollama, vLLM ni LM Studio; requieren el motor Decipher, que no es público.
- Modo rápido: introduce una ligera pérdida de calidad (3,4 puntos por debajo del modo exacto en AA-Omniscience con 175 preguntas emparejadas) a cambio de velocidad.
- Licencia: la Mistral 5 Ecosystem Open-Weight License permite usar, modificar y compartir, pero un negocio que lo ofrezca como servicio o una empresa con más de 1.000 millones de dólares de ingresos anuales necesita una licencia comercial separada de Mistral AI.
- Tamaño en disco: 31,9 GB de descarga más el espacio del motor y de las cachés; requiere SSD para el offload de expertos con un rendimiento sostenido decente.
- Riesgo de alucinación: como cualquier modelo de lenguaje de esta escala, puede generar contenido incorrecto, especialmente en ámbitos de conocimiento factual y ante la reducción de bloques aplicada.
- Modelo no afiliado ni respaldado por Mistral AI; el aviso de atribución (2026 – Mistral) debe conservarse.
- Repositorio recién publicado (0 descargas, 0 likes), sin validación independiente de terceros de las cifras del autor.

## Enlaces

- Hugging Face: https://huggingface.co/brandonlmaxim/Decipher
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia en el repositorio: LICENSE.md (referenciada en la model card)
- Artificial Analysis (referencia de resultados del original citada por el autor): no se proporciona URL directa en la información disponible
- Repositorio del motor Decipher: no público (no disponible)
