# FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF

## Resumen

Qwen4-35B-A3B-VortiaxFlow-GGUF es una reempaquetación del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario FJ-Martinez, orientada a la inferencia totalmente offline en dispositivos móviles iOS. Se trata de una cuantización Unsloth Dynamic UD-IQ2_XXS del modelo original, reorganizada para el motor Vortiax Flow, un fork de llama.cpp que transmite bajo demanda los expertos MoE desde el SSD del teléfono. El resultado permite generar aproximadamente 31 tokens por segundo en un iPhone 18 Pro Max, pese a que el modelo completo no cabe en la memoria que iOS concede a una aplicación.

La arquitectura es un transformer MoE híbrido de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atención dispersa (QSA), 256 expertos con 8 activos más un experto compartido, e hiperconexiones x4. Los parámetros totales declarados en safetensors son 56.807.870.920, aunque el autor distingue entre los ~35B del tronco, los ~3B activos por token, una tabla n-gram de 20B y una capa MTP de 2B.

La relevancia del artefacto es doble: por un lado demuestra que un MoE de este tamaño puede servirse en hardware de consumo extremo mediante streaming selectivo de expertos; por otro, el autor ha ajustado fino la capa de predicción multi-token (MTP) sobre los pesos ya cuantizados, elevando la velocidad de decodificación especulativa de 42,5 a 46,6 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos con 8 activos + 1 compartido, hiperconexiones x4 |
| Parametros totales | 56.807.870.920 (safetensors); ~35B tronco + 20B tabla n-gram + 2B capa MTP |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Unsloth Dynamic UD-IQ2_XXS (solo la capa MTP se reajusta; el resto conserva los valores de Unsloth) |
| Idiomas soportados | No declarados oficialmente; el autor reporta mediciones en español, inglés y código. La cabeza podada restringe la salida a escritura latina, ASCII, símbolos, puntuación y emoji |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF en dos ficheros (00001-of-00002: 12,17 GB; 00002-of-00002: 11,52 GB, tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas Gated DeltaNet (un tipo de atención lineal con estado recurrente) con capas de atención dispersa QSA, lo que reduce el coste de contexto largo frente a un transformer denso convencional. La capa MoE contiene 256 expertos enrutados, de los cuales 8 se activan por token, más un experto compartido siempre activo. Las hiperconexiones x4 conectan las salidas de las capas. Sobre esta base, el autor añade una tabla de embeddings n-gram de 20B parámetros (11,5 GB) que se lee desde el SSD y una capa MTP de 2B parámetros.

El trabajo de FJ-Martinez no reentrena el modelo: reorganiza los tensores (residentes primero, expertos enrutados al final), convierte los pesos del router de F32 a bf16 con valores idénticos, fusiona las matrices gate y up de cada experto en un único tensor `ffn_gate_up_exps` para que cada experto sea una sola lectura, y poda la cabeza de salida a 147.561 de 248.320 tokens. La única parte entrenada es la capa MTP: 52M parámetros (todo excepto sus expertos y su indexador de atención), ajustados sobre los valores cuantizados con ~9.800 conversaciones generadas por el propio modelo cuantizado en español e inglés, incluyendo código, usando preguntas de OpenAssistant/oasst2 (Apache 2.0). Además incorpora cinco pequeños predictores de expertos aprendidos dentro del GGUF para anticipar qué expertos se necesitarán antes de leerlos del SSD.

## Capacidades

- Generación de texto conversacional multi-turno con decodificación codiciosa o muestreo.
- Razonamiento y generación de código, con datos de ajuste que incluyen código en español e inglés.
- Decodificación especulativa mediante capa MTP: el modelo redacta 2 tokens por paso y los verifica, acelerando la generación sin alterar la calidad de las respuestas.
- Predicción aprendida de expertos para precarga desde SSD, integrada en el propio fichero GGUF.
- Inferencia totalmente offline en dispositivo, sin conexión de red.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.
- Multilingüismo limitado por la cabeza podada: con la cabeza podada no puede escribir otros alfabetos (chino, japonés, cirílico); la cabeza completa se recupera con `LLAMA_VOCAB_FULL_HEAD=1`.

## Casos de uso

- Asistente conversacional offline en iPhone: el modelo gestiona conversaciones de varios turnos en el propio dispositivo sin conexión, con una velocidad sostenida de ~43,5 tok/s en conversación de tres mensajes usando MTP, adecuado para escenarios de privacidad estricta donde los datos no pueden salir del teléfono.
- Autocompletado y redacción en aplicaciones iOS nativas: la cabeza podada y los kernels GPU específicos reducen el coste por token, lo que permite integrar el modelo en editores de texto o clientes de correo que necesitan latencia baja y funcionamiento sin red.
- Asistencia a desarrolladores en movilidad: gracias al ajuste con datos de código en español e inglés, puede resolver dudas de programación y generar fragmentos de código desde el propio teléfono, útil en entornos sin conectividad.
- Prototipado de agentes locales: la capa MTP y los predictores de expertos permiten experimentar con decodificación especulativa y streaming de expertos en hardware de consumo, sirviendo como banco de pruebas para arquitecturas MoE en el borde.
- Investigación sobre cuantización extrema: el artefacto documenta el comportamiento de UD-IQ2_XXS frente a UD-Q4_K_XL en el mismo dispositivo (30,9 frente a 17,3 tok/s), lo que lo convierte en material de referencia para estudiar el compromiso entre tamaño, caché de expertos y throughput.
- Demostraciones de inferencia privada en ferias o entornos aislados: al ejecutarse íntegramente offline con pesos residentes de ~1,6 GB y caché de ~4,4 GB, puede desplegarse en dispositivos sin acceso a infraestructura cloud.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en iPhone 18 Pro Max (12 GB, A20 Pro) del 13 de diciembre de 2026, con decodificación codiciosa y generación medida sobre los tokens 10-149:

| Prompt | Prefill | Time to first token | Generación |
|---|---|---|---|
| 48 tokens | 81 tok/s | 0,59 s | 31,0 tok/s |
| 749 tokens | 437 tok/s | 1,71 s | 31,2 tok/s |
| 2.357 tokens | 801 tok/s | 2,94 s | 30,9 tok/s |

Con MTP y muestreo de chat:

| Configuración | Pregunta única (media de 4 semillas) | Conversación automática de 3 mensajes |
|---|---|---|
| Capa MTP de Qwen (pesos 2026-12-07) | 42,5 tok/s | 39,8 tok/s |
| Capa MTP de este repo | 46,6 tok/s | 43,5 tok/s |

Comparación con cuantización de 4 bits en el mismo teléfono (ambas con la capa MTP de Qwen):

| Build | Generación (prompt de 48 tokens) | Chat con MTP |
|---|---|---|
| UD-IQ2_XXS (este repo) | 30,9 tok/s | 39,8 tok/s |
| UD-Q4_K_XL | 17,3 tok/s | 15,7 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta que la calidad medida con divergencia KL frente al build Q8_0 en texto español e inglés es equivalente con y sin los kernels GPU específicos.

## Requisitos de hardware

- VRAM/residentes: ~1,6 GB de pesos residentes en memoria GPU y ~4,4 GB de caché de expertos (131 de 256 expertos por capa) en el iPhone 18 Pro Max; el resto permanece en SSD y se lee bajo demanda.
- Almacenamiento: los dos ficheros GGUF suman ~23,7 GB, por lo que se requiere ese espacio libre en el dispositivo.
- GPU recomendadas: el artefacto está optimizado y medido para iPhone 18 Pro Max (A20 Pro, 12 GB). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay información sobre ejecución en GPUs de escritorio; el motor Vortiax Flow es un fork de llama.cpp orientado a streaming desde SSD en iOS.
- Opciones de despliegue: Vortiax Flow (llama.cpp fork con streaming de expertos desde SSD). La compatibilidad con vLLM, llama.cpp estándar, Ollama o TGI no está documentada.
- Latencia y throughput: prefill de 81 a 801 tok/s según longitud; time to first token de 0,59 a 2,94 s; generación de ~31 tok/s sin MTP y hasta 46,6 tok/s con MTP en pregunta única. Cada token lee ~22 MiB desde SSD en esta cuantización, frente a ~155 MiB en la de 4 bits.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VortiaxFlow-GGUF (este repo) | ~35B tronco, ~3B activos (+20B n-gram, +2B MTP) | no disponible | 31 tok/s sin MTP; 46,6 tok/s con MTP en iPhone 18 Pro Max | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | ~35B, ~3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Unsloth Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | ~35B, ~3B activos | no disponible | 17,3 tok/s generación; 15,7 tok/s chat con MTP en el mismo teléfono | no disponible | Hugging Face |
| Unsloth Qwen4-35B-A3B-GGUF (UD-IQ2_XXS) | ~35B, ~3B activos | no disponible | 30,9 tok/s generación; 39,8 tok/s chat con MTP | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cabeza de salida podada impide escribir alfabetos no latinos (chino, japonés, cirílico) salvo que se active `LLAMA_VOCAB_FULL_HEAD=1`, lo que incrementa el uso de memoria y el tiempo por token.
- El rendimiento está medido exclusivamente en un iPhone 18 Pro Max; no hay datos de latencia ni viabilidad en otros dispositivos iOS ni en GPUs de escritorio.
- El motor Vortiax Flow es un fork de llama.cpp no estándar; la portabilidad a otras herramientas de inferencia no está garantizada.
- La cuantización UD-IQ2_XXS es de 2 bits efectivos, con la consiguiente pérdida de precisión frente a Q8_0; el autor solo valida equivalencia de calidad mediante divergencia KL en español e inglés, no en otros idiomas ni tareas.
- Los kernels GPU específicos del motor redondean de forma distinta y pueden producir texto diferente al de la ruta de streaming simple.
- La capa MTP se ha ajustado con ~9.800 conversaciones en español e inglés; la aceleración no está medida en otros idiomas, aunque las respuestas se verifican igualmente.
- Riesgo de alucinación inherente a un modelo de ~35B cuantizado a 2 bits; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no disponible en la información proporcionada.
- Uso comercial permitido por licencia apache-2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la cuantización de Unsloth, cuyas licencias no se detallan en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FJ-Martinez/Qwen4-35B-A3B-VortiaxFlow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- README en español: README.es.md (dentro del repositorio)
- Paper, blog, repositorio del motor Vortiax Flow y demos: no disponibles en la información proporcionada.
