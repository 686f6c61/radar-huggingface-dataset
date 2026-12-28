# CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW

## Resumen

UncensoredOpenModel-0.5b es un modelo de lenguaje causal de tipo Transformer decoder-only denso, entrenado desde cero por el usuario CastIronMind y publicado bajo el identificador CastIronMind/UncensoredOpenModel-0.5b. Cuenta con 485.013.120 parámetros, 21 capas, dimensión oculta de 1024, FFN de 6144 con activación SwiGLU, 16 cabezas de atención y 4 cabezas KV (GQA), con embeddings atados y vocabulario de 32.768 tokens en BPE a nivel de byte. El autor indica que fue entrenado con 50,4 mil millones de tokens en inglés y ruso, y que su contexto es de 1024 tokens.

La particularidad declarada del modelo es que fue "no censurado desde el primer token": el corpus de preentrenamiento incluye fanfiction, foros, imageboards, libros, código y wikis sin filtrado, y no se aplicó RLHF, DPO, constitución ni ajuste de seguridad en ninguna etapa. Se distribuye aquí como una colección de ficheros GGUF (de IQ2_XS a f16) preparados para llama.cpp, Ollama y LM Studio, orientados a despliegue en dispositivos de borde o entornos con muy pocos recursos. La variante base produce continuación de texto cruda, sin plantilla de chat ni seguimiento de instrucciones.

Es relevante ahora por dos motivos: por un lado, es un ejemplo de modelo de ~0,5B entrenado íntegramente desde cero con una colección de cuantizaciones y mediciones de perplejidad publicadas; por otro, su orientación explícita a contenido NSFW y su ausencia total de alineamiento tienen implicaciones legales y de producto que conviene evaluar antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only denso (RoPE θ=10000, RMSNorm ε=1e-6, QK-norm, SwiGLU, embeddings atados, sin bias) |
| Parametros totales | 485.013.120 (485M) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | GGUF: IQ2_XS, IQ2_M, Q2_K, IQ3_XS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés y ruso (más código y otro texto latino) |
| Licencia | Apache-2.0 (la model card menciona "MIT / Apache-2.0") |
| Formato de pesos | GGUF (librería llama.cpp); el repositorio base está en transformers |

Detalles arquitectónicos adicionales declarados: 21 capas, hidden size 1024, FFN 6144, 16 cabezas de atención, 4 cabezas KV, dimensión de cabeza 64, vocabulario de 32.768 con BPE a nivel de byte. Tamaño del repositorio: 5,1 GB.

## Arquitectura y entrenamiento

Modelo Transformer causal decoder-only denso, sin mezcla de expertos. Emplea atención con query-key normalization (QK-norm) y GQA con 16 cabezas de consulta y 4 de clave-valor (ratio 4:1), RoPE con theta 10000, normalización RMSNorm con epsilon 1e-6 y bloques FFN con SwiGLU de dimensión 6144. Los embeddings de entrada y salida están atados y no se usan sesgos. El vocabulario es de 32.768 tokens mediante BPE a nivel de byte.

Según la model card, el entrenamiento se realizó desde cero sobre 50,4 mil millones de tokens con corpus de texto crudo (fanfiction, foros, imageboards, libros, código y wikis), sin filtro de contenido ni clasificador de seguridad, y exclusivamente en fase de preentrenamiento: no hay RLHF, DPO, constitución ni modelado de prompts de seguridad. El autor califica el resultado como "no censurado desde el primer token" en lugar de un modelo "descensurado" a posteriori. No se detallan en la información disponible la composición exacta del dataset, el cronograma de entrenamiento ni el uso de decodificación especulativa o técnicas de inferencia similares.

Las cuantizaciones IQ se generaron con una matriz de importancia (imatrix) calculada mediante `llama-imatrix` sobre 24 historias de ponyfiction (100 fragmentos). La perplejidad se midió con `llama-perplexity` sobre un texto en prosa rusa de 13 KB (3 fragmentos de 1024 tokens), con el modelo f16 como referencia (PPL 17,032).

## Capacidades

- Continuación de texto en bruto (modelo base): completa prefijos y textos, sin plantilla de chat ni seguimiento de instrucciones.
- Generación en inglés y ruso, más código y texto latino de forma incidental.
- Escritura creativa y roleplay, incluido fanfiction de tema pony y contenido erótico/NSFW explícito por diseño del corpus.
- Modelado de registro conversacional y de foro, heredado de las fuentes de entrenamiento.
- Sin tool calling, sin function calling y sin soporte declarado de agentes o razonamiento multi-paso.
- Sin modo thinking, visión, audio ni capacidades multimodales.
- Sin ajuste de seguridad: no hay rechazos ni filtrado de contenido en el pipeline declarado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio.
- No se documentan capacidades de razonamiento matemático, código de nivel de ingeniería ni instrucciones de formato estructurado.

## Casos de uso

- Generación de fanfiction y narrativa de género: el modelo base puede continuar relatos de temática pony o romance erótico con el registro y la voz del corpus, sin rechazos ni filtros; su ventana de 1024 tokens impone escenas cortas y continuaciones encadenadas.
- Simulación de chats de rol en personaje: al haberse entrenado con foros y fanfiction, reproduce estilos de conversación de rol; conviene emparejarlo con el hermano instruct (`CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW`) para diálogo con instrucciones.
- Autocompletado offline en dispositivo de borde: con cuantizaciones Q4_K_M (286 MB) o Q8_0 (493 MB) cabe en móviles, Raspberry Pi y portátiles sin GPU; la ejecución con llama.cpp no requiere Python.
- Pruebas de laboratorio sobre alineamiento y seguridad: sirve como referencia controlada de un modelo sin RLHF ni filtrado para estudiar tasas de contenido nocivo, sesgos o derivas de estilo en condiciones reproducibles.
- Investigación sobre cuantización: la colección de 16 GGUF con perplejidades medidas permite estudiar la degradación de calidad por bits (de +0,2 % en Q8_0 a +77,8 % en IQ2_XS frente al f16) en un modelo pequeño.
- Entrenamiento y eval de experimentos sobre modelos pequeños: al ser un check de 485M con tokenizador propio de 32.768 tokens, es barato de sjáfar como base para fine-tuning o para medir métricas en BPC sobre textos nuevos.
- Generación de texto en ruso en entornos sin conectividad: es uno de los pocos modelos desde cero de este tamaño con ruso declarado, utilizable para continuación de prosa en despliegues aislados.
- Ensayos de baja latencia en CPU: el tamaño hace viable la generación interactiva en CPU; no hay cifras de throughput publicadas, por lo que la latencia debe medirse en el hardware destino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor publica únicamente métricas propias de calidad de modelo base: BPC sobre un conjunto de evaluación inédito llamado BenchText (gráfica en el repositorio, sin valores numéricos en el texto) y perplejidad de cada cuantización sobre prosa rusa de 13 KB (3 fragmentos de 1024 tokens), con referencia f16 PPL 17,032.

| Fichero GGUF | Tamaño | PPL | Delta vs f16 | Veredicto declarado |
|---|---:|---:|---:|---|
| IQ2_XS | 150,0 MB | 30,278 | +77,8 % | calidad no garantizada |
| IQ2_M | 166,4 MB | 21,610 | +26,9 % | calidad no garantizada |
| Q2_K | 185,3 MB | 27,324 | +60,4 % | calidad no garantizada |
| IQ3_XS | 203,3 MB | 18,573 | +9,0 % | calidad no garantizada |
| Q3_K_S | 212,9 MB | 23,315 | +36,9 % | calidad no garantizada |
| IQ3_M | 218,0 MB | 18,221 | +7,0 % | bajo riesgo propio |
| Q3_K_M | 233,9 MB | 18,899 | +11,0 % | calidad no garantizada |
| Q3_K_L | 252,1 MB | 18,399 | +8,0 % | calidad no garantizada |
| IQ4_XS | 257,4 MB | 17,410 | +2,2 % | recomendada (imatrix) |
| Q4_K_S | 271,7 MB | 17,834 | +4,7 % | bajo riesgo propio |
| Q4_K_M | 286,2 MB | 17,495 | +2,7 % | recomendada |
| Q5_K_S | 323,9 MB | 17,215 | +1,1 % | buena |
| Q5_K_M | 332,2 MB | 17,165 | +0,8 % | buena |
| Q6_K | 381,0 MB | 17,122 | +0,5 % | buena |
| Q8_0 | 493,1 MB | 17,071 | +0,2 % | referencia |
| f16 | 926,7 MB | 17,032 | +0,0 % | referencia |

## Requisitos de hardware

- VRAM/RAM para inferencia: unos 150 MB con IQ2_XS, 286 MB con Q4_K_M (recomendada), 493 MB con Q8_0 y 927 MB con f16, más la memoria del contexto de 1024 tokens (KV cache de 4 cabezas KV, 21 capas, dimensión de cabeza 64).
- GPU recomendadas: no se indican modelos concretos en la información disponible; por tamaño, cualquier GPU consumer (RTX 3060 en adelante, portátiles integradas, iGPU) es suficiente y el modelo queda sobradamente cubierto en A100/H100 para fines de experimentación.
- Cabe en GPU consumer y en dispositivos de borde: móviles, Raspberry Pi, mini-PC sin GPU; la colección de cuantizaciones está específicamente orientada a `edge-deployment`.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-perplexity`, `llama-imatrix`), Ollama, LM Studio y plataformas compatibles con endpoints; la librería declarada es llama.cpp.
- Latencia y throughput estimados: no disponibles (no se publican cifras de tokens/s ni de latencia).
- Parámetros de muestreo recomendados por el autor: `temp 0.8`, `top_p 0.9`, `repetition_penalty 1.1`, contexto de 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento comparado |
|---|---|---|---|---|---|
| UncensoredOpenModel-0.5b-Base (este) | 485M, denso | 1024 tokens | en, ru | Apache-2.0 | PPL f16 17,032 (prosa rusa, 13 KB); BPC propio en BenchText sin cifras públicas |
| UncensoredOpenModel-0.5b-Instruct (variante del mismo autor) | 485M | 1024 tokens | en, ru | Apache-2.0 | Misma base con ajuste instruct; no se publican métricas comparativas |
| Alternativas de ~0,5B orientadas a chat/instrucciones (p. ej., la familia Qwen2.5-0.5B) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información disponible para una comparativa numérica con alternativas de la misma categoría. La única comparación documentada es interna: base frente a instruct y las 16 cuantizaciones frente al f16 del propio modelo.

## Limitaciones y advertencias

- Ausencia total de alineamiento: el autor declara cero refusals y contenido adulto extremadamente explícito; no hay filtrado ni clasificación de seguridad en ninguna etapa. La etiqueta `not-for-all-at-all-ages` del Hub corresponde a `not-for-all-audiences`.
- Riesgo alto de contenido ilegal o dañino según el contexto de uso: el modelo reproduce el registro de foros e imageboards de su corpus, incluidos sesgos, insultos y material no apto para menores o para entornos laborales.
- Alucinación y falta de fidelidad: es un modelo base de 485M sin instrucciones, sin tool calling ni razonamiento verificado; no debe usarse para datos factuales sin revisión humana.
- Contexto muy corto (1024 tokens): no admite conversaciones largas, documentos ni pipelines que requieran ventanas mayores; el autor recomienda usar la versión instruct para diálogo.
- Cobertura lingüística limitada a inglés y ruso, más código/latino incidental; el rendimiento en español no está evaluado ni declarado.
- Cuantizaciones bajas poco fiables: todo lo inferior a Q4 no está garantizado; Q2/IQ2 solo para experimentos de tamaño, con degradación de PPL de hasta +77,8 %.
- Licencia: Apache-2.0 permite uso comercial, modificación y redistribución manteniendo aviso de copyright y licencia, sin garantía de ningún tipo; la model card mezcla "MIT / Apache-2.0", por lo que conviene verificar la licencia exacta en el repositorio antes de producción.
- Sin garantías de corrección, seguridad ni decencia declaradas por el autor; la responsabilidad sobre la salida recae en el operador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay historial de uso ni validación comunitaria.
- Advertencia adicional: la model card incluye lenguaje explícito y ofensivo en el aviso de la cabecera; no es apropiada para entornos corporativos o educativos sin control.
- Los enlaces de búsqueda encontrados (sellbird y una pregunta de Zhihu sobre ChatGPT/Claude) no guardan relación con este modelo y no aportan información técnica.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Modelo base en transformers: https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b
- Hermanó instruct (GGUF): https://huggingface.co/CastIronMind/UncensoredOpenModel-0.5b-Instruct-GGUF-Qwen4Max-Claude-Roleplay-NSFW
- Gráfica de benchmark (BenchText, BPC): `benchmark.svg` en el repositorio del modelo
- Gráfica de barras de benchmark: `benchmark_bars.svg` en el repositorio del modelo
- Documentación de llama.cpp (implícita en la librería): no hay enlace explícito en la información proporcionada
- Papers, blogs, demos o repositorios adicionales: no disponibles
