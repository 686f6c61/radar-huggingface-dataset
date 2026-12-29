# FabrykaAI/Wrobel-Cwir-1.7B-v0.4

## Resumen

Wrobel-Cwir-1.7B-v0.4 es un checkpoint de investigación en desarrollo (work in progress) publicado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un fine-tune supervisado completo de SlayerLab/Wrobel-Cwir-1.7B-v0.3, que desciende de la familia LiquidAI/LFM3-1.7B-Base, y está orientado a funcionar como agente autónomo de ingeniería de software dentro de entornos de tool calling multi-turno (concretamente el arnés Oh-My-Pi / OMP y runtimes compatibles con la API de herramientas de OpenAI). Es un modelo Polish-first (polaco como idioma principal, con inglés como secundario) de 1.728.801.536 parámetros (1,73B) con embeddings de entrada y salida atados.

La arquitectura es Lfm3ForCausalLM, con 24 capas e intercalado híbrido de convolución de corto alcance con compuerta (ShortConv) y atención de consultas agrupadas (GQA), con tamaño oculto de 2048. El entrenamiento se hizo en una sola NVIDIA H200 en bf16, con ventana máxima de 32.768 tokens, 34 pasos de optimizador (2 épocas × 17 pasos), tasa de aprendizaje máxima 2e-5 con decaimiento coseno y pérdida solo sobre turnos del asistente.

Su relevancia es principalmente metodológica: el autor publica deliberadamente un checkpoint que no supera su umbral interno de liberación (exigía ≥7/10 tareas superadas en un bucle real de OMP y obtuvo 5/10, aproximadamente 2–3/10 tras revisión de contenido), junto con todos los resultados negativos. La mejora de v0.4 sobre v0.3 es de "cultura de trabajo" como agente (10/10 sesiones completadas solas frente a 6/10, 0 bucles frente a 3, y unas 48 llamadas a herramientas frente a 1.229), no de tasa de éxito en tareas reales. El propio autor señala que LFM3-1.7B-Instruct de LiquidAI pasó 9/10 en el mismo bucle y es claramente superior en OMP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM, híbrida: 24 capas con ShortConv con compuerta + GQA; hidden size 2048 |
| Parametros totales | 1.728.801.536 (1,73B), embeddings de entrada/salida atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens de entrenamiento (secuencias mayores filtradas, nunca truncadas) |
| Tipos de cuantizacion | no disponible en este repo; versiones GGUF en SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF |
| Idiomas soportados | pl (principal), en |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de la familia Lfm3: 24 capas con convolución de corto alcance con compuerta (ShortConv) combinadas con atención de consultas agrupadas (GQA), tamaño oculto 2048 y 1,73B parámetros. Proviene de la cadena de linaje LiquidAI/LFM3-1.7B-Base → SlayerLab/Wrobel-1.7B-Preview → 1.7B-v0.2 → 1.7B-v0.3 → multi-turn SFT v0.4 (32K). El SHA256 de los pesos iniciales (v0.3, bf16) es d656754947043e30133239d48a5a15b7fb8c62ed4081c187fed0d06fb4586dcd y el de los pesos publicados (v0.4, bf16) es 1bd322511f3926d6950a3d2e0fc8f103449f3ddeb96d07f966ac73835fd00eb8.

El fine-tune supervisado fue completo (todos los parámetros, bf16) con tasa de aprendizaje máxima 2e-5, decaimiento coseno, warmup 0.10, acumulación de gradiente 16 (micro-batch 1), 34 pasos de optimizador, longitud máxima 32.768, gradient checkpointing, entropía cruzada solo en turnos del asistente y semilla 20261223. El conjunto de datos está congelado: 263 conversaciones de entrenamiento y 9 de validación, cuyas 272 respuestas del asistente fueron generadas íntegramente por un profesor de pesos abiertos, meta-models/Muse-Glimmer-30B@1b461a26 (Apache-2.0 más política de uso del autor); no hay salidas de modelos cerrados. Las familias de tareas incluyen code_edit_lark (54 filas), general (50, con gsm8k, ARC e instrucciones estilo IFEval; 29 en inglés y 21 en polaco), delegate (29), ask_design (28), chat_pl (21), web_lookup (19), html_game_fix (15), skill_read (15), identity (13 + 11), subagent_close (6) y chat_to_task (2). Las fuentes de prompts incluyen openai/gsm8k (MIT), allenai/ai2_arc (CC BY-SA 4.0), OpenAssistant/oasst2 (Apache-2.0) y lmarena-ai/arena-webdev-preferences (CC BY 4.0, solo prompts traducidos al polaco). El checkpoint publicado es el final (paso 34, fin de época 2).

## Capacidades

- Generación de texto conversacional multi-turno orientada a agentes, con plantilla de chat dual-think incluida (chat_template.jinja) y enable_thinking = False en el entrenamiento.
- Tool calling y function calling en runtimes compatibles con OpenAI y en el arnés Oh-My-Pi (OMP).
- Edición de código dentro de OMP: leer, editar y ejecutar tests (familia code_edit_lark).
- Delegación y cierre de subagentes (familias delegate y subagent_close).
- Búsqueda web (familia web_lookup) y lectura de instrucciones skill:// (familia skill_read).
- Preguntas de aclaración antes de suponer (familia ask_design).
- Razonamiento y formato de respuesta con ejemplos de gsm8k, ARC e instrucciones estilo IFEval.
- Conversión de chat en tarea (chat_to_task) y reparación de juegos HTML (html_game_fix).
- Identidad de modelo propia: "Fabryka AI - Slayer Lab".
- Multilingüe pl/en, con polaco como idioma principal.

## Casos de uso

- Agente de edición de código en un arnés local: el modelo puede leer ficheros, editar y ejecutar tests dentro de OMP; es su tarea más representada en los datos (54 de 263 filas de entrenamiento), aunque con tasa de éxito real baja (5/10 en el bucle evaluado y 2–3/10 tras revisión de contenido).
- Orquestación de subagentes: las familias delegate y subagent_close enseñan a delegar trabajo y cerrar subagentes, lo que permite usarlo como coordinador en pipelines ramificados.
- Cliente de tool calling compatible con OpenAI: los tags indican endpoints_compatible, por lo que puede conectarse a runtimes de herramientas estándar.
- Asistente conversacional en polaco: la familia chat_pl (21 filas) y el origen OpenAssistant/oasst2 lo orientan a conversación diaria en polaco.
- Búsqueda web asistida: la familia web_lookup (19 filas) cubre la integración de búsqueda para consultas que requieren información externa.
- Aclaración de requisitos antes de actuar: la familia ask_design (28 filas) entrena al modelo a preguntar en lugar de adivinar, útil en flujos donde un error de suposición es costoso.
- Formulación de tareas a partir convicción conversacional: la familia chat_to_task permite transformar una charla en una tarea estructurada.
- Evaluación y comparación de checkpoints de investigación: al publicarse con resultados negativos y línea base v0.3, sirve como muestra para estudiar SFT multi-turno con datos generados por modelos abiertos.

## Benchmarks y rendimiento

No hay tabla de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos publicados son los de la evaluación interna en el bucle OMP:

| Metrica (10 tareas en bucle real OMP) | Wrobel-Cwir-1.7B-v0.4 | Wrobel-Cwir-1.7B-v0.3 | LFM3-1.7B-Instruct (LiquidAI) |
|---|---|---|---|
| Tareas superadas (sin revisión de contenido) | 5/10 | no disponible | 9/10 |
| Tareas superadas tras revisión de contenido | ~2–3/10 | no disponible | no disponible |
| Sesiones completadas de forma autónoma | 10/10 | 6/10 | no disponible |
| Bucles | 0 | 3 | no disponible |
| Llamadas a herramientas | ~48 | 1.229 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 1,73B parámetros en bf16 serían necesarios aproximadamente 3,5 GB de pesos, más overhead de contexto y caché.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1× NVIDIA H200.
- Encaje en GPU de consumo: no confirmado en la documentación; por tamaño (1,73B) es probable que quepa en tarjetas de consumo, pero no hay dato oficial.
- Opciones de despliegue: Transformers (library_name: transformers) y runtimes compatibles con la API de OpenAI (tag endpoints_compatible); existen cuantizaciones GGUF en SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en bucle OMP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.4 | 1,73B | 32.768 | 5/10 (≈2–3/10 tras revisión) | LFM Open License v1.0 | Hugging Face; GGUF en repo aparte |
| Wrobel-Cwir-1.7B-v0.3 | no disponible (misma familia) | no disponible | 6/10 sesiones completadas, 3 bucles, 1.229 tool calls | no disponible | Hugging Face |
| Wrobel-Cwir-2.5B-v0.4 | 2,46B (36 capas) | no disponible | no disponible | no disponible | Hugging Face |
| LFM3-1.7B-Instruct (LiquidAI) | no disponible | no disponible | 9/10 | no disponible | vendor |

## Limitaciones y advertencias

- Es un checkpoint work in progress (tag wip): no supera el umbral interno de liberación (≥7/10 tareas) y el veredicto interno del autor es "NOT A WIN"; no está destinado a producción.
- La tasa de éxito real es baja: 5/10 en el bucle de 10 tareas y aproximadamente 2–3/10 tras revisión de contenido.
- El modelo proveedor LFM3-1.7B-Instruct supera a este checkpoint en el mismo bucle (9/10), lo que limita su uso como alternativa generalista.
- Huecos conocidos en los datos de entrenamiento: cero tareas de agente en inglés, cero filas para el eje D (informar tras un error persistente de herramienta) y ninguna compuerta sobre el idioma de la respuesta.
- Riesgo de alucinación: no evaluado; solo hay datos de tarea, no de calibración.
- Idiomas: polaco primario e inglés secundario; sin cobertura de otros idiomas.
- Licencia: LFM Open License v1.0 (license: other); las condiciones comerciales no se detallan en la información disponible.
- Los datos provienen de un solo profesor (meta-models/Muse-Glimmer-30B@1b461a26), lo que puede introducir sesgos y limitar la diversidad estilística.
- Requiere código personalizado (tag custom_code) para cargar la arquitectura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FabrykaAI/Wrobel-Cwir-1.7B-v0.4
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Cuantizaciones GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF
- Hermano de 2,5B: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4
- Licencia LFM v1.0: LICENSE (referenciado en el repo)
