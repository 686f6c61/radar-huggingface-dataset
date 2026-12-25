# bartowski/Hy4.1-flash-GGUF

## Resumen

Hy4.1-flash es un modelo de lenguaje instructivo de tipo mezcla de expertos (MoE) desarrollado por el equipo Hy de Tencent, con capacidad de entrada de imagen construida sobre un codificador visual derivado de SigLIP2. El checkpoint original tiene aproximadamente 220 000 millones de parámetros (218.938.353.741 según los metadatos del Hub) y está pensado para trabajo de conocimiento cotidiano, desarrollo de frontend y uso de ordenador («computer use»), con un interruptor que activa o desactiva el razonamiento.

Esta ficha documenta la cuantización GGUF publicada por bartowski, que convierte el modelo original `tencent/Hy4.1-flash` a formato GGUF mediante llama.cpp (release b13560) con fichero imatrix. La cuantización es relevante porque permite ejecutar un modelo de esta escala en infraestructura local o servidores propios mediante llama.cpp, aunque los ficheros resultantes siguen siendo muy grandes (136,31 GB en Q4_K_M y hasta 232,82 GB en Q8_0).

Una advertencia importante: el borrador DFly2.1 usado para decodificación especulativa en el modelo original se descarta durante la conversión y no está incluido en esta publicación, por lo que la ruta de decodificación especulativa descrita en la ficha original no está disponible aquí. El modelo funciona exclusivamente con entrada de texto e imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con codificador visual derivado de SigLIP2 |
| Parametros totales | 218 938 353 741 (~220B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q6_K_S, Q5_K_M, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_0, IQ4_XS, Q3_K_L, IQ3_M, Q3_K_M, IQ3_XS |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia propia de Tencent, categoría «other» en el Hub) |
| Formato de pesos | GGUF (con fichero mmproj para la parte multimodal) |

## Arquitectura y entrenamiento

Hy4.1-flash es un transformer de mezcla de expertos con codificador visual derivado de SigLIP2, según la model card de la cuantización. El modelo original incluye un borrador DFly2.1 para decodificación especulativa, pero bartowski indica explícitamente que ese componente se elimina en la conversión y no está presente en esta publicación GGUF, de modo que la decodificación especulativa no está disponible en esta versión.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización se realizó con llama.cpp en su release b13560 y se generó un fichero imatrix para mejorar la calidad de los tipos de cuantización de baja precisión. La model card incluye el formato de prompt con etiquetas propias (`hy_start`, `hy_middle`, `hy_end`, `reasoning_mode`) y un bloque de definición de herramientas en XML para function calling.

## Capacidades

- Generación de texto conversacional en modo instructivo.
- Entrada de imágenes: el pipeline es `image-text-to-text` y requiere el fichero mmproj para la parte multimodal.
- Razonamiento conmutable: el formato de prompt incluye un campo `reasoning_effort` (por ejemplo `reasoning_effort:high`) y etiquetas think para activar o desactivar el modo de razonamiento.
- Llamada a funciones (function calling): el formato de prompt define herramientas en etiquetas XML `<tools>` y devuelve llamadas en etiquetas `tool_calls` / `tool_call`, con pares de argumentos clave-valor.
- Uso de ordenador («computer use») y desarrollo de frontend, según la descripción del modelo original.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con modo instructivo y function calling para consultar sistemas internos (por ejemplo, precios de acciones como en el ejemplo de la model card) mediante las etiquetas `tool_calls`.
- Automatización de tareas de conocimiento: redacción, resumen y análisis de documentos como aplicación principal declarada («everyday knowledge work»), con el razonamiento activable según la dificultad de la tarea.
- Desarrollo de frontend: generación y revisión de código de interfaz de usuario, aprovechando la orientación declarada del modelo a esta tarea.
- Agentes de «computer use»: el modelo está diseñado para interactuar con ordenadores; combinado con function calling puede encadenar acciones multi-paso sobre aplicaciones.
- Análisis de imágenes con texto: al soportar entrada de imagen vía `image-text-to-text` y fichero mmproj, sirve para describir capturas de pantalla, diagramas de interfaz o documentos escaneados.
- Asistente de razonamiento con esfuerzo configurable: el campo `reasoning_effort` permite ajustar el coste computacional del razonamiento según la tarea, útil en pipelines con presupuesto de latencia variable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 110,83 GB (IQ3_M) y 232,82 GB (Q8_0) solo para los pesos; hay que sumar la caché KV y el fichero mmproj para la entrada de imagen.
- Recomendación del autor: Q4_K_M (136,31 GB) como equilibrio entre tamaño y rendimiento; Q6_K (204,47 GB) y Q6_K_S (198,32 GB) para calidad casi perfecta.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de los pesos, se necesitan configuraciones multi-GPU o nodos de memoria unificada (tipo Apple silicon con memoria muy alta).
- ¿Cabe en GPU de consumo? No con los tamaños publicados: incluso la cuantización más pequeña (108,52 GB en Q3_K_M) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: llama.cpp (herramienta usada para la cuantización, release b13560); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo servidor compatible con OpenAI. No se confirma vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponibles. Además, la decodificación especulativa (DFly2.1) no está incluida en esta publicación.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. La única referencia disponible es el propio modelo original `tencent/Hy4.1-flash`, del que esta publicación es una cuantización: comparte los 220B parámetros totales, pero carece del borrador DFly2.1 para decodificación especulativa y ofrece pesos en GGUF frente al formato original.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bartowski/Hy4.1-flash-GGUF (esta cuantización) | 218,9B | no disponible | tencent-hy-license | GGUF, llama.cpp |
| tencent/Hy4.1-flash (original) | ~220B | no disponible | tencent-hy-license | Checkpoint original con DFly2.1 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sin decodificación especulativa: el borrador DFly2.1 se elimina en la conversión; si se necesita, hay que usar el checkpoint original.
- Entrada multimodal condicionada: la parte de imagen requiere descargar y cargar el fichero mmproj; sin él, solo funciona con texto.
- Licencia no estándar: `tencent-hy-license` (categoría «other» en el Hub); hay que revisar los términos para uso comercial y redistribución antes de desplegar en producción.
- Tamaño extremo: el repo ocupa 2713,8 GB y ningún fichero de pesos cabe en GPU de consumo; el despliegue exige infraestructura de gama alta.
- Riesgo de alucinación: no disponible en la información proporcionada; se recomienda validar salidas en tareas sensibles.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.
- Contexto: no se especifica la longitud de ventana en la model card; hay que comprobarla en el modelo original antes de planificar conversaciones largas.
- El modelo está creado y actualizado el 25 de diciembre de 2026 y registra 0 descargas y 0 «likes» en el momento de la consulta: es una publicación muy reciente y sin validación comunitaria todavía.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Hy4.1-flash-GGUF
- Modelo original: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp usada (b13560): https://github.com/ggml-org/llama.cpp/releases/tag/b13560
- Q4_K_M: https://huggingface.co/bartowski/Hy4.1-flash-GGUF/tree/main/Hy4.1-flash-Q4_K_M
