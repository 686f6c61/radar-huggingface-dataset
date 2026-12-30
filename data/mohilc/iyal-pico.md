# mohilc/iyal-pico

## Resumen

IYAL Pico es un micro-modelo autorregresivo a nivel de byte desarrollado por Mohilc, con tan solo 86.912 parámetros, diseñado específicamente para ejecutarse en hardware de borde con recursos extremadamente limitados, como el ESP32 (520 KB de SRAM) o el ESP32-S3 (8 MB de PSRAM). Emplea una arquitectura transformer causal compacta (d_model=64, 2 capas, 4 cabezas de atención) y un vocabulario de 260 tokens UTF-8 que cubre inglés, malayalam y manglish sin tokens fuera de vocabulario.

Su relevancia radica en que demuestra que es posible entrenar y cuantizar un modelo de lenguaje funcional desde cero para ejecución offline en microcontroladores, con soporte para tool calling y cuantizaciones INT8, INT4 con QAT y BitNet 1.58b. El proyecto incluye un motor de inferencia en Rust (`no_std`) sin dependencias externas y variantes experimentales con arquitectura Gated-SSM de estado O(1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (d_model=64, n_layers=2, n_heads=4, d_ff=128), embeddings posicionales aprendidos, embeddings de entrada/salida atados |
| Parametros totales | 86.912 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | FP32, INT8 (W8A8), INT4 con QAT + INT8 KV, BitNet 1.58b QAT (investigacion) |
| Idiomas soportados | Ingles (en), malayalam (ml), manglish |
| Licencia | Apache-2.0 |
| Formato de pesos | `.bin` (FP32), `.iyl8`, `.iyl4`, `.iyalm` (paquetes compilados para ESP32), `.pt` (PyTorch) |

## Arquitectura y entrenamiento

IYAL Pico es un transformer causal de 2 capas con dimensión de modelo 64, 4 cabezas de atención, dimensión feed-forward de 128 y ventana de contexto de 64 tokens. Utiliza un vocabulario a nivel de byte de 260 tokens UTF-8 (incluyendo tokens especiales pad/bos/eos/unk), lo que elimina el OOV en inglés, malayalam y manglish. Los embeddings de entrada y salida están atados para reducir el número de parámetros.

El modelo se entrenó desde cero sobre un dataset propio denominado `custom-iyal-pico-multilingual` con un split disjunto de 322/70/70. Se aplicó cuantización consciente del entrenamiento (QAT) para las variantes INT4 y BitNet 1.58b. Adicionalmente, el proyecto incluye una variante experimental con arquitectura Gated-SSM de estado O(1) que reduce el estado KV de 65.536 B a 512 B (128x menos) y mejora la perplejidad a 1.415. También se proporciona un clasificador de intención discriminativo separado basado en 1D-Conv con 13.896 parámetros. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto autorregresiva a nivel de byte en inglés, malayalam y manglish.
- Soporte de tool calling / function calling con salida JSON (94,29% de validez JSON en la variante INT4 QAT).
- Clasificación de intención mediante el modelo discriminativo auxiliar de 1D-Conv.
- Ejecución offline en microcontroladores ESP32 y ESP32-S3 sin dependencias externas.
- Inferencia en Rust `no_std` en hosts Windows, Linux y ARM64.
- Variante experimental con arquitectura de espacio de estados (Gated-SSM) de estado constante.
- No dispone de modo thinking, visión, audio ni razonamiento multi-paso complejo.

## Casos de uso

- Control por voz o texto en dispositivos IoT: el modelo puede interpretar comandos cortos como "fan on cheyyu" y generar llamadas a herramientas en JSON, ejecutándose íntegramente en un ESP32 sin conexión a red.
- Asistentes de borde para hogar inteligente: con 64 tokens de contexto y soporte de tool calling, puede gestionar interacciones breves de encendido/apagado de actuadores con latencias de milisegundos.
- Procesamiento de texto en malayalam en dispositivos de bajo coste: el vocabulario a nivel de byte cubre Unicode malayalam sin OOV, útil para teclados predictivos o correctores en hardware embebido.
- Clasificación de intenciones en pipelines de automatización: el clasificador 1D-Conv de 13.896 parámetros permite enrutar comandos de usuario en aplicaciones de domótica o atención al cliente de bajo recurso.
- Prototipado de modelos de lenguaje en Rust: el motor `iyal_core` (`no_std`) y `iyal_rs` sirven como referencia para quienes quieren implementar inferencia de transformers sin dependencias en sistemas embebidos.
- Educación e investigación en IA de borde: con 86.912 parámetros y pesos de 51 KB en INT4, es adecuado para demostrar conceptos de cuantización, QAT y arquitecturas SSM en entornos académicos con hardware limitado.

## Benchmarks y rendimiento

Resultados medidos en el split de evaluación (N=70, split disjunto 322/70/70):

| Variante | Pesos | KV/State SRAM | Answer PPL | Next-Token Acc | Tool JSON Valid | Tool Name Acc | Velocidad CPU host |
|---|---:|---:|---:|---:|---:|---:|---:|
| FP32 Baseline | 347.648 B | 65.536 B | 1,750 | 85,84% | 85,71% | 82,86% | 15,8k–21,7k tok/s |
| INT8 W8A8 | 93.712 B (3,71x) | 65.536 B | 1,749 | 85,96% | 85,71% | 82,86% | 10,7k–17,5k tok/s |
| INT4 QAT + INT8 KV | 51.088 B (6,805x) | 18.432 B (3,556x) | 1,789 | 85,96% | 94,29% | 80,00% | 3,8k–5,7k tok/s |
| BitNet 1.58b QAT (investigación) | 21.244 B (16,36x) | 65.536 B | 1,824 | 84,31% | 85,71% | 77,14% | 640,2 tok/s |
| Gated-SSM O(1) State (investigación) | 347.648 B (FP32) | 512 B (128x menos) | 1,415 | 90,22% | 94,29% | 68,57% | 21.251,9 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 21 KB (BitNet 1.58b) y 348 KB (FP32) de pesos, más 65.536 B de KV cache en variantes transformer o 512 B en la variante Gated-SSM.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU y microcontroladores, no requiere GPU.
- Cabe en cualquier hardware consumer, incluidos ESP32 (520 KB SRAM) y ESP32-S3 (8 MB PSRAM). La variante INT4 QAT deja 346.064 B de margen de SRAM en ESP32-S3.
- Opciones de despliegue: motor propio `iyal-rs` en Rust (`no_std`), ejecutable en Windows, Linux, ARM64 y microcontroladores. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15,8k–21,7k tok/s en host CPU con FP32; 10,7k–17,5k tok/s con INT8; 3,8k–5,7k tok/s con INT4 QAT; 640,2 tok/s con BitNet; 21.251,9 tok/s con Gated-SSM. No se reportan cifras de latencia en silicio ESP32 real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IYAL Pico | 86.912 | 64 tokens | Apache-2.0 | Hugging Face + GitHub |
| TinyStories-1M | ~1M | 512 tokens | MIT | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache-2.0 | Hugging Face |

IYAL Pico es entre uno y tres órdenes de magnitud menor que los modelos comparables de la misma categoría (micro-LLM), lo que le permite ejecutarse en microcontroladores donde ninguno de los alternativos cabe. A cambio, su ventana de contexto de 64 tokens y sus capacidades lingüísticas son muy limitadas. No se dispone de benchmarks comparativos directos con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 64 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Capacidad lingüística muy restringida: entrenado para inglés, malayalam y manglish; no hay evidencia de rendimiento en castellano ni en otras lenguas.
- Riesgo elevado de alucinación y respuestas incoherentes fuera de los dominios de entrenamiento, dado el tamaño extremo del modelo.
- La ejecución en silicio ESP32/ESP32-S3 real está pendiente de verificación física según la propia model card; las evaluaciones se han realizado en host.
- Las variantes BitNet 1.58b y Gated-SSM están marcadas como investigación y no como producción.
- El modelo no tiene pipeline estándar en Hugging Face (pipeline no disponible) y requiere el motor propietario `iyal-rs` para su ejecución.
- Licencia Apache-2.0 permiten uso comercial, pero la ausencia de benchmarks estándar y de evaluación en producción limita su adopción fuera de contextos experimentales.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mohilc/iyal-pico
- Repositorio GitHub: https://github.com/Mohilc/IYAL_model
- Dataset: `custom-iyal-pico-multilingual` (referenciado en la model card, sin enlace directo disponible)
