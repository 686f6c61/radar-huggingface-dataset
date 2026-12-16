# mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-bf16

## Resumen

`mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-bf16` es una conversión no oficial a formato MLX del modelo `BILGEM-AI/Bilge-9B-base`, un modelo de lenguaje base de 9.000 millones de parámetros desarrollado por TÜBİTAK BİLGEM (Turquía) y orientado principalmente al turco. La conversión, realizada por un autor independiente en calidad de comunidad, cuantiza las proyecciones del transformer a 4 bits con grupos afines de 64 pesos (escala y sesgo en bfloat16), mantiene los embeddings en 4 bits y deja la cabeza de salida en bfloat16. El resultado ocupa 5,93 GB de pesos en Apple Silicon.

El modelo es un modelo de *completado de texto* (pretrained base), sin plantilla de chat, lo que condiciona su uso: no está pensado para instrucciones conversacionales directas sin ajuste posterior. Su relevancia radica en ofrecer una vía de despliegue local eficiente en hardware Apple (MLX) para un modelo de 9B con contexto y vocabulario optimizados para turco, un idioma con menor cobertura en modelos abiertos habituales. La conversión preserva el tokenizador y la configuración de generación originales byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repo); pesos en MLX |
| Parametros totales | 9B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits en proyecciones (grupos afines de 64 pesos, escala/sesgo bf16), embeddings 4 bits, cabeza de salida bf16, normalizacion bf16 |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | `bilge-community-1.0` (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX), 5,93 GB en disco |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer de la familia Qwen3, segun las etiquetas del repositorio, con `rope_theta` de 1.000.000 copiado al nivel superior de `config.json` para compatibilidad con mlx-lm 0.31.1. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; esa información no está en la documentación proporcionada.

La innovación técnica destacable de esta ficha es la propia conversión a MLX: cuantización selectiva de precisión por capas, decidida tras comparar configuraciones sobre los mismos textos. Mantener la cabeza de salida en bf16 añade 848 MB pero reduce la perplejidad un 22,11 % respecto a la cuantización uniforme de 4 bits (de 27,448 a 21,38). El autor documenta que la revisión fuente utilizada fue `80a1afcddd45b33cebad7924d3233316d33dde88` y que `eos_token_id` se almacenó como `[1]` en lugar de `1`.

## Capacidades

- Generación de texto y completado de secuencias en turco e inglés.
- Modelo base sin plantilla de chat: no incorpora alineación conversacional ni modo instrucción.
- Razonamiento y conocimiento general heredados del modelo base (evaluados indirectamente mediante perplejidad, QA extractiva y clasificación de noticias).
- Capacidad multilingüe limitada a turco e inglés segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Completado de texto en turco para aplicaciones editoriales: el modelo puede continuar titulares, párrafos o resúmenes en turco con buena fluidez, aprovechando que el tokenizador y el entrenamiento están optimizados para ese idioma.
- Clasificación de noticias por categoría: la evaluación del autor sobre `trmteb/news-cat` alcanza 90,75 % de precisión con 5 demostraciones, lo que lo hace viable para etiquetado de contenidos en pipelines de medios.
- Respuesta extractiva sobre documentos: con 3 demostraciones obtiene 52,24 de exact match y 73,87 de F1 en `mteb/TurHistQuadRetrieval`, útil para sistemas de búsqueda y extracción de respuestas en corpus turcos.
- Punto de partida para ajuste fino (fine-tuning) en tareas turcas: al ser un modelo base, sirve como inicialización para SFT o LoRA en dominios como atención al cliente o documentación técnica.
- Despliegue local en Mac para prototipado: con mlx-lm 0.31.1 se ejecuta en Apple Silicon con 6,54 GB de asignación máxima, adecuado para desarrollo sin GPU dedicada.
- Generación aumentada por recuperación (RAG) en turco: el modelo puede integrarse como generador en pipelines RAG donde el contexto se inyecta en el prompt, aunque sin plantilla de chat requiere formateo manual.
- Evaluación comparativa de cuantizaciones: el repositorio incluye scripts y métricas reproducibles que permiten usar este modelo como referencia en estudios de precisión de cuantización en MLX.

## Benchmarks y rendimiento

Evaluación en turco realizada por el autor en un Apple M3 Max con 128 GB de memoria unificada, MLX 0.31.1 y mlx-lm 0.31.1, comparando con la misma conversión en bf16:

| Metrica | Este modelo | bf16 | Cambio [IC 95%] |
|---|---:|---:|---:|
| Perplejidad (menor es mejor) | 21,38 | 20,79 | +2,82 % [2,49; 3,15] |
| QA exact match | 52,24 | 53,24 | -1,00 [-3,07; 0,99] |
| QA word F1 | 73,87 | 75,36 | -1,49 [-2,98; 0,02] |
| Precision en noticias | 90,75 | 89,00 | +1,75 [0,50; 3,25] |

Datos adicionales aportados por el autor:

- KL media frente a bf16: 0,09444 nats por posición; coincidencia del token más probable en el 83,81 % de las posiciones.
- La cuantización uniforme de 4 bits usó 5,08 GB y obtuvo perplejidad 27,448; mantener la cabeza en bf16 añadió 848 MB con un cambio emparejado de -22,11 % [-22,65; -21,58] %.
- Muestra adicional de 220 documentos (60.866 posiciones): perplejidad 20,619 frente a 26,268 de la cuantización uniforme, cambio relativo de -21,50 % [-22,04; -20,98] %.
- Frente a los mismos pesos en fp32, coincidencia de token en el 78,99 % de posiciones; en el 30,08 % hubo empate en primera posición; KL media de 0,06359 nats por posición.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 5,93 GB de pesos; asignación máxima MLX de 6,54 GB durante la inferencia medida.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor midió en un M3 Max de 128 GB. No hay datos para A100, H100 ni RTX 4090 en la información proporcionada.
- Cabe en GPU de consumo: si, en equipos Apple con al menos 8-16 GB de memoria unificada (no confirmado por el autor).
- Despliegue: mlx-lm 0.31.1 (librería `mlx`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: con prompt de 402 tokens y 256 tokens greedy, mediana de 16,7 tokens/s (rango 6,8-48,6) y procesamiento de prompt de 409,8 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bilge-9B-base (MLX 4bit, este) | 9B | no disponible | bilge-community-1.0 | Hugging Face, formato MLX |
| BILGEM-AI/Bilge-9B-base (bf16) | 9B | no disponible | bilge-community-1.0 | Hugging Face, PyTorch |
| Cuantizacion uniforme 4-bit del mismo base | 9B | no disponible | bilge-community-1.0 | Conversión del autor (perplejidad 27,448) |

No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no responde a instrucciones conversacionales sin ajuste o formateo manual.
- Conversión no oficial: el autor indica explícitamente que no está aprobada, probada, certificada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM.
- La cuantización a 4 bits degrada la perplejidad un 2,82 % frente a bf16 y reduce el exact match de QA en 1 punto porcentual.
- Los benchmarks son exploratorios, con prompts y muestras distintos a los de la evaluación del editor; el solapamiento con datos de entrenamiento es desconocido.
- Cobertura lingüística limitada a turco e inglés; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinación propio de un modelo base sin alineación, especialmente en generación libre.
- Licencia `bilge-community-1.0`: es necesario revisar sus términos antes de uso comercial; la model card enlaza a `https://bilge.gov.tr/license`.
- En fp32 el 30,08 % de las posiciones presentan empates en primera posición, lo que indica sensibilidad a la precisión en la selección de token.
- Requiere mlx-lm 0.31.1 y hardware Apple Silicon; no hay soporte documentado para otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/mesutfelat/mesutfelat-Bilge-9B-base-MLX-4bit-head-bf16
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmark completo: https://huggingface.co/datasets/mesutfelat/mesutfelat-Bilge-9B-MLX-Benchmark
- Licencia Bilge: https://bilge.gov.tr/license
