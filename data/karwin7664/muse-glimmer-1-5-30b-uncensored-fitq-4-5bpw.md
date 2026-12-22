# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw es una cuantizacion derivada del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicada por el usuario karwin7664 en Hugging Face. El checkpoint emplea el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantizacion de trellis disenada para ser portable entre arquitecturas de hardware y encajar en un presupuesto de 24 GiB de VRAM con un contexto objetivo de 128k y KV en q8.

El modelo base es un modelo de 30.000 millones de parametros con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. La cuantizacion reduce el peso a 4,50 bits por peso (bpw) y un tamano efectivo de 18,81 GB, lo que permite ejecutarlo en una GPU de consumo con 24 GB como la RTX 3090 (sm_86), objetivo declarado por el autor.

La relevancia de esta ficha radica en que documenta un ejemplo de cuantizacion de bajo bitrate con portabilidad de hardware declarada, lo que interesa a desarrolladores que quieren desplegar modelos de 30B en equipos de consumo sin reconvertir pesos por arquitectura. El modelo no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no especificada) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (objetivo de cuantizacion declarado) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 4,50 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | FITQ 1.0 (.fitq) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, con relacion `quantized`. La cuantizacion se realizo con FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de trellis quantization que, segun la model card, es determinista y neutral respecto al hardware: el mismo archivo `.fitq` se ejecuta en runtimes CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal sin reconversion especifica por arquitectura. Solo el presupuesto de VRAM (24 GiB), el contexto (128k) y el dtype de KV (q8) determinan la asignacion de cuantizacion.

La conversion se realizo en una maquina EPYC2 con 3x Tesla V100 (sm_70) usando un fork publico de FITQ para Volta (wjsghk7664/fitq-Volta), derivado de Morrowmake/fitq (Apache-2.0). No se dispone de informacion sobre los datos de entrenamiento del modelo base, su composicion, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del modelo base (transformer, MoE, etc.).

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline image-text-to-text).
- Conversacion multi-turno (tag `conversational`).
- Capacidad multimodal de entrada: imagenes y texto.
- Contexto objetivo de 128k tokens declarado en la cuantizacion.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo puede recibir una imagen y una pregunta en texto para generar descripciones o respuestas, ejecutandose en una RTX 3090 de 24 GB gracias a la cuantizacion a 4,50 bpw.
- Asistentes conversacionales multimodales: con contexto de 128k tokens puede mantener conversaciones largas que incluyan imagenes como parte del historial.
- Prototipado de aplicaciones image-text-to-text en equipos de consumo: permite validar pipelines multimodales sin GPU de datacenter, usando el formato `.fitq` portable entre CUDA y Metal.
- Despliegue en estaciones de trabajo con GPU Ampere o Ada: el checkpoint es reutilizable en sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 sin reconversion, lo que simplifica la distribucion en flotas heterogeneas.
- Evaluacion de cuantizacion de bajo bitrate: util para investigadores que comparan la calidad de FITQ 4,5 bpw frente a otros esquemas de cuantizacion sobre un modelo de 30B.
- Generacion de texto sin restricciones de contenido: el modelo base se denomina "Uncensored", por lo que puede emplearse en escenarios donde se requiere menor filtrado de contenido, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24 GiB, segun el presupuesto declarado en la model card (KV en q8, contexto 128k).
- Tamano efectivo del checkpoint: 18,81 GB a 4,50 bpw.
- GPU objetivo declarada: NVIDIA GeForce RTX 3090 24 GB (sm_86).
- Portabilidad declarada: CUDA sm_70+, sm_80+, sm_86, sm_89, sm_90, sm_100, sm_120 y Apple Metal.
- Cabe en GPU de consumo: si, en GPU con 24 GB de VRAM (por ejemplo RTX 3090); no se especifica si cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: runtime FITQ (libreria `fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw | 30B | 128k (objetivo) | FITQ 1.0, 4,50 bpw | apache-2.0 | Hugging Face (1 descarga) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | no disponible | pesos originales | apache-2.0 | Hugging Face |
| Otros modelos de 30B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo base se etiqueta como "Uncensored", lo que implica un filtrado de contenido reducido; es responsabilidad del desplegador aplicar las salvaguardas adecuadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento multilingue concreto.
- La licencia apache-2.0 permite uso comercial, pero el checkpoint hereda los terminos del modelo base; conviene revisar el archivo LICENSE incluido.
- El formato FITQ 1.0 es propietario y requiere su runtime especifico; no es compatible directamente con vLLM, llama.cpp u Ollama.
- El checkpoint tiene 1 descarga y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de calidad ni de estabilidad.
- La cuantizacion a 4,50 bpw puede degradar la calidad respecto a los pesos originales; no se han publicado metricas comparativas.
- La arquitectura interna y los datos de entrenamiento del modelo base no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Checksums: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-4.5bpw/blob/main/LICENSE
