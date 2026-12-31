# keypa/Inkling-2-Mini-NoThink-GGUF

## Resumen

Inkling-2-Mini-NoThink-GGUF es una modificacion no oficial de `thinkingmachines/Inkling-2-Mini`, publicada por el usuario keypa en Hugging Face. El objetivo es conseguir que el modelo responda directamente, sin abrir bloques de razonamiento interno, en cualquier ajuste de esfuerzo. No hay entrenamiento implicado: la modificacion consiste en editar dos filas de la cabeza de salida y en adaptar la plantilla de chat.

El repositorio se distribuye como GGUF para llama.cpp y esta pensado para despliegues locales. Incluye un archivo listo para ejecutar de 11,4 GB basado en la cuantizacion IQ3_S de `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF`, un add-on en formato LoRA de 1,6 MB para aplicar sobre otros GGUF, una plantilla `chat_template_nothink.jinja` y scripts para parchear tanto GGUF como los safetensors oficiales.

Es relevante porque ofrece una via sencilla de eliminar los tokens de razonamiento en un modelo conversacional con cadena de pensamiento, lo que reduce de forma drastica la longitud de las respuestas. En las pruebas publicadas, GSM8K pasa de 596 a 77 tokens por respuesta manteniendo 12/12 aciertos. La licencia es Apache 2.0. Los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles completos no disponibles; el modelo base tiene 48 capas segun la informacion recogida en la busqueda web) |
| Parametros totales | No disponible (el recuento de parametros no aparece en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada en la model card; el ejemplo de ejecucion usa `-c 16384` y se ha probado con prompts de hasta 2.048 tokens |
| Tipos de cuantizacion | GGUF IQ3_S (archivo principal); add-on LoRA en GGUF de 1,6 MB; scripts para safetensors oficiales |
| Idiomas soportados | No disponibles (se incluye una prueba en frances, pero no hay lista oficial de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LoRA GGUF y safetensors (parcheable mediante script) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un modelo conversacional con soporte de razonamiento interno. La informacion disponible indica que tiene 48 capas, con 8 visitas globales y 40 visitas de ventana deslizante en el KV cache. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

Esta version no ha sido entrenada. La modificacion se limita a dos cambios: primero, dos filas de la cabeza de salida, de 201.024, se alteran de modo que `<|content_text|>` pasa a ser TEXT + THINK y `<|content_thinking|>` se convierte en una copia de un token nunca usado. Los embeddings no se tocan, por lo que el razonamiento antiguo presente en un historial de conversacion sigue siendo legible. Segundo, la plantilla de chat fuerza que todos los ajustes de esfuerzo, de `none` a `max`, se rendericen como 0,1 e inserta un bloque cerrado fijo ("I know what to do next.") antes de cada respuesta. Ese bloque forma parte del prompt y no se genera.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento aritmetico y matematico directo sin tokens de pensamiento visibles.
- Resolucion de problemas de logica y conteo, con resultados mixtos (un caso de caballeros y escuderos mostro autocorreccion).
- Generacion y depuracion de codigo, incluida la implementacion de un parser en Python que supero 26 comprobaciones.
- Extraccion de informacion estructurada, como JSON a partir de texto con correcciones.
- Solicitudes de herramientas (tool calling): se registraron 24/24 llamadas correctas cuando se requiere herramienta y 4/4 aciertos cuando no se requiere.
- Capacidad multilingue parcial (se verifico una respuesta en frances con reglas de formato).
- Modo sin pensamiento garantizado: cero tokens de razonamiento generados en todas las pruebas publicadas.
- Compatibilidad con endpoints y con llama.cpp mediante `--jinja`.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (se ha probado con ventanas de hasta 16.384 tokens) y respuestas directas sin latencia extra por razonamiento interno.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar o corregir fragmentos de codigo, con respuestas mas cortas y predecibles.
- Extraccion de datos estructurados: convierte texto libre con correcciones en JSON limpio, util para procesos de ingestion o normalizacion de registros.
- Asistentes de calculo y matematicas: resuelve operaciones aritmeticas y problemas de conteo con respuestas breves, adecuado para integraciones en hojas de calculo o herramientas educativas.
- Planificacion de viajes y gestion de restricciones: mantiene el recuerdo de restricciones actualizadas en conversaciones de varios turnos, aunque conviene validar los datos factuales.
- Despliegue en entornos con recursos limitados: el archivo IQ3_S de 11,4 GB se ejecuta en una GPU gratuita de Colab T4 con velocidades medidas de generacion de 38,6 tokens por segundo.
- Prototipado rapido con llama-server: la plantilla incluida y el formato GGUF permiten levantar un servidor compatible con la API de OpenAI en pocos minutos.

## Benchmarks y rendimiento

Los datos disponibles provienen de pruebas del autor con decodificacion greedy sobre IQ3_S y conjuntos pequenos.

| Prueba | Original (esfuerzo por defecto) | No-think |
|---|---|---|
| GSM8K, mismas 12 preguntas | 12/12, 596 tokens por respuesta | 12/12, 77 tokens por respuesta |
| MMLU-Pro, mismas 12 preguntas | 7/12 (5 cortadas a 4.000 tokens), 2.432+ tokens | 10/12, 289 tokens (1 cortada a 1.024) |
| GSM8K, 28 preguntas reservadas | No ejecutado | 27/28, 87 tokens |
| MMLU-Pro, 28 preguntas reservadas | No ejecutado | 23/28, 316 tokens |
| Solicitudes que requieren herramienta | No ejecutado | 24/24 |
| Solicitudes sin herramienta | No ejecutado | 4/4 |
| Tokens de pensamiento generados | 503 (GSM8K) y 2.288+ (MMLU-Pro) | 0 |

Ademas se publican 11 ejemplos de prompts ejecutados una vez, con resultados cualitativos: la aritmetica y el conteo fueron correctos; el parser en Python paso las 26 comprobaciones; la extraccion JSON fue correcta. El caso de caballeros y escuderos contradijo al principio y se autocorrigio en la respuesta visible.

## Requisitos de hardware

- VRAM estimada: el archivo IQ3_S ocupa 11,4 GB en disco, por lo que la inferencia completa en GPU requiere alrededor de 11,4 GB solo para pesos, mas espacio para el KV cache.
- GPU recomendadas: Tesla T4 (16 GB) funciona con todas las capas en GPU; se necesita mas VRAM para contextos mayores. GPUs de 24 GB como la RTX 4090 permiten mayor contexto y comodidad.
- Cabe en consumer GPU: si, en tarjetas con al menos 12-16 GB de VRAM; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y llama-server (con `--jinja`), vLLM y transformers parcheando los safetensors (no probado en modelo completo segun la model card), endpoints compatibles.
- Latencia y throughput medidos en Tesla T4 (todas las capas en GPU, `llama bench`, b13719, 3 repeticiones): prompt de 512 tokens a 355 +/- 48 tokens/s; prompt de 2.048 tokens a 593 +/- 12 tokens/s; generacion de 128 tokens a 38,6 +/- 0,1 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NoThink-GGUF | No disponible | No especificado (probado a 16.384) | 27/28 GSM8K held-out, 0 tokens de pensamiento | Apache 2.0 | HF GGUF |
| thinkingmachines/Inkling-2-Mini (original) | No disponible | No especificado | 12/12 GSM8K con ~596 tokens; MMLU-Pro 7/12 cortado a 4.000 tokens | No disponible | HF oficial |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | No disponible | No especificado | No disponible | No disponible | HF GGUF |

No hay modelos comparables clasicos con datos suficientes en la informacion proporcionada. La comparacion directa mas util es con el propio modelo base, que difiere en la supresion del razonamiento y en la reduccion de tokens generados.

## Limitaciones y advertencias

- La modificacion no ha sido entrenada; solo se editaron filas de la cabeza de salida y la plantilla de chat, por lo que puede haber efectos no previstos en tareas diferentes de las probadas.
- La comparacion en MMLU-Pro no demuestra que no-think sea mas preciso: el original fue cortado en 5 preguntas a 4.000 tokens. En una pregunta dificil el original acerto tras 3.685 tokens donde no-think fallo.
- Las muestras de evaluación son pequenas (12 y 28 preguntas); la tasa de tool calling puede bajar en solicitudes nuevas porque la redaccion de herramientas se eligio sobre las mismas solicitudes de prueba.
- El caso de caballeros y escuderos mostro autocorreccion: el modelo puede contradecirse antes de llegar a la respuesta correcta.
- Las recomendaciones de viaje generadas no fueron verificadas factualmente.
- El script para safetensors no ha sido probado en una ejecucion completa del modelo.
- Los idiomas soportados no estan documentados.
- Riesgo de alucinacion inherente a modelos generativos, reducido por la ausencia de razonamiento visible pero no eliminado.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de una modificacion no oficial conviene revisar las condiciones del modelo base antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keypa/Inkling-2-Mini-NoThink-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de origen: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Hilo de Reddit sobre memoria y velocidad: https://www.reddit.com/r/LocalLLM/comments/1y1xyqh/inkling_2_mini_memory_and_speed_explained_the/
