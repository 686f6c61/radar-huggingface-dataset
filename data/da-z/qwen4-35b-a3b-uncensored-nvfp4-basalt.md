# da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado en formato Basalt del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La versión que nos ocupa parte del checkpoint abliterado de OpenUncensored, que elimina los mecanismos de rechazo del modelo original, y ha sido cuantizada a NVFP4 por el usuario da-z para su ejecución en GPUs NVIDIA Blackwell (sm_120) mediante el runtime Basalt. Se distribuye como un único fichero `.basalt` de 92,4 GB que integra pesos del modelo principal, torre de visión, tabla de n-gramas y dos drafters para decodificación especulativa.

El modelo resuelve el problema de desplegar un MoE de 35 000 millones de parámetros totales con unos 3000 millones de parámetros activos en hardware de consumo Blackwell, manteniendo un pipeline multimodal de imagen-texto. La cuantización NVFP4 aplicada a los expertos enrutados reduce drásticamente el espacio en disco y la VRAM necesaria, mientras que la inclusión de drafters MTP (multi-token prediction) y DFlash 2 permite acelerar la generación mediante decodificación especulativa.

Es relevante ahora porque combina tres tendencias recientes: la cuantización de precisión ultra-baja (4 bits FP con escalas por bloque) para modelos MoE, la decodificación especulativa con múltiples drafters especializados y la distribución en formatos de runtime propietarios optimizados para una arquitectura de GPU concreta. No obstante, el autor advierte que no se ha realizado ninguna evaluación de calidad ni medición de tasa de rechazo sobre este empaquetado cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión; decodificación especulativa MTP y DFlash 2 |
| Parametros totales | 35 000 millones (aproximado, según nomenclatura 35B-A3B) |
| Parametros activos | 3000 millones (aproximado, según nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K y Q8_0 (proyecciones densas), Q8_0 (tabla de n-gramas), BF16 (drafter DFlash 2) |
| Idiomas soportados | no disponible (la model card no los detalla; se mencionan pruebas en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (runtime Basalt, GPU NVIDIA Blackwell sm_120) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con 35 000 millones de parámetros totales y aproximadamente 3000 millones activos por token, según la convención de nombres 35B-A3B. El checkpoint original Qwen4-35B-A3B incluye una torre de visión que habilita el pipeline image-text-to-text. Sobre esta base, OpenUncensored aplicó una edición de tipo abliteration que reduce los rechazos del modelo; da-z ha convertido ese checkpoint a formato Basalt y ha añadido los drafters.

El empaquetado cuantiza los expertos enrutados a NVFP4 redondeando desde BF16, mientras que las proyecciones densas se almacenan en Q6_K cuando las filas son bloques completos de 256 valores y en Q8_0 en caso contrario. La tabla de n-gramas usa Q8_0. Se incluyen dos drafters: el MTP de Qwen con pesos actualizados del 7 de diciembre de 2026 y vocabulario de borrador propio, y el DFlash 2 de RadixArk en BF16, entrenado sobre el modelo original. La torre de visión conserva los pesos del checkpoint. La conversión se realizó con las herramientas de Basalt en los commits `a52b5798` y `f88eaabe`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento general en un modelo MoE de gran tamaño con activación dispersa.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión incluida.
- Decodificación especulativa con dos drafters seleccionables (MTP y DFlash 2) para acelerar la inferencia.
- Capacidad de producir salidas estructuradas (structured output) con buen rendimiento según las pruebas del autor.
- Generación de prosa y conversación multi-turno.
- Comportamiento sin rechazos (abliterated): el modelo puede generar contenido dañino, ofensivo o falso de forma deliberada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no detalladas; se mencionan pruebas en chino.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU Blackwell de consumo: el empaquetado NVFP4 permite ejecutar un MoE de 35B en una RTX 5080 de 16 GB según las pruebas del autor, lo que habilita prototipado e inferencia local sin infraestructura de centro de datos.
- Generación de salidas estructuradas en pipelines: el autor reporta 671 tokens por segundo en la prueba de structured output con MTP actualizado, adecuado para extracción de datos, generación de JSON y formateo automático.
- Conversación multi-turno en asistentes: con 339 tokens por segundo en la prueba de conversación, el modelo puede sostener diálogos interactivos con latencia baja en hardware de consumo.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text, puede emplearse para captioning, respuesta a preguntas sobre imágenes y extracción de información visual.
- Investigación sobre alineación y abliteration: al ser una versión sin rechazos, sirve para estudiar el comportamiento de modelos abliterados, medir sesgos residuales y comparar con el modelo original.
- Generación de prosa y contenido creativo sin restricciones de rechazo: útil en entornos controlados donde se requiere explorar temáticas que el modelo original rechazaría, con la advertencia de responsabilidad sobre el uso.
- Benchmarking de decodificación especulativa: la inclusión de dos drafters permite comparar MTP frente a DFlash 2 en términos de throughput en distintas cargas de trabajo.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad (tokens por segundo) en una RTX 5080 de 16 GB con Basalt `f88eaabe`, `basalt-bench --seed 1 -r 3` y KV en int8. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Prueba | MTP anterior | MTP actualizado | DFlash 2 |
|---|---:|---:|---:|
| Conversación | 299 | 339 | 284 |
| Salida estructurada | 401 | 671 | 628 |
| Prosa | 267 | 295 | 234 |

Las columnas MTP son la media de dos ejecuciones y la de DFlash 2 la media de cuatro. El autor indica una variación de aproximadamente el 10 % entre ejecuciones. El benchmark usa prompts cortos y una petición a la vez; no se midieron contextos largos ni peticiones en paralelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.basalt` ocupa 92,4 GB en disco; el autor lo ejecuta en una RTX 5080 de 16 GB, lo que implica que el runtime Basalt aplica descarga dinámica de expertos o gestión de memoria fuera del dispositivo. No se detalla el desglose exacto de VRAM residente.
- GPU recomendadas: NVIDIA Blackwell con sm_120 (RTX 50-series, B100, B200). El runtime Basalt está específicamente orientado a esta arquitectura.
- Cabe en GPU de consumo: sí, según la prueba del autor en RTX 5080 de 16 GB.
- Opciones de despliegue: exclusivamente el runtime Basalt (`basalt serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.basalt` es propietario de ese runtime.
- Latencia y throughput: 234-671 tokens por segundo según la prueba y el drafter, con prompts cortos y una petición concurrente. No se midieron contextos largos ni paralelismo.
- Almacenamiento: 92,4 GB para el fichero único.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / ~3B activos | no disponible | NVFP4 + Q6_K/Q8_0 | Apache 2.0 | Hugging Face, runtime Basalt |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada. La diferencia principal entre el modelo original y el abliterado es la reducción de rechazos; la diferencia entre el BF16 y este empaquetado es la cuantización NVFP4 y la inclusión de drafters.

## Limitaciones y advertencias

- No se realizó ninguna evaluación de calidad ni medición de tasa de rechazo sobre este empaquetado cuantizado; las cifras de OpenUncensored corresponden a sus pesos BF16.
- El propio autor advierte que la cuantización de expertos a 4 bits puede debilitar el efecto de la abliteration.
- Pruebas puntuales en temas políticos chinos muestran que la abliteration elimina los rechazos pero deja respuestas sesgadas, incompletas o erróneas, especialmente sobre Xinjiang y en chino.
- El modelo puede producir contenido dañino, ofensivo o falso de forma deliberada; la responsabilidad de uso recae en el usuario.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de lenguaje de gran tamaño.
- Limitaciones de contexto e idioma: no documentadas; la model card no especifica longitud de contexto ni lista de idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede infringir normativas locales o políticas de plataforma.
- Dependencia de hardware: el formato `.basalt` requiere GPU NVIDIA Blackwell (sm_120) y el runtime Basalt; no es portable a otras arquitecturas sin reconversión.
- El benchmark de velocidad usa prompts cortos y una sola petición; el rendimiento en contextos largos y cargas concurrentes no está medido.
- La actualización del 8 de diciembre de 2026 sustituye los pesos del drafter MTP; es necesario volver a descargar el fichero para obtenerla.

## Enlaces

- [Hugging Face: da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt](https://huggingface.co/da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt)
- [Modelo base abliterado: OpenUncensored/Qwen4-35B-A3B-Uncensored](https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Drafter DFlash 2: RadixArk/Qwen4-35B-A3B-Dflash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [Runtime Basalt (GitHub)](https://github.com/jesdga95/basalt)
- [Pack oficial de referencia: jesdga/Qwen4-35B-A3B-Basalt](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt)
- [Commit de pesos MTP actualizados (revision e45bb952)](https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d)
- [Revisión anterior del fichero (963804c3)](https://huggingface.co/da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt/tree/963804c308c409da109749e3e09c77cfcf9b7eee)
