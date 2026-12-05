# litert-community/olmicro-275m-base

## Resumen

Olmicro 275M Base para LiteRT-LM es una conversión del modelo base `allenai/olmicro-275m-base` de Ai2, empaquetado por la comunidad `litert-community` como un único fichero LiteRT-LM optimizado para ejecución en CPU de dispositivos móviles. No se trata de un modelo nuevo ni de un fine-tune: es una reexportación de los 192 tensores BF16 originales a FP32 dentro de un grafo LiteRT, con el tokenizer original empaquetado sin modificar. El objetivo es permitir inferencia local en Android y macOS sin necesidad de frameworks de servidor, usando la herramienta `litert-lm` de Google AI Edge.

El modelo es un transformer decoder-only de 275 millones de parámetros con una ventana de contexto limitada a 2.048 tokens. Al ser un modelo base, no está alineado para seguir instrucciones ni para mantener conversaciones: su función es continuar texto. Esto lo sitúa en la categoría de modelos de investigación y experimentación educativa, no en la de asistentes listos para producción.

Su relevancia actual radica en la demostración de despliegue on-device: el autor reporta velocidades de prefill de 75 a 82 tokens por segundo y decodificación de 25 a 26 tokens por segundo en un Pixel 8a con CPU de 4 hilos, con una huella de fichero de 1,1 GB. Es un caso práctico de cómo llevar un modelo de 275M a hardware de consumo sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, sin instrucciones) |
| Parametros totales | 275 millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (kv2048) |
| Tipos de cuantizacion | FP32 (unica version publicada en este repo) |
| Idiomas soportados | no disponible (la model card no especifica) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (grafo LiteRT empaquetado), 1.113.505.792 bytes |
| Tamano del repo | 1,1 GB |
| Runtime | litert-lm (PyPI), LiteRT-LM v0.20.1 |
| Plantilla de chat | no (modelo base, sin chat template ni token de inicio) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo original de Ai2, un transformer decoder-only de 275M de parámetros. La model card de esta conversión no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original `allenai/olmicro-275m-base` y no se reproducen aquí. Lo que sí documenta esta ficha es el proceso de empaquetado: los 192 tensores BF16 del autor se expandieron a FP32 y se exportaron a un único grafo LiteRT, y el `tokenizer.json` original se incluyó sin cambios.

La innovación técnica relevante no está en el modelo sino en el formato de despliegue: un solo fichero `.litertlm` que contiene pesos, tokenizer y grafo, ejecutable con el comando `litert-lm` en CPU. La exportación mantiene equivalencia byte a byte con el modelo original en FP32 sobre CPU con decodificación greedy, según las comprobaciones del autor en macOS arm64 y Android arm64. No hay decodificación especulativa, atención lineal ni mecanismos híbridos documentados.

## Capacidades

- Generación de texto por continuación: completa secuencias a partir de un prefijo, sin seguir instrucciones.
- Razonamiento aritmético básico, aunque con errores frecuentes (el autor documenta que tras `17 × 23 =` escribe 391 y luego afirma que 391 es primo).
- Generación de texto en formato de preguntas de opción múltiple, como se observa en el ejemplo de la model card sobre la capital de Francia.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas.
- No dispone de modo thinking, visión ni audio.
- No tiene plantilla de chat, por lo que no es apto para conversación multi-turno sin un envoltorio externo.

## Casos de uso

- Experimentación educativa con modelos de lenguaje: sirve para estudiar el comportamiento de un modelo base pequeño, la diferencia entre prefill y decode, y el efecto de la temperatura y el top-k en la continuación de texto.
- Pruebas de despliegue on-device en Android: permite validar la cadena de herramientas LiteRT-LM en un Pixel 8a o dispositivo similar antes de invertir en modelos mayores, con métricas concretas de latencia y throughput.
- Generación de texto de relleno o completado en aplicaciones de demostración: al ser un modelo base, puede usarse para autocompletar fragmentos en prototipos donde no se requiera precisión factual.
- Benchmarking de runtime: comparar el rendimiento de LiteRT-LM frente a otras soluciones (llama.cpp, MLC) en el mismo hardware con un modelo de referencia pequeño y reproducible.
- Investigación sobre cuantización y exportación: el fichero FP32 sirve como referencia para medir la degradación al pasar a int8 o int4 en futuras versiones.
- Educación sobre limitaciones de los modelos base: el ejemplo documentado del error aritmético es un caso práctico para explicar por qué los modelos base no son asistentes fiables.

## Benchmarks y rendimiento

El autor publica métricas de velocidad en un Pixel 8a (Android 16, CPU de 4 hilos, LiteRT-LM v0.20.1, 2026-12-05):

| Ejecucion | Prefill 1.024 tokens (tokens/s) | Decode 256 tokens (tokens/s) | Time to first token (s) |
|---|---|---|---|
| 1 | 82,42 | 26,03 | 12,46 |
| 2 | 74,98 | 25,83 | 13,70 |
| 3 | 77,03 | 25,39 | 13,33 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en la configuración documentada; el modelo se ejecuta en CPU. El fichero ocupa 1,1 GB en disco y requiere memoria RAM equivalente para cargarse.
- GPU: el autor probó el delegado GPU en un Pixel 8a y en un Snapdragon Galaxy S26 y falló en ambos casos. El delegado rechazó cinco tipos de operaciones (ADD, EMBEDDING_LOOKUP, EXP, GATHER y RESHAPE) y la ejecución se detuvo antes de generar texto. No hay soporte GPU funcional documentado.
- CPU: funciona en Apple silicon (macOS arm64) y en Android arm64. El autor lo validó en un Pixel 8a con 4 hilos.
- Cabe en hardware de consumo: sí, en CPU de móvil y en portátiles Apple silicon.
- Despliegue: `litert-lm` desde PyPI (v0.20.1) o binarios `litert_lm_main` / `litert_lm_advanced_main` de las releases de LiteRT-LM en GitHub.
- Latencia: time to first token de 12,46 a 13,70 s en Pixel 8a con prefill de 1.024 tokens; decodificación de 25 a 26 tokens/s.
- Advertencia operativa: si la descarga se interrumpe sin error, el fichero truncado permanece en la caché (`~/.litert-lm/cache/huggingface/litert-community/olmicro-275m-base/`) y las ejecuciones posteriores lo reutilizan; litert-lm 0.20.1 no compara el tamaño descargado con el esperado. Ante errores de bus o `too large for file size`, hay que borrar el fichero y volver a descargarlo.
- Advertencia de stdin: cuando stdin no es un terminal (por ejemplo, una tubería), `litert-lm run` espera a que stdin se cierre y añade su contenido al prompt; conviene añadir `< /dev/null`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/olmicro-275m-base (este) | 275M | 2.048 | `.litertlm` FP32 | Apache-2.0 | Solo CPU; GPU no funcional en los dispositivos probados |
| allenai/olmicro-275m-base (original) | 275M | no disponible | safetensors BF16 | Apache-2.0 | Modelo fuente; requiere framework de inferencia estándar |
| Qwen3-0.6B (mencionado en la model card) | 600M | no disponible | varios | no disponible | Citado solo como caso de fallo del runtime en builds Android v0.18.0/v0.18.1 |

No se dispone de datos de benchmarks de calidad para establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; puede continuar con texto incorrecto.
- Error aritmético documentado: tras `17 × 23 =` escribe 391 y luego lo clasifica como número primo.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin soporte GPU funcional en los dispositivos probados (Pixel 8a y Snapdragon Galaxy S26); el delegado GPU rechaza cinco tipos de operaciones.
- Posible inestabilidad en builds Android de LiteRT-LM v0.18.0 y v0.18.1, que sufren SIGSEGV al construir el motor GPU para ficheros con pesos en sección TFLiteWeights (issue LiteRT-LM #3986).
- Gestión de caché deficiente en litert-lm 0.20.1: descargas truncadas no se detectan y se reutilizan.
- Idiomas soportados no documentados; no hay garantía de calidad multilingüe.
- Licencia Apache-2.0, pero la model card del autor original indica que el modelo "está destinado a investigación y uso educativo de acuerdo con las Responsible Use Guidelines de Ai2", lo que introduce una restricción de uso adicional a considerar en producción.
- Sin plantilla de chat ni token de inicio: requiere envoltorio externo para cualquier uso conversacional.
- Riesgo de alucinación alto por su naturaleza de modelo base y su tamaño reducido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/olmicro-275m-base
- Modelo original: https://huggingface.co/allenai/olmicro-275m-base
- Revisión del modelo original usada: https://huggingface.co/allenai/olmicro-275m-base/tree/04437a6ce781aa9fbd3063f74d372cf7e1999c06
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Issue LiteRT-LM #3986: https://github.com/google-ai-edge/LiteRT-LM/issues/3986
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- litert-lm en PyPI: https://pypi.org/project/litert-lm/
