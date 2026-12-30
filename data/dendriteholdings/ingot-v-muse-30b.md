# dendriteholdings/Ingot-V-Muse-30B

## Resumen

Ingot-V-Muse-30B es un espejo publico de un modelo cuantizado en formato GGUF que resulto ganador en Ingot, una subred de Bittensor en la que los mineros compiten por producir la cuantizacion que permanece mas cerca del modelo profesor original. El modelo deriva de `meta-models/Muse-Glimmer-1.5-30B` (relacion `quantized`) y fue enviado por el minero con hotkey `5F7T62bmpNoFeKKKLoqMwDJpXwc6fXVSeaiYPZUSYAtLth7P` (uid 206), a partir del envio `e52f33aa-cc9e-40e4-b5e4-710ca53d9b01`. Los pesos son la subida literal del minero, byte a byte.

Su relevancia es doble: por un lado, demuestra un mecanismo de evaluacion objetivo para cuantizaciones (divergencia KL por token de respuesta frente al profesor en BF16); por otro, exige un fork especifico de llama.cpp, por lo que no es un GGUF ejecutable con llama.cpp estandar. El repositorio ocupa 10,8 GB y los metadatos del Hub declaran 27.854.794.240 parametros de pesos completos.

La ficha se limita a los datos disponibles en el Hub y la model card; no hay informacion sobre licencia, idiomas ni benchmarks generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de `meta-models/Muse-Glimmer-1.5-30B`; el material disponible no detalla la arquitectura) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (nivel de cuantizacion concreto no disponible); tamano de repo 10,8 GB |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-V-Muse-30B.gguf`), libreria `llama.cpp` |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B` (relacion: cuantized) |
| Repositorio | 10,8 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No hay informacion en el material proporcionado sobre la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO). Tampoco se detalla el metodo de cuantizacion empleado por el minero.

Lo unico documentado es el procedimiento de evaluacion de Ingot: se compara la distribucion de probabilidad del siguiente token del modelo cuantizado frente al profesor en BF16, leyendo la misma respuesta, calculando la divergencia KL(profesor ‖ modelo) sobre los tokens de respuesta de cada dominio y ponderando los dominios por su proporcion de muestras. Cuanto menor es el valor, mayor es la cercania al profesor. En la evaluacion ganadora, este modelo obtiene una KL de 0,02181 frente a 0,02302 del "king" al que supero en la misma evaluacion. El modelo requiere un fork especifico de llama.cpp (DendriteLabs, derivado del fork de PrismML) en el commit `40e2018`; llama.cpp estandar no lo ejecuta.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del Hub).
- Ejecucion local mediante llama.cpp en el fork de Dendrite (soporte de servidor con `llama-server`).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modos especiales (thinking, vision, audio): no disponibles.

## Casos de uso

- Cuantizacion competitiva en Bittensor: el modelo sirve como referencia de una submission ganadora en la subred Ingot; un minero puede estudiar su nivel de KL (0,02181) como umbral a batir con nuevas cuantizaciones del mismo profesor.
- Investigacion sobre cuantizacion: permite medir experimentalmente la degradacion de la distribucion de siguiente token frente al profesor BF16 usando la metrica KL por token de respuesta descrita en la model card.
- Despliegue local de un modelo de ~28B en formato GGUF: con 10,8 GB de pesos, es candidato a inferencia en una unica GPU de gama alta o en configuraciones multigpu, usando el fork de Dendrite de llama.cpp.
- Servidor de generacion de texto: `llama-server` con `-ngl 99 -fa on --jinja` expone una API compatible con endpoints para integrar generacion conversacional en aplicaciones internas.
- Reproduccion de evaluaciones: el commit fijado (`40e2018`) y los parametros de ejecucion documentados permiten reproducir la inferencia en las mismas condiciones con las que Ingot puntuo el modelo.
- Auditoria de artefactos de mineros: al ser un espejo byte a byte de la subida del minero, sirve para verificar integridad y trazabilidad de submissions en la subred.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es la divergencia KL frente al profesor BF16:

| Metrica | Este modelo (eval ganadora) | "King" superado (misma eval) |
|---|---|---|
| KL(profesor ‖ modelo) por token de respuesta, ponderada por dominio | 0,02181 | 0,02302 |

No hay datos de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo GGUF ocupa 10,8 GB, por lo que el peso en memoria es de ese orden mas la cache KV y overhead de contexto (no cuantificado en el material).
- GPU recomendadas: no disponible. La model card solo indica compilacion con `-DGGML_CUDA=ON` y descarga completa de capas a GPU (`-ngl 99`).
- Cabe en GPU de consumo: no confirmado; con ~10,8 GB de pesos, cabria en GPUs de 16 GB o mas si la cache KV lo permite, pero no hay datos de contexto para calcularlo.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c`; llama.cpp estandar no lo ejecuta. vLLM, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponibles.
- Comando documentado: `llama-server -m Ingot-V-Muse-30B.gguf -ngl 99 -fa on --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-V-Muse-30B | 27.854.794.240 | no disponible | KL 0,02181 frente al profesor | no disponible | GGUF en Hugging Face, requiere fork de llama.cpp |
| `dendriteholdings/Ingot-genesis-Muse-30B-11GB` | no disponible (repo de ~11 GB) | no disponible | no disponible | no disponible | GGUF en Hugging Face; comparte layout y tokenizer con este modelo |
| `meta-models/Muse-Glimmer-1.5-30B` (profesor) | no disponible | no disponible | referencia BF16 de la evaluacion KL | no disponible | modelo base declarado en el Hub |

No se dispone de datos de parametros activos, contexto ni benchmarks de los modelos comparados, por lo que la comparativa se limita a lo anterior.

## Limitaciones y advertencias

- No hay informacion sobre la licencia: no puede asumirse uso comercial permitido sin verificarlo en el modelo base.
- Incompatibilidad con llama.cpp estandar: requiere el fork de Dendrite en el commit exacto `40e2018`; otras versiones pueden no cargar el modelo.
- La cuantizacion introduce una divergencia medible frente al profesor (KL 0,02181); no es equivalente al modelo BF16 original.
- No se documentan sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto.
- El modelo tiene 0 descargas y 0 likes y fue creado y actualizado el 2026-12-30: no hay evidencia de uso ni de validacion externa.
- Los pesos son una subida de un minero de Bittensor; el autor no garantiza su procedencia mas alla de la declaracion de que son byte a byte la subida original.
- No se han publicado benchmarks estandar, por lo que no se puede evaluar su calidad general frente a otras cuantizaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-V-Muse-30B
- Modelo de referencia con layout y tokenizer compartidos: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Fork de llama.cpp requerido (DendriteLabs): https://github.com/DendriteLabs/llama.cpp
- Commit exacto usado en la evaluacion de Ingot: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
- Modelo base declarado: `meta-models/Muse-Glimmer-1.5-30B` (sin URL directa en la informacion proporcionada)
