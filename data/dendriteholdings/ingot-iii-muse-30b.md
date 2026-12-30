# dendriteholdings/Ingot-III-Muse-30B

## Resumen

Ingot-III-Muse-30B es un espejo publico de un modelo cuantizado de 30B presentado en Ingot, una subred de Bittensor en la que los mineros compiten por producir la cuantizacion que mas se aproxima al profesor fijo (teacher). El modelo deriva de meta-models/Muse-Glimmer-1.5-30B y fue coronado a partir de la sumision `bf667c15-0926-4bf9-aeda-2fa86b1dc66c`, subida por el hotkey `5D89h2PDkz6hsgsL8WUPYBD4BqSmoyFzVqQqbCWAge9ym4gm` (uid 132). Los pesos publicados son exactamente los que subio el minero, sin modificaciones.

El repositorio contiene un unico archivo GGUF (`Ingot-III-Muse-30B.gguf`) de 10,8 GB con el layout y el tokenizador de dendriteholdings/Ingot-genesis-Muse-30B-11GB. Segun los metadatos del Hub, el modelo tiene 27.854.794.240 parametros. El interes ahora mismo es doble: por un lado, es una instantanea del estado del arte en destilacion/cuantizacion competitiva por fidelidad al teacher (KL de 0,02611 frente a 0,02974 del modelo anterior); por otro, su ejecucion requiere un fork concreto de llama.cpp, lo que lo hace relevante para cualquiera que evalue despliegues GGUF no estandar.

La ficha se limita a los datos disponibles: la model card no detalla la arquitectura interna del modelo base, los datos de entrenamiento, los idiomas ni la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: meta-models/Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (~27,9B en metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion concreta no disponible; repo de 10,8 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-III-Muse-30B.gguf`), compatible con fork de llama.cpp |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de meta-models/Muse-Glimmer-1.5-30B (`base_model_relation: quantized`). Los pesos son los enviados por el minero de la subred Ingot de Bittensor; el proceso de "entrenamiento" en este caso es un protocolo de competicion por fidelidad: varios mineros producen copias cuantizadas del mismo teacher y el validador selecciona la que minimiza la divergencia KL por token de respuesta respecto al teacher en BF16.

La metrica reportada en la model card es KL(teacher ‖ model) sobre las distribuciones del siguiente token en los tokens de respuesta, ponderando cada dominio por su proporcion en las muestras. El modelo coronado obtiene 0,02611; el modelo al que sustituyo ("the king it beat") obtuvo 0,02974 en la misma evaluacion. No se indican el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO; tampoco se describe ninguna innovacion arquitectonica propia, ya que la contribucion aqui es la cuantizacion y no la arquitectura.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Etiquetado `endpoints_compatible` en el Hub, lo que sugiere compatibilidad con endpoints de inferencia tipo OpenAI si se sirve con el backend adecuado.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en la model card.
- Soporte de tool calling o function calling: no documentado.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta cumplimentado).
- Modo thinking o capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Laboratorio de cuantizacion: el caso de uso principal es servir como referencia de calidad-amano para comparar tus propias cuantizaciones de Muse-Glimmer-1.5-30B usando la misma metrica (KL por token de respuesta frente al teacher en BF16). La model card da explicitamente la cifra de 0,02611 como linea base.
- Benchmark de infraestructura de inferencia: ejecutar el GGUF en el fork de llama.cpp indicado (commit `40e2018`) permite medir rendimiento con CUDA y flash-attention en un modelo de ~28B parametros y 10,8 GB, util para validar un stack de serving.
- Participacion en subredes Bittensor: la ficha documenta el formato exacto de artefacto (GGUF con el layout y tokenizador de `Ingot-genesis-Muse-30B-11GB`) y el flujo de validacion, reutilizable como plantilla para futuras rondas de Ingot.
- Conversacion y generacion de texto general si la calidad del modelo base es suficiente, siempre que se ejecute con el fork y el tokenizador correctos.
- Pruebas de reproducibilidad de sumisiones: el hash del archivo y los identificadores de la sumision permiten reproducir exactamente el entorno con el que el validador puntuo el modelo.
- Auditoria de atribucion: al ser los pesos del minero byte a byte, se puede trazar la contribucion del hotkey y uid citados, algo util para estudios sobre incentivos en subredes descentralizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la divergencia KL frente al teacher:

| Metrica | Valor |
|---|---|
| KL(teacher ‖ model), media ponderada por dominio | 0,02611 |
| KL del "king" anterior en la misma evaluacion | 0,02974 |

No se ofrece MMLU, HumanEval, GSM8K ni ninguna otra bateria estandar, ni tampoco latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el GGUF del repositorio ocupa 10,8 GB, lo que sugiere una cuantizacion en la banda de 3-4 bits por parametro (27,9B * ~3,1 bits ≈ 10,8 GB). Para cargar el archivo completo en GPU se necesitan aproximadamente 11-12 GB de VRAM, mas el overhead de contexto KV.
- GPUs recomendadas: cualquier GPU con al menos 12 GB de VRAM (RTX 3090/4080/4090, RTX A6000, L40S, A100, H100). Con `-ngl 99` se descarga toda la red a VRAM.
- Cabe en consumer GPU: si, en GPUs de 12 GB en adelante, siempre con el contexto controlado.
- Opciones de despliegue: llama.cpp en el fork de DendriteLabs, en el commit `40e2018879d328e41cb0695ecaa862755172612c`. No es compatible con llama.cpp estandar ni, por tanto, con Ollama/LM Studio sin ese fork. vLLM, TGI y otros backends no estan documentados.
- Comandos de compilacion y ejecucion indicados en la model card: `cmake -B build -DGGML_CUDA=ON`, `build/bin/llama-server -m Ingot-III-Muse-30B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-III-Muse-30B | ~27,9B | no disponible | KL 0,02611 vs teacher | no disponible | GGUF en HF, requiere fork |
| Ingot-genesis-Muse-30B-11GB | no disponible | no disponible | no disponible | no disponible | GGUF en HF (mismo layout/tokenizer) |
| "the king it beat" | no disponible | no disponible | KL 0,02974 vs teacher | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B (teacher) | 30B (segun nombre) | no disponible | referencia BF16 | no disponible | referenciado como base model |

No hay datos suficientes para comparar con modelos publicos de la misma categoria (p. ej. Llama-3-30B o Qwen3-30B); los unicos comparables identificables son los tres anteriores, todos ligados a la propia subred Ingot.

## Limitaciones y advertencias

- La licencia no esta especificada en la model card ni en los metadatos del Hub; no se puede asumir uso comercial sin verificar con el autor o con el modelo base.
- Los pesos originales pertenecen a meta-models/Muse-Glimmer-1.5-30B; los terminos del modelo base pueden aplicar y no aparecen en esta ficha.
- No es ejecutable con llama.cpp estandar: sin el fork de DendriteLabs en el commit exacto (`40e2018`), el modelo no carga o no reproduce la evaluacion.
- La metrica KL es una medida de fidelidad al teacher, no de calidad absoluta: un KL bajo no implica que el modelo sea bueno en tareas dificiles, solo que imita bien al teacher.
- La cuantizacion de ~3-4 bits introduce degradacion esperable en tareas de razonamiento encadenado y contexto largo, aunque el dato de KL la acote.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto, por lo que faltan los controles habituales para produccion.
- La contribucion no aplica a la arquitectura ni a los datos de entrenamiento: no se debe citar como mejora tecnica sobre Muse-Glimmer-1.5-30B mas alla de la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dendriteholdings/Ingot-III-Muse-30B
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (sin enlace directo en la card)
- Repositorio GGUF de referencia (mismo layout y tokenizador): https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Fork de llama.cpp usado en la evaluacion: https://github.com/DendriteLabs/llama.cpp
- Commit exacto: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
