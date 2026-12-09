# Altworld/Hemmingway-1

## Resumen

Hemmingway-1 es un modelo de lenguaje de 27 000 millones de parámetros desarrollado por Hemmingway AI (Pty) Ltd, una empresa sudafricana, mediante ajuste fino supervisado sobre Qwen3.8-27B. Su objetivo declarado no es competir en razonamiento generalista, sino especializarse en escritura cotidiana: mensajes, correos, notas a compañeros de trabajo y comunicaciones administrativas. El modelo se presenta como una alternativa que entrega el texto directamente, sin preámbulos, listas de opciones ni comentarios meta que el usuario deba filtrar.

El modelo emplea la arquitectura del Qwen3.8-27B subyacente (transformer denso con atención completa, etiquetado internamente como `qwen3_5_text` en los tags de Hugging Face) y conserva su ventana de contexto de 262 144 tokens. El repositorio ocupa 54,7 GB en formato safetensors, con 26 895 998 464 parámetros reales según el archivo de pesos.

La relevancia actual del modelo reside en su enfoque: en lugar de optimizar para benchmarks académicos, el autor publica evaluaciones propias orientadas a comunicación interpersonal (CommunicationBench, human-likeness) y a inteligencia emocional (EQ-Bench 4), donde reporta resultados competitivos frente a modelos propietarios de mayor tamaño. La licencia CC BY-NC 4.0 restringe el uso comercial sin acuerdo previo, lo que limita su adopción en producción empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B; tag interno `qwen3_5_text`) |
| Parametros totales | 26 895 998 464 (aproximadamente 27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-NC 4.0 (uso no comercial libre; uso comercial mediante acuerdo) |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 54,7 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | Transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Hemmingway-1 es un ajuste fino del modelo Qwen3.8-27B, por lo que hereda su arquitectura transformer densa con atención completa y su tokenizador. No se documenta en la model card ningún cambio estructural respecto al modelo base: no hay mezcla de expertos, ni capas de estado recurrente, ni mecanismos de atención lineal. El tag `qwen3_5_text` sugiere que el checkpoint base pertenece a la familia Qwen 3.5/3.8 en su variante exclusivamente textual, sin torre de visión.

El entrenamiento se describe únicamente como ajuste fino orientado a escritura conversacional cotidiana. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o preferencias sintéticas. Tampoco se detallan hiperparámetros ni la infraestructura utilizada. La única innovación técnica destacable es de producto, no de arquitectura: el modelo está optimizado para evitar el formato de "memo" (preámbulos, opciones múltiples y notas explicativas) y devolver directamente el texto solicitado, algo que el autor mide con una métrica propia de "wrapped responses".

## Capacidades

- Generación de texto conversacional en inglés con estilo natural y registro cotidiano.
- Redacción de mensajes, correos y comunicaciones administrativas (propietarios, trabajo, trámites).
- Escritura creativa y narrativa: la model card reporta resultados en StoryBench, aunque el propio autor reconoce que pierde frente a modelos especializados en narrativa hostil y turnos largos de historia.
- Razonamiento emocional y adaptación de tono: evaluado en EQ-Bench 4, donde el autor reporta tercer puesto.
- Conversación multi-turno con ventana de contexto de 262 144 tokens.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los tags), lo que permite usarlo con el SDK de OpenAI apuntando a la API del proveedor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe limitada al inglés según el campo `language` de la model card.

## Casos de uso

- Redacción de comunicaciones administrativas: el modelo genera directamente el texto para un propietario, una reclamación o un trámite, sin preámbulos ni opciones, lo que encaja con su optimización declarada para "entregar el mensaje, no un memo".
- Correos profesionales cotidianos: actualizaciones a compañeros, solicitudes internas y respuestas delicadas donde el tono importa más que la extensión; el ajuste en inteligencia emocional (EQ-Bench 4) respalda esta aplicación.
- Asistente de escritura integrado en aplicaciones de mensajería: gracias a la ventana de 262 144 tokens puede mantener el hilo de una conversación larga y reescribir borradores con contexto completo.
- Generación de ficción y narrativa breve: la model card reporta resultados en StoryBench a la altura de modelos mayores, útil para autores que necesitan borradores rápidos en inglés.
- Moderación de tono y reescritura: reescribir mensajes potencialmente conflictivos para suavizar el registro, aprovechando la capacidad de "leer la sala" medida en benchmarks de inteligencia emocional.
- Despliegue self-hosted para investigación en estilística: al publicarse en safetensors y con licencia no comercial, sirve para estudiar cómo el ajuste fino sobre un modelo base grande altera el estilo de escritura sin cambiar la arquitectura.
- Prototipado mediante API compatible con OpenAI: el proveedor ofrece endpoint en `https://hemmingway.io/v1` con crédito inicial de 0,50 USD, útil para evaluar el modelo sin GPU propia antes de decidir un despliegue local.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de evaluaciones internas del autor (CommunicationBench, human-likeness, EQ-Bench 4 y StoryBench). No se publican resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| CommunicationBench (interno, 80 peticiones, comparación por pares) | Primer puesto; +50 puntos sobre GPT-6 Astra según el autor | Benchmark propietario, no reproducible de forma independiente |
| Human-likeness (interno) | +26 puntos sobre el siguiente modelo | Mismo protocolo de comparación por pares ciego |
| Categoría "hard asks" | 72% frente a 9% de GPT-6 Astra | Subconjunto del benchmark interno |
| EQ-Bench 4 (público) | Tercer puesto, por delante de GPT-5.5, Opus 4.7 y Opus 4.8; a 12 puntos del primero | Benchmark externo, ejecutado con su propio harness |
| StoryBench | Nivel de Kimi K3; +504 puntos sobre el modelo base Qwen3.8-27B | Benchmark interno según la model card |
| Velocidad de generación (app alojada, noviembre 2026) | 382 tokens/s de mediana | Medición del servicio alojado, no de inferencia local |

Advertencia: salvo EQ-Bench 4, todos los resultados proceden de arneses propios del autor y no han sido verificados por terceros.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 54 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 27-30 GB, viable en una RTX 4090 de 24 GB solo con cuantización de 4 bits (no publicada oficialmente) o mediante offloading.
- GPU recomendadas: A100 80 GB, H100 80 GB o dos RTX 4090/5090 en paralelo con tensor parallelism. Para contexto completo de 262 144 tokens la caché KV exige memoria adicional considerable.
- Cabe en GPU de consumo: solo con cuantizaciones agresivas no oficiales; el repositorio no publica GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa sin conversión manual.
- Opciones de despliegue: vLLM (el autor documenta `vllm serve Altworld/Hemmingway-1 --max-model-len 262144`), Transformers con `device_map="auto"`, y la API alojada compatible con OpenAI en `https://hemmingway.io/v1`.
- Latencia y throughput: el autor reporta 382 tokens/s de mediana en su servicio alojado; no hay datos publicados de throughput en hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Hemmingway-1 | 27B | 262 144 | CC BY-NC 4.0 | Escritura cotidiana, tono humano | Pesos en HF + API |
| Qwen3.8-27B (base) | 27B | No disponible en la informacion | Segun Qwen | Modelo generalista | Pesos en HF |
| Hemmingway-1.5 | No disponible | No disponible | No disponible en la informacion | Sucesor; detector de IA superado 9 de 10 veces segun el autor | Pesos en HF |
| Hemmingway-1-Unlocked | No disponible | No disponible | No disponible en la informacion | Ficcion 18+ sin censura, SillyTavern | Pesos en HF |

La model card menciona comparaciones con Fable 5.1, GPT-6 Astra, Kimi K3, GLM-5.3, Grok 4.6 y DeepSeek V4 Pro, pero no aporta sus parámetros, contexto ni licencias, por lo que no es posible construir una comparativa técnica completa con ellos.

## Limitaciones y advertencias

- Sesgos: no se documenta ninguna evaluación de sesgos demográficos, políticos o culturales; al derivar de Qwen3.8-27B hereda los sesgos del modelo base, que tampoco se detallan.
- Alucinación: no hay datos publicados sobre tasas de alucinación; el enfoque en escritura cotidiana reduce la exposición a errores factuales, pero no la elimina en tareas de recuperación de información.
- Idioma: soporte exclusivo de inglés según el campo `language`; no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: CC BY-NC 4.0 prohíbe el uso comercial sin acuerdo previo con Hemmingway AI (Pty) Ltd; esto descarta su uso en productos comerciales sin negociación.
- Benchmarks no verificados: la mayoría de resultados provienen de arneses internos del autor y no son reproducibles de forma independiente.
- Formato: solo se publican safetensors; no hay GGUF, AWQ ni GPTQ oficiales, lo que complica el despliegue en hardware de consumo.
- Modelo sucesor: el autor recomienda Hemmingway-1.5 como versión por defecto en su API, lo que sugiere que Hemmingway-1 queda en segundo plano para nuevos despliegues.
- Contexto largo: aunque la ventana es de 262 144 tokens, no se documenta la calidad de recuperación en contextos extensos ni el coste de memoria asociado.

## Enlaces

- Pesos en Hugging Face: https://huggingface.co/Altworld/Hemmingway-1
- Modelo sucesor Hemmingway-1.5: https://huggingface.co/HemmingwayAI/Hemmingway-1.5
- Variante sin censura: https://huggingface.co/HemmingwayAI/Hemmingway-1-Unlocked
- Sitio del producto: https://hemmingway.io
- Aplicaciones: https://hemmingway.io/apps/
- Plataforma API y claves: https://hemmingway.io/platform/#keys
- Documentación de la API: https://hemmingway.io/docs/
- Benchmark de velocidad: https://hemmingway.io/speed/
- Repositorio de código: https://github.com/lukeckprobierts/Hemmingway-1
- Product Hunt: https://www.producthunt.com/products/hemmingway-ai
- Sobre la empresa: https://hemmingway.io/about/
- Hemmingway Unlocked (SillyTavern): https://wise.hemmingway.io/
