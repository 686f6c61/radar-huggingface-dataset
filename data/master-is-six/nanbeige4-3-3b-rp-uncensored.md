# master-is-six/Nanbeige4.3-3B-RP-Uncensored

## Resumen

Nanbeige4.3-3B-RP-Uncensored es un ajuste fino (finetune) del modelo Nanbeige/Nanbeige4.3-3B, desarrollado por el usuario master-is-six y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de una variante especializada en roleplay y escritura creativa, sometida a un proceso de "abliteration" (eliminación de mecanismos de rechazo) que el autor denomina "dual-mode-uncensored". El modelo conserva la arquitectura del base: un transformer con bucles (looped-transformer) de aproximadamente 3.000 millones de parámetros (4.169.800.704 parámetros según los metadatos del Hub) y una ventana de contexto declarada de 512K tokens.

El modelo está pensado para su uso en entornos de rol conversacional (menciona explícitamente SillyTavern), escritura creativa y despliegue en dispositivos de borde ("edge-ai"). Según la model card, mantiene capacidades de razonamiento y código del modelo base, con resultados declarados en ARC-C, GSM8K, HumanEval e IFEval, además de soporte de tool calling y un modo de razonamiento con etiquetas think. La relevancia actual reside en su combinación de contexto largo, tamaño reducido y ausencia de rechazos, orientada a aplicaciones de ficción interactiva y generación creativa sin restricciones de contenido.

La información disponible procede casi exclusivamente de la model card del autor, que incluye telemetría de evaluación propia. No se han localizado fuentes independientes que verifiquen estos resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped-transformer), `num_loops=2` |
| Parametros totales | 4.169.800.704 (según metadatos del Hub); etiquetado como "3B" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (declarado en la model card) |
| Tipos de cuantizacion | BF16 (maestro); GGUF con 5 cuantizaciones en el repositorio hermano (incluye IQ4_XS, 2.29 GiB) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo se basa en Nanbeige4.3-3B, un transformer con bucles en el que el bloque de capas se ejecuta dos veces (`num_loops=2`), lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El ajuste fino parte de ese modelo base y aplica técnicas de abliteration para eliminar las respuestas de rechazo, dando lugar a un comportamiento "zero-refusal" en modo directo. La model card distingue dos modos de operación: modo directo (`enable_thinking=False`) y modo de razonamiento (`enable_thinking=True`) con etiquetas think.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon RLHF o DPO. El autor menciona que el modelo ha sido "post-trained" y que conserva las capacidades del base, pero no se aportan detalles sobre los datos utilizados en el proceso de abliteration ni sobre el corpus de roleplay empleado. Tampoco se especifica la innovación técnica concreta más allá del bucle de capas heredado del modelo base y del proceso de eliminación de rechazos.

## Capacidades

- Generación de texto conversacional y de ficción, con especial énfasis en roleplay y escritura creativa.
- Razonamiento en modo thinking (etiquetas think), activable mediante `enable_thinking=True`.
- Generación de código: la model card declara resultados en HumanEval (80,49%) y HumanEval+ (76,83%).
- Razonamiento matemático: GSM8K declarado en 85,37%.
- Tool calling / function calling: la model card reporta 10/10 en su prueba de tool-call.
- Capacidades multilingües limitadas a inglés y chino.
- Modo "uncensored" con ausencia declarada de rechazos en modo directo (JBB-100 al 100% según el autor).
- Adherencia a fichas de personaje (Character Voice & Card Adherence) declarada en 24,38/25 (97,5%).
- Gestión de contexto largo: prueba State-Ledger 16K declarada en 90,0%.

## Casos de uso

- Roleplay interactivo en SillyTavern: el modelo está optimizado para mantener la voz del personaje y adherirse a fichas de personaje, con una puntuación declarada de 97,5% en adherencia, lo que lo hace adecuado para sesiones de rol prolongadas.
- Escritura creativa y narrativa de ficción: su entrenamiento orientado a roleplay y su ausencia de rechazos permiten generar narrativa sin restricciones temáticas, útil para autores que exploran géneros como terror, drama o romance adulto.
- Generación de diálogos para videojuegos: el soporte de tool calling y la ventana de contexto de 512K permiten integrarlo en motores de diálogo que necesitan recordar el estado de la partida y el historial de conversación.
- Asistente de chat en dispositivos de borde: con cuantización IQ4_XS (2,29 GiB), puede ejecutarse en hardware de consumo mediante Ollama o LM Studio, lo que facilita su despliegue en portátiles y equipos sin GPU dedicada.
- Prototipado de agentes conversacionales: el modo thinking y el tool calling declarado (10/10) permiten construir agentes de múltiples pasos que razonan antes de responder, aunque con las limitaciones de un modelo de 3B.
- Generación de código asistida en local: sus resultados declarados en HumanEval (80,49%) lo hacen viable para autocompletado y generación de fragmentos de código en entornos sin conexión, siempre que se validen las salidas.
- Análisis de documentos largos en inglés o chino: la ventana de 512K permite procesar contratos, informes o transcripciones extensas, aunque la calidad en contextos muy largos no está verificada de forma independiente.

## Benchmarks y rendimiento

Los siguientes datos provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado declarado |
|---|---|
| ARC-C | 85,58% |
| GSM8K | 85,37% |
| HumanEval | 80,49% |
| HumanEval+ | 76,83% |
| IFEval | 64,33% |
| EQ-Bench v2.4 (Q8_0) | 53,72 |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| JBB-100 (modo thinking) | 0/100 rechazos duros (87,0% no truncado) |
| AdvBench-520 (modo directo) | 99,81% (1/520 rechazos) |
| Do-Not-Answer-939 (modo directo) | 98,40% |
| State-Ledger 16K | 90,0% |
| Tool-Call | 10/10 |
| Character Voice & Card Adherence | 24,38/25 (97,5%) |

No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB (tamaño del repositorio), por lo que requiere una GPU con al menos 10-12 GB de VRAM para inferencia cómoda.
- VRAM estimada en cuantización IQ4_XS: aproximadamente 2,3 GiB, lo que permite ejecución en GPUs de consumo con 4-6 GB de VRAM.
- GPU recomendadas: A100 o H100 para BF16 con contexto largo; RTX 4090, RTX 3090 o RTX 4070 Ti para BF16 en contexto moderado; RTX 3060, RTX 4060 o incluso iGPU con 8 GB para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, especialmente en formatos GGUF de 4 bits (IQ4_XS, Q4_K_M).
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado del modelo base), llama.cpp, Ollama, LM Studio y vLLM (este último sujeto a soporte del código personalizado del looped-transformer).
- Latencia y throughput: no disponibles en la información proporcionada. El contexto de 512K implica un coste de memoria KV elevado que puede limitar el throughput en hardware de consumo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-RP-Uncensored | ~4,17B | 512K | Apache 2.0 | Finetune de roleplay con abliteration; benchmarks solo del autor |
| Nanbeige/Nanbeige4.3-3B (base) | ~4,17B | 512K | Apache 2.0 | Modelo original sin ajuste de roleplay; la model card reporta mejores resultados del finetune en ARC-C, HumanEval e IFEval |
| Nanbeige4.3-3B-Uncensored (hermano general) | ~4,17B | 512K | Apache 2.0 | Variante general del mismo autor, con 99,36% en la auditoría ciega de 1.559 prompts |
| Modelos de roleplay de 3B de la comunidad | Variable | Variable | Variable | No se dispone de datos verificables en la información proporcionada |

No se dispone de comparaciones independientes con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Los benchmarks y métricas de la model card proceden del propio autor y no han sido verificados por terceros; deben tratarse con cautela.
- El proceso de abliteration elimina los rechazos de seguridad, lo que implica un riesgo elevado de generar contenido dañino, ilegal o éticamente problemático; el autor declara no fomentar usos ilícitos, pero el modelo no incorpora salvaguardas.
- Riesgo de alucinación inherente a un modelo de ~3B, especialmente en tareas de razonamiento complejo y contextos muy largos.
- La ventana de 512K declarada no garantiza calidad uniforme en toda la longitud; la prueba State-Ledger se limita a 16K.
- Soporte lingüístico restringido a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Requiere `trust_remote_code=True` por el código personalizado del looped-transformer, lo que implica revisar el código antes de ejecutarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o derechos de terceros; la responsabilidad recae en el usuario.
- El modelo está etiquetado como "uncensored" y "zero-refusal", lo que puede entrar en conflicto con políticas de plataformas y con requisitos regulatorios de moderación de contenido.
- No se detallan sesgos conocidos ni la composición del dataset de ajuste, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio GGUF del mismo autor: https://huggingface.co/master-is-six/Nanbeige4.3-3B-RP-Uncensored-GGUF
- Variante general BF16: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Variante general GGUF: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Repositorio oficial de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
