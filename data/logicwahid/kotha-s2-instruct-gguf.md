# logicwahid/Kotha-S2-Instruct-GGUF

## Resumen

Kotha-S2-Instruct-GGUF es la distribución en formato GGUF del modelo Kotha-S2-Instruct, un pequeño modelo de lenguaje (SLM) bilingüe bengalí-inglés de aproximadamente 201,4 millones de parámetros desarrollado por Kotha Lab. Se trata de un modelo entrenado desde cero sobre la arquitectura Qwen2, con un tokenizador BPE propio de 32K orientado a cubrir bengalí, inglés y bengalí romanizado (Banglish). Esta versión GGUF está pensada para inferencia rápida y offline en CPU, teléfonos Android y dispositivos de borde mediante llama.cpp y runtimes compatibles.

El modelo resuelve un nicho concreto: ofrecer un asistente conversacional ligero y funcional en bengalí sin requerir GPU ni conexión a internet, algo poco habitual en el ecosistema de modelos abiertos, donde el bengalí suele aparecer como idioma secundario en modelos multilingües mucho más grandes. Con un tamaño de fichero de entre 125 MB (Q4_K_M) y 385,5 MB (F16), es desplegable en hardware muy limitado.

La relevancia actual del modelo reside en su combinación de licencia MIT, contexto de hasta 8.192 tokens y un conjunto de cuantizaciones bien documentado con velocidades de referencia en CPU estándar (60-76 tokens/s según cuantización). Es un modelo de referencia para quien necesite procesamiento de lenguaje natural en bengalí en entornos con recursos restringidos o sin conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 |
| Parámetros totales | 201.406.208 (~201,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens (2.048-4.096 recomendados en móvil) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Bengalí (bn), inglés (en) y bengalí romanizado (Banglish) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2, un transformer decoder-only, con 201,4 millones de parámetros totales. Incorpora un tokenizador ByteLevel BPE personalizado de 32K vocabulario, diseñado específicamente para el bilingüismo bengalí-inglés y para el bengalí romanizado. El modelo fue preentrenado desde cero por Kotha Lab (no es un fine-tuning de un modelo Qwen2 existente), partiendo del modelo base Kotha-S2 y dando lugar a la variante Instruct mediante ajuste supervisado.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la elección de arquitectura y tokenizador. El formato de chat es ChatML, con tokens `<|im_start|>` y `<|im_end|>`, y el autor recomienda una configuración de muestreo concreta: temperatura 0,6, top-p 0,9, min-p 0,05 y repeat penalty 1,18.

## Capacidades

- Generación de texto conversacional multi-turno en bengalí, inglés y bengalí romanizado.
- Comprensión y generación en bengalí nativo, incluyendo texto escrito en alfabeto bengalí.
- Manejo de bengalí romanizado (Banglish), útil para entradas informales de usuarios.
- Formato de chat ChatML con system prompt configurable.
- Inferencia offline en CPU, Android, iOS y escritorio.
- Exposición como API compatible con OpenAI mediante `llama-server`.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia conversacional offline en bengalí: el modelo puede gestionar diálogos multi-turno en dispositivos sin conexión, con un contexto de hasta 8.192 tokens que permite mantener historiales de conversación moderadamente largos en local.
- Aplicaciones móviles de chat en Android e iOS: con la cuantización Q4_K_M (125 MB) cabe en memoria de teléfonos de gama media y se integra en clientes como PocketPal AI, ChatterUI o Layla.
- Traducción y asistencia bilingüe bengalí-inglés: útil para redactar o reformular textos entre ambos idiomas en entornos educativos o de atención al ciudadano sin infraestructura cloud.
- Procesamiento de texto en dispositivos de borde: al ejecutarse con llama.cpp en CPU con velocidades de 60-76 tokens/s, es adecuado para tareas de resumen, reescritura o clasificación de texto en raspberry pi o equipos similares.
- Prototipado rápido de asistentes en bengalí: su licencia MIT y su reducido tamaño permiten iterar en local y desplegar un endpoint compatible con OpenAI mediante `llama-server` para pruebas de integración.
- Normalización de Banglish a bengalí formal: el tokenizador y el entrenamiento bilingüe permiten usar el modelo para convertir entradas romanizadas informales en texto bengalí estándar en aplicaciones de mensajería.
- Educación y alfabetización digital: un asistente local en bengalí que funciona sin internet resulta útil en regiones con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente proporciona velocidades de inferencia estimadas en CPU estándar según cuantización:

| Cuantización | Tamaño | Velocidad estimada (CPU estándar) |
|---|---|---|
| Q8_0 | ~205,5 MB | ~60 tokens/s |
| Q6_K | ~160 MB | ~65 tokens/s |
| Q4_K_M | ~125 MB | ~76+ tokens/s |
| F16 | ~385,5 MB | No disponible |

## Requisitos de hardware

- VRAM/RAM estimada: entre 125 MB (Q4_K_M) y 385,5 MB (F16) solo para los pesos; el consumo total depende del contexto configurado (2.048-8.192 tokens).
- GPU: no requiere GPU; está diseñado para CPU. Puede ejecutarse en GPU mediante llama.cpp, pero no se documentan requisitos ni rendimiento en A100, H100 o RTX 4090.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos móviles de gama media y equipos de borde.
- Opciones de despliegue: `llama-cli`, `llama-server` (API compatible con OpenAI), LM Studio, Jan, KoboldCpp, Ollama, PocketPal AI, ChatterUI y Layla.
- Latencia y throughput: el autor reporta 60 tokens/s (Q8_0), 65 tokens/s (Q6_K) y 76+ tokens/s (Q4_K_M) en CPU estándar. No se documentan latencias en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor frente a otros modelos. A continuación se comparan únicamente parámetros y características estructurales verificables:

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kotha-S2-Instruct-GGUF | ~201,4 M | 8.192 | bn, en, Banglish | MIT | GGUF |
| Qwen2-0.5B-Instruct | ~500 M | 32.768 | Multilingüe | Apache 2.0 | safetensors, GGUF |
| SmolLM2-135M-Instruct | ~135 M | 8.192 | Principalmente inglés | Apache 2.0 | safetensors, GGUF |
| Gemma-2-2B-it | ~2,6 B | 8.192 | Multilingüe | Gemma | safetensors, GGUF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La diferencia principal de Kotha-S2-Instruct es su especialización en bengalí y su tokenizador dedicado, frente a modelos genéricos de tamaño similar que tratan el bengalí como idioma secundario.

## Limitaciones y advertencias

- Con ~201 M de parámetros, la memoria factual es limitada y el modelo puede alucinar hechos, especialmente en consultas de conocimiento general.
- Las cuantizaciones bajas (Q4_K_M) pueden mostrar repeticiones en bengalí; el autor recomienda Q8_0 o Q6_K cuando la memoria lo permita.
- El contexto máximo es de 8.192 tokens, con 2.048-4.096 recomendados en móvil, lo que limita tareas de contexto largo.
- Cobertura lingüística restringida a bengalí, inglés y bengalí romanizado; no se documenta soporte de otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- La licencia MIT permite uso comercial, pero no se documentan garantías ni evaluaciones de seguridad o sesgos.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no está cuantificado.
- El modelo fue creado en 2026 según los metadatos; verificar la vigencia de la información antes de usarlo en producción.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/logicwahid/Kotha-S2-Instruct-GGUF
- Modelo Instruct original: https://huggingface.co/logicwahid/Kotha-S2-Instruct
- Modelo base: https://huggingface.co/logicwahid/Kotha-S2
- Kotha Lab: https://kothalab.com
