# kataguru/gemma-4-e4b-it-QuantWise-v5-MLX

## Resumen

`kataguru/gemma-4-e4b-it-QuantWise-v5-MLX` es una cuantización de precisión mixta del modelo `google/gemma-4-e4b-it`, publicada por el usuario `kataguru` en formato MLX para su ejecución en Apple Silicon (mlx-lm, LM Studio). La receta aplicada, denominada "QuantWise 5.0", combina un backbone en 6 bits con capas MLP en 4 bits y un esquema de escalado llamado "Locked Crest Q8_0 v2", que sustituye la cuantización RTN estándar por un escalado ponderado con la matriz hessiana en atención, expertos compartidos, embeddings y `lm_head`, sin añadir bytes extra y manteniendo compatibilidad con llama.cpp y LM Studio.

El paquete ocupa 5.442 GiB repartidos en dos shards, con 492 tensores cuantizados (219 a 6 bits y 273 a 4 bits) y 1.638 tensores mantenidos en BF16 (torre de visión, normalizaciones y capas PLE). Según el autor, esta configuración reduce el error cuadrático medio de cuantización un 8,48 % frente a la línea base RTN de mlx-lm. Es relevante ahora porque permite desplegar el modelo base, con sus capacidades de visión, razonamiento y tool calling intactas, en equipos Apple de 8 a 16 GB de memoria unificada.

La ficha se elabora a partir de la información pública de la model card; el recuento de parámetros del modelo base y de la cuantización no está verificado y no se aporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas PLE (según model card; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 128K tokens (según tabla de "Avail KV" del autor) |
| Tipos de cuantizacion | Mixta: backbone en 6 bits (`Locked Crest Q8_0 v2`), MLP/expertos en 4 bits; 492 tensores cuantizados (219 a 6-bit, 273 a 4-bit) y 1.638 en BF16; tiers alternativos Good (~5,65 bpw), Medium (~4,45 bpw) y Small (~3,25 bpw) |
| Idiomas soportados | no disponible (heredados del modelo base `google/gemma-4-e4b-it`) |
| Licencia | gemma |
| Formato de pesos | safetensors en formato MLX; 2 shards, 5.442 GiB |

## Arquitectura y entrenamiento

Esta publicación es una cuantización del modelo base `google/gemma-4-e4b-it`, no un modelo entrenado desde cero. El autor indica que el backbone es un transformer denso con capas PLE ("Pure Dense + PLE"), con torre de visión (mmproj-BF16 y mmproj-Q8_0 v2) y una política de "0 % pruning": no se elimina ningún experto ni neurona, por lo que se conservan intactos los dominios del modelo base (código, razonamiento, texto multilingüe, seguimiento de instrucciones y tool calling).

La innovación técnica es la receta de cuantización QuantWise 5.0 con "Locked Crest Q8_0 v2": escalado ponderado con la matriz hessiana ("crest-factor scaling") en atención, expertos compartidos, embeddings y `lm_head`, sustituyendo la cuantización RTN ciega de llama.cpp sin añadir bytes y manteniendo compatibilidad con llama.cpp, LM Studio y Basalt. Según la model card, la cuantización reduce el MSE un 8,48 % frente a la línea base RTN de mlx-lm, con 1.638 tensores mantenidos en BF16 (visión, normas y PLE). No se indica si hubo RLHF, DPO ni datos adicionales de entrenamiento; el autor afirma que no se edita la alineación del modelo base. La publicación cita el artículo del propio autor: "QuantWise 5.0 — BF16, Q8_0, and KLD Are Broken — Fixing All Three in Stock llama.cpp" (DOI: 10.5281/zenodo.25823124).

## Capacidades

- Generación de texto, razonamiento, codificación, instrucción y tool calling, heredados del modelo base `google/gemma-4-e4b-it` según la model card.
- Capacidades de visión: la torre de visión se conserva en BF16 (mmproj-BF16 y mmproj-Q8_0 v2).
- Multilingüe: soportado según la descripción del modelo base; no se detallan idiomas concretos.
- Capas PLE en Q8_0 v2 / IQ4_NL, presentes según la model card.
- No se mencionan capacidades de audio, ni modo de razonamiento extendido, ni etiquetas think.

## Casos de uso

- **Asistente local en Apple Silicon**: con 5.442 GiB de pesos, el modelo cabe en un MacBook Air/Mac Mini/Pro de 8–16 GB de memoria unificada, permitiendo ejecutar un modelo instructivo con visión y tool calling sin GPU dedicada.
- **Procesamiento de documentos con OCR/visión en el dispositivo**: la torre de visión sin cuantizar (BF16) permite extraer información de imágenes en flujos de ofimática local sin enviar datos a la nube.
- **Copiloto de código en IDE local**: las capas de atención y `lm_head` de 6 bits preservan más fidelidad que una cuantización 4-bit uniforme, lo que reduce la degradación en tareas de generación de código.
- **Agentes multi-paso con contexto largo**: la ventana declarada de hasta 128K tokens (con KV cache en Q8_0) permite encadenar razonamiento con documentos largos, siempre que la memoria disponible lo permita según la tabla de "Avail KV".
- **Automatización con function calling**: integración en pipelines de automatización mediante tool calling heredado del modelo base, en entornos donde la cuantización 6-bit del backbone mejora la fidelidad frente a cuantizaciones 4-bit.
- **Prototipado e investigación sobre cuantización**: la publicación sirve como referencia para evaluar la receta QuantWise 5.0 frente a RTN de mlx-lm, con métricas de ΔMSE publicadas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| QuantWise 5.0 MLX (backbone 6-bit / MLP 4-bit, 5.442 GiB, 2 shards) | ΔMSE −8,48 % frente a la línea base RTN de mlx-lm (492 tensores cuantizados: 219 a 6-bit + 273 a 4-bit; 1.638 tensores en BF16: visión, normas y PLE) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la diferencia de MSE de cuantización frente a la línea base RTN de mlx-lm.

## Requisitos de hardware

- **VRAM/memoria estimada**: pesos de 5.442 GiB en 2 shards; el autor indica que cabe en memoria unificada de Mac de 8 GB y 16 GB. No se verifican cifras de GPU CUDA más allá de la tabla de "Avail KV" del autor, que asume un buffer de runtime CUDA de 1,4 GiB.
- **GPU recomendadas expressadas por el autor**: tabla de memoria disponible para KV cache por tier (16, 24, 32, 48, 64 y 96 GB de VRAM), con hasta 128K de contexto en todos los niveles según la model card.
- **Consumer GPU**: apto para Apple Silicon (mlx-lm, LM Studio); también compatible con llama.cpp según el autor. No se indica compatibilidad con RTX 4090 u otras GPU NVIDIA concretas.
- **Opciones de despliegue**: mlx-lm, LM Studio y llama.cpp (compatibilidad declarada); Basalt también mencionado por el autor.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kataguru/gemma-4-e4b-it-QuantWise-v5-MLX` | no disponible | hasta 128K | ΔMSE −8,48 % vs RTN (mlx-lm) | gemma | Hugging Face (0 descargas, 0 likes) |
| `google/gemma-4-e4b-it` (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Cuantizaciones estándar RTN de mlx-lm del modelo base | no disponible | no disponible | línea base de la comparación del autor | gemma | Hugging Face |

No se dispone de datos de rendimiento estándar ni de parámetros verificados para realizar una comparativa cuantitativa fiable con modelos similares.

## Limitaciones y advertencias

- **Datos no verificados**: la model card indica explícitamente que el recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- **Cuantización no oficial**: es una cuantización comunitaria (autor `kataguru`), no publicada por Google; la precisión y el comportamiento pueden diferir del modelo base.
- **Sesgos y alucinaciones**: no hay información específica sobre sesgos ni tasas de alucinación de esta cuantización; se heredan los del modelo base, pero no se documentan.
- **Idiomas**: no se detalla lista de idiomas; las capacidades multilingües del base no están verificadas para esta cuantización.
- **Licencia**: la licencia `gemma` impone términos de uso de Gemma; es necesario revisar sus restricciones para uso comercial antes de producción.
- **Restricciones de distribución**: la política de artefactos del autor indica que solo se distribuyen cuantizaciones ≤ Q6_K (≤ 6-bit), sin pesos BF16/Q8_0 completos.
- **Contexto y memoria**: las cifras de 128K de contexto dependen de la disponibilidad de KV cache según la tabla del autor; en configuraciones de 8 GB de memoria unificada el contexto útil puede ser muy limitado.
- **Despliegue**: formato MLX orientado a Apple Silicon; el uso en GPU NVIDIA depende de la compatibilidad declarada con llama.cpp, no verificada en la información disponible.
- **Madurez**: publicación recién creada con 0 descargas y 0 likes; no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kataguru/gemma-4-e4b-it-QuantWise-v5-MLX
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Artículo citado (DOI): https://doi.org/10.5281/zenodo.25823124
