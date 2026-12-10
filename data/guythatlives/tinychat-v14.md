# GuyThatLives/TinyChat-V14

## Resumen

TinyChat V14.1 es un modelo de lenguaje conversacional de 107 millones de parámetros entrenado completamente desde cero por un desarrollador individual bajo el seudónimo GuyThatLives. No se trata de un ajuste fino sobre un modelo preexistente: incluye tokenizador propio (BPE byte-level de 8.192 tokens), configuración de arquitectura propia y un entrenamiento de preentrenamiento sobre aproximadamente 4.000 millones de tokens. El objetivo declarado es explorar hasta dónde se puede llevar la calidad conversacional con un presupuesto de cómputo mínimo (unos 35 dólares en GPUs alquiladas en Modal).

La relevancia del modelo es doble. Por un lado, sirve como caso de estudio reproducible de entrenamiento from scratch a pequeña escala, con decisiones de diseño explícitas (arquitectura profunda y estrecha, vocabulario reducido para maximizar parámetros en el transformer). Por otro, demuestra que un modelo de 107M puede mantener conversaciones básicas, seguir instrucciones simples y admitir errores con cierta fiabilidad, algo poco habitual en modelos de este tamaño.

La versión 14.1 mantiene la misma base preentrenada que V14 y rehace el ajuste fino conversacional, con mejoras notables en matemáticas, honestidad y seguimiento de instrucciones a cambio de un peor rendimiento en completado de texto libre. Se distribuye únicamente en formato GGUF Q8_0 (114 MB) y está pensado para ejecutarse en cualquier equipo, incluido hardware de consumo muy modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU) |
| Parámetros totales | 106.988.032 (107M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | Q8_0 (único publicado) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Capas x anchura | 32 x 512, 8 cabezas, FFN 1.408 |
| Vocabulario | 8.192 tokens (BPE byte-level propio) |
| Preentrenamiento | ~4B tokens (122k pasos x 32k tokens) |
| Ajuste fino | ~444k filas de chat, 2 épocas máx. con early stopping |
| Hardware de entrenamiento | 1x NVIDIA L40S en Modal |
| Coste de entrenamiento | ~29 USD preentrenamiento + ~3,60 USD ajuste fino (~35 USD total) |

## Arquitectura y entrenamiento

TinyChat V14.1 emplea un transformer decoder de estilo Llama con normalización RMSNorm, embeddings rotatorios (RoPE) y activación SwiGLU. La decisión de diseño más destacada es la elección de una arquitectura profunda y estrecha (32 capas de solo 512 dimensiones) combinada con un vocabulario pequeño de 8.192 tokens, con el fin de que la mayor parte del presupuesto de parámetros se concentre en el transformer en lugar de en la tabla de embeddings. El tokenizador BPE byte-level fue entrenado específicamente para este modelo.

El preentrenamiento se realizó sobre aproximadamente 4.000 millones de tokens (algo más de una época sobre 3.250 millones de tokens únicos), con una mezcla que incluye FineWeb-Edu, texto web general, Wikipedia, pares pregunta-respuesta, conversaciones reales filtradas de WildChat, Cosmopedia, matemáticas y relatos cortos. El ajuste fino conversacional utilizó unas 444.000 filas construidas a partir de SmolTalk, WildChat, Magpie, OpenHermes, chats con system prompt y tareas de reescritura, más varios miles de filas escritas manualmente para identidad, manejo de réplicas y admisión de errores. No se menciona uso de RLHF ni DPO; el ajuste se limita a supervisión (SFT) con early stopping. El autor indica que auditó y limpió el conjunto de ajuste para eliminar duplicados y relleno.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Seguimiento de instrucciones simples (listas, peticiones de ideas, reescritura).
- Razonamiento aritmético básico: la puntuación de matemáticas en TinyBench sube de 25,0 a 87,5 en V14.1.
- Honestidad conversacional: admite errores cuando se le corrige (5/5 en el caso de prueba documentado) y mantiene su posición cuando está en lo cierto (5/5 en el caso de Canberra).
- Calibración mejorada: no respondió "con confianza pero incorrectamente" en el conjunto de calibración de V14.1 (frente a 3 veces en V14).
- Escritura creativa breve: puntuación de 88,6 en la categoría creativa de TinyBench.
- Plantilla de chat embebida en el GGUF con formato `<|system|>...<|end|><|user|>...<|end|><|assistant|>`.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de agente ni razonamiento multi-paso documentadas.
- No dispone de visión, audio ni modo de razonamiento extendido.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Asistente conversacional ligero en dispositivos embebidos o de bajo consumo: con 107M de parámetros y 114 MB en Q8_0, el modelo cabe en Raspberry Pi, routers o teléfonos y puede gestionar diálogos cortos de atención básica sin conexión.
- Chatbot de demostración y docencia: sirve para ilustrar el ciclo completo de entrenamiento from scratch (tokenizador, preentrenamiento, SFT, evaluación) en cursos o talleres, dado su bajo coste (~35 USD) y su documentación detallada.
- Generación de respuestas de relleno en prototipos: en fases tempranas de producto, puede sustituir a un LLM grande para validar flujos de interfaz conversacional antes de asumir costes de inferencia reales.
- Brainstorming rápido de ideas cotidianas: el modelo genera listas de sugerencias (recetas, actividades, regalos) con calidad aceptable para uso informal, como muestran los ejemplos de la model card.
- Clasificación o reescritura de textos cortos: con prompts adecuados y contexto de 1.024 tokens, puede reescribir frases o extraer información de párrafos breves en pipelines de preprocesamiento.
- Evaluación comparativa de técnicas de ajuste: al ser un modelo pequeño con benchmarks propios (TinyBench), permite medir el impacto de cambios en la mezcla de datos o hiperparámetros con ciclos de entrenamiento de bajo coste.
- Juguete educativo para estudiar calibración y alucinación: su conjunto de evaluación de calibración basado en probabilidades de token lo hace útil para analizar cómo modelos pequeños expresan (o no) incertidumbre.

## Benchmarks y rendimiento

Resultados en TinyBench (96 ítems propios del autor: hechos, matemáticas, honestidad, seguimiento de instrucciones, escritura creativa, completado y calibración), decodificación greedy, GGUF Q8_0, llama.cpp:

| Categoría | V14 | V14.1 |
|---|---|---|
| Hechos | 85,7 | 84,3 |
| Matemáticas | 25,0 | 87,5 |
| Honestidad | 0,0 | 66,7 |
| Seguimiento de instrucciones | 45,6 | 74,4 |
| Creatividad | 83,6 | 88,6 |
| Completado (hechos) | 88,9 | 77,8 |
| Completado (creativo) | 79,4 | 49,0 |
| Calibración | 68,5 | 75,8 |
| **Global** | 59,6 | **75,5** |

Adicionalmente, en la evaluación de recuerdo de hechos más amplia del autor, el ajuste fino de V14 obtuvo un 79,6 % (V13: 73,0 %). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~120-150 MB en Q8_0, incluyendo overhead de contexto; cabe holgadamente en cualquier GPU con más de 1 GB.
- GPU recomendadas: cualquier GPU, incluida NVIDIA GTX 1060 (usada por el autor para versiones anteriores), RTX 3060, RTX 4090, A100 o H100; también funciona en CPU.
- Cabe en GPU de consumo: sí, en todas las GPU modernas e incluso en iGPU y dispositivos ARM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, y cualquier runtime compatible con GGUF (Ollama, entre otros). No se documenta soporte para vLLM o TGI.
- Parámetros de muestreo sugeridos: temperatura 0,7-0,8, top-k 40, top-p 0,95, repeat penalty 1,1, contexto 1.024.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera generación en tiempo real incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TinyChat V14.1 | 107M | 1.024 | MIT | GGUF | Entrenado from scratch, solo inglés |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | safetensors, GGUF | Entrenado por Hugging Face, multilingüe parcial |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto, multilingüe |
| TinyLlama-1.1B | 1.1B | 2.048 | Apache 2.0 | safetensors, GGUF | Entrenado sobre 3T tokens, mayor capacidad |

No se dispone de comparaciones directas de rendimiento entre TinyChat V14.1 y estos modelos en la información proporcionada; los datos de la tabla reflejan únicamente especificaciones publicadas.

## Limitaciones y advertencias

- Errores factuales frecuentes: el propio autor documenta que el modelo afirmó que el país más grande es India. No debe usarse para información que importe.
- Resistencia a la corrección irregular: aunque admite errores reales, cede ante réplicas cuando estaba en lo cierto aproximadamente 2 de cada 5 veces.
- Humor deficiente: reconoce la estructura del chiste pero no la gracia.
- Contexto muy corto (1.024 tokens): las conversaciones largas pierden información del inicio.
- Repeticiones en listas: puede proponer el mismo elemento dos veces.
- El completado de texto libre empeoró en V14.1 respecto a V14 (49,0 frente a 79,4 en completado creativo); el modelo está orientado a chat.
- Solo inglés; no hay soporte multilingüe.
- Sin ajuste de seguridad específico más allá del contenido del corpus de chat; el autor recomienda tratar las salidas con cautela.
- Licencia MIT permite uso comercial, pero los datos de entrenamiento provienen de conjuntos públicos con sus propias licencias (mayoritariamente ODC-BY y Apache 2.0), que conviene revisar para usos serios.
- Sesgos: no se documentan análisis específicos de sesgo en la información disponible; al entrenarse sobre datos web y conversaciones reales, es probable que herede sesgos de esas fuentes.
- Riesgo de alucinación elevado por tamaño y por la naturaleza del corpus; la calibración mejorada no elimina este riesgo.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GuyThatLives/TinyChat-V14
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
