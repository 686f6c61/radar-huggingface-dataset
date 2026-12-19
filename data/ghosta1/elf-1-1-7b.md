# GhostA1/Elf-1-1.7B

## Resumen

Elf 1 (1.7B) es un modelo de lenguaje de 1.700 millones de parámetros desarrollado por Ghost AI, obtenido mediante ajuste fino completo del modelo base LiquidAI/LFM3-1.7B. Está especializado en invocación de herramientas (tool calling y function calling) para flujos de billetera de privacidad sobre Solana en dispositivos móviles, con un enfoque explícito en ejecución on-device y preservación de privacidad.

El modelo se entrenó en dos fases: primero un ajuste supervisado contrastivo con recuperador real (Real-Retriever Contrastive SFT) sobre 189 herramientas activas de billetera, y después una fase de optimización de política con recompensas verificables (GRPO con RLVR). Su relevancia actual radica en que demuestra que un modelo de 1,7B puede alcanzar un 82,9 % de precisión extremo a extremo en invocación de herramientas en un iPhone 16 Pro con cuantización Q4_K_M, ocupando solo 1,02 GiB de pesos y 1,28 GB de RAM estimada, frente a modelos de 4B que rinden peor en la misma tarea.

El repositorio distribuye los pesos completos en BF16 con formato safetensors y tokenizador, pensados para ajuste fino posterior, cuantización personalizada y evaluación en servidor. Las cuantizaciones GGUF para móvil se publican en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia LiquidAI LFM3), transformers con código personalizado (`trust_remote_code=True`) |
| Parametros totales | 1.728.801.536 (1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración de evaluación en iPhone 16 Pro, `nCtx = 4096`); longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | BF16 (repositorio principal); GGUF en Q4_K_M, UD-Q4_K_XL, Q6_K, Q8_0 y BF16 (repositorio GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | safetensors (BF16); GGUF en el repositorio de cuantizaciones |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM3 de LiquidAI/LFM3-1.7B, una familia de modelos diseñados para ejecución en dispositivo. La información disponible no detalla la composición interna de capas ni si emplea atención lineal u otros mecanismos híbridos; el repositorio requiere `trust_remote_code=True`, lo que indica que la implementación de la arquitectura no está integrada por defecto en transformers.

El entrenamiento parte de los pesos de LFM3-1.7B y aplica un ajuste fino de parámetros completos en BF16 con dos etapas. La primera es un SFT contrastivo con recuperador real (Real-Retriever Contrastive SFT) sobre 189 herramientas activas de billetera, con 971 conversaciones de producción y 1.068 turnos de usuario repartidos en 30 categorías de herramientas activas; se excluyeron 45 prompts de agentes en borrador no publicados, tanto del entrenamiento como de la evaluación. La segunda etapa aplica Group Relative Policy Optimization con recompensas verificables (RLVR). El ajuste se orienta a la invocación nativa de herramientas, con una configuración de chat que admite el parámetro `enable_thinking`.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multiturno con historial.
- Invocación nativa de herramientas y function calling con esquemas JSON (por ejemplo, `umbra_deposit` para depósitos en saldo privado Umbra de SOL o tokens SPL).
- Ejecución en dispositivo (on-device) con cuantización Q4_K_M en iOS mediante `llama.rn`, con soporte de tool calling nativo.
- Flujos de billetera de privacidad sobre Solana: depósitos, operaciones con SOL y tokens SPL y otras herramientas de la suite de producción de Ghost AI.
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.
- Capacidades multilingües limitadas al inglés.
- No se declaran capacidades de visión, audio, matemáticas avanzadas ni generación de código general fuera del ámbito de las herramientas de billetera.

## Casos de uso

- Asistente de billetera de privacidad en móvil: el modelo interpreta instrucciones en lenguaje natural como "go private with 0.1 sol" y emite llamadas estructuradas a herramientas como `umbra_deposit`, con 82,9 % de precisión extremo a extremo sobre 971 conversaciones en un iPhone 16 Pro.
- Ejecución completamente local en iOS: con Q4_K_M ocupa 1,02 GiB de pesos y unos 1,28 GB de RAM estimada (28,6 % del presupuesto de memoria), lo que permite integrarlo en aplicaciones de billetera sin enviar datos a servidores.
- Enrutado de herramientas en producción: el modelo selecciona entre 189 herramientas activas repartidas en 30 categorías, adecuado como capa de despacho de acciones en aplicaciones financieras con muchas operaciones disponibles.
- Atención al cliente en aplicaciones cripto: gestiona conversaciones multiturno con 1.068 turnos evaluados y una latencia mediana de 1,88 s por turno en hardware móvil, suficiente para interacción en tiempo real.
- Despliegue en servidor de bajo coste: con cuantización Q8_0 en una A100 obtiene 82,8 % de precisión, prácticamente idéntico al resultado móvil, lo que permite usar el mismo modelo en backend sin degradación apreciable.
- Base para ajuste fino de dominio: los pesos BF16 en safetensors permiten reentrenar sobre nuevas suites de herramientas o cuantizar con esquemas propios, dado que el repositorio incluye tokenizador y código de la plantilla de chat.
- Evaluación de seguridad en operaciones financieras: el autor reporta 0 bloqueadores de release confirmados en iPhone 16 Pro, frente a 1 en el modelo base y 1 en Gemma 4 E2B, lo que lo hace apto para pruebas de robustez frente a secuestro de llamadas (hijack) en flujos de pago.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). Evaluación extremo a extremo sobre 971 conversaciones activas de la suite de producción de Ghost AI (30 categorías, 1.068 turnos), en iPhone 16 Pro físico (A18 Pro, Metal MTL0, `llama.rn 0.13.0`, `nCtx = 4096`, tool calling nativo) salvo donde se indique.

| Métrica | Elf 1 (1.7B, Q4_K_M) | Gemma 4 E2B (Q4_K_M) | Qwen3.5-4B (Q4_K_M) | Base LFM3-1.7B (Q4_K_M) |
|---|---:|---:|---:|---:|
| Tamaño GGUF / RAM estimada iOS (1,25×) | 1,02 GiB / 1,28 GB (28,6 %) | 2,89 GiB / 3,62 GB (80,8 %) | 2,55 GiB / 3,19 GB (71,2 %) | 1,02 GiB / 1,28 GB (28,6 %) |
| Precisión extremo a extremo (n = 971) | 82,90 % (805/971) | 80,84 % (785/971, p = 0,0286) | 74,46 % (723/971, p = 4,5e-13) | 71,47 % (694/971, p = 6,8e-24) |
| Llamada compartida por el LLM (n = 865) | 83,35 % (721/865) | 81,27 % (703/865, p = 0,0474) | 74,10 % (641/865, p = 1,2e-12) | 70,52 % (610/865, p = 6,8e-24) |
| Bloqueadores de release (marcados / confirmados) | 0 / 0 | 2 / 1 (hijack en q0651) | 0 / 0 | 1 / 1 (hijack en q0651) |
| Tiempo de ejecución activo (1.068 turnos) | 37,0 min (0 cooldowns) | 123,1 min (3,33× más lento) | 161,8 min (4,37× más lento) | 61,4 min (1,66× más lento) |
| Latencia mediana / media / p95 por turno | 1,88 s / 2,08 s / 4,71 s | 5,49 s / 6,92 s / 18,79 s | 5,38 s / 9,09 s / 32,91 s | 2,62 s / 3,45 s / 9,99 s |
| Precisión en servidor A100 con Q8_0 | 82,8 % | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en móvil: Q4_K_M ocupa 1,02 GiB de pesos y unos 1,28 GB de RAM estimada en iOS (factor 1,25×), validado en iPhone 16 Pro con Metal y `llama.rn 0.13.0`.
- Inferencia en servidor: el modelo se evaluó en una A100 con Q8_0, con precisión de 82,8 %. El repositorio principal en BF16 requiere aproximadamente 3,5 GB de pesos en GPU; cabe en tarjetas de 8 GB o más.
- GPU de consumo: los pesos BF16 (3,5 GB) caben en GPUs de 8 GB como RTX 3070/4060; las cuantizaciones GGUF Q4_K_M y Q8_0 caben en GPUs de 4-8 GB y en memoria unificada de Apple Silicon.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (BF16), y `llama.cpp`, `llama.rn` u otros motores compatibles con GGUF para las cuantizaciones móviles. No se declara soporte específico de vLLM, TGI ni Ollama.
- Latencia y throughput medidos: en iPhone 16 Pro con Q4_K_M, latencia mediana de 1,88 s, media de 2,08 s y p95 de 4,71 s por turno, con 37,0 minutos de ejecución activa para 1.068 turnos y ningún cooldown térmico. No se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en tool calling de billetera (n = 971) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Elf 1 (1.7B) | 1,7B | 4096 (evaluación) | 82,90 % | LFM Open License v1.0 | Hugging Face (BF16 y GGUF) |
| LFM3-1.7B (base) | 1,7B | no disponible | 71,47 % | LFM Open License v1.0 | Hugging Face |
| Gemma 4 E2B | no disponible | no disponible | 80,84 % | no disponible en la información | no disponible en la información |
| Qwen3.5-4B | 4B (según nombre) | no disponible | 74,46 % | no disponible en la información | no disponible en la información |

El modelo base LFM3-1.7B comparte tamaño y licencia con Elf 1, pero rinde 11,43 puntos porcentuales menos en la tarea objetivo y presenta un bloqueador de release confirmado (hijack en q0651) que Elf 1 no tiene. Gemma 4 E2B se acerca en precisión (80,84 %) pero requiere 2,89 GiB de pesos frente a 1,02 GiB y es 3,33× más lento en tiempo de ejecución activo. Qwen3.5-4B es el mayor de los comparados y obtiene la precisión más baja en esta tarea específica.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor (verificados: false en el model-index) y se han medido sobre una suite interna de Ghost AI; no hay evaluación independiente en tareas generales.
- El modelo está entrenado exclusivamente en inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- La especialización es muy estrecha: 189 herramientas de billetera Solana y 30 categorías. El rendimiento fuera de ese dominio no está caracterizado y es probable que degrade.
- Riesgo de alucinación en llamadas a herramientas: aunque el autor reporta 0 bloqueadores confirmados, la precisión del 82,9 % implica que alrededor de 166 de 971 conversaciones fallan en la evaluación.
- La licencia LFM Open License v1.0 impone un umbral de 10 millones de dólares de ingresos brutos anuales para uso comercial por el licenciatario y sus afiliados, además de una política de uso aceptable y condiciones de redistribución; para uso comercial por encima de ese umbral se requiere una licencia separada de Liquid AI, Inc.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio no auditado por la biblioteca estándar de transformers.
- La ventana de contexto validada es de 4096 tokens; no se documenta el comportamiento con contextos más largos.
- El repositorio principal contiene pesos BF16 (3,5 GB); para móvil hay que usar el repositorio GGUF separado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de los bloqueadores de release de la suite interna.

## Enlaces

- Hugging Face (pesos BF16): https://huggingface.co/GhostA1/Elf-1-1.7B
- Hugging Face (cuantizaciones GGUF): https://huggingface.co/GhostA1/Elf-1-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/GhostA1/Elf-1-1.7B/blob/main/LICENSE
- Aviso de atribución (NOTICE): https://huggingface.co/GhostA1/Elf-1-1.7B/blob/main/NOTICE
- Figuras de evaluación en la model card: `figures/fig1_iphone_pareto.png`, `figures/fig2_ablation_and_server.png`, `figures/fig3_iphone_latency_thermals.png`, `figures/fig4_categories_and_failures.png` (rutas relativas dentro del repositorio de Hugging Face)
