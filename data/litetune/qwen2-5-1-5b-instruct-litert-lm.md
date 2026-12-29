# litetune/qwen2.5-1.5b-instruct-litert-lm

## Resumen

`litetune/qwen2.5-1.5b-instruct-litert-lm` es una conversión cuantizada del modelo `Qwen/Qwen2.5-1.5B-Instruct` empaquetada en un único bundle `.litertlm` para ejecución en el dispositivo (on-device) con el runtime LiteRT-LM. El trabajo lo firma litetune, un proyecto centrado en ajustar, convertir y verificar modelos para dispositivos locales, no el propietario original de los pesos. El resultado es un artefacto de 1,80 GB con cuantización de pesos a `int8` y activaciones en `float32`, pensado para correr exclusivamente sobre CPU.

El objetivo del paquete no es mejorar el modelo original, sino trasladar un chat modelo de 1,5B parámetros y 32.768 tokens de contexto al formato nativo de LiteRT-LM 0.21.0 sin degradar su precisión de forma apreciable. Para justificarlo, el autor publica una verificación empírica sobre 1.000 frases del dataset `dair-ai/emotion`: la precisión pasa del 44,9 % del original en float32 al 44,4 % del bundle, una diferencia de -0,5 puntos que queda dentro del intervalo de confianza del 95 % (±1,22 puntos). Además, el formato incluye la plantilla de chat, de modo que el runtime la aplica automáticamente.

La relevancia de esta publicación es limitada pero concreta: aparece como una de las pocas distribuciones listas para usar de Qwen2.5-1.5B-Instruct en formato LiteRT-LM, un paso habitualmente engorroso que exige conversión, cuantización y validación de recipientes. Con solo 13 descargas y ningún like desde su creación el 26 de diciembre de 2026, la adopción es todavía experimental; conviene verificarlo en producción antes de depender de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la ficha; hereda la del modelo base Qwen2.5-1.5B-Instruct |
| Parametros totales | 1,5B (según el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | Pesos `int8` dinámicos, activaciones `float32` (`dynamic_wi8_afp32`) |
| Idiomas soportados | Más de 29 (según el modelo base); idiomas concretos no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es una derivación directa de `Qwen/Qwen2.5-1.5B-Instruct` en la revisión `989aa798`, convertida y cuantizada con litetune 0.13.1 (`litetune convert litertlm`) y validada con `litetune verify` sobre LiteRT-LM 0.21.0. La model card no describe los detalles arquitectónicos del transformer subyacente ni datos de entrenamiento del modelo original (composición del dataset, número de tokens, uso de RLHF o DPO): esa información debe consultarse en la ficha de Qwen.

Lo relevante de este paquete es el proceso de verificación. Antes de medir, la herramienta comprueba que el bundle responde (sin salidas vacías, repetidas ni tokens especiales) y que tanto el runtime como el modelo original renderizan los mismos tokens de prompt. La cuantización aplicada es `dynamic_wi8_afp32`, que mantiene las activaciones en punto flotante de 32 bits y reduce solo los pesos a 8 bits, por lo que el bundle ocupa 1.802.957.744 bytes (sha256 `d990f0f0`).

## Capacidades

- Generación de texto con modo instructivo (chat template incluido en el bundle).
- Razonamiento y resolución de tareas generales de lenguaje, heredados del modelo base de 1,5B.
- Generación de código básico, sujeta a las limitaciones de un modelo de 1,5B.
- Capacidad multilingüe declarada para más de 29 idiomas por el modelo base.
- Conversaciones multi-turno gestionadas por el runtime de LiteRT-LM.
- Ejecución completamente local sobre CPU, sin necesidad de GPU ni conexión a internet.

## Casos de uso

- **Clasificación ligera en el dispositivo**: el propio autor valida el bundle en clasificación de emociones sobre 1.000 frases con precisión del 44,4 %, una aplicación real de etiquetado de texto sin salida a red.
- **Asistentes personales en Android, iOS o Flutter**: el bundle se puede integrar en aplicaciones móviles según la documentación de litetune, lo que permite un asistente conversacional que no envía los mensajes a un servidor.
- **Autocompletado y sugerencias en aplicaciones de escritorio**: gracias a los 32.768 tokens de contexto heredados, el modelo puede mantener un historial largo de interacciones en un equipo Apple M5 Pro, el dispositivo en el que el autor probó el artefacto.
- **Prototipado de chatbots offline**: IoT o hardware embebido con CPU arm64 puede usar LiteRT-LM para pruebas internas de diálogo sin necesidad de servidores.
- **Preprocesado de texto en pipelines locales**: resumen breve o extracción de etiquetas antes de un envío al servidor, reduciendo el volumen transmitido.
- **Evaluación comparativa de cuantizaciones**: el conjunto de métricas de `litetune verify` sirve como referencia para equipos que quieran reproducir la verificación o comparar sus propios bundles.
- **Integración dentro de aplicaciones con el SDK `litert-lm`**: el ejemplo incluido en la ficha (`execution_engine.create_conversation()`) facilita un primer arranque y sirve como plantilla de integración.

## Benchmarks y rendimiento

Se ha publicado un único resultado, medido sobre el conjunto `dair-ai/emotion` (1.000 frases) en el que la respuesta solo se acepta si coincide exactamente con una de seis etiquetas (sadness, joy, love, anger, fear, surprise):

| Modelo | Precisión | Diferencia vs. original |
|---|---|---|
| Original Qwen2.5-1.5B-Instruct (Transformers, float32) | 44,9 % | — |
| Bundle `int8/` (`dynamic_wi8_afp32`) | 44,4 % | -0,5 puntos (IC 95 % ±1,22; sin diferencia clara) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks base en la información disponible.

## Requisitos de hardware

- **Almacenamiento**: 1,80 GB por el bundle `int8/model.litertlm`.
- **Memoria RAM**: no se publica un mínimo oficial; con 1,5B parámetros en `int8` y activaciones en `float32`, se puede estimar en torno a 2–3 GB de RAM libre en CPU. Dato oficial: no disponible.
- **GPU**: el bundle está pensado para ejecutarse en CPU; no se documenta ejecución en GPU.
- **Prueba realizada**: autor indica haber testado todos los bundles `int*` en CPU de un Apple M5 Pro con LiteRT-LM 0.21.0. No hay pruebas publicadas para arm64 Android, iOS o x86.
- **Despliegue**: `litert-lm==0.21.0` es el único runtime documentado; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `litetune/qwen2.5-1.5b-instruct-litert-lm` | 1,5B | 32.768 | Apache 2.0 | `.litertlm` | Cuantizado `int8` de pesos, CPU |
| `Qwen/Qwen2.5-1.5B-Instruct` (original) | 1,5B | 32.768 | Apache 2.0 | safetensors | Referencia en float32/bfloat16; requiere Transformers o un runtime estándar |
| Llama 3.2 1B-Instruct | 1,2B | 128.000 | Licencia Llama | safetensors / GGUF | No disponible en LiteRT-LM en este repositorio |
| Gemma 3 1B | 1,0B | 32.000 | Términos de Google | safetensors / GGUF | No disponible en LiteRT-LM en este repositorio |

La comparativa cuantitativa con Llama 3.2 1B y Gemma 3 1B no se ha publicado en la información del repositorio; las cifras de parámetros y contexto pertenecen a las fichas públicas de esos modelos, no a este artefacto.

## Limitaciones y advertencias

- La verificación de precisión se limita a una sola tarea (clasificación de emociones con seis etiquetas) y a 1.000 frases; no se han evaluado razonamiento, código ni matemáticas cuantitavamente en el bundle.
- Al ser una cuantización `int8` de un modelo de 1,5B, cabe esperar degradación en tareas de razonamiento de varios pasos no medidas, a pesar de la insignificante pérdida observada en la tarea de clasificación.
- No se proporcionan idiomas concretos aunque el modelo base declara más de 29; el rendimiento multilingüe tras la cuantización no se ha validado.
- El repositorio es muy reciente (26 de diciembre de 2026) y tiene 13 descargas y 0 likes: no existe comunidad que lo haya validado en producción.
- El runtime requerido es LiteRT-LM 0.21.0 exactamente; no se documenta compatibilidad con versiones anteriores o posteriores.
- La ejecución está verificada únicamente en CPU de Apple M5 Pro; no hay datos de rendimiento para Android, iOS ni servidores x86.
- Licencia Apache 2.0 heredada del modelo base, sin restricciones adicionales conocidas del autor de la conversión.
- La model card acredita la conversión a litetune 0.13.1, pero no documenta qué configuración exacta de calibración se usó para la cuantización `dynamic_wi8_afp32`.

## Enlaces

- Repositorio del bundle: https://huggingface.co/litetune/qwen2.5-1.5b-instruct-litert-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ficha en litetune.dev: https://litetune.dev/models/qwen2-5-1-5b-instruct
- Repositorio litetune (GitHub): https://github.com/DenisovAV/litetune
- Documentación de verificación de litetune: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Guía de uso en aplicaciones (Android, iOS, Web, Flutter): https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
