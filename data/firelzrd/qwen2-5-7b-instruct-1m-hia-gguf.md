# firelzrd/Qwen2.5-7B-Instruct-1M-HIA-GGUF

## Resumen

Qwen2.5-7B-Instruct-1M-HIA-GGUF es una cuantización GGUF publicada por el usuario firelzrd del modelo Qwen2.5-7B-Instruct-1M de Alibaba Qwen, preparada específicamente para usarse con HIA (Hierarchical Indexed Attention), un mecanismo de atención dispersa (sparse attention) sin entrenamiento que acelera la generación en contextos largos dentro de llama.cpp sobre CUDA. El modelo base es un transformer denso de 7.615.616.512 parámetros con una ventana de contexto declarada de hasta 1 millón de tokens, orientado a generación de texto y conversación en inglés.

La relevancia de esta ficha radica en que los pesos no están modificados: HIA vive en el motor de inferencia (el fork hiattn de llama.cpp), no en el modelo, de modo que el mismo archivo GGUF funciona con atención completa en un llama.cpp estándar. El autor reporta mejoras de throughput notables frente a atención completa a partir de 131k tokens, llegando a 47 tokens/s a 993k tokens en una RTX 3090, donde la atención completa no cabe o cae a 3,6 tokens/s con dos GPU.

Se trata de una publicación de nicho (163 descargas, 0 likes en el momento de la consulta) pensada para desarrolladores que necesitan procesar documentos muy largos en hardware consumer con llama.cpp, no para uso generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), con atención completa estándar; HIA es una atención dispersa aplicada en el motor, no en los pesos |
| Parámetros totales | 7.615.616.512 (7,6B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens en el modelo base (1M); el ejemplo de la model card usa `-c 262144`; el autor reporta degradación severa cerca de 1M sin Dual Chunk Attention |
| Tipos de cuantización | IQ4_NL (GGUF); la model card menciona `-ctk q8_0 -ctv q8_0` para la caché KV |
| Idiomas soportados | Inglés (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct-1M, un transformer decoder-only denso de 7,6B parámetros de la familia Qwen2.5 de Alibaba, ajustado con instrucciones y extendido a una ventana de contexto de 1M tokens. La model card de esta publicación no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo base Qwen/Qwen2.5-7B-Instruct-1M, no incluida en la información proporcionada.

La innovación destacable de esta publicación no está en el entrenamiento sino en la inferencia: HIA (Hierarchical Indexed Attention) es una atención dispersa *training-free* implementada en el fork hiattn de llama.cpp. Según la model card, HIA requiere `-np 1` (un solo texto en la caché) y se configura mediante variables de entorno como `HIATTN=1`, `HIATTN_PP=1`, `HIATTN_REST=2`, `HIATTN_PLANES=1`, `HIATTN_READ_GROUPS=6144,1216,512,512`, `HIATTN_ALIKE=6` y `HIATTN_SUBS=32`. El archivo `Qwen2.5-7B-Instruct-1M-IQ4_NL.gguf` es una copia exacta del publicado por bartowski (revisión `381ac20`), por lo que la cuantización no es propia del autor.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento y matemáticas (capacidades heredadas de Qwen2.5-7B-Instruct-1M; no se detallan en la model card).
- Generación de código (heredada del modelo base; no se detalla).
- Procesamiento de contextos muy largos: la model card demuestra recuperación de códigos ocultos en ventanas de 256k tokens (119/120 con HIA frente a 120/120 con atención completa).
- Atención dispersa acelerada en CUDA mediante HIA en llama.cpp, con caché KV cuantizada a q8_0.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite servirlo vía `llama-server`.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Análisis de repositorios de código extensos: con 256k–512k tokens de contexto y HIA, el modelo puede ingerir múltiples archivos y responder preguntas cruzadas sobre ellos en una RTX 3090, donde la atención completa requeriría dos GPU o se ralentiza hasta 7,2 tokens/s.
- Procesamiento de expedientes legales o contractuales largos: la ventana de 1M tokens permite cargar contratos completos y hacer preguntas de recuperación; el autor valida 119/120 aciertos a 256k, suficiente para tareas de extracción.
- Resumen y QA sobre libros o informes técnicos de cientos de miles de tokens en hardware consumer, aprovechando que HIA mantiene 47–73 tokens/s entre 262k y 993k tokens.
- Servidor de inferencia local con `llama-server` para un único usuario o flujo secuencial (`-np 1` obligatorio), adecuado para pipelines batch de documentos largos.
- Evaluación comparativa de mecanismos de atención dispersa: investigadores pueden reproducir los experimentos de la model card (recuperación de códigos ocultos a distintas longitudes) con el fork hiattn.
- Prototipado de asistentes conversacionales con memoria de contexto muy extendida en inglés, siempre que el caso no requiera paralelismo de peticiones (HIA no lo soporta con `-np 1`).
- Investigación sobre cuantización IQ4_NL aplicada a modelos de contexto largo, comparando la copia de bartowski con otras cuantizaciones.

## Benchmarks y rendimiento

La model card publica throughput de generación (tokens/s) en RTX 3090, medido una vez por configuración:

| Contexto | Atención completa, q8_0 | Atención completa, f16 | HIA (1 GPU, q8_0) |
|---|---|---|---|
| 131k | 26,3 | 67,6 | 78,9 |
| 262k | 13,4 | 42,9 | 73,0 |
| 512k | 7,2 (2 GPU) | 25,4 (2 GPU) | 66,0 |
| 993k | 3,6 (2 GPU) | no cabe | 47,0 |

Resultados de recuperación (hidden codes): a 256k tokens, HIA encuentra 119 de 120 códigos y la atención completa 120 de 120; a ~1M tokens ambos obtienen 0/40, y el autor atribuye el fallo a que el modelo necesita Dual Chunk Attention a esa longitud, ausente en llama.cpp.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF pesa 4,4 GB; con cuantización IQ4_NL de 7,6B parámetros los pesos ocupan aproximadamente 4,2–4,5 GB, a lo que se suma la caché KV cuantizada a q8_0 (el coste crece con la longitud de contexto; a 262k tokens es sustancial y no se especifica cifra exacta).
- GPU recomendadas: RTX 3090 (todas las mediciones de la model card son en RTX 3090); a 993k tokens HIA cabe en una sola GPU, mientras que la atención completa necesita dos o no cabe en f16.
- Cabe en GPU consumer: sí, en RTX 3090 y previsiblemente en tarjetas con ≥12–16 GB para contextos moderados; para 512k–993k se recomienda ≥24 GB.
- Opciones de despliegue: exclusivamente llama.cpp con el fork hiattn (compilado desde github.com/firelzrd/hiattn) para aprovechar HIA; en un llama.cpp estándar funciona con atención completa. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: según la tabla anterior, 78,9 tokens/s a 131k, 73,0 a 262k, 66,0 a 512k y 47,0 a 993k con HIA en una RTX 3090.
- Restricción operativa: `-np 1` obligatorio (un solo texto en la caché); no hay paralelismo de peticiones con HIA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-1M-HIA-GGUF (esta ficha) | 7,6B denso | Hasta 1M (útil ~256k; falla a ~1M sin DCA) | 78,9 tok/s a 131k, 47,0 a 993k con HIA en RTX 3090 | Apache 2.0 | GGUF en HF, requiere fork hiattn para HIA |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6B denso | 1M | No disponible en la información | Apache 2.0 | Pesos originales en HF |
| bartowski/Qwen2.5-7B-Instruct-1M-GGUF | 7,6B denso | 1M | No disponible en la información | Apache 2.0 | GGUF estándar en HF (fuente de la cuantización IQ4_NL) |
| Qwen2.5-7B-Instruct (sin extensión 1M) | 7,6B denso | 128k (según familia Qwen2.5) | No disponible en la información | Apache 2.0 | HF y múltiples cuantizaciones GGUF |

La diferencia clave frente a las alternativas es el motor: esta publicación no mejora el modelo, sino que lo empaqueta para HIA, con ganancias de throughput de 2,5× a 13× frente a atención completa q8_0 en contextos de 262k–993k según la tabla del autor.

## Limitaciones y advertencias

- A ~1M tokens la recuperación cae a 0/40 tanto con HIA como con atención completa; el modelo necesita Dual Chunk Attention, que llama.cpp no implementa, por lo que el contexto útil real es de unos 256k tokens.
- HIA exige `-np 1`: no admite procesamiento paralelo de varias peticiones en la caché, lo que limita su uso en servidores multi-cliente.
- Depende de un fork no oficial de llama.cpp (hiattn); sin él, el modelo funciona pero pierde toda la ventaja de rendimiento y vuelve a la atención completa.
- Los benchmarks se midieron una sola vez por configuración en RTX 3090, sin intervalos de confianza ni repeticiones.
- Idioma declarado únicamente inglés en los metadatos del Hub; el rendimiento en castellano no está documentado.
- Riesgo de alucinación propio de un modelo de 7,6B cuantizado a 4 bits; la cuantización IQ4_NL puede degradar tareas de precisión (matemáticas, código) respecto al modelo en f16.
- Licencia Apache 2.0 permite uso comercial, pero la cuantización procede de bartowski y el mecanismo HIA del fork hiattn; conviene revisar las condiciones de ambos repositorios antes de producción.
- Publicación con muy poca tracción (163 descargas, 0 likes) y sin validación comunitaria; el soporte y mantenimiento del fork no están garantizados.
- El ejemplo de la model card usa `-c 262144` con caché KV q8_0, que consume VRAM considerable; no se documenta el consumo exacto.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Qwen2.5-7B-Instruct-1M-HIA-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Cuantización original (bartowski): https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-1M-GGUF
- Código hiattn: https://github.com/firelzrd/hiattn
- Documentación HIA: https://github.com/firelzrd/hiattn/blob/hia/docs/hiattn.md
- Paper (inglés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_en.pdf
- Paper (japonés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_ja.pdf
