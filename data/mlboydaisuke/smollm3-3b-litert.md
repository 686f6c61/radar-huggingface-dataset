# mlboydaisuke/SmolLM3-3B-LiteRT

## Resumen

SmolLM3-3B-LiteRT es la conversión al formato LiteRT-LM (`.litertlm`) del modelo SmolLM3-3B de Hugging Face, empaquetada por el usuario mlboydaisuke para inferencia en dispositivo (on-device) con el runtime LiteRT-LM de Google. El modelo base es un decoder transformer de 3B parámetros totalmente abierto bajo licencia Apache-2.0, con atención GQA, esquema de atención NoPE y entrenamiento en contexto largo, pensado como razonador compacto de propósito general.

La relevancia de esta ficha concreta no está en el modelo base, sino en el artefacto: un bundle de ~1,9 GB con cuantización int4 por bloques (bloque 32) más clipping óptimo OCTAV, embeddings en INT8 y cómputo entero, que cabe y corre en un teléfono moderno. El autor reporta ~22,5 tok/s en un iPhone 17 Pro con backend Metal y ~93 tok/s en un Mac con chip M-series, con una huella en memoria de ~1,24 GB.

El objetivo es claro: llevar un modelo de 3B con capacidad de razonamiento a entornos edge (Android, iOS, macOS, Linux, Windows) sin depender de servidores. El bundle incluye tokenizador y plantilla de prompt ChatML, y se integra con la app Google AI Edge Gallery y con el CLI de LiteRT-LM, que expone un servidor local compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base SmolLM3-3B): GQA, esquema de atención NoPE, entrenamiento en contexto largo |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens de KV cache en este bundle (el modelo base soporta contexto largo; el límite efectivo aquí es 4096) |
| Tipos de cuantizacion | Pesos int4 blockwise (bloque 32) + OCTAV optimal-clipping, simétrico; embeddings INT8; cómputo entero |
| Idiomas soportados | no disponible (el modelo base es multilingüe; la model card no detalla la lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM, ~1,9 GB; incluye tokenizador y plantilla ChatML) |

## Arquitectura y entrenamiento

El modelo base SmolLM3-3B es un transformer decoder de 3B parámetros con atención de consultas agrupadas (GQA) y un esquema de atención NoPE (sin codificación posicional explícita en determinadas capas), entrenado con contexto largo y soporte multilingüe. La model card del bundle no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo original y no se reproducen aquí.

La innovación técnica de este artefacto es la cadena de cuantización: pesos int4 por bloques de 32 elementos con clipping óptimo OCTAV en modo simétrico, embeddings en INT8 y cómputo entero, todo empaquetado en el formato `.litertlm` que transporta tokenizador y plantilla de prompt. El autor reporta paridad de calidad con el modelo en bf16 en GSM8K (81,0% en ambas configuraciones), lo que sugiere que la cuantización int4 no degrada de forma medible esa tarea. El bundle actualizó su plantilla de chat el 21 de septiembre de 2026 para aceptar el formato de partes de contenido de la versión 0.18, manteniendo pesos, tokenizador y metadatos del ejecutor idénticos byte a byte.

## Capacidades

- Generación de texto y razonamiento de propósito general en un modelo de 3B parámetros.
- Razonamiento matemático verificable: el autor reporta 81,0% en GSM8K con cadena de pensamiento greedy y extracción de respuesta `#### <n>`.
- Modo de razonamiento (thinking) con presupuesto de tokens configurable mediante `thinking_token_budget`; en la versión 0.18.0 del runtime no puede desactivarse con `ThinkingConfig(enable_thinking=False)`.
- Soporte multilingüe heredado del modelo base (la lista concreta de idiomas no está disponible en la información proporcionada).
- Inferencia totalmente on-device con backend GPU (Metal) o CPU.
- Integración con la app Google AI Edge Gallery (importación directa desde Hugging Face en la versión 1.0.16+).
- API Kotlin para incrustar el modelo en apps Android propias (`com.google.ai.edge.litertlm:litertlm-android`).
- Servidor local compatible con la API de OpenAI mediante `litert-lm serve`.
- No se documenta soporte de tool calling, function calling, visión ni audio en este bundle.

## Casos de uso

- Asistente conversacional offline en Android: el bundle se importa en Google AI Edge Gallery (versión 1.0.16 o superior) directamente desde Hugging Face y se ejecuta con backend GPU, sin necesidad de ordenador ni de `adb`. Adecuado por su huella de ~1,24 GB y ~22,5 tok/s en hardware móvil reciente.
- Chat de escritorio local con API compatible con OpenAI: `litert-lm serve` expone el modelo como endpoint local, lo que permite conectarlo a clientes o herramientas que ya hablan el protocolo de OpenAI sin modificar código.
- Aplicaciones Android embebidas: mediante la API Kotlin de LiteRT-LM se puede integrar el modelo en una app propia para funciones de resumen, redacción o respuesta a preguntas sin enviar datos a la nube, lo que resulta relevante por privacidad.
- Tutor de matemáticas de nivel escolar: con 81,0% en GSM8K y modo thinking con presupuesto de tokens, puede resolver problemas aritméticos paso a paso en local, útil en entornos educativos sin conectividad.
- Prototipado de agentes edge: el modo thinking y el servidor local compatible con OpenAI permiten experimentar con flujos multi-paso en un portátil o teléfono antes de escalar a infraestructura mayor.
- Procesamiento de documentos con contexto moderado: con 4096 tokens de KV cache puede resumir correos, notas o fragmentos de documentación en el propio dispositivo, sin depender de servicios externos.
- Demos y pruebas de campo sin red: al ser un bundle autocontenido (tokenizador y plantilla incluidos), sirve para validar experiencias de IA generativa en ferias, entornos industriales o zonas sin cobertura.

## Benchmarks y rendimiento

El autor publica únicamente resultados de GSM8K (n=100, greedy, 0-shot con cadena de pensamiento, mismo prompt y extracción para ambas filas; solo cambia la cuantización):

| Configuracion | GSM8K |
|---|---|
| bf16 (referencia) | 81,0% |
| LiteRT int4 (BOCTAV4, este bundle) | 81,0% |

Rendimiento de decodificación reportado por el autor:

| Plataforma | Backend | Velocidad | Notas |
|---|---|---|---|
| iPhone 17 Pro | Metal GPU | ~22,5 tok/s | Carga en 7,7 s; huella ~1,24 GB |
| Mac con chip M-series | LiteRT-LM, Metal GPU, greedy | ~93 tok/s | — |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,24 GB de huella en dispositivo según el autor (bundle de ~1,9 GB en disco).
- Cabe en GPU de consumo: sí, por tamaño; el runtime objetivo es LiteRT-LM con backend Metal o CPU, no CUDA.
- GPU recomendadas: GPU integrada Apple (Metal) en iPhone y Mac M-series; backend CPU también funcional en Android y escritorio.
- Despliegue: LiteRT-LM CLI (`pip install litert-lm`), app Google AI Edge Gallery (1.0.15+ para `.litertlm`; 1.0.16+ para importación directa desde Hugging Face), API Kotlin de LiteRT-LM para Android.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI: el formato `.litertlm` requiere el runtime LiteRT-LM.
- Latencia y throughput: ~22,5 tok/s en iPhone 17 Pro y ~93 tok/s en Mac M-series (greedy, Metal).
- Advertencia operativa: en litert-lm 0.18.x y 0.19.0, una llamada bloqueante `send_message` que siga generando tras 10 minutos falla con `DEADLINE_EXCEEDED` y puede provocar el crash del proceso; para respuestas largas conviene reducir `max_output_tokens` o usar `send_message_async`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-LiteRT (este) | 3B | 4096 (KV cache del bundle) | `.litertlm` / LiteRT-LM | Apache-2.0 | Hugging Face, 66 descargas |
| SmolLM3-3B (base) | 3B | contexto largo (según model card original) | safetensors / transformers | Apache-2.0 | Hugging Face |
| Otros bundles `litert-community/*` | no disponible | no disponible | `.litertlm` / LiteRT-LM | no disponible | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks comparativos frente a alternativas de la misma categoría (por ejemplo, otros modelos de 3B orientados a edge), por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El modo thinking no puede desactivarse en litert-lm 0.18.0: con un tope de 400 tokens, el canal de pensamiento consume todo el presupuesto y no aparece texto de respuesta. Es necesario fijar `thinking_token_budget` y un límite superior por encima de él.
- Timeout fijo de 10 minutos en llamadas bloqueantes `send_message` en litert-lm 0.18.x y 0.19.0, sin ajuste posible, con riesgo de crash del proceso tras el fallo.
- Descargas incompletas: el CLI (0.14.0 a 0.19.2 y nightly 0.20.0.dev20261112) puede conservar un archivo incompleto en `~/.litert-lm/cache/huggingface/mlboydaisuke/SmolLM3-3B-LiteRT/` e importarlo sin verificar el tamaño, provocando errores como bus error o `too large for file size`. Hay que borrar el archivo y repetir `import`.
- Si se importó el archivo antes del reemplazo del 21 de septiembre de 2026 (17:24 UTC), la copia cacheada es la anterior; es necesario borrarla para obtener la versión actual.
- Contexto limitado a 4096 tokens en este bundle, inferior al contexto largo del modelo base.
- Riesgo de alucinación inherente a un modelo de 3B parámetros; no se documentan evaluaciones de factualidad ni de sesgos.
- La lista de idiomas soportados no está disponible; el multilingüismo se hereda del modelo base sin garantías explícitas en esta conversión.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del runtime LiteRT-LM por separado.
- Dependencia del ecosistema LiteRT-LM: no es desplegable en stacks estándar de servidor (vLLM, TGI, llama.cpp).
- Repositorio con 66 descargas y 0 likes: ecosistema de validación muy reducido, sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/SmolLM3-3B-LiteRT
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Guía de inicio de la API Kotlin: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/api/kotlin/getting_started.md
- App Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Releases de la app Gallery: https://github.com/google-ai-edge/gallery/releases
- Guía de importación de modelos locales: https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-(optional)
