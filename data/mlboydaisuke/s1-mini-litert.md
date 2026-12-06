# mlboydaisuke/S1-mini-LiteRT

## Resumen

S1-mini es un modelo de lenguaje especializado en la normalización de transcripciones de voz (ASR post-processing). Lo desarrolla Superwhisper, y esta ficha cubre la conversión a LiteRT-LM publicada por el usuario mlboydaisuke para inferencia en dispositivo (on-device). El modelo toma una transcripción cruda de speech-to-text y la reescribe como texto escrito limpio: elimina muletillas, resuelve falsos arranques y autocorrecciones, aplica puntuación y mayúsculas, y convierte números, fechas, horas, monedas y direcciones de correo habladas a su forma escrita. No es un modelo conversacional: si se le plantea una pregunta, la normaliza en lugar de responderla.

Arquitectura y tamaño: se trata de un finetune de Qwen3 con 0,6 mil millones de parámetros, según la model card del autor de la conversión. El repositorio de LiteRT-LM contiene un único artefacto de pesos en formato `.litertlm` cuantizado a int8 dinámico, con un tamaño de 688 MB. El contexto de entrenamiento recomendado ronda los 1000 tokens por entrada, con troceado para transcripciones más largas. El modelo es monolingüe inglés.

La relevancia de esta ficha está en el empaquetado: LiteRT-LM es el runtime de Google AI Edge para ejecutar modelos en móviles y dispositivos edge, y esta conversión busca paridad byte a byte con el checkpoint original en fp32. La model card documenta verificaciones de equivalencia en CPU y GPU (10/10 casos en macOS, 12/12 en Pixel 8a CPU) y ofrece mediciones de rendimiento en Apple M4 Max, Pixel 8a e iPhone 17 Pro, lo que la convierte en un caso práctico interesante para quienes despliegan post-procesado de dictado en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (finetune de Qwen3, según la model card) |
| Parametros totales | 0,6B (según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la model card recomienda entradas de ~1000 tokens y trocear transcripciones más largas |
| Tipos de cuantizacion | int8 dinámico en lineales y embedding (`dynamic_wi8_afp32`); se probó y descartó un build int4 blockwise-32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | `s1-mini-license` (licencia propia, categoría `other`); exige que el modelo siga identificándose como "S1-mini" |
| Formato de pesos | `.litertlm` (LiteRT-LM); repo de 1,4 GB con un artefacto de 688 MB |

## Arquitectura y entrenamiento

El modelo base es `superwhisper/s1-mini`, descrito en la model card como un finetune de Qwen3 de 0,6B parámetros orientado a una única tarea de normalización de texto. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. Sí se especifica el contrato de entrada: una línea de control con tres ejes independientes (`Styling` con valores casual, semi-casual, semi-formal y formal; `Structure` con prose y lists; `Context` con general y email), seguida de una transcripción cruda. La model card afirma que todas las combinaciones de esos ejes fueron entrenadas y que valores fuera de esos conjuntos producen salidas alucinadas o corruptas.

La conversión a LiteRT-LM no reentrena pesos: cuantiza a int8 dinámico y empaqueta el tokenizador, los metadatos del ejecutor y la plantilla de chat, con el system prompt obligatorio embebido en la plantilla. La decisión de usar solo int8 se justifica con mediciones: un build int4 blockwise-32 eliminaba la coma antes de "and", descartaba palabras de discurso como "hmm" y decodificaba más lento que int8 en el mismo equipo. La decodificación codiciosa es el comportamiento entrenado (`do_sample: false` en el `generation_config.json` upstream); en aplicaciones con muestreo expuesto se recomienda top-k 1 y temperatura 0. En cuanto a innovaciones técnicas, la model card documenta la verificación de equivalencia funcional entre el bundle y el checkpoint HF en fp32 mediante comparación exacta de cadenas, y una comprobación A/B de BOS que no altera las salidas.

## Capacidades

- Normalización de transcripciones ASR: eliminación de muletillas, resolución de falsos arranques y autocorrecciones al valor final que eligió el hablante.
- Puntuación y capitalización: aplicación de comas, puntos y mayúsculas según el registro solicitado.
- Renderizado de números hablados: fechas, horas, monedas y direcciones de correo electrónico en forma escrita.
- Control de registro mediante el eje `Styling`: casual, semi-casual, semi-formal y formal.
- Estructuración de salida: `Structure: lists` permite viñetas Markdown para contenido genuinamente enumerable; `Structure: prose` mantiene prosa.
- Formato de correo electrónico: `Context: email` genera disposición de saludo, cuerpo y despedida.
- Manejo de entradas solo de relleno: cuando la transcripción es únicamente muletillas, la salida correcta es cadena vacía, y el modelo la produce.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio de forma nativa según la información disponible; es un modelo de una sola tarea.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Post-procesado de dictado en aplicaciones de escritorio: el modelo se ejecuta en local con LiteRT-LM y convierte la salida cruda del ASR en texto presentable antes de insertarlo en el editor, sin enviar audio ni transcripciones a la nube.
- Normalización de transcripciones de reuniones: con `Structure: lists` se pueden convertir enumeraciones habladas (puntos de una agenda, acciones pendientes) en viñetas Markdown listas para pegar en un acta.
- Redacción de correos por voz: con `Context: email` el modelo produce saludo, cuerpo y despedida a partir de un dictado informal, adecuado para clientes de correo con entrada por voz.
- Corrección de notas de voz en móvil: el artefacto int8 de 688 MB y las mediciones en Pixel 8a e iPhone 17 Pro indican que es viable en un teléfono de gama alta; útil para apps de notas que quieren limpiar la transcripción antes de mostrarla.
- Limpieza de subtítulos y transcripciones de vídeo: aplicación de puntuación y truecasing sobre la salida de un ASR para mejorar la legibilidad de subtítulos en inglés.
- Preprocesado en pipelines de datos de voz: normalizar grandes lotes de transcripciones antes de indexarlas o analizarlas, con decodificación codiciosa para mantener determinismo y reproducibilidad.
- Formateo de datos sensibles dictados: conversión de números de tarjeta, importes o fechas habladas a su forma escrita dentro de un flujo on-device, evitando el envío de la transcripción a servicios externos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K; el modelo no está orientado a esas tareas. Sí se documentan comprobaciones de equivalencia y mediciones de rendimiento del runtime.

Comprobaciones de corrección de la conversión:

| Prueba | Resultado |
|---|---|
| Bundle vs HF fp32 greedy, comparación exacta de cadenas (macOS, CPU y GPU) | 10/10 casos byte a byte idénticos |
| Pixel 8a CPU vs salida macOS del mismo bundle (12 ejemplos de la model card upstream) | 12/12 byte a byte idénticos |
| Pixel 8a GPU | 9/12; dos diferencias menores y una real (pérdida de separador de fecha: "March 32026" en lugar de "March 3rd, 2026") |

Rendimiento en Apple M4 Max (`litert-lm benchmark`, `-p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (256) | Decode | TTFT | Init |
|---|---|---|---|---|
| GPU (Metal) | 3673 tok/s | 144,6 tok/s | 0,077 s | 2,8 s |
| CPU | 427 tok/s | 33,3 tok/s | 0,63 s | 6,4 s |

Rendimiento en Pixel 8a (Tensor G3), prompt de 254 tokens:

| Backend | Prefill (254) | Decode | TTFT |
|---|---|---|---|
| GPU (OpenCL, LiteRT CompiledModel) | 434 tok/s | 12,3 tok/s | 0,67 s |
| CPU (XNNPACK) | 40 tok/s | 5,8 tok/s | 6,5 s |

Rendimiento en iPhone 17 Pro, prompt de 180 tokens, arranque en frío:

| Backend | Prefill | Decode | TTFT | Memoria pico |
|---|---|---|---|---|
| GPU (Metal) | 768–801 tok/s | 32,0 tok/s | 0,31 s | 1,7 GB |
| CPU | 281 tok/s | 15,5 tok/s | 0,74 s | 1,4 GB |

La model card advierte que las mediciones del iPhone se tomaron con el dispositivo en estado térmico `serious`, por lo que deben leerse como suelo de rendimiento.

## Requisitos de hardware

- VRAM o memoria estimada: el artefacto int8 ocupa 688 MB; en iPhone 17 Pro la memoria pico medida es de 1,7 GB en GPU y 1,4 GB en CPU.
- GPU recomendadas: no aplica el esquema de datacenter; el modelo está pensado para GPUs integradas y móviles (Metal en Apple Silicon, OpenCL en Tensor G3). No hay datos de ejecución en A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño; el requisito real es que el runtime LiteRT-LM soporte el backend. Las mediciones documentadas son en Apple M4 Max, Pixel 8a e iPhone 17 Pro.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm run` y `litert-lm benchmark`, además de `litert_lm_advanced_main` del kit v0.16.0). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: en M4 Max, TTFT de 0,077 s y 144,6 tok/s en GPU; en Pixel 8a, TTFT de 0,67 s y 12,3 tok/s en GPU; en iPhone 17 Pro, TTFT de 0,31 s y 32,0 tok/s en GPU.
- Elección de backend: la model card recomienda CPU cuando la exactitud es crítica en Pixel 8a y GPU cuando prima el tiempo hasta el primer token.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con alternativas de normalización ASR. La comparación se limita a características del empaquetado.

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S1-mini LiteRT (esta ficha) | 0,6B | no disponible (~1000 tokens recomendados) | `.litertlm` int8 | `s1-mini-license` | Hugging Face, 96 descargas |
| superwhisper/s1-mini (base) | 0,6B | no disponible | safetensors (fp32/bf16, según la model card) | `s1-mini-license` | Hugging Face |
| Alternativas de normalización ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo conversacional: normaliza las preguntas en lugar de responderlas; usarlo como chat produce resultados incorrectos.
- Solo inglés; no hay soporte multilingüe documentado.
- Contrato de entrada estricto: valores de `Styling`, `Structure` o `Context` fuera de los conjuntos definidos provocan salidas alucinadas o corruptas según la model card upstream.
- Deriva respecto a la model card del checkpoint: el checkpoint liberado conserva marcadores de discurso ("Hmm,", "So") que la tabla de ejemplos de la model card elimina; esta conversión reproduce el checkpoint, no la tabla.
- En Pixel 8a con backend GPU se pierde de forma determinista un separador de fecha en el ejemplo denso en números; usar CPU cuando la exactitud sea prioritaria.
- Recomendación de trocear transcripciones por encima de ~1000 tokens; no se especifica la longitud de contexto real del modelo.
- Licencia `s1-mini-license`: exige mantener la identificación "S1-mini" en el modelo y en cualquier trabajo derivado; conviene revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinación en la normalización: la model card advierte sobre salidas corruptas fuera de contrato, y el propio modelo puede introducir cambios no presentes en la transcripción.
- Decodificación codiciosa como comportamiento entrenado; el muestreo puede degradar la fidelidad de puntuación.
- El dato de `Init` en las mediciones del CLI cuenta dos veces la creación del motor (issue LiteRT-LM #4057), por lo que no debe tomarse como tiempo de arranque real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/S1-mini-LiteRT
- Modelo base: https://huggingface.co/superwhisper/s1-mini
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Issue LiteRT-LM #4057 (medición de Init): https://github.com/google-ai-edge/LiteRT-LM/issues/4057
