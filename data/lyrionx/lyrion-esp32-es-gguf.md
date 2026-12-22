# lyrionx/Lyrion-ESP32-ES-GGUF

## Resumen

Lyrion-ESP32-ES-GGUF es el repositorio de pesos cuantizados de la familia Lyrion, una colección de nano-modelos de lenguaje en español entrenados desde cero por el autor lyrionx para ejecución completamente offline en microcontroladores ESP32-S3 N16R8, Android y PC. El repositorio incluye dos variantes: Lyrion-X (8,56 millones de parámetros), orientada a chat, narrativa corta y matemáticas paso a paso mediante un mecanismo de scratchpad, y Lyrion-OSOB (7 millones de parámetros), enfocada en conversación directa de un turno.

Ambos modelos emplean una arquitectura Llama compacta (LlamaForCausalLM) con tokenizador SentencePiece de 2.048 tokens y ventanas de contexto muy reducidas (256 tokens para Lyrion-X y 128 para Lyrion-OSOB), lo que refleja su orientación a dispositivos con recursos extremadamente limitados. Su relevancia radica en demostrar que es viable ejecutar inferencia de un LLM en un microcontrolador con unos pocos megabytes de RAM a aproximadamente 2,5 tokens por segundo, sin conexión a red.

La publicación se distribuye bajo licencia Apache 2.0 e incluye pesos en formatos GGUF (F16, Q8_0, Q5_K_M, Q4_0) y binarios OSOB Q4_0 listos para flashear en ESP32-S3, junto con un motor C/C++ dual-core y sketches de Arduino IDE en un repositorio de GitHub complementario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | Lyrion-X: 8,56 M; Lyrion-OSOB: ~7 M (metadatos del Hub: 7.475.456) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Lyrion-X: 256 tokens; Lyrion-OSOB: 128 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_0 (GGUF); OSOB Q4_0 (.bin para ESP32) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y binario OSOB Q4_0 |

Detalles arquitectónicos adicionales de Lyrion-X: `hidden_size=288`, 8 capas, GQA con ratio 6/2, vocabulario SentencePiece de 2.048 tokens, tokens especiales BOS=2 y EOS=3. Lyrion-OSOB: `dim=256`, `hidden_dim=704`, 8 capas, MHA 4/4, vocabulario de 2.048 tokens, BOS=1 y EOS=2.

## Arquitectura y entrenamiento

Ambos modelos son transformers decoder-only de tipo Llama con un número muy reducido de capas (8) y dimensiones de embedding de 288 (Lyrion-X) y 256 (Lyrion-OSOB). Lyrion-X utiliza atención con query grouping (GQA 6/2), mientras que Lyrion-OSOB emplea atención multi-cabeza estándar (MHA 4/4). El tokenizador es SentencePiece con un vocabulario de 2.048 tokens, dimensionado para minimizar el coste de memoria en el dispositivo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card menciona que los modelos fueron entrenados desde cero en español y que Lyrion-X incorpora un mecanismo de scratchpad para resolver operaciones matemáticas paso a paso, con temperaturas recomendadas de 0.0 para matemáticas y 0.6 para chat y narrativa. Lyrion-OSOB recomienda temperatura 0.45 para conversación directa.

## Capacidades

- Generación de texto en español con formato de prompt específico: `Tú: {mensaje}\nLyrion:` para Lyrion-X y `Tú: {mensaje}\nOso:` para Lyrion-OSOB.
- Razonamiento matemático paso a paso mediante scratchpad en Lyrion-X (sumas con acarreo, tablas de multiplicar, operaciones combinadas).
- Chat conversacional corto en español, con respuestas variadas (Distinct-2 del 89,4% en chat y 71,6% en cuentos según la model card).
- Narrativa corta (cuentos) con temperatura 0.6 en Lyrion-X.
- Conversación directa de un turno en Lyrion-OSOB.
- Ejecución 100% offline en ESP32-S3 N16R8, Android y PC.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional embebido en ESP32-S3: el modelo cabe en los 8 MB de PSRAM del N16R8 y genera respuestas a ~2,5 tok/s por puerto serie a 115200 baudios, permitiendo integrar un chatbot offline en dispositivos IoT sin conectividad.
- Cálculo aritmético en dispositivos sin red: Lyrion-X con temperatura 0.0 y scratchpad resuelve sumas de dos dígitos con acarreo (100% de exactitud en la evaluación del autor) y tablas de multiplicar, útil para calculadoras habladas o asistentes de bolsillo.
- Juguetes educativos y dispositivos infantiles: la ventana de 128-256 tokens y el vocabulario de 2.048 tokens permiten respuestas breves y controladas, adecuadas para interacciones de un turno en un peluche o robot de bajo coste.
- Prototipado de narrativa corta en Android: los GGUF Q8_0 (8,73 MB) y Q5_K_M (6,70 MB) se ejecutan con llama.cpp en móviles de gama baja, sirviendo para generar cuentos breves o mensajes personalizados sin depender de la nube.
- Demostración educativa de TinyML y LLMs: el repositorio de firmware (kevinmm44z/esp32-s3-offline-llm-spanish) incluye motor C/C++ dual-core, sketches de Arduino y scripts de flasheo, lo que lo convierte en material didáctico para enseñar inferencia de transformers en microcontroladores.
- Pruebas de concepto de privacidad por diseño: al ejecutarse íntegramente en el dispositivo, ningún dato del usuario sale del ESP32-S3 ni del teléfono, lo que encaja en escenarios de salud o domótica donde no se admite tráfico a la nube.
- Evaluación de cuantización extrema: los distintos formatos (F16, Q8_0, Q5_K_M, Q4_0 y OSOB Q4_0) permiten comparar el impacto de la cuantización en perplejidad y calidad de generación en un modelo de menos de 9 M de parámetros.

## Benchmarks y rendimiento

Datos publicados por el autor para Lyrion-X (8,56 M):

| Metrica | Resultado |
|---|---|
| Token Perplexity | 22,08 |
| BPB (Bits-Per-Byte) | 1,751 |
| Byte-PPL (Byte Perplexity) | 3,366 |

Matemáticas (temperatura 0.0, 120 problemas):

| Categoria | Exact Match |
|---|---|
| Sumas 2 dígitos con acarreo | 100,0% |
| Tablas 0-12 | 65,0% |
| Combinadas | 57,5% |
| Global | 74,2% |

Índice Anti-Perico (10 ejecuciones, temperatura 0.6):

| Metrica | Resultado |
|---|---|
| Respuestas únicas | 100% |
| Distinct-2 (cuentos) | 71,6% |
| Distinct-2 (chat) | 89,4% |

Velocidad en ESP32-S3 N16R8: ~2,5 tok/s a 115200 baudios. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 20 MB en F16 (16,38 MB de pesos); entre 4 y 9 MB en cuantizaciones Q4_0, Q5_K_M y Q8_0.
- GPU recomendadas: no se requiere GPU; el modelo está pensado para CPU, microcontroladores y móviles. Cualquier GPU consumer o profesional puede ejecutarlo con llama.cpp sin cuello de botella.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en CPU de bajo consumo; también en ESP32-S3 N16R8 (8 MB PSRAM) con los binarios OSOB Q4_0.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-cpp-python`), motor propio `oso_engine.h`/`oso_engine.cpp` en C/C++ para ESP32-S3, sketches de Arduino IDE (`LyrionX_ESP32S3_Serial`, `LyrionOSOB_ESP32S3_Serial`), y descarga vía `huggingface_hub`.
- Latencia y throughput: ~2,5 tok/s en ESP32-S3 N16R8 a 115200 baudios; no se documentan cifras de latencia ni throughput en PC o Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Ejecucion en microcontrolador |
|---|---|---|---|---|---|
| Lyrion-X (este repo) | 8,56 M | 256 tokens | Español | Apache 2.0 | Sí (ESP32-S3 N16R8, ~2,5 tok/s) |
| Lyrion-OSOB (este repo) | ~7 M | 128 tokens | Español | Apache 2.0 | Sí (ESP32-S3 N16R8, ~2,5 tok/s) |
| TinyStories-based SLM (orden de 1-10 M) | ~1-10 M | Variable, típicamente 128-512 | Inglés mayoritariamente | Variable | Parcial, según formato |
| SmolLM-135M | 135 M | 2.048 tokens | Inglés | Apache 2.0 | No (requiere >100 MB) |

No se dispone de comparativas oficiales frente a otros nano-modelos en español publicadas por el autor. Los modelos de la familia Lyrion son, por tamaño, uno o dos órdenes de magnitud menores que alternativas como SmolLM-135M, lo que explica su contexto reducido y su especialización en tareas muy acotadas.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (256 tokens en Lyrion-X y 128 en Lyrion-OSOB), lo que impide conversaciones multi-turno largas o documentos extensos.
- Vocabulario de solo 2.048 tokens, lo que restringe la cobertura léxica y puede degradar la calidad en dominios técnicos o con vocabulario poco frecuente.
- Riesgo elevado de alucinación y de respuestas incoherentes fuera de los dominios entrenados (matemáticas simples, chat corto y cuentos breves).
- El modelo está entrenado únicamente en español; no se garantiza un comportamiento correcto en otros idiomas.
- La model card advierte de que `tokenizer.model` no se incluye en el repositorio, lo que puede complicar la reproducción exacta del pipeline de tokenización.
- La exactitud en matemáticas cae al 57,5% en operaciones combinadas y al 65,0% en tablas de multiplicar, por lo que no es fiable para cálculo general.
- El formato de prompt es rígido (`Tú: ...\nLyrion:` o `Tú: ...\nOso:`) y las temperaturas recomendadas son específicas por tarea; usarlo fuera de esas condiciones degrada la calidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el tamaño y las capacidades del modelo limitan su aplicación a productos muy acotados; no es apto para tareas de razonamiento complejo ni para producción con requisitos de precisión.
- El repositorio tiene un tamaño declarado de 0,0 GB en los metadatos del Hub y solo 90 descargas, lo que sugiere un proyecto incipiente con poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lyrionx/Lyrion-ESP32-ES-GGUF
- Demo en vivo: https://huggingface.co/spaces/lyrionx/Lyrion-ESP32-Demo
- Repositorio de código y firmware: https://github.com/kevinmm44z/esp32-s3-offline-llm-spanish
