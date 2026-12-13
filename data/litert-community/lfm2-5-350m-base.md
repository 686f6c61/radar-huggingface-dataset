# litert-community/LFM2.5-350M-Base

## Resumen

LFM2.5-350M-Base es un modelo de lenguaje de tipo decoder, preentrenado y de caracter continuador (no instruido), desarrollado por LiquidAI. Esta ficha concreta corresponde a la versión empaquetada por la comunidad litert-community para LiteRT-LM, el runtime de Google AI Edge orientado a inferencia en dispositivo (on-device) sobre CPU y NPU. El modelo original es un transformer híbrido de 16 capas (10 de convolución corta y 6 de atención GQA completa), con 1.024 dimensiones ocultas y un vocabulario de 65.536 tokens, que totaliza 0,354 mil millones de parámetros y una ventana de contexto de 2.048 tokens.

El problema que resuelve esta distribución es el despliegue real en hardware móvil y edge: los bundles `.litertlm` incluyen el tokenizador, los pesos int8 y los grafos de prefill/decode ya compilados para backends concretos, de modo que no hace falta convertir ni cuantizar nada. Hay tres variantes: una portable para CPU con XNNPACK (Android arm64, Linux y macOS), una compilada AOT para el SoC Qualcomm SM8850 (Hexagon HTP v81, presente en dispositivos como el Galaxy S26 Ultra) y otra para Google Tensor G6.

Su relevancia actual radica en que demuestra que un modelo de 350 millones de parámetros puede ejecutarse con offload de operadores del 100 % en una sola partición sobre NPU móvil, con tamaños de bundle de entre 383 y 711 MB. Está pensado como base para continuación de texto, no como asistente conversacional, y soporta nueve idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido LFM2.5: 16 capas (10 de convolución corta, 6 de atención GQA completa), hidden 1.024 |
| Parámetros totales | 0,354 B (354 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | Int8 (dynamic_wi8_afp32 en CPU; AOT-compiled con embedder sin DEQUANTIZE en NPU) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es, pt |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM 0.1.3 con TFLiteModel, tokenizador zlib y pesos mmap); no se distribuyen safetensors ni GGUF en este repo |
| Vocabulario | 65.536 tokens |
| Tamaño del repo | 1,5 GB |
| Backends soportados | CPU/XNNPACK portable; Qualcomm SM8850 (Hexagon HTP v81); Google Tensor G6 |
| Runtime | LiteRT-LM (librería `litert-lm`, CLI `litert_lm_advanced_main`) |

## Arquitectura y entrenamiento

La arquitectura es un decoder híbrido de 16 capas que combina 10 capas de convolución corta con 6 capas de atención con query grouping (GQA) completa. Esta mezcla reduce el coste de atención a contexto corto y favorece la eficiencia en dispositivo, a costa de una ventana limitada a 2.048 tokens. El modelo tiene 1.024 dimensiones ocultas y un vocabulario de 65.536 tokens, lo que da un total de 0,354 B de parámetros.

Se trata de un modelo `-Base`, es decir, preentrenado sin ajuste por instrucciones ni alineación conversacional. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada. La innovación técnica destacable de este paquete no está en el modelo en sí, sino en el pipeline de despliegue: los bundles para NPU están compilados AOT con offload del 100 % de operadores en una sola partición (prefill_128 2039/2039 para SM8850 y 2128/2128 para Tensor G6; decode 1029/1029 y 1123/1123 respectivamente), con `vtcm_size=4` en el caso de Qualcomm y un embedder separado sin operaciones DEQUANTIZE. Los bundles usan KV cache de 2.048 posiciones y buckets de prefill entre 1.024 y 1.

## Capacidades

- Generación de texto y continuación de texto sin formato conversacional (modo Session, sin plantilla de chat).
- Razonamiento básico y respuesta a preguntas derivados del preentrenamiento, sin garantías de instrucción.
- Capacidades multilingües en nueve idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano, español y portugués.
- Inferencia en dispositivo sobre CPU (Android arm64, Linux, macOS) y sobre NPU de Qualcomm SM8850 y Google Tensor G6.
- Ejecución asíncrona o síncrona mediante el runtime LiteRT-LM (`--async=false` recomendado para modo Session).
- No dispone de tool calling, function calling, modo thinking, visión ni audio según la información disponible.
- No es un modelo de agentes ni de razonamiento multi-paso entrenado específicamente.

## Casos de uso

- Autocompletado y continuación de texto en aplicaciones móviles: al ser un modelo Base de 354 M en formato int8 de 383 MB, puede integrarse en apps Android para sugerir continuaciones de frases o párrafos sin conexión, usando el modo Session para evitar el envolvimiento con plantilla de chat.
- Procesamiento de texto en el propio dispositivo con privacidad: clasificación, etiquetado o reformateo de texto local en un teléfono con Snapdragon SM8850, aprovechando el offload del 100 % a la NPU Hexagon y evitando enviar datos a la nube.
- Prototipado de pipelines edge con LiteRT-LM: servir como modelo de referencia para validar la integración del SDK Kotlin/C++ y el runtime NPU de Google antes de pasar a modelos mayores de la familia LFM2.5.
- Generación de texto embebida en dispositivos con Google Tensor G6: el bundle específico de 711,5 MB permite ejecutar inferencia en la TPU/NPU del dispositivo dentro de una app Android mediante `Backend.NPU`.
- Experimentación académica con modelos híbridos conv/atención: su tamaño reducido y su arquitectura de 10 capas convolucionales más 6 de atención lo hacen útil para estudiar el comportamiento de modelos híbridos en contextos cortos.
- Tareas de continuación de dominio específico tras fine-tuning: al ser un modelo Base, sirve como punto de partida para ajuste supervisado en dominios concretos (texto técnico, jurídico, etc.) antes de reempaquetar a `.litertlm`.
- Evaluación comparativa de backends: los tres bundles permiten medir diferencias de latencia y throughput entre CPU XNNPACK y NPU en el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo aporta métricas de compilación y offload de operadores:

| Métrica | Qualcomm SM8850 | Google Tensor G6 |
|---|---|---|
| Offload de operadores en prefill_128 | 2039/2039 (100,0 %, 1 partición) | 2128/2128 (100,0 %, 1 partición) |
| Offload de operadores en decode | 1029/1029 (100,0 %, 1 partición) | 1123/1123 (100,0 %, 1 partición) |
| Tamaño del bundle | 445,6 MB | 711,5 MB |
| KV cache | 2.048 | 2.048 |

No se proporcionan cifras de latencia ni de tokens por segundo.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle CPU int8 ocupa 383,6 MB en disco; en ejecución hay que sumar la KV cache de 2.048 posiciones y el overhead del runtime, por lo que se recomienda al menos 1 GB de memoria libre.
- CPU: cualquier Android arm64, Linux o macOS con soporte XNNPACK; la model card usa 4 hilos de CPU en el ejemplo de CLI.
- NPU Qualcomm: SoC SM8850 con Hexagon HTP v81 (por ejemplo, Galaxy S26 Ultra).
- NPU Google: SoC Tensor G6, con el runtime `com.google.ai.edge.litert:litert-npu-runtime-google-tensor` de Maven.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; este paquete no está pensado para GPU de servidor y no se documenta ese backend.
- Cabe holgadamente en cualquier dispositivo móvil moderno con al menos 1 GB de RAM disponible.
- Opciones de despliegue: CLI `litert_lm_advanced_main` (build con Bazel `--config=android_arm64`), SDK Python `litert-lm` (`engine.create_session()`), SDK Kotlin/C++ de LiteRT-LM para apps Android.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato edge | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-Base (este) | 354 M | 2.048 | `.litertlm` (CPU, SM8850, Tensor G6) | LFM Open License v1.0 | Hugging Face, litert-community |
| LiquidAI/LFM2.5-350M-Base (original) | 354 M | 2.048 | Pesos originales de LiquidAI (no detallado aquí) | LFM Open License v1.0 | Hugging Face, LiquidAI |
| Otros modelos edge de ~350 M | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Es un modelo Base preentrenado: no está instruido ni alineado, por lo que no debe usarse como asistente conversacional sin fine-tuning. La model card insiste en usar modo Session (`--use_session=true --async=false` o `engine.create_session()`) para evitar el envolvimiento con plantilla de chat.
- Ventana de contexto muy corta (2.048 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación y de generar contenido sesgado o inapropiado propio de un modelo preentrenado sin filtros de alineación.
- No soporta tool calling, agentes, visión ni audio.
- La licencia LFM Open License v1.0 es "other": conviene revisar el archivo LICENSE antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Los bundles están atados a backends concretos: el de Qualcomm SM8850 no funcionará en otros SoC, y el de Tensor G6 requiere el runtime NPU de Google correspondiente.
- El rendimiento real en dispositivo (latencia, consumo) no está documentado; las métricas de offload no garantizan velocidad.
- El modelo tiene solo 112 descargas y 1 like en el momento de la consulta, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/litert-community/LFM2.5-350M-Base
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Documentación LiteRT para on-device AI: https://developers.google.com/edge/litert/next/n
- Licencia: archivo LICENSE incluido en el repositorio de Hugging Face
