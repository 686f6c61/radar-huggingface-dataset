# mlboydaisuke/Llama-3.2-3B-Instruct-LiteRT

## Resumen

Llama-3.2-3B-Instruct-LiteRT es una conversión del modelo meta-llama/Llama-3.2-3B-Instruct al formato `.litertlm` de Google, pensada para inferencia totalmente en dispositivo (on-device) mediante el runtime LiteRT-LM. Lo publica el usuario mlboydaisuke y no es un modelo nuevo: es el mismo transformer denso de 3B parámetros de Meta, cuantizado a int4 en bloques de 32 con embeddings en INT8, empaquetado junto con tokenizer y plantilla de chat en un único fichero de aproximadamente 2,1 GB.

El objetivo es ejecutar un modelo instruct de 3B en hardware de consumo —teléfonos Android, Apple Silicon, portátiles— sin depender de la nube, manteniendo una calidad cercana a la versión bf16. El autor reporta paridad en GSM8K con un build MLX 4-bit de control (73,0 % frente a 73,3 %), lo que lo convierte en una opción práctica para prototipos de asistentes locales y aplicaciones edge.

Es relevante ahora porque el ecosistema LiteRT-LM permite importar el modelo directamente desde Hugging Face en la app Google AI Edge Gallery y también servirlo como API compatible con OpenAI en escritorio, lo que reduce la fricción para desarrolladores que quieren probar inferencia local cuantizada sin montar infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.2), cuantizado para LiteRT-LM |
| Parametros totales | 3B (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (KV cache en el bundle) |
| Tipos de cuantizacion | int4 blockwise (bloque 32, simétrico) en pesos; embeddings INT8 externalizados; cómputo entero |
| Idiomas soportados | no disponible (heredados del modelo base, sin listado explícito en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | `.litertlm` (bundle único con tokenizer y plantilla de chat; ~2,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct original: un transformer decoder-only denso con atención estándar, entrenado por Meta con datos no detallados en esta model card. Esta publicación no entrena ningún modelo nuevo; se limita a la conversión y cuantización del checkpoint base. La innovación técnica está en el pipeline de cuantización: pesos int4 en bloques de 32 con simetría, embeddings INT8 en una sección externalizada y cómputo en enteros, todo empaquetado en el formato `.litertlm` que consume el runtime LiteRT-LM de Google.

El bundle incluye la plantilla nativa de Llama 3 (`<|start_header_id|>role<|end_header_id|>`, token de inicio `<|begin_of_text|>`, tokens de parada `<|eot_id|>` y `<|end_of_text|>`), de modo que no se necesitan ficheros de tokenizer separados. La model card documenta una actualización de plantilla el 2026-09-21 para aceptar la forma de content-parts 0.18, manteniendo pesos, tokenizer y metadatos del ejecutor idénticos byte a byte. No se mencionan fases de RLHF o DPO adicionales más allá de las del modelo base de Meta.

## Capacidades

- Generación de texto conversacional en formato instruct, con terminación limpia en `<|eot_id|>`.
- Razonamiento aritmético de varios pasos: la model card valida GSM8K en modo chain-of-thought 0-shot.
- Respuesta directa sin bloque de razonamiento explícito (no usa etiquetas think).
- Inferencia totalmente local en GPU (Metal) o CPU mediante LiteRT-LM.
- Ejecución en Android a través de Google AI Edge Gallery o de la API Kotlin de LiteRT-LM.
- Servidor local compatible con OpenAI en escritorio mediante `litert-lm serve`.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistentes de chat en Android sin conexión: el bundle `.litertlm` se importa en Google AI Edge Gallery (v1.0.16 o superior) directamente desde Hugging Face y se ejecuta en la GPU del teléfono; el autor reporta unos 18,5 tok/s en iPhone 17 Pro con Metal y TTFT de 0,64 s.
- Prototipado de aplicaciones edge propias: la API Kotlin de LiteRT-LM (artefacto `com.google.ai.edge.litertlm:litertlm-android`) permite incrustar el modelo en una app Android con backend GPU o CPU, sin dependencias de red.
- Servidor de desarrollo compatible con OpenAI: `litert-lm serve` expone el modelo como endpoint local en macOS, Linux o Windows, útil para probar integraciones de agentes o clientes que esperan la API de OpenAI antes de migrar a infraestructura mayor.
- Pruebas de razonamiento matemático en local: con 73,0 % en GSM8K (n=100, greedy, 0-shot CoT) el modelo sirve para validar pipelines de evaluación o demos de resolución de problemas aritméticos en hardware de consumo.
- Evaluación comparativa de cuantizaciones: al ofrecer paridad documentada frente a bf16 y a un control MLX 4-bit, es un punto de referencia útil para medir el impacto de int4 blockwise en tareas de razonamiento.
- Despliegue en portátiles Apple Silicon: el autor reporta aproximadamente 87 tok/s en Mac M4 Max en modo greedy, suficiente para asistentes de escritorio interactivos o generación de borradores de texto en local.
- Demos educativas de IA on-device: el fichero único con tokenizer y plantilla incluidos simplifica talleres y charlas donde no se quiere configurar un stack de serving completo.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre GSM8K (n=100, greedy, 0-shot chain-of-thought pidiendo `#### <n>`, mismo prompt y extracción de respuesta para todas las filas):

| Configuración | GSM8K |
|---|---|
| bf16 (referencia) | 78,0 % |
| MLX 4-bit (control) | 73,3 %¹ |
| Este modelo — LiteRT int4 | 73,0 % |

¹ El control MLX sufrió un aborto reproducible por falta de memoria en Metal en una pregunta, por lo que bf16, LiteRT int4 y MLX se comparan sobre el subconjunto común de 45 preguntas (77,8 / 73,3 / 73,3); el dato principal de LiteRT int4 (73,0 %) corresponde al n=100 completo. El modelo supera además la comprobación local de calidad 8/8 (sin degeneración). El 78,0 % de bf16 coincide con el GSM8K 8-shot publicado por Llama (~77,7 %), lo que calibra el arnés de evaluación.

Rendimiento de decodificación reportado por el autor:

| Plataforma | Velocidad | Notas |
|---|---|---|
| iPhone 17 Pro (Metal GPU) | ~18,5 tok/s | TTFT 0,64 s |
| Mac M4 Max | ~87 tok/s | decodificación greedy |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el bundle ocupa ~2,1 GB en disco; en inferencia conviene reservar espacio adicional para el KV cache de 4096 tokens (no cuantificado en la información disponible) y buffers del runtime.
- GPU recomendadas: GPU integradas de Apple Silicon (validado en Mac M4 Max), GPU Metal de smartphones de gama alta (validado en iPhone 17 Pro) y GPU Android compatibles con el backend GPU de LiteRT-LM.
- Cabe en hardware de consumo: sí; el diseño es explícitamente on-device y edge.
- Opciones de despliegue: LiteRT-LM CLI (`litert_lm_main` con backend GPU o CPU), `pip install litert-lm` con `run` y `serve` (servidor compatible con OpenAI), Google AI Edge Gallery en Android y API Kotlin `com.google.ai.edge.litertlm:litertlm-android`.
- Latencia y throughput: ~18,5 tok/s con TTFT 0,64 s en iPhone 17 Pro; ~87 tok/s en Mac M4 Max en modo greedy. No hay datos publicados para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-LiteRT (este) | 3B denso | 4096 | int4 blockwise + embeddings INT8 | 73,0 % (n=100) | llama3.2 | Hugging Face, formato `.litertlm` |
| meta-llama/Llama-3.2-3B-Instruct (bf16) | 3B denso | 128k (modelo base) | bf16 | 78,0 % (medido en el mismo arnés) | llama3.2 | Hugging Face, safetensors |
| MLX 4-bit de Llama-3.2-3B-Instruct (control) | 3B denso | no disponible | 4-bit MLX | 73,3 % (subconjunto de 45) | llama3.2 | Ecosistema MLX |

La comparativa se limita a variantes del mismo modelo base porque la model card no ofrece referencias frente a otros modelos de 3B. El contexto del bundle LiteRT (4096) es sustancialmente menor que el del modelo base, una diferencia clave a considerar en despliegues con conversaciones largas.

## Limitaciones y advertencias

- Contexto reducido: el KV cache del bundle está fijado en 4096 tokens, muy por debajo de la ventana del modelo base; las conversaciones o documentos largos se truncarán.
- Pérdida de calidad por cuantización: ~5 puntos en GSM8K respecto a bf16, con posible degradación adicional en tareas no evaluadas (código, multilingüe, instrucciones complejas).
- Riesgo de alucinación: inherente al modelo base de 3B; no hay evaluaciones de fidelidad factual en la información disponible.
- Sesgos: no documentados en esta model card; deben asumirse los del Llama-3.2-3B-Instruct original.
- Idiomas: no se lista el conjunto soportado; conviene validar el comportamiento multilingüe antes de usarlo en producción fuera del inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de Meta antes de desplegar.
- Madurez del tooling: la model card documenta fallos conocidos del CLI (descargas incompletas en `~/.litert-lm/cache`, abortos con exit status 138, ficheros obsoletos tras la actualización del 2026-09-21) que requieren borrar la caché y reimportar.
- Compatibilidad de app: las builds antiguas de Google AI Edge Gallery (paquete `com.google.aiedge.gallery`, 1.0.x) rechazan `.litertlm`; se requiere 1.0.15 o superior con el paquete `com.google.ai.edge.gallery`.
- Sin soporte documentado de tool calling ni de modo thinking, lo que limita su uso en pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/Llama-3.2-3B-Instruct-LiteRT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Repositorio LiteRT-LM (documentación de API Kotlin): https://github.com/google-ai-edge/LiteRT-LM
- Guía de inicio de la API Kotlin: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/api/kotlin/getting_started.md
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Releases de Google AI Edge Gallery: https://github.com/google-ai-edge/gallery/releases
- Guía de importación de modelos locales: https://github.com/google-ai-edge/gallery/wiki/6.-Importing-Local-Models-(optional)
