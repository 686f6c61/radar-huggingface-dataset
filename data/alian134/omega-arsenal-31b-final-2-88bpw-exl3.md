# Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3

## Resumen

Omega-Arsenal-31B-Final-2.88bpw-EXL3 es una cuantización EXL3 (ExLlamaV3) del modelo ReadyArt/Omega-Arsenal-31B-Final, un modelo de 31B basado en la arquitectura Gemma 4 con capacidad de visión y orientado a roleplay, narrativa creativa y conversación no censurada. El autor de la cuantización es Alian134, y el artefacto está empaquetado en formato EXL3 con un peso efectivo de 12,8 GB en GPU, diseñado específicamente para caber en tarjetas de 16 GB de VRAM.

La relevancia de esta versión radica en su enfoque de cuantización selectiva: aplica perfiles de sensibilidad por capa, protege las capas de atención global (10 de 60 capas en un esquema híbrido 5:1 de ventana deslizante) y mantiene los embeddings en BF16 sin cuantizar, lo que permite contextos de hasta 40.960 tokens en configuración estándar y 54.272 tokens en el límite de 16 GB, manteniendo el codificador visual a 6,00 bpw.

La model card advierte explícitamente que esta build de 2.88 bpw es una versión antigua calibrada con 8k tokens y con bloqueos de atención global sobreasignados, por lo que el propio autor recomienda la build de 2.74 bpw como superior en calidad y contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 con atención híbrida (50 capas de ventana deslizante local + 10 capas de atención global, ratio 5:1) y torre de visión SigLIP (Gemma4VisionModel) |
| Parametros totales | 31B (modelo base); 7.376.875.756 parámetros en los pesos del repo cuantizado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 40.960 tokens (configuración estándar de escritorio) y 54.272 tokens (límite máximo de 16 GB) en modo cache 6,4; 32.768 / 46.080 en modo 6,6 |
| Tipos de cuantizacion | EXL3 a 2.88 bpw (media, excluyendo cabeza de salida); cabeza de salida a 8 bits; embeddings en BF16 sin cuantizar; torre de visión a 6,00 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 de 31B parámetros con una disposición de atención híbrida 5:1: 50 capas de atención local con ventana deslizante de hasta 1.024 tokens y 10 capas de atención global (capas 5, 11, 17, 23, 29, 35, 41, 47, 53 y 59) que gestionan la memoria de largo alcance. Incluye una torre de visión SigLIP (Gemma4VisionModel) con embeddings de soft-tokens.

La cuantización EXL3 de 2.88 bpw se construyó con calibración de 8.000 tokens (240 secuencias × 12.288 tokens en la build de 2.74 bpw, según la documentación del autor; la de 2.88 bpw usa calibración de 8k). Aplica escalado automático por canal de la cabeza de salida (8 o 16 bits según menor error), mantiene los embeddings de entrada en BF16 sin cuantizar (0 MB de VRAM en ExLlamaV3, residen en RAM del sistema) y perfila la sensibilidad por capa combinando la atribución de sensibilidad de Gemma 4 base con sondeos de error específicos del fine-tune. Las capas de ventana deslizante insensibles pueden bajar hasta 1,50 bpw, mientras que las capas de razonamiento y prosa creativa conservan más bits. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y narrativa creativa, con especial énfasis en roleplay multi-turno y ficción.
- Razonamiento y matemáticas de múltiples pasos (evaluado en el audit de 68.061 tokens con aritmética encadenada y bloqueos de persona).
- Capacidad de visión: procesa imágenes mediante la torre SigLIP, con contexto visual de hasta ~33k tokens en GPU (vision_offload: false) o ~30k–31k con offload.
- Modo de pensamiento (thinking mode) activable mediante `enable_thinking: true`.
- Conversaciones de contexto largo con seguimiento de pistas enterradas entre turnos.
- Restricciones de formato negativo y bloqueos de persona en prompts complejos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Roleplay multi-turno de contexto largo: el modelo mantiene coherencia de personaje y sigue pistas enterradas entre turnos gracias a sus 40.960–54.272 tokens de contexto efectivo y a las 10 capas de atención global que preservan memoria de largo alcance más allá de la ventana local de 1.024 tokens.
- Generación de ficción y prosa creativa: la cuantización protege las capas MLP de razonamiento y prosa creativa, lo que permite generar narrativa extensa con consistencia estilística en sesiones de decenas de miles de tokens.
- Asistente conversacional con visión en 16 GB de VRAM: con la torre SigLIP a 6,00 bpw y vision_offload: false, el modelo procesa imágenes y mantiene ~33k tokens de contexto visual, adecuado para análisis de capturas, documentos escaneados o ilustraciones en equipos de consumo.
- Evaluación de cuantizaciones y auditoría de calidad: los datos de KLD (0,525276 en 16 filas no vistas) y acuerdo Top-1 (78,94 %) permiten usar esta build como referencia para comparar estrategias de cuantización en modelos Gemma 4 de 31B.
- Despliegue local en estación de trabajo con RTX 4090 o similar: con 12,8 GB de pesos en GPU y cache_mode 6,4, cabe en una tarjeta de 16 GB dejando ~1 GB para el sistema operativo y el navegador en configuración estándar de escritorio.
- Investigación en alineación y comportamiento no censurado: el modelo está etiquetado como "unaligned" y "nsfw", lo que lo hace útil para estudiar respuestas sin filtros en entornos controlados de investigación sobre seguridad de modelos.
- Servidor de inferencia con TabbyAPI: la model card documenta ajustes concretos (max_batch_size: 1, chunk_size: 2048, cache_mode: 6,4) para maximizar contexto y velocidad de prefill en Windows con 16 GB de VRAM.

## Benchmarks y rendimiento

Datos de KLD no visto en 16 filas (131.056 tokens, comparación contra log-probabilidades BF16 en caché):

| Cuantizacion | KLD global (16 filas) | Acuerdo Top-1 | Roleplay (fila 1) | Instruccion (fila 10) | Matematicas / logica (fila 14) |
|---|---|---|---|---|---|
| 2.74bpw | 0,591784 | 77,37 % | 0,578722 | 0,896300 | 0,714237 |
| 2.88bpw | 0,525276 | 78,94 % | 0,497416 | 0,818724 | 0,581806 |
| 2.70bpw | 0,598519 | 76,82 % | 0,564447 | 0,918146 | 0,743610 |
| i1-IQ4_XS | 0,475880 | 78,93 % | 0,493473 | 0,651682 | 0,464633 |

Comparativa de precisión de la torre de visión (frente a BF16 sin cuantizar):

| Bitrate de vision | Similitud coseno | RMSE | SQNR (dB) | Contexto visual en 16 GB | Notas |
|---|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 dB | 39.936 (39k) | Deriva notable en detalles pequeños o de bajo contraste |
| VB6 (6,00 bpw, seleccionado) | 0,996350 | 0,121885 | 21,34 dB | 34.816 (34k) | +11,1 dB más limpio que VB4 y +5k de contexto frente a VB8 |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 dB | 29.696 (29k) | Salida visual casi idéntica a VB6 con 5k menos de contexto |

El audit multi-turno de roleplay y matemáticas (68.061 tokens, 12 turnos alternos con texto de *Pride and Prejudice* intercalado, 6 pistas enlazadas y aritmética multi-paso) se ejecutó con cache_mode 6,4 y enable_thinking: true, pero no se reportan puntuaciones numéricas concretas de ese audit en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,8 GB de pesos en GPU para la build de 2.88 bpw (12,3 GB en 2.74 bpw, 12,1 GB en 2.70 bpw); los embeddings en BF16 residen en RAM del sistema (0 MB de VRAM).
- GPU recomendadas: tarjetas de 16 GB de VRAM como objetivo principal (RTX 4080, RTX 4090, RTX 5080, Tesla T4 de 16 GB, A4000 de 16 GB). No se documentan requisitos para A100 o H100, aunque el modelo puede ejecutarse en ellas con mayor contexto.
- Cabe en consumer GPU: sí, en GPUs de 16 GB. En configuración estándar de escritorio se reservan ~1 GB para Windows y el navegador; el límite máximo de 16 GB asume aplicaciones de fondo mínimas.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (librería nativa del formato EXL3). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 es específico de ExLlamaV3.
- Ajustes recomendados en TabbyAPI: max_batch_size: 1 (Gemma 4 por defecto usa 4, que bloquea la carga en 16 GB incluso a 2k de contexto), chunk_size: 2048, vision_offload: false, cache_mode: 6,4, y EXL3_QC_STAGING=0 para recuperar ~3k–4k tokens adicionales a costa de un prefill ~30 % más lento.
- Latencia y throughput: no disponibles en la información proporcionada, salvo la referencia cualitativa de que chunk_size 2048 da un prefill más rápido que 128 o 1024 en Windows con 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD (16 filas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-2.88bpw-EXL3 | 31B (7,38B en pesos cuantizados) | 40.960–54.272 tokens | 0,525276 | Apache 2.0 | Hugging Face (168 descargas) |
| Omega-Arsenal-31B-Final-2.74bpw-EXL3 | 31B | 58.368–70.656 tokens | 0,591784 | Apache 2.0 | Hugging Face (build recomendada por el autor) |
| Omega-Arsenal-31B-Final-2.70bpw-EXL3 | 31B | 62.464–74.752 tokens | 0,598519 | Apache 2.0 | Hugging Face (build antigua, superada por 2.74bpw) |
| i1-IQ4_XS (formato GGUF) | 31B | No disponible | 0,475880 | No disponible | No disponible |

La build de 2.88 bpw presenta mejor KLD global que las otras dos builds EXL3 (0,525276 frente a 0,591784 y 0,598519) y mejor acuerdo Top-1 (78,94 %), pero sacrifica contexto (40k frente a 57k de 2.74 bpw) y es descrita por el autor como una build antigua con bloqueos de atención global sobreasignados. El formato i1-IQ4_XS obtiene el mejor KLD global (0,475880) y un acuerdo Top-1 similar (78,93 %), pero no se dispone de datos de contexto, licencia ni disponibilidad en la información proporcionada.

## Limitaciones y advertencias

- La model card del propio autor desaconseja esta build de 2.88 bpw frente a la de 2.74 bpw, que ofrece mejor equilibrio entre calidad y contexto (57k frente a 40k tokens en configuración estándar).
- Contenido no apto para todos los públicos: el modelo está etiquetado como "nsfw" y "not-for-all-audiences", con orientación a roleplay sin censura y comportamiento "unaligned". No es adecuado para despliegues de cara al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad factual; el audit de roleplay y matemáticas no reporta puntuaciones numéricas concretas.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un fine-tune de Gemma 4, cuyos términos de uso pueden imponer condiciones adicionales no detalladas en la información proporcionada.
- Dependencia de ExLlamaV3: el formato EXL3 no es portable a otros motores de inferencia (vLLM, llama.cpp, Ollama), lo que limita las opciones de despliegue.
- Configuración delicada en 16 GB: requiere ajustes específicos (max_batch_size: 1, cache_mode 6,4, chunk_size 2048) para cargar; con los valores por defecto de TabbyAPI el modelo no carga en tarjetas de 16 GB.
- El rendimiento en contexto largo depende de cache_mode y de la reserva de VRAM del sistema operativo; en Windows con navegador abierto el contexto máximo cae de 54.272 a 40.960 tokens.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face (build 2.88bpw): https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Build 2.74bpw (recomendada por el autor): https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/main?not-for-all-audiences=true
- Build 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw?not-for-all-audiences=true
- Árbol de la build 2.88bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.88bpw?not-for-all-audiences=true
- Referencia a la atribución de sensibilidad de Gemma 4 base (noise_attrib.json de Dino0040): no disponible como enlace directo en la información proporcionada
