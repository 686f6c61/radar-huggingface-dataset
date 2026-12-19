# florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-STQ-Basalt es un empaquetado cuantizado del modelo base `baidu/ERNIE-5.5-Flash-Preview-BF16`, publicado por el usuario florian862-art. Se trata de una cuantización de tipo STQ (`PAIR1` v8) con codificación trellis estructurada sobre bloques de pesos rotados con Hadamard, asignación de bitrate mixto por experto y compensación de error sensible a activaciones. El resultado es un archivo de 108,51 GiB a 2,750 bits por peso (bpw), un 30,1 % más pequeño que el empaquetado oficial MXFP4 (155,27 GiB), pensado para ejecutarse en estaciones de trabajo con 128-192 GB de RAM y al menos 16 GB de VRAM.

El modelo base es un MoE de la familia ERNIE de Baidu con 42 capas MoE y 21.504 expertos enrutados. El pack incluye además un drafter de decodificación especulativa DSpark de tres etapas (10,28 GiB), lo que permite acelerar la generación con un 99,4 % de aceptación estructural según el autor. La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino, con etiqueta multilingual.

Su relevancia radica en que permite ejecutar un modelo MoE de clase 300B en hardware de escritorio de gama alta sin volcar a NVMe, algo que el empaquetado MXFP4 oficial no consigue en equipos de 128 GB. No obstante, requiere compilar el motor Basalt desde el PR #2335, que aún no está fusionado en la rama principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas MoE, 21.504 expertos enrutados) |
| Parametros totales | no disponible (el autor lo describe como "clase 300B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ `PAIR1` v8, 2,750 bpw; tronco en Q8_0/BF16; expertos con bitrate mixto por experto |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | Formato nativo de Basalt (STQ-Trellis), no GGUF ni safetensors estándar |
| Tamano del repositorio | 224,6 GB |
| Tamano del archivo activo | 108,51 GiB (87,12 GiB expertos + tronco Q8_0/BF16 + 10,28 GiB drafter DSpark) |
| Libreria | basalt |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview-BF16 |
| Descargas / likes | 286 / 4 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 42 capas MoE y 21.504 expertos enrutados. El autor indica que ERNIE-5.5-Flash no emplea tabla Engram/PLE, por lo que el archivo de 108,51 GiB contiene el modelo activo completo. La cuantización se realizó directamente desde los pesos BF16 oficiales de Baidu, sin pasar por GGUF ni por pesos de expertos reempaquetados de terceros, evitando el doble redondeo que se produce al cuantizar desde 4 bits.

La innovación técnica principal es el esquema STQ `PAIR1` v8: codificación trellis estructurada sobre bloques de pesos rotados con Hadamard, asignación de bitrate mixto por experto (más precisión en expertos de alto impacto, menos en expertos fríos) y compensación de error sensible a las activaciones. El pack incorpora además un drafter de decodificación especulativa DSpark de tres etapas, con un 99,4 % de aceptación estructural declarada por el autor. Los kernels de decodificación están optimizados a mano en CUDA y AVX2 para desempaquetar pesos al vuelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino, con etiqueta multilingual.
- Razonamiento y conversación multi-turno (el autor reporta evaluación en 36 conversaciones de código, razonamiento y chat).
- Generación de código y tareas de razonamiento, según las métricas multi-dominio reportadas por el autor.
- Decodificación especulativa nativa mediante el drafter DSpark incluido en el pack.
- Ejecución en modo multi-GPU con `--gpu-mode peer` en el motor Basalt.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Inferencia local de un MoE de clase 300B en estaciones de trabajo: el pack de 108,51 GiB cabe en equipos con 128-192 GB de RAM y 16 GB o más de VRAM sin volcar a disco, lo que permite ejecutar el modelo en local con latencia de producción.
- Generación de texto en inglés y chino: adecuado para aplicaciones bilingües que requieran un modelo grande sin depender de API externa, aprovechando los dos idiomas declarados.
- Servicio de chat y conversación multi-turno: el autor reporta 0,000016 de KLD mediana en 36 conversaciones de chat, razonamiento y código, lo que indica estabilidad en diálogos largos.
- Despliegue con decodificación especulativa: el drafter DSpark incluido permite alcanzar 266 t/s en modo estructurado y 108 t/s en conversación y prosa según el autor, útil para servicios interactivos con requisitos de throughput.
- Evaluación e investigación de cuantización: el pack sirve como referencia para estudiar el impacto de STQ `PAIR1` frente a MXFP4 en modelos MoE grandes, con métricas de PPL-ratio y KLD publicadas por el autor.
- Pipelines de código y razonamiento: el autor reporta 93,58 % de Top-1 multi-dominio en 36 conversaciones de código, razonamiento y chat, lo que lo hace apto para asistentes de programación en local.
- Estaciones de trabajo con múltiples GPU: el soporte `--gpu-mode peer` de Basalt permite repartir el modelo entre varias GPU para prefill rápido (3.039 t/s en estaciones de doble GPU según el autor).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| WikiText-2 PPL-Ratio | 1,090× | +0,086 nats, referencia independiente |
| Multi-Domain Top-1 | 93,58 % | 36 conversaciones de código, razonamiento y chat |
| KLD mediana | 0,000016 | Sobre las 36 conversaciones |
| Bucles de degeneración severos | 0 | Según el autor |
| Aceptación estructural DSpark | 99,4 % | Decodificación especulativa |
| Throughput estructurado | 266 t/s | Según el autor |
| Throughput conversación y prosa | 108 t/s | Según el autor |
| Prefill | 3.039 t/s | Estaciones de doble GPU, según el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: al menos 16 GB según el autor; el pack está dimensionado para 128-192 GB de RAM del sistema con 0 % de volcado a NVMe.
- RAM del sistema: 128-192 GB recomendados; el archivo activo ocupa 108,51 GiB.
- GPU recomendadas: no se especifican modelos concretos; el autor menciona estaciones de trabajo NVIDIA y modo multi-GPU con `--gpu-mode peer`.
- Cabe en GPU de consumo: no disponible; el requisito de 16 GB de VRAM sugiere que una RTX 4090 (24 GB) podría alojar parte del modelo, pero no se confirma en la información.
- Opciones de despliegue: motor Basalt compilado desde el PR #2335 (no fusionado en `main`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 266 t/s en modo estructurado, 108 t/s en conversación y prosa, 3.039 t/s de prefill en doble GPU, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-STQ-Basalt (este) | MoE clase 300B (42 capas, 21.504 expertos) | no disponible | STQ `PAIR1` v8, 2,750 bpw, 108,51 GiB | Apache 2.0 | HF, requiere Basalt PR #2335 |
| ERNIE-5.5-Flash-Preview-BF16 (base) | MoE clase 300B | no disponible | BF16 | Apache 2.0 | HF (baidu) |
| ERNIE-5.5-Flash-Preview MXFP4 (oficial) | MoE clase 300B | no disponible | MXFP4, 155,27 GiB | Apache 2.0 | HF (oficial) |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El motor Basalt necesario para ejecutar este pack está implementado en el PR #2335, que no está fusionado en la rama principal; es obligatorio compilar desde ese PR.
- El formato de pesos es propietario de Basalt (STQ-Trellis), no compatible con GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Los benchmarks reportados (PPL-Ratio, Top-1 multi-dominio, KLD, throughput) son mediciones del autor, no evaluaciones independientes.
- El requisito de 128-192 GB de RAM excluye su uso en equipos de consumo convencionales.
- La longitud de contexto no está documentada en la información disponible.
- Solo se declaran inglés y chino; el rendimiento en otros idiomas no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Baidu y conviene verificar los términos del modelo original.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El número de descargas (286) y likes (4) es bajo, lo que limita la validación comunitaria del pack.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-BF16
- Perfil del autor: https://huggingface.co/florian862-art
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #2335 (soporte ERNIE-5.5 STQ-Trellis): https://github.com/jesdga95/basalt/pull/2335
- PR #1793: https://github.com/jesdga95/basalt/pull/1793
- PR #1887: https://github.com/jesdga95/basalt/pull/1887
- PR #2215: https://github.com/jesdga95/basalt/pull/2215
- PR #2422: https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Licencia: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-STQ-Basalt/blob/main/LICENSE
- Ko-fi del autor: https://ko-fi.com/florian862art
