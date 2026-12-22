# kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF

## Resumen

Ling-3.2-air-ROCmFP4-STRIX-GGUF es una cuantización GGUF en formato ROCmFP4 del modelo inclusionAI/Ling-3.2-air, publicada por el usuario kingjones777 y optimizada específicamente para el chip AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151). El modelo base es un MoE de 124.000 millones de parámetros totales con 5,5.000 millones activos por token, entrada de visión y una ventana de contexto de 262.144 tokens.

La relevancia de esta publicación radica en que permite ejecutar un modelo de 124B en hardware AMD de consumo (128 GB de memoria unificada) con un rendimiento medido de 597,3 tok/s en procesamiento de prompt y 44,7 tok/s en generación en el prompt de 1.641 tokens. La cuantización usa una matriz de importancia de bartowski/Ling-3.2-air-GGUF, con cabeza de salida y embeddings en Q6_K, bloque de predicción multi-token en Q8_0 y pesos de router y convolución en F32.

El repositorio contiene el archivo de modelo (69,81 GB) y un proyector de visión bf16 (0,88 GB), y está pensado para usarse con el runtime Super Roc (release 0.25.0). Hereda la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE con atención lineal KDA y MLA); 42 capas en grupos de seis (cinco KDA + una MLA), las dos primeras densas; 512 expertos, 8 activos por token, más un experto compartido; una capa de predicción multi-token; vocabulario de 157.184 tokens |
| Parametros totales | 124.000 millones (127.486.405.600 según metadatos del Hub) |
| Parametros activos | 5.500 millones por token |
| Longitud de contexto | 262.144 tokens (modelo base); el ejemplo de servicio usa 32.768 |
| Tipos de cuantizacion | ROCmFP4 STRIX (Q4_0 con matriz de importancia); cabeza de salida y embeddings en Q6_K; bloque MTP en Q8_0; router y convolución en F32; proyector de visión bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo) + GGUF bf16 (proyector de visión) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura bailingmoe3, un transformer de mezcla de expertos con 42 capas organizadas en grupos de seis: cinco capas de atención lineal KDA seguidas de una capa de atención multi-head latent (MLA). Las dos primeras capas son densas. Cada token activa 8 de los 512 expertos, además de un experto compartido, lo que da 5,5B parámetros activos sobre 124B totales. Incluye una capa de predicción multi-token (MTP) y un vocabulario de 157.184 tokens.

Esta publicación es una cuantización, no un entrenamiento nuevo: se generó con la herramienta `superroc-quant` en modo STRIX a partir del modelo BF16, usando la matriz de importancia de bartowski/Ling-3.2-air-GGUF (revisión 2073edb5). Los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas en formato de chat (etiquetas think mencionadas en la model card, con opción de desactivarlas).
- Generación de código (medida a 42,8 tok/s en 6 prompts).
- Comprensión de imágenes (pipeline image-text-to-text, con proyector de visión bf16).
- Tool calling / function calling: 6/6 llamadas correctas en la prueba del autor; soporta llamadas requeridas y automáticas.
- Reutilización de caché de prompt en conversaciones largas (3.155 de 3.178 tokens reutilizados en la prueba de servicio).
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada y mantiene 44,7 tok/s de generación, suficiente para interacción en tiempo real sin GPU discreta.
- Programación asistida en local: genera código a 42,8 tok/s y soporta tool calling, lo que permite integrarlo en flujos de edición de código con llamadas a herramientas.
- Análisis de documentos técnicos largos: con 262.144 tokens de contexto y buena perplejidad en documentos de 11.467 tokens leídos en una pasada dentro de la plantilla de chat (5,8808), es adecuado para resumir o consultar documentación extensa.
- Preguntas sobre imágenes: el proyector de visión bf16 permite consultas image-text-to-text, útil para descripción de capturas, diagramas o documentos escaneados.
- Agentes con múltiples pasos: el soporte de tool calling y la reutilización de caché de prompt facilitan bucles de agente con contexto acumulado.
- Evaluación de cuantizaciones en hardware AMD: el repositorio sirve como referencia reproducible para comparar ROCmFP4 frente a Q4_0 estándar en gfx1151.
- Despliegue de un endpoint compatible con OpenAI mediante Super Roc (`--served-model-name ling-3.2-air`).

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, Super Roc 0.25.0, una petición a la vez, temperatura 0, caché de prompt fría:

| Medicion | ROCmFP4 STRIX | Q4_0 stock |
|---|---:|---:|
| Procesamiento de prompt, 1.641 tokens | 597,3 tok/s | 612,5 tok/s |
| Procesamiento de prompt, 13.837 tokens | 534,5 tok/s | 563,1 tok/s |
| Procesamiento de prompt, 27.727 tokens | 463,3 tok/s | 483,8 tok/s |
| Generación tras esos prompts (hasta 256 tokens) | 44,7 / 39,1 / 36,0 tok/s | 36,1 / 32,5 / 30,2 tok/s |
| Generación de código, 6 prompts, media (rango) | 42,8 tok/s (42,8-42,9) | 34,8 tok/s (34,7-34,8) |
| Llamadas a herramienta correctas | 6/6 | 6/6 |
| Perplejidad, documento técnico de 11.467 tokens en plantilla de chat | 5,8808 | 5,8345 |
| Perplejidad en ventanas independientes de 512 tokens (texto sin plantilla) | 12,37 | 12,54 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo de modelo ocupa 69,81 GB y el proyector de visión 0,88 GB; se necesita al menos ~71 GB de memoria para cargar todo en GPU. El autor lo probó en un Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) es el objetivo principal. Hay una build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPU de consumo: no cabe en GPUs consumer con menos de 71 GB de VRAM; en GPUs con menos memoria el runtime puede mantener algunas capas en memoria del sistema a menor velocidad.
- Despliegue: Super Roc (release 0.25.0 o superior) es el runtime probado; otros runtimes no se han probado con estos archivos.
- Latencia y throughput: 597,3 tok/s de procesamiento de prompt y 44,7 tok/s de generación en el prompt de 1.641 tokens; la decodificación especulativa con la capa MTP propia del modelo redujo la generación a 37,5 tok/s frente a 44,7 tok/s, por lo que no se usa en el comando de servicio recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-air-ROCmFP4-STRIX-GGUF | 124B totales / 5,5B activos | 262.144 | MIT | GGUF para Super Roc (AMD Strix Halo) |
| Ling-3.2-air (base, BF16) | 124B totales / 5,5B activos | 262.144 | MIT | Hugging Face (inclusionAI) |
| Ling-3.2-air-GGUF (bartowski) | 124B totales / 5,5B activos | 262.144 | MIT | GGUF estándar (Q4_0 y otras) |
| Ling-3.0-flash | no disponible | no disponible | no disponible | misma familia bailingmoe3 según la model card |

## Limitaciones y advertencias

- Solo está probado con Super Roc 0.25.0; otros runtimes (llama.cpp, vLLM, Ollama, TGI) no se han validado con estos archivos.
- La cuantización ROCmFP4 está orientada a gfx1151; en otras GPUs AMD solo hay una build de vista previa sin velocidades publicadas.
- Las llamadas a herramienta forzadas (`tool_choice: "required"` o función con nombre) no se aplican en esta familia: si el modelo responde sin llamada, el servidor devuelve HTTP 502 con `tool_choice_unsatisfied`.
- La decodificación especulativa con la capa MTP del modelo empeora la velocidad en este hardware (37,5 frente a 44,7 tok/s).
- Sin la plantilla de chat, la precisión cae a partir de unos 7.000 tokens en una sola lectura; para entradas largas hay que usar la plantilla de chat.
- La perplejidad del archivo ROCmFP4 (5,8808) es ligeramente peor que la del Q4_0 stock (5,8345).
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card.
- Licencia MIT: permite uso comercial con atribución, pero el modelo base y los archivos derivados deben conservar la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- GGUF de referencia (bartowski): https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Release 0.25.0: https://github.com/kingjones30/superroc/releases/tag/v0.25.0
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Documentación del modelo en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/models/ling-3.2-air/README.md
