# dendriteholdings/Ingot-IX-Muse-30B

## Resumen

Ingot-IX-Muse-30B es una cuantización en formato GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por `dendriteholdings` como espejo público de una participación ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que se mantiene más próxima a él. El modelo no es un entrenamiento nuevo: los pesos son exactamente los subidos por el minero (hotkey `5CWziaQJnMqmAWLrqRoLhcYfViWykG7meGPj4uHkbD5sscSJ`, uid 210) y su interés radica en la fidelidad de la cuantización respecto al profesor en BF16.

El repositorio ocupa 10,8 GB y los metadatos del Hub declaran 27.854.794.240 parámetros de pesos completos, coherentes con un modelo de aproximadamente 30B. La ficha del autor reporta una divergencia KL(profesor ‖ modelo) de 0,01611 por token de respuesta frente a 0,01653 de la participación que superó, lo que sitúa la cuantización en un régimen de pérdida muy baja respecto al original.

Su relevancia práctica es acotada pero clara: permite ejecutar una versión cuantizada de Muse-Glimmer-1.5-30B con llama.cpp, siempre que se use la bifurcación de Dendrite de llama.cpp en el commit exacto con el que se evaluó, ya que llama.cpp estándar no carga este GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `meta-models/Muse-Glimmer-1.5-30B`, no detallada en la información) |
| Parametros totales | 27.854.794.240 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado; el nivel de cuantización concreto (Q4, Q5, etc.) no está especificado |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-IX-Muse-30B.gguf`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base Muse-Glimmer-1.5-30B en los datos proporcionados (tipo de transformer, número de capas, atención, ventana de contexto, etc.). Lo que sí se documenta es el proceso de producción de esta variante: el modelo base se cuantiza a GGUF y se evalúa frente al profesor en BF16 midiendo, por cada token de respuesta, la divergencia KL entre las distribuciones de siguiente token del profesor y del modelo, agregando dominios ponderados por su cuota de muestras. Cuanto menor es la KL, más fiel es la copia.

La evaluación reportada arroja KL 0,01611 para esta participación, frente a 0,01653 de la participación "king" que desbancó en la misma evaluación. No se indican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO), porque el modelo no se ha entrenado: es una cuantización. El GGUF conserva el layout y el tokenizador de `dendriteholdings/Ingot-genesis-Muse-30B-11GB`.

## Capacidades

- Generación de texto conversacional: la pipeline declarada es `text-generation` y el tag es `conversational`.
- Compatibilidad con endpoints: el repositorio incluye el tag `endpoints_compatible`.
- Ejecución mediante llama.cpp: requiere la bifurcación de Dendrite de llama.cpp en el commit `40e2018`, con opciones `-ngl 99 -fa on --jinja`.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (etiquetas think).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local de un modelo ~30B cuantizado: desplegar el GGUF con `llama-server` mediante la bifurcación de Dendrite y servir peticiones de generación de texto en un servidor propio.
- Conversación con plantilla Jinja: el flag `--jinja` habilita el uso de la plantilla de chat del tokenizador para diálogos multi-turno.
- Estudios de fidelidad de cuantización: utilizar la métrica KL frente al profesor en BF16 como referencia para comparar estrategias propias de cuantización sobre Muse-Glimmer-1.5-30B.
- Investigación sobre subredes de Bittensor: analizar cómo se evalúan y seleccionan cuantizaciones en Ingot, usando este modelo como ejemplo de participación ganadora.
- Despliegue con descarga completa de capas en GPU: con `-ngl 99` se puede cargar el modelo íntegro en aceleradores con VRAM suficiente (el fichero ronda los 10,8 GB).
- Reproducción de evaluación: repetir la evaluación del commit `40e2018` para validar resultados de fidelidad reportados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la divergencia KL frente al profesor BF16:

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-IX-Muse-30B (evaluación ganadora) | 0,01611 |
| Participación "king" superada, misma evaluación | 0,01653 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 10,8 GB, de modo que la inferencia en el formato suministrado requiere aproximadamente esa cantidad de VRAM más el overhead de contexto y caché KV (el nivel de cuantización no está especificado, por lo que la cifra es la del fichero real).
- GPU recomendadas: no documentadas en la información; con ~10,8 GB cabría en GPUs de consumo de gama alta con 12-16 GB o más, aunque no se especifica soporte validado.
- Opciones de despliegue: llama.cpp mediante la bifurcación de Dendrite (`DendriteLabs/llama.cpp`, commit `40e2018879d328e41cb0695ecaa862755172612c`). llama.cpp estándar no es compatible. No se indica compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ingot-IX-Muse-30B | 27,85B | no disponible | no disponible | GGUF vía bifurcación de Dendrite (commit `40e2018`) |
| Ingot-genesis-Muse-30B-11GB | ~11 GB en GGUF (parámetros no disponibles) | no disponible | no disponible | GGUF de referencia de layout y tokenizador |
| meta-models/Muse-Glimmer-1.5-30B | ~30B (según base del GGUF) | no disponible | no disponible | Modelo base original |

No se dispone de más datos comparativos (rendimiento, cuantizaciones, licencias) en la información suministrada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; debe consultarse la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de cualquier despliegue.
- Compatibilidad restringida: llama.cpp estándar no ejecuta este GGUF; se exige la bifurcación de Dendrite en el commit exacto `40e2018`.
- Nivel de cuantización y parámetros de arquitectura no especificados, lo que impide estimar con precisión la calidad y la memoria en distintos contextos.
- Riesgo de alucinación y sesgos no evaluados en la información disponible.
- El único dato de calidad es la KL frente al profesor; no hay benchmarks de tareas que permitan valorar el rendimiento real.
- Idiomas soportados no disponibles.
- El modelo es una cuantización, no un modelo alineado ni instruido de forma independiente: sus comportamientos dependen íntegramente del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IX-Muse-30B
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B`
- GGUF de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Bifurcación de llama.cpp de Dendrite: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
