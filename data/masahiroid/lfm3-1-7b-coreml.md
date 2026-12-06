# masahiroid/LFM3-1.7B-CoreML

## Resumen

LFM3-1.7B-CoreML es una conversión no oficial del modelo LiquidAI/LFM3-1.7B al formato Core ML de Apple, publicada por el usuario masahiroid. El objetivo es permitir la inferencia totalmente local y on-device en dispositivos iOS 18 y macOS 15 o superiores, aprovechando los estados persistentes (stateful graph) de Core ML para mantener la caché KV y los estados de convolución corta entre pasos de decodificación. No es un lanzamiento de Liquid AI: se trata de un trabajo de conversión derivado de los pesos originales.

El modelo subyacente, LFM3-1.7B, pertenece a la familia Liquid Foundation Models y está orientado a generación de texto conversacional en inglés y japonés. Esta conversión concreta recorta la ventana de contexto a 2048 tokens (frente a los 256K del original) y ofrece dos variantes de pesos: int4 (0,9 GB) y fp16 (3,2 GB). La interfaz expone entradas de `input_ids` de hasta 128 tokens por llamada y una salida de logits para el último token, lo que la hace adecuada para integración en aplicaciones nativas.

Su relevancia radica en que demuestra un flujo viable para ejecutar un modelo de 1,7B parámetros en hardware Apple sin conexión, con velocidades de decodificación medidas de 20 a 28 tok/s en un Apple M2 Pro. Es un recurso interesante para desarrolladores de apps iOS/macOS que quieran incorporar generación de texto local con control total sobre los datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención y convolución corta (según modelo base LFM3); grafo stateful en Core ML |
| Parametros totales | 1,7B (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en esta conversión (el modelo original soporta 256K) |
| Tipos de cuantizacion | int4 (block size 32, simétrica) y fp16 |
| Idiomas soportados | en, ja |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | Core ML `.mlpackage` (int4: 0,9 GB; fp16: 3,2 GB) |

## Arquitectura y entrenamiento

La conversión parte de los pesos de LiquidAI/LFM3-1.7B, un modelo de la familia Liquid Foundation Models que combina capas de atención con capas de convolución corta (short-conv). El autor reimplementó el modelo en PyTorch (`lfm3_stateful.py`) y lo convirtió a Core ML con coremltools 9.0, torch 2.7.1 y transformers 5.21, generando un grafo stateful con 35 buffers de estado: 13 estados de convolución corta y cachés K/V para las 11 capas de atención.

La conversión mantiene el tokenizador y la plantilla de chat del modelo original (`tokenizer.json`, `chat_template.jinja`). No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. La innovación técnica principal de esta conversión es el uso de `ct.StateType` para mantener el estado entre llamadas, permitiendo prefill por bloques de hasta 128 tokens y decodificación token a token con `T = 1`. Las capas de ventana deslizante se implementan mediante máscaras.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y respuesta a preguntas en formato chat mediante plantilla de chat del modelo original.
- Inferencia on-device con estado persistente (caché KV y estados de convolución) entre pasos.
- Prefill por bloques de hasta 128 tokens y decodificación autorregresiva token a token.
- Ejecución con `CPU_AND_GPU` en Apple Silicon (probado en M2 Pro).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional local en apps iOS/macOS: el modelo puede gestionar diálogos multi-turno manteniendo el estado entre llamadas gracias al grafo stateful, sin enviar datos a servidores externos.
- Traducción y asistencia bilingüe inglés-japonés: adecuado para apps dirigidas a usuarios de ambos idiomas, con tokenizador y plantilla de chat nativos del modelo.
- Autocompletado y generación de texto en editores nativos: la variante int4 de 0,9 GB permite integrarse en apps con presupuesto de almacenamiento reducido.
- Prototipado de funciones de IA en macOS: útil para validar flujos de generación de texto en Mac antes de migrar a soluciones en la nube o a otros runtimes.
- Procesamiento de prompts cortos con privacidad estricta: al ejecutarse totalmente on-device, es apto para casos donde los datos no pueden salir del dispositivo (notas, mensajes, documentos personales).
- Demostraciones técnicas y experimentación con Core ML: el repositorio incluye scripts de conversión y verificación que sirven como referencia para convertir otros modelos stateful a Core ML.

## Benchmarks y rendimiento

Datos de verificación publicados por el autor (decodificación greedy, 2 prompts x 32 tokens, macOS, Apple M2 Pro, `CPU_AND_GPU`):

| Variante | Coseno de logits (fin de prompt) | Tokens idénticos al original | Velocidad de decodificación |
|---|---|---|---|
| fp16 | 0,999999 | 32/32 en ambos prompts | 22 tok/s |
| int4 | 0,975 - 0,983 | 20/32 y 32/32 (salidas coherentes) | 20 - 28 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta conversión. El autor indica que no se midió la ejecución en Neural Engine (`CPU_AND_NE`), ni velocidad/memoria en iPhone, ni comportamiento con contexto largo (más de 256 tokens).

## Requisitos de hardware

- Almacenamiento: 0,9 GB (int4) o 3,2 GB (fp16) para los pesos.
- Plataforma: iOS 18 / macOS 15 o posterior, requerido por `ct.StateType`.
- GPU: Apple Silicon (probado en Apple M2 Pro con `CPU_AND_GPU`); no se documentan requisitos de memoria RAM concretos.
- No cabe en GPU de consumo NVIDIA de forma nativa: el formato es Core ML, no GGUF ni safetensors.
- Opciones de despliegue: Core ML (`coremltools`), integración en apps iOS/macOS mediante Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20-28 tok/s en decodificación sobre M2 Pro con una implementación de atención no optimizada (atención enmascarada de longitud completa sobre la caché); el autor espera margen de mejora.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-CoreML (esta conversión) | 1,7B | 2048 tokens | Core ML | LFM Open License v1.0 | Hugging Face (no oficial) |
| LiquidAI/LFM3-1.7B (original) | 1,7B | 256K tokens | safetensors (transformers) | LFM Open License v1.0 | Hugging Face (oficial) |
| Otros modelos de ~1-2B en Core ML | no disponible | no disponible | Core ML | variable | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Liquid AI y no cuenta con su respaldo.
- Ventana de contexto reducida a 2048 tokens frente a los 256K del modelo original.
- El comportamiento con contexto largo (más de 256 tokens) no está verificado; las capas de ventana deslizante solo se cubrieron con prompts cortos.
- No se midió la ejecución en Neural Engine ni el rendimiento o memoria en iPhone.
- La cuantización int4 degrada ligeramente los logits (coseno 0,975-0,983) y puede producir divergencias en la decodificación greedy respecto al original.
- Riesgo de alucinación inherente a modelos de 1,7B; no se documentan evaluaciones de sesgo.
- Idiomas limitados a inglés y japonés; el castellano no está soportado oficialmente.
- Licencia LFM Open License v1.0: el uso comercial no está licenciado para entidades legales con ingresos anuales de 10 millones de dólares o más.
- Requiere iOS 18 / macOS 15 o superior, lo que excluye dispositivos con versiones anteriores del sistema.
- La implementación de atención no está optimizada, por lo que la velocidad puede mejorar con trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/LFM3-1.7B-CoreML
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- README en japonés: https://huggingface.co/masahiroid/LFM3-1.7B-CoreML/blob/main/README.ja.md
- Licencia: https://huggingface.co/masahiroid/LFM3-1.7B-CoreML/blob/main/LICENSE
