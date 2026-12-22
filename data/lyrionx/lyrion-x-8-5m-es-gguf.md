# lyrionx/Lyrion-X-8.5M-ES-GGUF

## Resumen

Lyrion-X (8.56M) es un nano-LLM en español entrenado desde cero por el usuario lyrionx, diseñado específicamente para ejecución 100 % offline en microcontroladores ESP32-S3, Android y PC. Emplea una arquitectura `LlamaForCausalLM` con `hidden_size=288`, 8 capas, atención GQA 6/2, una ventana de contexto de solo 256 tokens y un vocabulario SentencePiece de 2.048 tokens, lo que da un total de 8.557.344 parámetros.

Su relevancia radica en el nicho: modelos de lenguaje de menos de 10 millones de parámetros que caben en la memoria de un ESP32-S3 N16R8 (con cuantización Q4_0 en formato OSOB de 4,94 MiB) y que además incorporan razonamiento matemático tipo Scratchpad en español. Es un experimento de "tiny language model" orientado a edge AI más que a competición con LLM de escala general.

La publicación incluye pesos en GGUF (F16, Q8_0 y Q5_K_M) para PC y Android, y un binario Q4_0 para el firmware C++ de ESP32-S3. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only con GQA 6/2) |
| Parámetros totales | 8.557.344 (8,56M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | F16, Q8_0, Q5_K_M, Q4_0 (OSOB para ESP32-S3) |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y OSOB Q4_0 (`lyrion_x_q4.bin`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de tipo Llama, con `hidden_size=288`, 8 capas, GQA con 6 cabezas de consulta y 2 de clave/valor, y un tokenizador SentencePiece con vocabulario de 2.048 tokens. El contexto máximo es de 256 tokens. Los tokens especiales son `BOS=2` y `EOS=3`.

El autor indica que Lyrion-X se entrenó "desde cero" en español, pero no se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del modo Scratchpad para razonamiento matemático, que se activa usando temperatura 0.0 durante la inferencia. El modelo está optimizado para inferencia offline y para el motor C++ propio del repositorio de ESP32-S3.

## Capacidades

- Generación de texto en español con prompt concreto (`Tú: ... / Lyrion: ...`).
- Razonamiento matemático elemental mediante Scratchpad: sumas de dos dígitos con acarreo, tablas de multiplicar del 0 al 12 y operaciones combinadas.
- Generación de cuentos y conversación de chat con diversidad léxica (Distinct-2 de 71,6 % en cuentos y 89,4 % en chat).
- Ejecución 100 % offline en ESP32-S3, Android y PC.
- No hay soporte documentado de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso general.
- Capacidad multilingüe limitada al español (idioma único declarado).

## Casos de uso

- Firmware educativo en ESP32-S3: ejecutar un chatbot mínimo en un microcontrolador sin conexión a internet, usando el binario Q4_0 de 4,94 MiB y el motor C++ del repositorio del autor, útil para demostraciones de edge AI en aula o prototipos.
- Calculadora conversacional embebida: aprovechar el modo Scratchpad a temperatura 0.0 para resolver sumas de dos dígitos con acarreo (100 % de Exact Match) en dispositivos sin acceso a la nube, como un asistente de bolsillo para operaciones básicas.
- Generación de cuentos cortos en español en aplicaciones Android: el modelo cabe en 6,70 MB en Q5_K_M y produce texto con Distinct-2 del 71,6 %, adecuado para juguetes educativos o apps infantiles de narración.
- Chat de entretenimiento en dispositivos sin conectividad: con temperatura 0.6 y Distinct-2 del 89,4 % en chat, sirve para prototipos de conversación lúdica en un contexto de 256 tokens (intercambios muy breves).
- Investigación en modelos de lenguaje a escala TinyML: banco de pruebas reproducible para estudiar tokenización SentencePiece de 2.048 tokens, cuantización Q4_0 en OSOB y comportamiento de modelos de menos de 10M de parámetros.
- Práctica de entrenamiento desde cero: por su tamaño reducido y licencia Apache 2.0, es un caso de estudio útil para quienes quieren reproducir el pipeline completo (tokenizador, arquitectura Llama pequeña y conversión a GGUF) sin grandes recursos de cómputo.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Token Perplexity | 22,08 |
| BPB (Bits-Per-Byte) | 1,751 |
| Byte Perplexity | 3,366 |

Matemáticas (`temp=0.0`, 120 problemas):

| Categoría | Exact Match |
|---|---|
| Sumas de 2 dígitos con acarreo | 100,0 % |
| Tablas 0-12 | 65,0 % |
| Combinadas | 57,5 % |
| Global | 74,2 % |

Índice Anti-Perico (10 ejecuciones, `temp=0.6`):

| Métrica | Resultado |
|---|---|
| Respuestas únicas | 100 % |
| Distinct-2 (cuentos) | 71,6 % |
| Distinct-2 (chat) | 89,4 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,38 MB en F16, 8,73 MB en Q8_0, 6,70 MB en Q5_K_M y 4,94 MiB en Q4_0 (OSOB).
- GPU recomendadas: no disponible; el modelo está pensado para CPU, Android y microcontroladores, no para GPU de datacenter.
- Cabe en cualquier GPU de consumo (incluso iGPU) y en ESP32-S3 N16R8 con la versión Q4_0.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF en PC y Android; motor C++ propio del repositorio `kevinmm44z/esp32-s3-offline-llm-spanish` con sketch de Arduino IDE para ESP32-S3. No hay soporte documentado de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Lyrion-X 8.5M ES | 8,56M | 256 tokens | español | Apache 2.0 | GGUF, OSOB Q4_0 | Hugging Face |
| TinyStories (variantes <10M) | ~1-10M | ~512 tokens | inglés | variable | PyTorch/GGUF | Hugging Face |
| SmolLM2-135M | 135M | 8.192 tokens | inglés | Apache 2.0 | safetensors/GGUF | Hugging Face |

Lyrion-X se sitúa un orden de magnitud por debajo de SmolLM2-135M en parámetros y contexto, y se distingue por su orientación explícita a español y a microcontroladores ESP32-S3 con aritmética Scratchpad. La comparación con TinyStories es de categoría (nano-LLM entrenados desde cero), pero Lyrion-X añade soporte de español y despliegue en hardware embebido. No se dispone de datos de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: no admite conversaciones largas ni documentos extensos.
- Vocabulario de 2.048 tokens: limita la cobertura léxica y la calidad ortográfica en español.
- Token Perplexity de 22,08 y BPB de 1,751 indican calidad de lenguaje propia de un modelo de escala TinyML, con alta probabilidad de incoherencias y alucinaciones en preguntas abiertas.
- Rendimiento matemático limitado: 65 % en tablas del 0 al 12 y 57,5 % en operaciones combinadas; no es fiable para cálculo general.
- Idioma único (español); no hay soporte multilingüe.
- No soporta tool calling, agentes, visión ni audio.
- El tokenizador (`tokenizer.model`) no se incluye en la publicación, lo que puede complicar la reproducción exacta en algunos motores.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción en tareas críticas por su fiabilidad.
- No se documentan sesgos conocidos ni detalles del dataset de entrenamiento, lo que impide evaluar riesgos de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/lyrionx/Lyrion-X-8.5M-ES-GGUF
- Repositorio de código y motor C++ para ESP32-S3: https://github.com/kevinmm44z/esp32-s3-offline-llm-spanish
