# anoane/DeepSeek-V4.1-Flash-1017-fitq-hybrid-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1017-fitq-hybrid-3.0bpw es una cuantización híbrida del modelo base DeepSeek-V4.1-Flash-1017 (arquitectura MoE) publicada por el usuario anoane. El repositorio contiene únicamente los expertos enrutados de 34 de las 40 capas MoE del modelo original, codificados en formato FITQ 1.0 mediante el encoder Anemone con un presupuesto exacto de 434.862.387.200 bytes servidos. Las capas 9, 24-26, 28 y 29, junto con las capas MTP, conservan los expertos enrutados MXFP4 originales de DeepSeek, y todos los tensores que no son expertos son los oficiales.

El interés de esta ficha radica en que documenta una técnica de cuantización extrema (3,0 bits por peso efectivos) para un modelo MoE de gran escala, con métricas de calidad publicadas frente a variantes comparables (v3, r1 y A4NX 3.0) en dos conjuntos de evaluación. El repo pesa 163,1 GB y está pensado para servirse con el runtime Anemone v0.0.13-beta en configuración TP4_FITQ sobre GPU, no como un checkpoint autónomo de uso directo.

La licencia declarada es MIT, aunque el modelo base pertenece a DeepSeek y las condiciones de uso del original deben verificarse por separado. No se dispone de información sobre idiomas soportados, longitud de contexto ni parámetros totales del modelo base en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas MTP; 40 capas MoE en el modelo base, 34 cuantizadas en este repo |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 con anchos variables: t2p5 en gate/up y t3 en down para capas 0-8 y 10-20; t3 en capas 21-23, 27 y 30-39; MXFP4 original en capas 9, 24-26, 28, 29 y MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout EXL3 de Anemone, weight format 7, codebook word `fitq`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek. Esta publicación no reentrena el modelo: aplica una cuantización post-entrenamiento sobre los expertos enrutados de 34 de las 40 capas MoE. El proceso de codificación (encoder Anemone, build R&D eba4df95) emplea block LDLQ con error feedback, Hessians de entrada calculados a partir de 502 conversaciones de autocalibración en seis dominios (1.032.614 filas por capa, combinadas con una captura anterior), damping de 0,01, shrinkage consciente del recuento hacia la media de la capa, y búsqueda beam con `--keep 64 --lookahead --tail 256:2`. Posteriormente se realiza un refit end-to-end de las escalas de fila en float32 contra la salida del modelo original (c = 0,03), sin redondeo a FP16.

El presupuesto de bytes servidos es exactamente 434.862.387.200 bytes, coincidente con el mapa público v3. Las capas 2-8, 10-19, 21-23, 27 y 30-36 usan las filas combinadas; las capas 0, 1, 20 y 37-39 usan solo la captura anterior. El repo contiene 36 archivos con un total de 163.070.325.018 bytes, con `SHA256SUMS` para verificación de integridad. No se especifican datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto (pipeline `text-generation` declarado en el repo).
- Razonamiento y capacidades del modelo base DeepSeek-V4.1-Flash-1017, no detalladas en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la documentación proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Nota: al tratarse de una cuantización que solo sustituye los expertos enrutados, las capacidades funcionales son las del modelo base, pero no se documentan en esta ficha.

## Casos de uso

- Evaluación de técnicas de cuantización extrema en MoE: investigadores que comparan FITQ 1.0 frente a MXFP4 y otras cuantizaciones (A4NX, r1) pueden reproducir las métricas de KL, NLL, PPL y top-1 agreement sobre los conjuntos dev y golden publicados, usando el mismo runtime y las mismas tarjetas.
- Despliegue en clústeres de 3x80 GB: el modelo está diseñado para servirse con Anemone en colocación TP4_FITQ, lo que permite ejecutar un MoE de gran escala en un presupuesto de memoria de tres GPU de 80 GB.
- Investigación de formatos de pesos: el repo documenta el layout EXL3 (weight format 7, codebook `fitq`), útil para desarrolladores que implementan decodificadores o kernels compatibles.
- Benchmarking de calidad a igualdad de bytes: sirve como referencia para medir la degradación de NLL/PPL frente al modelo original (NLL 1,743992 en el dev set) en condiciones controladas.
- Integración en pipelines de evaluación de modelos: los archivos `quantization_config.json` y `model.safetensors.index.json` permiten auditar anchos por tensor y procedencia (hashes y firmas de los ficheros FITQ).
- Reproducción de experimentos de calibración: la receta detallada (502 conversaciones, seis dominios, 1.032.614 filas por capa) permite replicar el proceso de captura de Hessians para otros modelos MoE.

## Benchmarks y rendimiento

Conjunto dev retenido (1.385 ventanas de 511 posiciones, 707.735 posiciones, evaluado en TP4_FITQ contra la salida PP5 del modelo original; KL sobre los 64 tokens más probables más un bin de cola):

| Métrica | Este modelo | v3 | r1 | A4NX 3.0 |
|---|---:|---:|---:|---:|
| Bytes servidos | 434.862.387.200 | 434.862.387.200 | 432.989.106.176 | propio |
| KL | 0,057504 | 0,055787 | 0,060120 | 0,06712 |
| NLL | 1,746614 | 1,750802 | 1,752409 | 1,74694 |
| PPL | 5,73515 | 5,75922 | 5,76848 | 5,73702 |
| Top-1 agreement con el original | 92,045 % | 92,221 % | 91,961 % | 91,43 % |

El modelo original obtiene NLL 1,743992 (PPL 5,72013) en las mismas posiciones.

Corpus golden público (381 casos retenidos, 58.531 posiciones, generaciones greedy del modelo exacto, puntuadas sobre el vocabulario completo en TP4_FITQ; A4NX 3.0 en TP4_A4NX):

| Métrica | Este modelo | v3 | A4NX 3.0 | Este modelo - v3 |
|---|---:|---:|---:|---:|
| KL | 0,027879 | 0,029063 | 0,037615 | -0,001184 ± 0,000593 |
| NLL | 0,100696 | 0,100088 | 0,111031 | +0,000608 ± 0,001066 |
| Top-1 agreement | 97,041 % | 97,084 % | 96,504 % | -0,043 ± 0,072 puntos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repo pesa 163,1 GB y el presupuesto de bytes servidos de los expertos cuantizados es de 434.862.387.200 bytes, pero el total en memoria incluye además los tensores no expertos y las capas MXFP4 originales, cuyo tamaño no se detalla.
- GPU recomendadas: el despliegue documentado es TP4_FITQ, orientado a configuraciones de 3x80 GB (el nombre de los checkpoints comparables, `3x80GB`, sugiere este perfil).
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repo (163,1 GB) y el presupuesto de bytes servidos, no es viable en GPU de consumo convencionales.
- Opciones de despliegue: Anemone v0.0.13-beta con `--placement=tp4_fitq` (R&D, opt-in, lossy). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Bytes servidos | KL (dev) | NLL (dev) | Top-1 (dev) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Este modelo (FITQ 3.0 bpw, Anemone) | 434.862.387.200 | 0,057504 | 1,746614 | 92,045 % | MIT | Hugging Face (repo de expertos) |
| v3 (mattbelli/ds41-flash-3x80gb v3 sobre Mbelli1 FITQ 3.0 bpw) | 434.862.387.200 | 0,055787 | 1,750802 | 92,221 % | no disponible | Hugging Face |
| r1 (Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB) | 432.989.106.176 | 0,060120 | 1,752409 | 91,961 % | no disponible | Hugging Face |
| A4NX 3.0 (Mbelli1/DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB) | propio | 0,06712 | 1,74694 | 91,43 % | no disponible | Hugging Face |

En el corpus golden, este modelo supera a v3 en KL (-0,001184 ± 0,000593) y a A4NX 3.0 en las tres métricas, con NLL y top-1 dentro del ruido frente a v3.

## Limitaciones y advertencias

- El repositorio contiene solo los expertos enrutados de 34 capas MoE; no es un checkpoint autónomo. Requiere el checkpoint oficial de DeepSeek-V4.1-Flash-1017 y el runtime Anemone para funcionar.
- El despliegue documentado (`tp4_fitq`) está marcado como R&D, opt-in y lossy; no es una configuración de producción estable.
- La cuantización introduce degradación medible: top-1 agreement del 92,045 % en dev frente al modelo original, y KL de 0,057504.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse sobre el modelo base.
- Idiomas soportados y longitud de contexto: no disponibles; no se puede garantizar cobertura multilingüe ni ventanas largas.
- Licencia MIT declarada en el repo, pero el modelo base es de DeepSeek y sus condiciones de uso deben verificarse por separado antes de uso comercial.
- El recuento de parámetros del repo no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- Las métricas de calidad publicadas son comparativas frente a otras cuantizaciones del mismo modelo, no benchmarks de capacidades (razonamiento, código, matemáticas).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anoane/DeepSeek-V4.1-Flash-1017-fitq-hybrid-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Encoder Anemone: https://github.com/anoane/anemone
- Especificación del formato FITQ: https://github.com/Morrowmake/fitq/blob/ab9047bd0d7e08dc67aaf22bc1521372d42b0604/FORMAT.md
- Checkpoint v3 de referencia: https://github.com/mattbelli/ds41-flash-3x80gb
- Checkpoint Mbelli1 FITQ 3.0 bpw: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw
- Checkpoint r1: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB
- Checkpoint A4NX 3.0: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-A4NX-3.0bpw-3x80GB
- Dataset golden: https://huggingface.co/datasets/anoane/anemone-ds41f1017-golden
