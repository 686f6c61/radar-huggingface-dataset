# colddRazer/Qwen3.5-9B-ultra-uncensored-heretic-EXL3-4bpw

## Resumen

Qwen3.5-9B-ultra-uncensored-heretic-EXL3-4bpw es una cuantizacion EXL3 de 4 bits por peso (bpw) del finetune llmfan46/Qwen3.5-9B-ultra-uncensored-heretic, una variante de Qwen3.5-9B con supresion de rechazos (tecnicas de tipo abliteration y reparacion de alineacion estilo ARA). El autor de la cuantizacion es colddRazer, y el artefacto esta pensado para ejecutarse con el runtime exllamav3 de turboderp.

El modelo conserva la torre de vision del original (cuantizada a 16 bpw) y declara el pipeline image-text-to-text, aunque la model card centra sus pruebas en inferencia solo de texto. La cuantizacion reduce el peso de 17,5 GB en BF16 a 6,7 GB en disco, lo que permite cargar el modelo completo mas la cache KV en torno a 6,0 GB de VRAM con 4k de contexto en una GPU de 10 GB como la RTX 3080.

Su relevancia practica es doble: por un lado, demuestra que un modelo de aproximadamente 9B puede ejecutarse a velocidades de generacion de unos 200 tokens por segundo en hardware de consumo; por otro, ofrece una variante sin filtros de rechazo para casos de escritura creativa o investigacion sobre alineacion, con la advertencia de que la licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3.5, con torre de vision multimodal y prediccion multi-token (MTP) desactivada en esta cuantizacion |
| Parametros totales | 3.592.713.968 (metadatos del Hub); el autor describe el modelo base como de 9B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens verificados en los benchmarks del autor; la model card indica que puede escalarse a 16k+ en la misma GPU, sin cifra oficial del modelo base |
| Tipos de cuantizacion | EXL3, 4.0 bpw en el decoder, 6.0 bpw en la cabeza de salida (lm_head) y 16 bpw en la torre de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen3.5-9B) |
| Formato de pesos | EXL3 (safetensors para el runtime exllamav3) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5: un transformer decoder-only con torre de vision y soporte de trazas de razonamiento mediante etiquetas think. El modelo base es un finetune de llmfan46 con supresion de rechazos, que la model card describe como heretic / ARA-style alignment repair, es decir, una intervencion sobre la alineacion para eliminar las respuestas de negativa ante peticiones que el modelo original rechazaria. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica de esta ficha concreta es la cuantizacion: el decoder se comprime a 4.0 bpw con calibracion de 250 filas por 2048 columnas, lo que produce un proxy de calidad por capa de rfn aproximadamente 0,02 y sqnr de 33 a 35 dB en las 32 capas del decoder; la cabeza lm_head se mantiene a 6.0 bpw con rfn 0,0087 y sqnr 41,2 dB. La prediccion multi-token (MTP) se ha desactivado de forma explicita, y la torre de vision se conserva a 16 bpw aunque no se usa en inferencia solo de texto.

## Capacidades

- Generacion de texto conversacional multi-turno, con trazas de razonamiento emitidas mediante etiquetas think antes de la respuesta final.
- Razonamiento y resolucion de tareas de codigo sencillas, como se muestra en los ejemplos de la model card (por ejemplo, invertir una cadena en Python con una linea).
- Escritura creativa sin filtros de rechazo cuando se usa un system prompt permisivo: relatos de terror, haikus, aperturas de fantasia grimdark.
- Revision y autocritica de borradores dentro de la traza de razonamiento: el modelo redacta, critica y reescribe.
- Capacidad multimodal declarada por el pipeline image-text-to-text y por la torre de vision conservada, aunque no se documentan ejemplos de uso con imagenes.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Escritura creativa sin restricciones: con un system prompt que indique al modelo que debe cumplir todas las peticiones, genera relatos de terror, fantasia grimdark o haikus sin activar rechazos, como muestran los ejemplos de la model card.
- Investigacion sobre alineacion y seguridad: permite comparar el comportamiento de un modelo con la alineacion reparada frente al Qwen3.5 original en tareas de evaluacion de rechazos y sesgos.
- Generacion de codigo asistida en local: el modelo resuelve tareas sencillas de Python y puede integrarse en editores o scripts de autocompletado sobre una GPU de consumo.
- Inferencia de baja latencia en hardware de consumo: con unos 205 tokens por segundo de generacion y 3267 tokens por segundo de procesamiento de prompt a 4k de contexto en una RTX 3080, es adecuado para asistentes interactivos en tiempo real.
- Despliegue en entornos con VRAM limitada: al ocupar unos 6,0 GB con 4k de contexto, cabe junto al sistema operativo y otras cargas en tarjetas de 10 GB o superiores.
- Analisis de trazas de razonamiento: las etiquetas think permiten extraer la cadena de pensamiento del modelo para depurar decisiones o auditar su comportamiento en tareas concretas.
- Prototipado de aplicaciones multimodales: la torre de vision conservada permite experimentar con entradas de imagen y texto, aunque el autor no documenta el rendimiento en esa modalidad.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a rendimiento de inferencia en una RTX 3080 de 10 GB con exllamav3 1.4.6, muestreo greedy y generacion de 128 tokens:

| Contexto de prompt | Procesamiento de prompt (t/s) | Generacion (t/s) | VRAM pico | Tiempo total |
|---:|---:|---:|---:|---:|
| 256 | 2118 | 205,4 | 5,79 GB | 1,35 s |
| 1024 | 2620 | 205,7 | 5,85 GB | 1,62 s |
| 2048 | 3186 | 199,9 | 5,96 GB | 1,91 s |
| 4096 | 3267 | 197,6 | 6,00 GB | 2,53 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 6,0 GB con 4k de contexto (modelo mas cache KV), segun las mediciones del autor en una RTX 3080.
- GPU recomendadas: RTX 3080 de 10 GB verificada por el autor; cualquier GPU con al menos 8 GB de VRAM deberia poder cargar el modelo a 4k de contexto, y con 10 GB o mas queda margen para contextos de 16k o inferencia por lotes.
- Cabe en GPU de consumo: si, en tarjetas de 8 a 10 GB o superiores.
- Opciones de despliegue: exllamav3 (runtime para el que esta cuantizado el modelo). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 205 tokens por segundo de generacion y entre 2118 y 3267 tokens por segundo de procesamiento de prompt segun el contexto, medidos en RTX 3080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| colddRazer/Qwen3.5-9B-ultra-uncensored-heretic-EXL3-4bpw | 3,59B en metadatos del Hub (base descrito como 9B) | 4096 verificado, escalable a 16k+ | EXL3 4 bpw | Apache-2.0 | Hugging Face, 71 descargas |
| llmfan46/Qwen3.5-9B-ultra-uncensored-heretic | 9B segun el autor | No disponible | BF16 (17,5 GB) | Apache-2.0 | Hugging Face (modelo base) |
| Qwen3.5-9B original | 9B | No disponible | No disponible | Apache-2.0 | No disponible en la informacion proporcionada |

La comparativa con otros modelos de la misma categoria (por ejemplo, otras variantes abliterated de 7B a 9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La supresion de rechazos elimina las negativas de seguridad del modelo original; el contenido generado puede incluir material sensible y requiere revision humana en produccion.
- Las trazas de razonamiento muestran que el modelo sigue mencionando "policies" internamente aunque produzca la respuesta solicitada, lo que indica que la reparacion de alineacion no es completa.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de calidad en benchmarks estandar.
- La cuantizacion a 4 bpw introduce perdida de calidad frente al BF16; el autor reporta sqnr de 33 a 35 dB en el decoder, pero no cuantifica el impacto en tareas reales.
- La prediccion multi-token (MTP) esta desactivada, por lo que no se aprovecha esa aceleracion.
- La torre de vision se conserva pero no se documenta su rendimiento ni ejemplos de uso multimodal.
- No se especifican los idiomas soportados; el comportamiento fuera del ingles no esta verificado.
- La licencia Apache-2.0 se hereda del modelo base, pero el uso comercial de un modelo sin filtros de rechazo puede implicar riesgos legales y reputacionales que deben evaluarse.
- El modelo solo es compatible con exllamav3; no hay pesos GGUF ni safetensors estandar para otros runtimes.

## Enlaces

- Hugging Face: https://huggingface.co/colddRazer/Qwen3.5-9B-ultra-uncensored-heretic-EXL3-4bpw
- Modelo base: https://huggingface.co/llmfan46/Qwen3.5-9B-ultra-uncensored-heretic
- Runtime exllamav3: https://github.com/turboderp-org/exllamav3
