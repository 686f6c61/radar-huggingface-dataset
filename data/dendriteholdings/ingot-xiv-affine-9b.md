# dendriteholdings/Ingot-XIV-Affine-9B

## Resumen

Ingot-XIV-Affine-9B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings, derivado por cuantizacion del modelo base dendriteholdings/Affine-9B-head (relacion `quantized`). Con 8.953.803.264 parametros (aproximadamente 9B), el modelo se distribuye como mirror publico de una submission ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador selecciona la copia cuya distribucion de salida permanece mas cerca del profesor.

Su relevancia esta en el criterio de evaluacion: la fidelidad al profesor se mide con divergencia KL por token de respuesta frente al profesor en BF16, ponderando dominios por su peso en las muestras. El modelo obtuvo KL 0,05405 en su evaluacion ganadora, frente a 0,05654 del modelo rey al que supero. El repositorio ocupa 4,1 GB y los pesos son el upload del minero, byte a byte.

La ejecucion no es directa con llama.cpp estandar: requiere el fork de Dendrite de llama.cpp de PrismML en el commit `40e2018`, con la maquetacion y el tokenizer de Ingot-genesis-Affine-9B-4GB. No hay datos publicados sobre licencia, idiomas, cuantizaciones alternativas ni benchmarks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de generacion de texto; el model card no describe la arquitectura) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (unico archivo publicado: `Ingot-XIV-Affine-9B.gguf`); niveles de cuantizacion adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (libreria llama.cpp; requiere fork de Dendrite) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones de embedding) en la documentacion proporcionada. El modelo es una derivacion cuantizada de dendriteholdings/Affine-9B-head, segun el campo `base_model_relation: quantized` de los metadatos del Hub.

El proceso de generacion de este modelo es el de Ingot, subnet de Bittensor: existe un modelo profesor fijo y los mineros compiten por producir la copia cuantizada que mejor preserva el comportamiento del profesor. La metrica de seleccion es la divergencia KL entre la distribucion de siguiente token del profesor en BF16 y la del modelo candidato, calculada sobre los tokens de respuesta de cada dominio y agregada ponderando los dominios por su cuota de muestras (valores menores indican mayor fidelidad). La submission ganadora corresponde al minero con hotkey `5EU2NoC7DVr6iUxhmZMimHtGx52GxxnyBjPQ7CWWx1zZorgg` (uid 78), submission `1e45ecdb-177a-4329-8932-40b014c23fbb`. No constan datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni tecnicas de alineacion (RLHF/DPO) en el modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Preservacion de la distribucion de salida del modelo profesor, medida con KL por token de respuesta.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Inferencia mediante el fork de Dendrite de llama.cpp de PrismML en el commit `40e2018`, con soporte de `llama-server`, `-ngl` y `-fa on`.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no documentadas; no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el model card no enumera idiomas.

## Casos de uso

- Distribucion de un modelo de ~9B en entornos con limite de memoria: el repo de 4,1 GB en GGUF permite cargar el modelo con `-ngl 99` en una GPU de consumo con memoria suficiente, reduciendo el coste frente al modelo profesor en BF16.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como caso de referencia para replicar la metrica KL frente al profesor y comparar estrategias de cuantizacion en un ranking de mineros de Bittensor.
- Servicio conversacional autoalojado: mediante `llama-server` con `--jinja` se puede exponer un endpoint compatible con la API de chat y gestionar conversaciones multi-turno (longitud de contexto no documentada).
- Investigacion sobre fidelidad de modelos destilados o cuantizados: el par (profesor BF16, este GGUF) permite medir deriva de distribucion por dominio siempre que se disponga del profesor y del conjunto de evaluacion.
- Despliegue en pipelines de generacion de texto sin requisitos conversacionales: por ejemplo, resumen, clasificacion o reescritura, donde la fidelidad al profesor es el criterio principal de calidad.
- Replicacion de resultados de Ingot: el commit fijado (`40e2018`) permite reproducir exactamente la inferencia con la que el modelo fue puntuado, util para verificacion por terceros o auditors del subnet.

## Benchmarks y rendimiento

El unico dato de evaluacion publicado es la divergencia KL frente al profesor BF16:

| Modelo | KL (menor es mejor) |
|---|---|
| Ingot-XIV-Affine-9B (evaluacion ganadora) | 0,05405 |
| Modelo rey al que supero, misma evaluacion | 0,05654 |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no documentada. El repositorio ocupa 4,1 GB, por lo que la carga de pesos en memoria se situa en ese orden; el overhead de contexto y de cache KV depende de la longitud de contexto (no disponible).
- GPU recomendadas: no disponibles. El comando del model card usa `-ngl 99` y `-fa on`, es decir, descarga completa de capas en GPU con Flash Attention.
- GPU de consumo: el tamano de pesos (4,1 GB) sugiere que cabe en GPUs de consumo con memoria suficiente para pesos mas cache, pero no se especifican modelos concretos.
- Opciones de despliegue: exclusivamente el fork de Dendrite de llama.cpp de PrismML, commit `40e2018879d328e41cb0695ecaa862755172612c`; llama.cpp estandar no ejecuta el archivo. Compilacion sugerida: `cmake -B build -DGGML_CUDA=ON && cmake --build build -j`, y arranque con `build/bin/llama-server -m Ingot-XIV-Affine-9B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-XIV-Affine-9B | 8.953.803.264 | No disponible | KL 0,05405 frente al profesor BF16 | No disponible | GGUF en Hugging Face; requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-4GB | No disponible | No disponible | No disponible | No disponible | GGUF en Hugging Face; comparte layout y tokenizer |
| Affine-9B-head (modelo base) | No disponible | No disponible | No disponible | No disponible | En Hugging Face (base de este modelo) |

No hay datos comparativos de contexto, benchmarks estandar ni licencias para establecer una comparacion cuantitativa con modelos de terceros.

## Limitaciones y advertencias

- Requiere la libreria llama.cpp no estandar: el fork de Dendrite de PrismML en el commit `40e2018`; llama.cpp estandar no ejecuta este GGUF.
- Licencia no especificada en la informacion disponible: no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- Idiomas y longitud de contexto no documentados: no es posible garantizar comportamiento multilingue ni trafico con contextos largos.
- Sesgos, riesgo de alucinacion y dominio de entrenamiento del profesor no documentados.
- Los pesos son el upload del minero sin modificaciones: la calidad esta acotada por la fidelidad al profesor y por los dominios de evaluacion del subnet.
- La metrica KL mide proximidad a una distribucion, no calidad absoluta; un KL bajo no implica un rendimiento superior en tareas externas.
- El modelo no presenta descargas ni likes en el momento de la consulta, sin historial de uso que permita evaluar estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-XIV-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de layout y tokenizer: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit fijado: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
