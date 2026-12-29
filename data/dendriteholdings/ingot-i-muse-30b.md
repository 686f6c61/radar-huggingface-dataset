# dendriteholdings/Ingot-I-Muse-30B

## Resumen

Ingot-I-Muse-30B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings como espejo publico de una cuantizacion ganadora en Ingot, una subnet de Bittensor en la que los mineros cuantizan un modelo profesor fijo (meta-models/Muse-Glimmer-1.5-30B) y el validador corona la copia que mas se aproxima a el. Los pesos son el envio original del minero (hotkey 5Eb2tmtujgVs528iGwFeckrwjiZZzp8tDHt8wXAcK5whtB4Z, uid 200), sin modificaciones.

El modelo deriva de Muse-Glimmer-1.5-30B, con 27.854.794.240 parametros almacenados en pesos completos segun los metadatos del Hub y un repositorio de 10,7 GB, lo que corresponde a una cuantizacion agresiva del profesor de 30B. Su relevancia es metodologica: es un ejemplo de cuantizacion evaluada por divergencia KL frente al profesor en BF16 (0,03644 en la evaluacion ganadora, frente a 0,04270 del "king" al que supero), y sirve como referencia para estudiar tecnicas de compresion de modelos de ~30B guiadas por fidelidad distribucional.

Requiere un fork especifico de llama.cpp (DendriteLabs/llama.cpp, commit 40e2018) y el layout y tokenizador de Ingot-genesis-Muse-30B-11GB; la version upstream de llama.cpp no lo ejecuta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: meta-models/Muse-Glimmer-1.5-30B; formato GGUF para llama.cpp) |
| Parametros totales | 27.854.794.240 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (un unico fichero GGUF cuantizado, ~10,7 GB de repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Ingot-I-Muse-30B.gguf), libreria llama.cpp |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o mecanismo de atencion. Lo unico documentado es el proceso de cuantizacion: el modelo es el resultado de un concurso en la subnet Ingot de Bittensor, donde los mineros cuantizan un profesor fijo y el validador puntua cada copia por su divergencia KL(profesor ‖ modelo) por token de respuesta, agregada sobre dominios ponderados por su cuota de muestras.

La metrica de fidelidad publicada es KL = 0,03644 en la evaluacion ganadora, frente a 0,04270 del modelo "king" al que supero, siempre comparando contra el profesor en BF16 con las mismas respuestas. No se documentan datos de entrenamiento del modelo base, ni fases de RLHF/DPO, ni innovaciones arquitectonicas. La cuantizacion emplea un layout y tokenizador propios (los de Ingot-genesis-Muse-30B-11GB) que exigen el fork de DendriteLabs de llama.cpp en el commit 40e2018.

## Capacidades

- Generacion de texto conversacional (pipeline_tag: text-generation; tag: conversational).
- Ejecucion en llama.cpp mediante llama-server con flag --jinja, lo que implica soporte de plantilla de chat Jinja para conversaciones multi-turno.
- Compatibilidad con endpoints OpenAI-style (tag: endpoints_compatible).
- Cuantizacion fiel al profesor: el criterio de seleccion garantiza que las distribuciones de siguiente token se aproximan al modelo original con KL bajo.
- No hay informacion sobre tool calling, function calling, uso de agentes, razonamiento multi-paso, matematicas, codigo o capacidades multimodales.
- Idiomas soportados: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local de un modelo de ~28B parametros en formato GGUF de ~10,7 GB: adecuado para despliegues en una sola GPU consumer o en equipos con VRAM moderada, usando llama-server con offloading completo de capas (-ngl 99) y flash attention (-fa on).
- Investigacion en cuantizacion de LLM: sirve como referencia reproducible de fidelidad (KL 0,03644 frente a BF16) para comparar estrategias de cuantizacion sobre el mismo profesor.
- Benchmarking de validadores de subnet Bittensor: permite reproducir la evaluacion de Ingot con el commit 40e2018 y contrastar la metrica KL frente a otros envios.
- Servicio de chat conversacional autoalojado: el soporte de endpoints compatibles y plantilla Jinja permite integrarlo en aplicaciones existentes con API estilo OpenAI sin cambios de cliente.
- Prototipado de aplicaciones de texto en entornos con restricciones de memoria: el peso de 10,7 GB reduce el requisito de VRAM respecto al profesor de 30B en BF16 (que ocuparia del orden de 60 GB).
- Analisis de preservacion de comportamiento tras compresion: util para equipos que necesitan verificar si una cuantizacion mantiene la calidad del modelo original antes de sustituirlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion proporcionado es la divergencia KL frente al profesor en BF16:

| Metrica | Ingot-I-Muse-30B | King al que supero |
|---|---|---|
| KL(profesor ‖ modelo), evaluacion ganadora | 0,03644 | 0,04270 |

Lower es mejor (menor KL indica mayor cercania al profesor).

## Requisitos de hardware

- Almacenamiento: repositorio de 10,7 GB; el fichero GGUF ocupa aproximadamente ese tamano.
- VRAM estimada para inferencia: no disponible de forma explicita; con un fichero GGUF de ~10,7 GB para 27,85B parametros, el peso comprimido ronda los 3 bits por parametro, por lo que se necesita al menos ~11 GB de VRAM para los pesos mas la cache KV (dependiente del contexto y de la arquitectura, no disponible).
- GPU recomendadas: no especificadas por el autor. El procedimiento documentado compila con GGML_CUDA=ON y usa -ngl 99 -fa on; son razonables GPUs con 16-24 GB de VRAM (RTX 4080/4090, A10, L4) y, con mayor holgura de contexto, A100 o H100.
- GPU consumer: si, cabe en tarjetas de 16 GB o mas si la cache KV y el contexto elegido lo permiten; el dato exacto de consumos no esta publicado.
- Opciones de despliegue: llama.cpp en el fork DendriteLabs/llama.cpp, commit 40e2018879d328e41cb0695ecaa862755172612c, tanto con llama-server como con el binario equivalente; la version estandar de llama.cpp no es compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-I-Muse-30B | 27,85B | no disponible | KL 0,03644 frente al profesor | no disponible | GGUF en HF, requiere fork de llama.cpp |
| Ingot-genesis-Muse-30B-11GB | no disponible (~11 GB GGUF) | no disponible | no disponible | no disponible | GGUF en HF, mismo layout y tokenizador |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | no disponible (etiqueta "30B") | no disponible | referencia BF16 | no disponible | modelo base en HF |

La comparativa con alternativas de terceros de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial, modificacion o redistribucion; debe verificarse antes de cualquier despliegue en produccion.
- Requiere un fork especifico de llama.cpp (commit 40e2018) y un layout/tokenizador propios; la version upstream de llama.cpp no lo ejecuta, lo que complica el mantenimiento y la integracion con ecosistemas estandar.
- Riesgo de alucinacion: no cuantificado; al tratarse de una cuantizacion de ~3 bits por parametro, es esperable cierta degradacion respecto al profesor, aunque el KL medido es bajo.
- Sesgos conocidos: no documentados. Al derivar de un modelo base no especificado, hereda los sesgos de este.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Longitud de contexto: no disponible; no debe asumirse una ventana amplia.
- Metadatos de Hub indican 0 descargas y 0 likes en el momento de la consulta; el modelo es un espejo reciente (creado el 29 de diciembre de 2026) con soporte comunitario limitado.
- El credito de los pesos corresponde al minero original; el repositorio es un espejo sin modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-I-Muse-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Fork de llama.cpp usado: https://github.com/DendriteLabs/llama.cpp
- Commit exacto de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
