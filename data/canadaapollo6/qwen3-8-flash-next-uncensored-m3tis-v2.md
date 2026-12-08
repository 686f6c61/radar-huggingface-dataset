# CanadaApollo6/Qwen3.8-Flash-Next-Uncensored-M3TiS-v2

## Resumen

Qwen3.8-Flash-Next-Uncensored-M3TiS-v2 es un empaquetado de inferencia del modelo Qwen3.8-Flash-Next, publicado por el usuario CanadaApollo6 como adaptación lista para cargar con su motor propio M3TiS. No se trata de un modelo entrenado desde cero, sino de una redistribución cuantizada en formato EXL3 (2,66 bits por peso) del modelo abliterated y uncensored derivado de Qwen/Qwen3.8-Flash-Next, que a su vez es un modelo de lenguaje con arquitectura MoE y codificador visual nativo Qwen3-VL. El paquete incluye los pesos enrutados de los expertos en un fichero propietario (`experts.m3tis`) y el resto de tensores en dos shards safetensors.

La relevancia de esta ficha es fundamentalmente técnica: demuestra cómo servir un modelo MoE de gran tamaño (125 mil millones de parámetros de lenguaje, unos 6 mil millones activos por token, más una tabla PLE de n-gramas de 48,28 GiB y un codificador visual) en una única GPU de consumo RTX 3090 con 24 GiB de VRAM, mediante streaming desde NVMe y RAM del sistema. El autor verifica paridad bit a bit con decodificación especulativa y visión en streaming sobre ese hardware.

El bundle tiene 98,3 GB en el repositorio, requiere unos 92 GiB en NVMe y está pensado para Linux con 64 GiB de RAM. La licencia es la Qwen Community License 1.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención GatedDeltaNet, hyper-connections, capa MTP y codificador visual Qwen3-VL |
| Parámetros totales | 3.681.934.848 (dato de safetensors del bundle); el modelo base declara 125 mil millones de parámetros de lenguaje, de los que unos 6 mil millones están activos por token |
| Parámetros activos | Aproximadamente 6 mil millones por token (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 1.7.0: expertos enrutados a 3,0 bpw (k2=6) en capas 0-3 y 44-47, 2,5 bpw (k2=5) en capas 4-43; atención densa, GatedDeltaNet, expertos compartidos, lm_head y torre visual a 6,0 bpw; expertos MTP a 2,5 bpw; embeddings en BF16; tabla PLE n-gramas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en el repo) |
| Formato de pesos | Safetensors (2 shards) más pack propietario `experts.m3tis` (formato `M3TISPK3`) y `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos con 48 capas y 512 expertos enrutados por capa, complementada con expertos compartidos, atención densa y capas GatedDeltaNet (atención lineal con decaimiento). Incluye además hyper-connections y una capa MTP (multi-token prediction) para decodificación especulativa integrada. El codificador visual es nativo Qwen3-VL, lo que habilita la modalidad image-text-to-text. Una particularidad arquitectónica es la tabla PLE (probabilistic lookup embedding) de n-gramas, con 128 shards BF16 y K=8, que actúa como memoria léxica externa de 48,28 GiB.

No hay información disponible sobre el volumen de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo original. El proceso de "abliteration" y "uncensoring" aplicado por el autor intermedio (orcarouter) consiste en la eliminación de direcciones de rechazo en el espacio de activaciones, práctica que no está documentada en detalle en la información proporcionada. La cuantización EXL3 se calibró con 217 x 2048 muestras y codebook `mul1`, con `out_scales=auto`.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones (modelo de chat con plantilla `chat_template.jinja`).
- Procesamiento de imagen y vídeo en modalidad image-text-to-text con codificador Qwen3-VL nativo.
- OCR y lectura de gráficos: el autor verifica lectura exacta de títulos de gráficos con 1.500 tokens de visión.
- Decodificación especulativa mediante capa MTP integrada y drafter externo DFlash2 (hasta 7,06 tokens por ronda con 100 % de aceptación).
- Comportamiento sin filtros de rechazo (abliterated/uncensored), orientado a contenido que los modelos alineados estándar rechazan.
- No se documenta soporte explícito de tool calling ni de flujos de agentes en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de un MoE grande en una sola RTX 3090: el bundle está diseñado para servir el modelo con streaming de expertos desde NVMe y RAM fijada, lo que permite ejecutar un modelo de 125 mil millones de parámetros en 24 GiB de VRAM con latencias de decodificación de varios tokens por ronda.
- Investigación sobre cuantización extrema: sirve como caso de estudio reproducible de EXL3 a 2,5-3,0 bpw con verificación bit a bit frente al modelo sin cuantizar, útil para evaluar el impacto de la cuantización en la calidad.
- Análisis de imágenes y documentos: con el codificador Qwen3-VL, se puede usar para extraer texto de gráficos, tablas e infografías en pipelines locales sin depender de APIs externas.
- Evaluación de modelos abliterated: permite a investigadores comparar el comportamiento de un modelo sin rechazos frente a su versión alineada en tareas de seguridad y alineación.
- Prototipado de asistentes conversacionales sin restricciones de contenido: para entornos de investigación donde se necesita estudiar respuestas del modelo ante prompts que los modelos estándar bloquean.
- Pruebas de decodificación especulativa: la combinación con DFlash2 y la capa MTP permite medir tasas de aceptación y aceleración en hardware de consumo, con datos de referencia del propio autor.
- Despliegue de un servidor de API local: el motor `metis` expone un endpoint en `http://127.0.0.1:8080`, útil para integrar el modelo en aplicaciones locales de escritorio o laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí documenta métricas de verificación en RTX 3090:

| Prueba | Resultado |
|---|---|
| Paridad greedy con DFlash2 en frío | 128/128 tokens exactos |
| Paridad greedy con DFlash2 en caliente | 128/128 tokens exactos, 7,06 tok/rd, 100 % de aceptación |
| Paridad con MTP integrado (`M3TIS_QWEN4_MTP=1`) | 64/64 tokens exactos, 2,86 tok/rd, 93,2 % de aceptación |
| Visión en streaming (OCR de título de gráfico) | 1.500 tokens de visión, +0,0 MiB de VRAM en reposo, 4,60 tok/rd, 90,0 % de aceptación DFlash2 |
| Arranque en caliente (caché `M3TISWGT` v1) | Acierto de caché de 3.843,4 MiB en 2,18-2,34 s; carga total en caliente de 15,09-15,84 s |

## Requisitos de hardware

- VRAM: 24 GiB es suficiente según la verificación del autor (RTX 3090). El streaming de expertos permite mantener en VRAM solo las partes densas y una fracción de los expertos enrutados.
- RAM del sistema: 64 GiB recomendados para el streaming de expertos y la tabla PLE.
- Almacenamiento: unos 92 GiB en NVMe para el bundle, más 1,2 GB para el drafter DFlash2. El pack `experts.m3tis` ocupa 36,33 GiB y la tabla de n-gramas 48,28 GiB.
- GPU recomendadas: RTX 3090 verificada. GPU con más VRAM (A100, H100, RTX 4090 con 24 GiB) podrían alojar más expertos en memoria, aunque no hay datos publicados al respecto.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GiB con el motor M3TiS y streaming desde NVMe.
- Opciones de despliegue: motor M3TiS (`metis pull` / `metis run`), con servidor local en el puerto 8080. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado el formato propietario del pack de expertos.
- Latencia y throughput: 2,86 tok/rd con MTP integrado y hasta 7,06 tok/rd con DFlash2; arranque en caliente en torno a 15 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-M3TiS-v2 | 125B totales, ~6B activos | No disponible | EXL3 2,66 bpw empaquetado | Qwen Community 1.0 | Hugging Face (repo del autor) |
| Qwen/Qwen3.8-Flash-Next | 125B totales, ~6B activos | No disponible | BF16 | Qwen Community 1.0 | Hugging Face (oficial) |
| turboderp/Qwen3.8-Flash-Next-exl3 | 125B totales, ~6B activos | No disponible | EXL3 2,68 bpw | Qwen Community 1.0 | Hugging Face |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | 125B totales, ~6B activos | No disponible | BF16 | Qwen Community 1.0 | Hugging Face |

La diferencia principal del bundle M3TiS frente a las alternativas es el empaquetado para el motor M3TiS con streaming de expertos y la verificación de paridad bit a bit; el modelo subyacente es el mismo que el de las otras variantes.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: no aplica filtros de rechazo, por lo que puede generar contenido dañino, ilegal o sexualmente explícito. No apto para producción orientada al público sin moderación externa.
- Riesgo de alucinación inherente al modelo base; la cuantización a 2,5-3,0 bpw en los expertos puede incrementar la degradación en tareas de razonamiento largo, aunque el autor reporta paridad de tokens en greedy.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Qwen Community License 1.0: impone restricciones de uso comercial y obligaciones de atribución; revisar el fichero LICENSE antes de cualquier despliegue productivo.
- El formato `experts.m3tis` es propietario del motor M3TiS; no es portable a vLLM, llama.cpp ni TGI sin conversión, que no está documentada.
- Requiere Linux, NVMe y 64 GiB de RAM; el rendimiento depende críticamente de la velocidad del almacenamiento (`O_DIRECT` + `io_uring`).
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad más allá de la verificación del propio autor.
- La fecha de creación del repositorio (2026-12-08) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad y procedencia de los pesos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-Uncensored-M3TiS-v2
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Revisión concreta del modelo base: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored/tree/32a925741f0eb3c61954e72f1e63316d5fa039ac
- Cuantización EXL3 de referencia: https://huggingface.co/turboderp/Qwen3.8-Flash-Next-exl3
- Drafter DFlash2: https://huggingface.co/CanadaApollo6/Qwen3.8-Flash-Next-DFlash2
- Motor M3TiS: https://github.com/CanadaApollo6/M3TiS
