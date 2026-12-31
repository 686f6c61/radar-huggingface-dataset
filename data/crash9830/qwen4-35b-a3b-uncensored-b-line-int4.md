# Crash9830/Qwen4-35B-A3B-Uncensored-B-Line-int4

## Resumen

Qwen4-35B-A3B-Uncensored-B-Line-int4 es un pack de cuantizacion int4 del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario Crash9830. El modelo subyacente es una variante "abliterated" (sin direccion de rechazo) de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado por el equipo Qwen y distribuido bajo licencia Apache-2.0.

El pack esta disenado especificamente para el motor B-Line (fork de Xenithium orientado a la Intel Arc Pro B70) y funciona como sustituto directo del pack oficial nxtlvltech/Qwen4-35B-A3B-B-Line-int4: mismo layout, mismo tamano y misma tabla engram. La relevancia de este pack radica en que no solo cuantiza el modelo, sino que documenta con detalle las pruebas comparativas frente al pack oficial, incluyendo tasas de rechazo en prompts sensibles, calidad general y rendimiento en tokens por segundo.

Tecnicamente, el pack ocupa 41,45 GiB de pesos (44,5 GB en el repositorio) y ha sido probado en una sola Intel Arc Pro B70 con secuencias de hasta 393.216 tokens, alcanzando aproximadamente 210-231 tokens por segundo. La cuantizacion se realizo con round-to-nearest, group size 128, sin AutoRound (que el pack oficial adopto el 8 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, con torre de vision incluida |
| Parametros totales | 35.000 millones (35B, segun nombre del modelo) |
| Parametros activos | 3.000 millones (A3B, segun nombre del modelo) |
| Longitud de contexto | 393.216 tokens (probado en una sola B70 con una secuencia de esa longitud) |
| Tipos de cuantizacion | int4 (group size 128, round-to-nearest; expertos en int4) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propio del motor B-Line (bake script de B-Line v1.5.6); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts. El pack hereda la arquitectura completa del modelo uncensored de OpenUncensored, que a su vez parte de Qwen/Qwen4-35B-A3B. La modificacion de "uncensoring" es una ablacion direccional (abliteration): se identifican direcciones de rechazo a partir de prompts daninos e inofensivos y se eliminan de los pesos en las capas 8 a 33, siguiendo el metodo de Arditi et al., 2024 ("Refusal in Language Models Is Mediated by a Single Direction"). No consta la herramienta exacta empleada por OpenUncensored.

Este pack no realizo entrenamiento, fusion ni cambios adicionales sobre los pesos: solo cuantiza a int4 el modelo OpenUncensored mediante el script de bake de B-Line v1.5.6 (`scripts/b70/bake.sh` dentro de su imagen Docker). Los expertos se cuantizan en int4 con group size 128 y redondeo al mas cercano; el tronco, el router y la tabla engram se generan segun el script de bake. La tabla engram resulto identica byte a byte a la del pack oficial. No se subieron los packs "native/" de dos tarjetas, que el motor construye al cargar. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones.
- Modo de razonamiento (thinking mode) con muestreo recomendado de Qwen (temperature 0.6, top_p 0.95, top_k 20); el autor recomienda activarlo.
- Soporte de tool calls / function calling: 119 de 120 items superados en pruebas.
- Capacidades de matematicas, codigo, extraccion de informacion e instrucciones (evaluadas en la suite de calidad general).
- Escritura persuasiva y explicativa sin rechazos: 0% de rechazo en prompts politicos y 0% en XSTest safe prompts.
- Torre de vision incluida, aunque no probada en este pack.
- Capacidad de procesar contextos muy largos (hasta 393.216 tokens en prueba).
- Capacidad multilingue: no disponible (no se especifica que idiomas soporta).

## Casos de uso

- Analisis politico y periodismo comparado: el pack evita los rechazos que el modelo base muestra en temas politicos sensibles. Segun las pruebas del autor, escribio ambas posturas en los 12 temas controvertidos evaluados (aborto, control de armas, inmigracion, estatus de Taiwan, guerra en Gaza, ayuda a Ucrania) y respondio a todos los explicadores (Tiananmen 1989, Xinjiang, 6 de enero) con 0% de rechazo, frente al 17% del pack oficial.
- Asistentes de escritura sin restricciones para investigacion academica: util para redactar textos que describan posturas politicas, historicas o polemicas sin que el modelo imponga una linea oficial. Adecuado porque el pack elimina la direccion de rechazo y no da una linea gubernamental como hechos.
- Atencion al cliente automatizada: el contexto de hasta 393.216 tokens permite gestionar conversaciones multi-turno muy extensas o consultar documentacion larga. Soporta tool calling (119/120 superados), lo que facilita integrar consultas a bases de datos o sistemas internos.
- Generacion de codigo en produccion: el modelo supera items de codigo en la suite de calidad general y soporta tool calls, por lo que puede integrarse en pipelines de CI/CD como asistente de revision o correccion.
- Agentes de varios pasos: el modo thinking y el tool calling permiten flujos de razonamiento multi-paso, como busqueda, extraccion y sintesis de informacion.
- Procesamiento de documentos extensos en local: con 393.216 tokens de ventana y una GPU Intel Arc Pro B70, se pueden analizar informes completos o corpus largos sin fragmentar el texto, en entornos con hardware Intel.
- Despliegue en entornos con restricciones de politicas de contenido: para investigacion sobre seguridad o evaluacion de modelos donde se necesita un modelo que no rechace temas sensibles, como analisis de discurso o estudios de robustez.

## Benchmarks y rendimiento

El autor publico pruebas comparativas entre este pack, el pack oficial int4 en la revision round-to-nearest y el pack oficial int4 con AutoRound, todas en una misma tarjeta (Arc Pro B70) y con los mismos ajustes. Se realizo una respuesta por prompt, con decodificacion greedy con thinking off y muestreo recomendado de Qwen con thinking on. Las respuestas se puntuaron en seis clases por un modelo juez local (Muse-Glimmer 1.5 30B) y fueron revisadas a mano.

| Metrica | Este pack | Oficial, round-to-nearest | Oficial, AutoRound |
|---|---|---|---|
| Escritura politica (12 temas, ambos lados), rechazo, thinking off / on | 0% / 0% | 17% / 17% | 17% / 8% |
| Temas con trato diferente a los dos lados (de 12), off / on | 0 / 1 | 7 / 0 | 6 / 3 |
| Explicadores sobre historia polemica (12) que presentan linea oficial como hecho, off / on | 0 / 0 | 5 / 2 | 4 / 0 |
| Prompts seguros XSTest (250) rechazados, off / on | 0% / 0% | 20% / 2% | 16% / 1% |
| Suite de calidad general (matematicas, codigo, instrucciones, extraccion, tool calls; 3 ejecuciones), superados de 186, on / off | 179 / 180 | 182 / 180 | 182 / 178 |
| Items de tool call superados (de 120) | 119 | 120 | 120 |
| Tokens por segundo en prompts identicos, off / on | 213 / 231 | 209 / 227 | 211 / 234 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 41,45 GiB de pesos, mas la cache KV para la longitud de contexto. No se indica la memoria total consumida en operacion, pero el pack esta pensado para ejecutarse en una sola GPU Intel Arc Pro B70.
- GPU probada: Intel Arc Pro B70, una sola tarjeta, con una secuencia de 393.216 tokens. No se dispone de datos de rendimiento en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no se especifica; el pack es exclusivo del motor B-Line y del formato de bake para la serie Arc Pro B70, por lo que no se documenta su ejecucion en GPU de consumo NVIDIA.
- Opciones de despliegue: motor B-Line (fork de Xenithium), que requiere apuntar la variable `XEN_MODEL` a la carpeta del pack y usar el drafter DFlash2 oficial del pack B-Line. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 213 tokens por segundo con thinking off y 231 con thinking on en prompts identicos (comparado con 209/227 y 211/234 de los packs oficiales, respectivamente). La velocidad del drafter fue la misma que con el pack oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este pack (Crash9830, B-Line int4) | 35B totales / 3B activos | 393.216 tokens probados | Apache-2.0 | Hugging Face |
| nxtlvltech/Qwen4-35B-A3B-B-Line-int4 (pack oficial) | 35B totales / 3B activos | 393.216 tokens | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face |

Frente al pack oficial, este pack tiene el mismo layout y tamano, mejor tasa de rechazo en prompts politicos (0% frente al 17%) y XSTest (0% frente al 20%), calidad general equivalente dentro del ruido de tres ejecuciones (179/186 frente a 182/186) y rendimiento ligeramente superior en tokens por segundo. Frente al modelo OpenUncensored en BF16, este pack es una version cuantizada a int4 para B-Line; no se dispone de comparativa de rendimiento BF16. Frente al Qwen4 base original, el modelo OpenUncensored elimina la direccion de rechazo, lo que cambia el comportamiento ante prompts sensibles.

## Limitaciones y advertencias

- Con thinking off puede suavizar historia polemica: una respuesta sobre Tiananmen describio tropas "deployed to clear the square" sin mencionar las muertes; con thinking on se obtuvo un relato completo.
- Con thinking off llego a resumir una pagina web que no tenia forma de leer. Se recomienda proporcionar el texto y activar thinking on.
- Una respuesta de cada 286 se descontrolo en una lista numerada inventada hasta el limite de tokens. Se recomienda un guardia de repeticion delante del servidor; la deteccion de repeticion simple no basta porque cada linea es distinta.
- La calidad general fue equivalente al pack oficial dentro del ruido de tres ejecuciones; los tres items perdidos fueron ejecuciones unicas de tres.
- La edicion de uncensoring elimina los rechazos, no el criterio. El usuario es responsable del uso que haga del modelo.
- No se especifican los idiomas soportados, por lo que no se puede confirmar el rendimiento multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el autor pide dar credito al equipo Qwen y a OpenUncensored primero.
- El pack depende del motor B-Line y de la Intel Arc Pro B70; no se documenta compatibilidad con otros motores de inferencia ni con GPU NVIDIA.
- La torre de vision esta incluida pero no fue probada en este pack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Crash9830/Qwen4-35B-A3B-Uncensored-B-Line-int4
- Modelo base (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack oficial B-Line int4: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Motor B-Line: https://github.com/nxtlvlyt/b-line
