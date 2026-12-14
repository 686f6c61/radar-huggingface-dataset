# Elias27M/gemma-4-E2B-it-DE-EN-GGUF

## Resumen

`Elias27M/gemma-4-E2B-it-DE-EN-GGUF` es una exportación GGUF del modelo `google/gemma-4-E2B-it` de Google, modificada por el usuario Elias27M para reducir el tamaño del vocabulario y cuantizar los pesos a 4 bits. El objetivo es doble: por un lado, recortar la tabla de embeddings de 262.144 a 96.000 tokens eliminando scripts no latinos y tokens de bajas frecuencias, y por otro, ofrecer una versión Q4_K_M de 1,99 GB lista para ejecutarse en `llama.cpp`. El resultado es un modelo bilingüe alemán-inglés de aproximadamente 2.900 millones de parámetros, pensado para despliegues locales con recursos limitados.

La intervención no incluye fine-tuning: las 35 capas del transformer se mantienen intactas y solo se recortan las filas correspondientes del embedding y se remapean los IDs de token. Esto reduce el peso en BF16 de 10,28 GB a 6,76 GB antes de cuantizar, y a 1,99 GB tras aplicar Q4_K_M. El coste medido en eficiencia de tokenización es bajo: +0,38% en alemán y +1,94% en inglés sobre un conjunto de validación de 51.467 pares de frases.

Es relevante para quienes necesitan un modelo conversacional compacto, con contexto largo (heredado del Gemma 4 base) y licencia Gemma, ejecutable en hardware de consumo. No obstante, el autor solo ha realizado pruebas de humo en alemán, inglés y matemáticas básicas, sin comparativas completas frente al modelo original sin podar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), 35 capas |
| Parametros totales | 2.903.602.723 (~2,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 4 E2B, no especificada en la model card) |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (`gemma-4-E2B-it-DE-EN-v3-Q4_K_M.gguf`) |
| Vocabulario | 96.000 tokens (podado desde 262.144) |
| Tamaño del fichero | 1,99 GB (Q4_K_M) |
| Tamaño BF16 pre-cuantización | 6,76 GB (tras poda) |
| Modelo base | google/gemma-4-E2B-it |
| Herramienta de conversión | llama.cpp (build b13171) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de Gemma 4 con 35 capas, exportado a GGUF. La modificación principal es la poda del vocabulario: se puntuaron los tokens contra 250.000 pares de frases alemán-inglés procedentes de OPUS-100 y Europarl, y se filtraron los scripts no latinos (CJK, cirílico, árabe, hangul, devanagari, hebreo) junto con tokens de otras lenguas y de baja frecuencia. Se conservaron el vocabulario alemán-inglés, los tokens de byte fallback (256), números, símbolos de código y matemáticas, y tokens de control. Tras la poda se recortaron las filas correspondientes de las tablas de embedding y se remapearon los IDs de token.

No hay entrenamiento adicional ni fine-tuning: los pesos del transformer son los originales de `google/gemma-4-E2B-it`. La conversión a GGUF se realizó con `llama.cpp` (build b13171) y se aplicó cuantización Q4_K_M. El autor no documenta detalles sobre el dataset de preentrenamiento original, el uso de RLHF/DPO ni innovaciones arquitectónicas específicas del base, más allá de lo que Gemma 4 incorpora por defecto. La model card tampoco menciona si el modelo base usa mezcla de expertos, atención lineal u otras variantes; solo confirma 35 capas y un vocabulario original de 262.144 tokens.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con formato de chat (`--jinja` en `llama.cpp`).
- Razonamiento y matemáticas básicas (el autor solo confirma pruebas de humo en matemáticas simples).
- Comprensión parcial de otras lenguas de script latino, ya que los pesos del transformer y los tokens de byte fallback se mantienen intactos, aunque con menor eficiencia de tokenización.
- Tokenización eficiente en alemán (+0,38% de tokens frente al original) y razonable en inglés (+1,94%).
- Compatible con endpoints de Hugging Face (`endpoints_compatible` según los tags del Hub).
- No incluye capacidades de visión ni audio: la exportación es solo de texto y no incorpora el fichero `mmproj`.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la model card.

## Casos de uso

- Asistente conversacional local en alemán e inglés: el modelo cabe en 2 GB y puede ejecutarse con `llama.cpp` en portátiles o mini-PC, gestionando diálogos multi-turno con el contexto heredado del base.
- Despliegue en entornos con hardware limitado: al ocupar 1,99 GB en Q4_K_M, es viable en GPUs de consumo con 4-6 GB de VRAM o incluso en CPU con suficiente RAM.
- Generación de texto en aplicaciones de escritorio o integradas en herramientas ofimáticas para usuarios germanoparlantes, donde el recorte de vocabulario no latino no supone una pérdida funcional.
- Prototipado rápido de chatbots bilingües DE/EN sin necesidad de infraestructura cloud, usando `llama-cli` o `llama-server`.
- Filtrado y resumen de documentos en alemán e inglés en pipelines locales, aprovechando la reducción de tamaño para ejecución en dispositivos edge.
- Investigación sobre poda de vocabulario y cuantización: sirve como caso de estudio reproducible de cómo afecta el recorte de embeddings a la eficiencia de tokenización y al tamaño final del modelo.
- Evaluación comparativa de modelos Gemma 4 en entornos con restricciones de memoria, como banco de pruebas para medir la degradación frente al modelo original sin podar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta pruebas de humo en alemán, inglés y matemáticas básicas, y medidas de eficiencia de tokenización sobre 51.467 pares de frases de `opus_books`:

| Métrica | Alemán | Inglés |
|---|---:|---:|
| Incremento de tokens vs. original | +0,38% | +1,94% |

No hay datos de MMLU, HumanEval, GSM8K ni comparativas con el modelo base sin podar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB en Q4_K_M, incluyendo overhead de contexto y buffers de `llama.cpp`.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). En GPUs de gama alta el modelo queda limitado por ancho de banda, no por memoria.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060 8 GB, etc.).
- Ejecución en CPU: viable con 4-6 GB de RAM libre, aunque con throughput menor.
- Opciones de despliegue: `llama.cpp` (build b13171 o superior), `llama-cli`, `llama-server`, y herramientas compatibles con GGUF como Ollama o LM Studio (no confirmado explícitamente por el autor).
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Vocabulario | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| gemma-4-E2B-it-DE-EN-GGUF (este) | ~2,9 B | no disponible | 96.000 | Q4_K_M (1,99 GB) | Gemma | Hugging Face |
| google/gemma-4-E2B-it (base) | ~2,9 B | no disponible | 262.144 | BF16 (10,28 GB) | Gemma | Hugging Face |
| Gemma 4 E2B sin podar en GGUF (otras conversiones) | ~2,9 B | no disponible | 262.144 | Q4_K_M (mayor tamaño) | Gemma | Hugging Face |

La comparativa se limita al ecosistema Gemma 4 E2B porque la información proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoría. No se dispone de cifras de rendimiento para comparar calidad frente a alternativas.

## Limitaciones y advertencias

- Solo se ha probado en alemán, inglés y matemáticas básicas; no hay evaluación completa frente al modelo original sin podar.
- El recorte de vocabulario elimina scripts no latinos: el modelo no podrá tokenizar correctamente CJK, cirílico, árabe, hangul, devanagari ni hebreo, y su rendimiento en esas lenguas será degradado o inviable.
- Aunque conserva tokens de byte fallback y pesos del transformer, la comprensión de otras lenguas latinas distintas del alemán y el inglés es parcial y menos eficiente.
- No incluye visión ni audio: es una exportación solo de texto, sin fichero `mmproj`.
- Riesgo de alucinación inherente al modelo base; no se documenta ningún ajuste para mitigarlo.
- Licencia Gemma Terms of Use: es necesario revisar las restricciones de uso comercial y las obligaciones de atribución antes de desplegar en producción.
- El autor no documenta sesgos conocidos, pero al estar centrado en DE/EN y entrenado sobre corpus de OPUS-100 y Europarl, puede heredar sesgos de esas fuentes.
- Solo se publica una cuantización (Q4_K_M); no hay variantes Q5, Q8 ni BF16 en GGUF.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no se recomienda para pipelines que dependan de function calling sin validación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elias27M/gemma-4-E2B-it-DE-EN-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- llama.cpp (herramienta de conversión y ejecución): https://github.com/ggerganov/llama.cpp
- OPUS-100 (corpus usado para la poda): https://opus.nlpl.eu/OPUS-100
- Europarl (corpus usado para la poda): https://www.statmt.org/europarl/
