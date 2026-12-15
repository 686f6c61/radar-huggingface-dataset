# alphawolfdev/Sundance-26B-A4B-it-qat

## Resumen

Sundance-26B-A4B-it-qat es un ajuste fino (fine-tune) de tipo instructivo orientado a escritura creativa y roleplay, publicado por el usuario alphawolfdev en Hugging Face. Parte del modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, una variante derivada de la familia Gemma 4 con cuantización QAT (quantization-aware training) y sin censura, según indican los metadatos del repositorio. El modelo está especializado en narrativa ambientada en el siglo XIX, con especial énfasis en escenarios fronterizos del Oeste americano, y trabaja en inglés y español.

Su relevancia radica en que combina una base de tipo Mixture-of-Experts (la nomenclatura A4B sugiere 4.000 millones de parámetros activos sobre un total de 26.000 millones, aunque el dato no está confirmado en la información disponible) con un ajuste fino muy específico de dominio: tres colecciones literarias de 4.000 muestras cada una (Timberline, Penny y Nifty) que cubren narrativa fronteriza, prosa victoriana del *Irish Penny Journal* y literatura adulta. El resultado es un modelo con voz de época, diálogo bilingüe natural y menor tendencia a rechazos en temáticas maduras.

El repositorio ocupa 51,6 GB, se distribuye en formato safetensors y no declara licencia. Existe además una versión GGUF lista para ejecutar publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de la nomenclatura A4B y de la familia Gemma 4; no confirmada en la información disponible |
| Parametros totales | 26.000 millones (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 4.000 millones (según la nomenclatura A4B; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT (quantization-aware training) en el modelo base; versión GGUF publicada aparte; el repositorio principal está en safetensors |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo principal); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Gemma 4, presumiblemente un transformer con mezcla de expertos dada la nomenclatura "26B-A4B" (26.000 millones de parámetros totales, 4.000 millones activos por token). El modelo base incluye cuantización QAT, una técnica de entrenamiento consciente de la cuantización que busca preservar la calidad del modelo cuando se comprime a baja precisión. El modelo base también está marcado como "uncensored-heretic-v2", lo que indica una variante con los mecanismos de rechazo atenuados o eliminados.

El ajuste fino de Sundance se construyó a partir de tres colecciones literarias de 4.000 muestras cada una: Timberline, con textos fronterizos del siglo XIX en inglés y español; Penny, con prosa y folclore del *Irish Penny Journal*; y Nifty, con literatura adulta en ambos idiomas. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto narrativo con voz de época: prosa ambientada en el siglo XIX, con diálogo desgastado, paisajes vívidos y ritmo pausado.
- Roleplay orientado a personajes: conversaciones multi-turno en escenarios como salones, pueblos fronterizos, campamentos mineros y ranchos.
- Escritura creativa bilingüe en inglés y español, con diálogo y narración naturales en ambos idiomas.
- Ficción con sabor de época: cartas, entradas de diario y voces de personajes ancladas en el siglo XIX.
- Temáticas maduras y conflicto descarnado sin rechazos rígidos, gracias al ajuste con literatura adulta.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Roleplay interactivo de época: el modelo puede sostener conversaciones multi-turno entre personajes en escenarios del Oeste americano (salones, diligencias, campamentos) con voz consistente y diálogo creíble, gracias a su ajuste específico sobre narrativa fronteriza.
- Escritura de ficción histórica: generación de capítulos, cartas y entradas de diario ambientadas en el siglo XIX, aprovechando la mezcla de prosa fronteriza y estilo victoriano del *Irish Penny Journal*.
- Narrativa bilingüe inglés-español: redacción de escenas y diálogos que alternan ambos idiomas de forma natural, útil para proyectos editoriales bilingües o localización creativa.
- Juegos de rol de mesa asistidos: generación de descripciones de escenario, PNJ y respuestas de personajes en partidas ambientadas en el siglo XIX, con ajustes de muestreo recomendados por el autor para mantener la frescura de la prosa.
- Ficción para adultos: escritura de romance y drama maduro sin los rechazos rígidos habituales de modelos alineados, gracias al componente Nifty del ajuste fino.
- Prototipado de personajes conversacionales: creación de bots de rol con personalidad de época para demos o comunidades de escritura, usando la versión GGUF para despliegue local en hardware de consumo.
- Generación de material de ambientación: descripciones de lugares, objetos y costumbres del siglo XIX para proyectos de worldbuilding o documentación creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio principal ocupa 51,6 GB en safetensors, lo que sugiere pesos de precisión alta (probablemente BF16/FP16); una cuantización a 4 bits reduciría el requisito a aproximadamente 13-15 GB, pero es una estimación no confirmada.
- GPU recomendadas: no disponible. Para los pesos completos en safetensors sería necesario hardware de gama alta (A100, H100 o varias GPU de 24 GB); para la versión GGUF cuantizada, GPUs de consumo como RTX 4090 o RTX 3090 podrían ser suficientes según el nivel de cuantización, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente sí con la versión GGUF cuantizada, pero no hay confirmación en la información disponible.
- Opciones de despliegue: llama.cpp, Ollama u otros runners compatibles con GGUF para la versión compacta; vLLM o TGI para los pesos safetensors si la arquitectura Gemma 4 está soportada. No se documentan opciones específicas en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base declarado es `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, del que Sundance es un fine-tune; no se ofrecen comparativas con otras alternativas de escritura creativa o roleplay.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sundance-26B-A4B-it-qat | 26B totales / 4B activos (no confirmado) | No disponible | No disponible | Fine-tune de escritura creativa y roleplay |
| gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 | 26B totales / 4B activos (no confirmado) | No disponible | No disponible | Modelo base del que deriva Sundance |
| Otras alternativas | No disponible | No disponible | No disponible | No se dispone de información comparable |

## Limitaciones y advertencias

- Contenido para adultos: el modelo fue ajustado en parte con literatura adulta y está marcado como "not-for-all-audiences"; requiere supervisión y no es apto para usuarios menores de 18 años.
- Sesgos de dominio: el ajuste fino está muy sesgado hacia narrativa del siglo XIX, el Oeste americano y prosa victoriana; su rendimiento en tareas generales (código, matemáticas, razonamiento técnico) no está documentado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; en ficción histórica puede inventar detalles de época plausibles pero incorrectos.
- Limitaciones de idioma: solo se declaran inglés y español; no hay información sobre calidad en otros idiomas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Gemma antes de cualquier despliegue en producción.
- Caveats de producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria mínima; el recuento de parámetros no está verificado y la arquitectura exacta no está confirmada en la documentación.
- Sin datos de contexto: se desconoce la longitud de ventana, lo que dificulta planificar sesiones de roleplay largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Versión GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
