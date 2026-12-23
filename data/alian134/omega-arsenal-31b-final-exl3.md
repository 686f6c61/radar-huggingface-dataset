# Alian134/Omega-Arsenal-31B-Final-EXL3

## Resumen

Omega-Arsenal-31B-Final-EXL3 es una cuantización en formato EXL3 (ExLlamaV3) del modelo ReadyArt/Omega-Arsenal-31B-Final, un fine-tune de Gemma 4 orientado a roleplay, escritura creativa y razonamiento, publicado por el usuario Alian134. El objetivo de esta versión es hacer viable el modelo en GPUs de 16 GB de VRAM mediante cuantizaciones de baja precisión (2,70, 2,74 y 2,88 bits por peso) que mantienen el codificador de visión en 6,00 bpw y las embeddings de entrada en BF16 sin pérdida.

El modelo base emplea una arquitectura híbrida de atención con ventana deslizante y atención global en proporción 5:1 (50 capas locales de 1.024 tokens y 10 capas globales), lo que permite ventanas de contexto efectivas que, según el autor, alcanzan entre 57.000 y 73.000 tokens en tarjetas de 16 GB con la configuración recomendada. La cuantización incorpora perfilado de sensibilidad específico del fine-tune y protección selectiva de capas de atención global para conservar capacidad de razonamiento y prosa creativa.

Es relevante porque demuestra una receta de cuantización extremadamente agresiva (2,74 bpw) con auditorías de KLD y de visión publicadas, algo poco habitual en cuantizaciones comunitarias, y porque habilita el despliegue de un modelo de 31B con visión en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención local con ventana deslizante + atención global, proporción 5:1), basado en Gemma 4 |
| Parametros totales | 31B (modelo base); 7.376.875.756 parámetros en los pesos del repositorio cuantizado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 58.368–74.752 tokens según cuantización y configuración en 16 GB (ver tabla del autor); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 a 2,70 bpw, 2,74 bpw y 2,88 bpw; torre de visión a 6,00 bpw (VB6); cabeza de salida a 8 bits; embeddings de entrada en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 31B con un diseño de atención híbrido: 50 capas de atención local con ventana deslizante de 1.024 tokens y 10 capas de atención global (capas 5, 11, 17, 23, 29, 35, 41, 47, 53 y 59) que gestionan la memoria de largo alcance. La cuantización EXL3 se construyó con una mezcla de calibración de 240 secuencias de 12.288 tokens (2,95 millones de tokens) que combina roleplay multiturno, ficción creativa, fichas de personaje, lore enciclopédico, diálogo y preguntas de instrucción y lógica.

La receta de cuantización incluye perfilado de sensibilidad específico del fine-tune (combinando atribución de ruido del Gemma 4 base con sondeo de error de cuantización sobre Omega-Arsenal-31B-Final), escalado automático por canal de salida con selección de escalas de 8 o 16 bits según el error, y protección selectiva de capas de atención global y tempranas. Las capas de ventana deslizante poco sensibles pueden bajar hasta 1,50 bpw. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, dataset, RLHF/DPO).

## Capacidades

- Generación de texto y escritura creativa orientada a roleplay y narrativa.
- Razonamiento de múltiples pasos y matemáticas (auditado con aritmética multietapa y pistas encadenadas).
- Capacidad de visión mediante torre SigLIP (Gemma4VisionModel) cuantizada a 6,00 bpw.
- Modo de razonamiento activable mediante etiquetas think (parámetro `enable_thinking: true` en las auditorías del autor).
- Seguimiento de instrucciones con restricciones de formato negativo y bloqueos de persona.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes: no disponible de forma explícita.

## Casos de uso

- Roleplay y chat de personaje en local: el modelo está ajustado específicamente para conversaciones multiturno con fichas de personaje, y la ventana de contexto de 57.000–70.000 tokens en 16 GB permite mantener historiales largos y lore extenso sin truncar.
- Escritura creativa y narrativa larga: la protección selectiva de capas MLP de prosa creativa durante la cuantización busca preservar la calidad literaria, adecuada para generar ficción por capítulos con continuidad de personajes.
- Asistente con visión en hardware de consumo: la torre de visión a 6,00 bpw con ~34.000 tokens de contexto visual permite describir imágenes, extraer texto de capturas y responder preguntas sobre documentos escaneados en una GPU de 16 GB.
- Razonamiento matemático y lógico asistido: las auditorías de matemáticas y lógica (KLD de 0,58–0,74 según versión) indican que el modelo retiene capacidad para aritmética multietapa, útil en tutores o verificadores de cálculos.
- Evaluación comparativa de cuantizaciones: las métricas de KLD y acuerdo top-1 publicadas convierten este repositorio en referencia para investigadores que estudian el impacto de EXL3 a bitrates extremos frente a IQ4_XS.
- Despliegue en estaciones de trabajo con tabbyAPI: las instrucciones específicas (max_batch_size 1, chunk_size 2048, cache_mode 6,4, vision_offload false) permiten montar un servidor local de inferencia en una RTX 4090 o similar con contexto de decenas de miles de tokens.
- Generación de diálogo con restricciones de formato: útil en prototipos de agentes conversacionales que exigen respuestas con formato estricto y bloqueos de persona.

## Benchmarks y rendimiento

Datos publicados por el autor (KLD sobre 16 secuencias no vistas de 8.192 tokens, 131.056 tokens en total, vocabulario completo de 262.144 en float32 frente a log-probabilidades BF16):

| Cuantizacion | KLD global (16 filas) | Acuerdo top-1 | Roleplay (fila 1) | Instruccion (fila 10) | Matematicas / logica (fila 14) |
|---|---|---|---|---|---|
| 2.74bpw | 0.591784 | 77.37% | 0.578722 | 0.896300 | 0.714237 |
| 2.88bpw | 0.525276 | 78.94% | 0.497416 | 0.818724 | 0.581806 |
| 2.70bpw | 0.598519 | 76.82% | 0.564447 | 0.918146 | 0.743610 |
| i1-IQ4_XS | 0.475880 | 78.93% | 0.493473 | 0.651682 | 0.464633 |

Calidad de la torre de visión (frente al BF16 sin cuantizar, sobre embeddings SigLIP):

| Bitrate de vision | Similitud coseno | RMSE | SQNR (dB) | Contexto de vision en 16 GB | Notas |
|---|---|---|---|---|---|
| VB4 (4.02 bpw) | 0.952367 | 0.438280 | 10.23 dB | 39.936 (39k) | Deriva notable en detalles pequeños o de bajo contraste |
| VB6 (6.00 bpw, elegido) | 0.996350 | 0.121885 | 21.34 dB | 34.816 (34k) | +11,1 dB mejor que VB4 con +5k de contexto frente a VB8 |
| VB8 (8.00 bpw) | 0.999677 | 0.037616 | 31.55 dB | 29.696 (29k) | Salida visual casi idéntica a VB6 con 5k menos de contexto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos en GPU: 12,1 GB (2,70 bpw), 12,3 GB (2,74 bpw) y 12,8 GB (2,88 bpw), más ~490 MB del codificador de visión a 6,00 bpw.
- GPU objetivo: tarjetas de 16 GB de VRAM (el autor menciona explícitamente Windows con 16 GB); no se documentan pruebas en A100, H100 ni RTX 4090, aunque por tamaño debería caber en cualquier GPU con 16 GB o más.
- Cabe en GPU de consumo: sí, en modelos de 16 GB como RTX 4080, RTX 4090, RTX 5080 o equivalentes, con margen para ~1 GB de sistema en escritorio estándar.
- Despliegue: exclusivamente ExLlamaV3 / tabbyAPI (formato EXL3); no hay versiones GGUF ni compatibilidad con llama.cpp, Ollama, vLLM o TGI documentadas.
- Límites de contexto recomendados por el autor (cache_mode 6,4, chunk_size 2048, vision activada, vision_offload false):

| Modo | Escritorio estandar | Techo maximo 16 GB |
|---|---|---|
| 2.74bpw (6,4) | 58.368 (57k) | 70.656 (69k) |
| 2.70bpw (6,4) | 62.464 (61k) | 74.752 (73k) |
| 2.88bpw (6,4) | 40.960 (40k) | 54.272 (53k) |
| 2.88bpw (6,6) | 32.768 (32k) | 46.080 (45k) |

- Ajustes clave: `max_batch_size: 1` (evita bloquear la carga en 16 GB), `chunk_size: 2048`, `vision_offload: false`, `cache_mode: 6,4`, y opcionalmente `EXL3_QC_STAGING=0` para recuperar ~3.000–4.000 tokens a costa de un prefill ~30% más lento.
- Latencia y throughput: no disponible (solo se menciona el impacto relativo de `EXL3_QC_STAGING=0` en el prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-EXL3 (2.74bpw) | 31B (7,38B en pesos cuantizados) | Hasta ~57k–69k en 16 GB | KLD 0,5918, top-1 77,37% | Apache 2.0 | Hugging Face, formato EXL3 |
| Omega-Arsenal-31B-Final-EXL3 (2.88bpw) | 31B | Hasta ~40k–53k en 16 GB | KLD 0,5253, top-1 78,94% | Apache 2.0 | Hugging Face, formato EXL3 |
| Omega-Arsenal-31B-Final IQ4_XS | 31B | no disponible | KLD 0,4759, top-1 78,93% | Apache 2.0 (heredada del base) | Hugging Face, formato GGUF (referencia del autor) |
| ReadyArt/Omega-Arsenal-31B-Final (BF16) | 31B | Contexto nativo de Gemma 4 | Sin cuantizar (referencia) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de 31B comparables en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y no apto para todo público: el modelo está etiquetado como `not-for-all-audiences` y ajustado para roleplay sin alineamiento (`unaligned`), por lo que puede generar contenido sensible sin filtros.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; el ajuste de roleplay y el modo de razonamiento no garantizan exactitud factual.
- Pérdida de precisión por cuantización agresiva: los KLD de 0,48–0,60 son elevados frente a cuantizaciones de 4 bits (IQ4_XS obtiene 0,4759), lo que implica degradación medible en instrucciones, matemáticas y prosa.
- Idiomas soportados no documentados: no hay garantía de calidad multilingüe más allá de lo heredado del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base está marcado como `unaligned` y con contenido NSFW, lo que puede requerir revisión legal y de políticas en entornos productivos.
- Dependencia de ExLlamaV3: sin soporte en llama.cpp, Ollama, vLLM o TGI, lo que limita las opciones de despliegue y obliga a usar tabbyAPI o la librería ExLlamaV3.
- Configuración sensible en 16 GB: `max_batch_size` por defecto (4) impide cargar el modelo; el contexto máximo depende críticamente de `cache_mode`, `chunk_size` y del uso de VRAM del sistema operativo.
- Modo de razonamiento: las auditorías se ejecutaron con etiquetas think activadas; el comportamiento sin ese modo no está documentado.
- Fecha de creación del repositorio (2026-12-07) y autor comunitario con 168 descargas y 0 likes: sin validación independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Rama 2.74bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/main?not-for-all-audiences=true
- Rama 2.88bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.88bpw?not-for-all-audiences=true
- Rama 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw?not-for-all-audiences=true
