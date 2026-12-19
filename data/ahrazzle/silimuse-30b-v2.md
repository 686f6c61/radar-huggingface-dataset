# ahrazzle/silimuse-30b-v2

## Resumen

SiliMuse-Glimmer-30B v2 es una version comprimida del modelo denso de generacion de texto Muse-Glimmer-30B de Meta, empaquetada por el usuario ahrazzle en un unico archivo binario con formato propietario `.slqw v5` de 8,1677 GiB. El objetivo declarado es ejecutar un modelo de clase 30B en una GPU con 8 GiB de VRAM y 31 GiB de RAM de sistema, algo inviable con los pesos en precision completa o en cuantizaciones convencionales de 4 bits.

El modelo conserva la arquitectura del upstream: 52 capas densas con atencion de ventana deslizante de 2048 tokens en patron 3:1 local/global, capas globales sin codificacion posicional (NoPE), dimension oculta de 6656 y vocabulario de 202.048 tokens. La compresion se apoya en codecs de cuantizacion sobre reticulos (D4 y E8) con tasas de 2,125 y 4,125 bits por peso, embeddings en MXFP8 y 209 tensores sensibles mantenidos en FP32.

Es relevante por su propuesta de despliegue extremo a bajo coste, pero tambien por sus caveats: el autor reconoce que el ajuste real en 8 GiB de VRAM, el throughput, el comportamiento de la cache KV y la precision end-to-end no estan verificados. El modelo es solo texto: se eliminaron 809 tensores de vision y proyector multimodal del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas, atencion de ventana deslizante 2048 en patron 3:1 local/global, capas globales NoPE |
| Parametros totales | No disponible de forma explicita (clase 30B segun el nombre del modelo base); geometria declarada: 52 capas, hidden 6656, vocab 202048 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (no verificado en Stage-2); ventana local de 2048 tokens |
| Tipos de cuantizacion | `.slqw v5` propietario: D4_SHIFT256_H64 (2,125 bpw), E8_H64 (4,125 bpw), MXFP8_G32 (8,25 bpw), FP32_RAW (exacto); tambien referenciado D4_4D4STAR_H64 (1,5625 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del upstream) |
| Formato de pesos | Archivo binario unico `.slqw` v5 (`silimuse_30b_v2.slqw`, 8.770.051.200 bytes) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-30B es un transformer denso de 52 capas con dimension oculta 6656 y un vocabulario de 202.048 tokens. La innovacion arquitectonica principal es el uso de atencion de ventana deslizante (SWA) con ventana de 2048 tokens en la mayoria de capas, combinada con capas globales en un patron 3:1 (tres capas locales por cada capa global). Las capas globales emplean NoPE (sin codificacion posicional explicita), de modo que la informacion de posicion se deriva del propio patron de atencion. Este diseno acota el coste de prompts largos y reduce el tamano de la cache KV en la mayoria de capas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF, DPO u otro ajuste por preferencias. La contribucion de este repositorio no es el entrenamiento, sino el repacking de los pesos upstream (commit `1297fd7dfeac4598948a5d15886968435c81c2b7`) en un archivo `.slqw v5`. La compresion usa cuantizacion sobre reticulos: D4_SHIFT256_H64 a 2,125 bits por peso para casi todas las proyecciones lineales, E8_H64 a 4,125 bpw para la LM head, MXFP8_G32 a 8,25 bpw para los embeddings y FP32 exacto para 209 tensores pequenos o sensibles (por ejemplo, layer norms). Se eliminaron 809 tensores de vision y proyector multimodal, por lo que el resultado es estrictamente solo texto. El autor reporta un SQNR minimo de dequantizacion zero-shot de 9,8396 dB y una media de 19,8011 dB excluyendo los tensores FP32_RAW, medidos en CPU sobre 4 tensores no escalares.

## Capacidades

- Generacion de texto autoregresiva a partir de prompts, en modo continuacion o conversacional.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas en esta version cuantizada.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.
- Sin vision, audio ni video: los 809 tensores multimodales del upstream fueron eliminados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Contexto largo: ventana teorica de 32768 tokens, con atencion local de 2048 en la mayoria de capas; comportamiento real de la cache KV no verificado.

## Casos de uso

- Asistentes de texto en equipos con GPU de 8 GiB: el modelo esta disenado para caber en 8 GiB de VRAM y 31 GiB de RAM de sistema, lo que permite ejecutar un modelo de clase 30B en portatiles o estaciones con GPU consumer de gama media, a cambio de perdida de precision.
- Procesamiento de documentos largos en local: la ventana teorica de 32768 tokens y la atencion de ventana deslizante de 2048 reducen el coste de prompts extensos, util para resumen o extraccion sobre contratos, informes o articulos sin salir del equipo.
- Generacion de codigo en entornos con restricciones de memoria: para equipos sin acceso a GPUs de datacenter, siempre que se acepte la precision reducida de las proyecciones lineales a 2,125 bpw y se valide la calidad en la tarea concreta.
- Prototipado de pipelines de generacion de texto: permite experimentar con un modelo de clase 30B en una sola GPU consumer antes de decidir si se migra a una implementacion en precision superior o a un servicio en la nube.
- Investigacion sobre cuantizacion extrema: el repositorio incluye recibos de verificacion (CRC-32, SHA-256, SQNR) que lo convierten en un caso de estudio reproducible de compresion a ~2 bits por peso con codecs de reticulo.
- Despliegue offline en entornos aislados: al ser un unico archivo binario con licencia Apache 2.0 y sin dependencias de servicios externos, puede copiarse a maquinas sin conexion junto con el runtime CUDA que entienda el formato `.slqw`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la perplejidad del modelo completo, la precision, la velocidad y el comportamiento real en una GPU de 8 GiB quedan sin verificar. Los unicos datos de calidad publicados son las metricas de dequantizacion zero-shot:

| Metrica | Valor |
|---|---|
| SQNR minimo de dequantizacion (4 tensores, todos los codecs) | 9,8396 dB (suelo calibrado >= 8,0 dB) |
| SQNR medio solo cuantizados (sin FP32_RAW) | 19,8011 dB (suelo calibrado >= 14,00 dB) |
| Perplejidad, precision end-to-end | No disponible |
| Throughput, latencia | No disponible |
| Consumo energetico (GPU, por token, tokens por julio) | No registrado (telemetria NVML ausente) |

## Requisitos de hardware

- VRAM objetivo: 8 GiB, segun el diseno del archivo `.slqw v5`; el ajuste real no esta verificado.
- RAM de sistema: 31 GiB objetivo.
- GPU recomendadas: no disponibles; el autor menciona hardware Ampere de 8 GiB como objetivo de evaluacion pendiente (Stage-3).
- GPU consumer: el modelo esta pensado para GPUs consumer de 8 GiB, pero no hay evidencia publicada de que funcione en ellas.
- Despliegue: requiere un runtime CUDA que entienda el formato `.slqw` (libreria declarada: `custom-cuda`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato propietario no es compatible con esos motores.
- El repositorio completo (config.json, LICENSE, recibos, SHA256SUMS y el binario) debe mantenerse junto al binario en ejecucion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo que permitan una comparativa cuantitativa fiable. A nivel estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| SiliMuse-Glimmer-30B v2 | Clase 30B (denso, 52 capas) | 32768 (no verificado) | `.slqw` v5 propietario, 8,17 GiB | Apache 2.0 | Publicado, sin evaluacion end-to-end |
| Muse-Glimmer-30B (upstream) | Clase 30B (denso, 52 capas) | No disponible | Safetensors | Apache 2.0 | Modelo base |
| Cuantizaciones GGUF de modelos 30B | Clase 30B | Depende del modelo | GGUF (Q4, Q5, etc.) | Segun modelo base | Ecosistema estandar (llama.cpp, Ollama) |

La diferencia clave frente a cuantizaciones GGUF equivalentes es el formato propietario y la tasa de compresion mas agresiva (2,125 bpw en proyecciones lineales), a costa de un SQNR minimo de 9,8396 dB y de la ausencia de motores de inferencia estandar.

## Limitaciones y advertencias

- Precision degradada: las proyecciones lineales se almacenan a 2,125 bits por peso; el SQNR minimo medido es de 9,8396 dB, lo que anticipa perdida de calidad frente al modelo original.
- Evaluacion incompleta: perplejidad, precision end-to-end, velocidad, comportamiento de la cache KV y ajuste real en 8 GiB de VRAM no estan verificados.
- Formato propietario: `.slqw v5` exige un runtime CUDA especifico y no es compatible con vLLM, llama.cpp, Ollama ni TGI; el ecosistema de herramientas es practicamente inexistente.
- Solo texto: se eliminaron 809 tensores de vision y proyector multimodal; no hay soporte de imagen, audio ni video.
- Idiomas no declarados: no se especifican idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- Riesgo de alucinacion: no evaluado; se desconoce el impacto de la cuantizacion en la fidelidad factual.
- Telemetria energetica ausente: no hay datos de consumo ni de eficiencia; el autor marca el perfil como no controlado.
- Licencia Apache 2.0 heredada del upstream, con archivos LICENSE y NOTICE_UPSTREAM_LICENSE.txt incluidos; el uso comercial esta permitido por la licencia, pero la calidad del modelo cuantizado no esta garantizada.
- Dependencia operativa: el repositorio completo debe permanecer junto al binario; no basta con descargar el archivo `.slqw`.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/silimuse-30b-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Licencia upstream: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE
