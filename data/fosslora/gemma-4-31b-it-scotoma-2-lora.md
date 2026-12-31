# fosslora/gemma-4-31B-it-scotoma-2-LoRA

## Resumen

Scotoma-2 31B LoRA es un adaptador LoRA extraído de los pesos publicados de Scotoma-2, un modelo afinado por Aes Sedai (ReadyArt) sobre google/gemma-4-31B-it. Lo distribuye el usuario de Hugging Face fosslora y su propósito es reproducir el comportamiento del modelo original (roleplay y escritura creativa) sin necesidad de cargar los pesos completos de 31B modificados. Se trata, por tanto, de un adaptador PEFT que debe aplicarse sobre el checkpoint oficial de Gemma 4 31B instruct.

El adaptador tiene rango 64 a 128, ocupa 1,17 GB en float16 y se ofrece también en formato GGUF (F16 y Q8_0) para su uso con llama.cpp. Según la model card, la reconstrucción alcanza un 97,6 % de coincidencia (LoRA match) con el LoRA original y un 97,2 % de Top-1 frente al modelo Scotoma-2 completo en respuestas de roleplay. Es relevante porque permite aplicar un ajuste de estilo y comportamiento conversacional sobre el modelo de base sin duplicar el espacio de almacenamiento ni reescribir los pesos base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/gemma-4-31B-it; la arquitectura del modelo base es no disponible |
| Parámetros totales | No verificable; recuento de parámetros sin verificar. El adaptador ocupa 1,17 GB en float16 |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | float16 (safetensors y GGUF F16) y Q8_0 (gguf) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) y GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del LoRA (datos, número de tokens, método de optimización, RLHF o DPO), más allá de que fue extraído de los pesos ya publicados del modelo Scotoma-2 mediante un proceso de recuperación de adaptadores. El adaptador tiene rango entre 64 y 128 y se aplica sobre las matrices del modelo Gemma 4 31B instruct.

La model card advierte de un caveat técnico relevante: el redondeo de pesos producido durante las fusiones originales de Scotoma-2 eliminó aproximadamente el 80 % de sus rondas de entrenamiento anteriores, y lo que sobrevivió no cabe exactamente en un LoRA. La reconstrucción es aproximada y, en una matriz típica, omite alrededor de la mitad del cambio de pesos respecto a Scotoma-2; según el autor, esa parte perdida se concentra en los pesos más pequeños y afecta menos a las predicciones de lo que sugiere el porcentaje.

## Capacidades

- Generación de texto orientada a roleplay y escritura creativa, heredada del ajuste Scotoma-2.
- Conversación multi-turno con plantilla de chat propia de Gemma 4.
- Modo thinking activable o desactivable mediante la plantilla del modelo base.
- Capacidades generales de razonamiento, código y matemáticas del modelo base Gemma 4 31B instruct, no documentadas específicamente para este adaptador.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Personajes conversacionales persistentes: aplicar el LoRA sobre Gemma 4 31B para reproducir el estilo de Scotoma-2 en asistentes de ficción interactiva, con la plantilla de chat de Gemma 4 y el modo thinking desactivado en producción.
- Escritura creativa asistida: generar diálogos, descripciones y continuaciones narrativas manteniendo la voz que el ajuste original confería al modelo.
- Experimentación con adaptadores: cargar el LoRA con PEFT y transformers para comparar el comportamiento frente al modelo base sin necesidad de descargar un checkpoint fusionado de mayor tamaño.
- Despliegue con llama.cpp: usar el GGUF Q8_0 (0,62 GB) junto con el GGUF de Gemma 4 31B y la opción `--lora` para entornos sin capacidad de ejecutar transformers.
- Investigación sobre extracción de LoRA: evaluar la fidelidad de la recuperación de adaptadores comparando las métricas declaradas (LoRA match 97,6 %, Top-1 97,2 %) con inferencias propias.
- Reproducción de estilo en prototipos: incorporar el ajuste a pipelines existentes de Gemma 4 31B sin reentrenar, gracias a la licencia apache-2.0 del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas de reconstrucción facilitadas por el autor son:

| Métrica | Safetensors F16 / GGUF F16 | GGUF Q8_0 |
|---|---|---|
| LoRA match | 97,6 % | 97,5 % |
| Top-1 frente a scotoma-2 | 97,2 % | 97,2 % |
| Rango | 64 a 128 | 64 a 128 |
| Tamaño | 1,17 GB | 0,62 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador añade 1,17 GB en float16 (0,62 GB en Q8_0) sobre el espacio requerido por el modelo base google/gemma-4-31B-it.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: PEFT con transformers para safetensors; llama.cpp con `--lora` para los GGUF, combinado con un GGUF de Gemma 4 31B (la model card enlaza el de mradermacher).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B LoRA Scotoma-2 (este) | google/gemma-4-31B-it | Adaptador de 1,17 GB (F16) | No disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| gemma-4-31B-it-scotoma-2 (ReadyArt) | google/gemma-4-31B-it | Modelo fusionado completo | No disponible | No disponible | Hugging Face |
| G4-LuneLight-31B-LoRA (fosslora) | google/gemma-4-31B-it | Adaptador LoRA | No disponible | No disponible | Hugging Face |

Comparativa adicional con otras alternativas de la misma categoría: no disponible.

## Limitaciones y advertencias

- El LoRA es una reconstrucción aproximada: el redondeo en las fusiones originales eliminó cerca del 80 % de las rondas de entrenamiento previas y la reconstrucción omite aproximadamente la mitad del cambio de pesos en una matriz típica.
- La coincidencia Top-1 con el modelo completo es del 97,2 %, no del 100 %; fusionar el LoRA introduce redondeo adicional que puede alejar más las predicciones.
- El contenido de la model card no sitúa este adaptador como válido para LuneLight: para ese caso recomienda usar su propio LoRA.
- Idiomas soportados no documentados; no hay garantía de comportamiento multilingüe del ajuste.
- Riesgo de sesgos y de alucinación: no documentado en la información disponible.
- Uso comercial: el adaptador declara licencia apache-2.0, pero el uso debe respetar también las condiciones del modelo base google/gemma-4-31B-it, cuya licencia no se detalla en esta información.
- El repositorio tiene 0 descargas y 0 likes, y el recuento de parámetros está sin verificar; conviene validar el comportamiento antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fosslora/gemma-4-31B-it-scotoma-2-LoRA
- Modelo original Scotoma-2: https://huggingface.co/ReadyArt/gemma-4-31B-it-scotoma-2
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GGUF de Gemma 4 31B: https://huggingface.co/mradermacher/gemma-4-31B-it-GGUF
- LoRA alternativo de LuneLight: https://huggingface.co/fosslora/G4-LuneLight-31B-LoRA
