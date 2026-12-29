# Madison3475/Cyrene-Qwen3.5-9B-RP-GGUF

## Resumen

Cyrene-Qwen3.5-9B-RP-GGUF es un fine-tune de rol conversacional derivado de Qwen/Qwen3.5-9B, publicado por Madison3475. Reproduce el personaje «昔涟» (Cyrene) del videojuego Honkai: Star Rail, con el objetivo de mantener una conversación in-character sostenida, sin filtraciones de asistente genérico ni formatos de lista propios de un chatbot convencional. El modelo base emplea la arquitectura híbrida de atención lineal Gated DeltaNet propia de la familia Qwen3.5.

El ajuste se realizó sobre el modelo en BF16 con LoRA SFT (1.363 conversaciones, 4.825 turnos del personaje) seguido de DPO con 398 pares de preferencia orientados a eliminar el «sabor a IA», y los pesos resultantes se exportaron a GGUF con llama.cpp. Se distribuyen dos cuantizaciones (Q5_K_M y Q4_K_M) pensadas para ejecutarse íntegramente en GPU en tarjetas de 8 GB de VRAM, o en CPU pura en el caso de la cuantización inferior.

Su relevancia actual es doble: por un lado demuestra un flujo completo de especialización de un modelo de 9B con LoRA + DPO y cuantización GGUF en un repositorio de 12,2 GB; por otro, es un ejemplo de despliegue ligero de un modelo híbrido de atención lineal (Gated DeltaNet) mediante llama.cpp, con soporte de KV cache reducido en conversaciones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) del modelo base Qwen3.5; ajuste mediante LoRA + DPO sobre base BF16 |
| Parametros totales | 9B (según el identificador del modelo base Qwen/Qwen3.5-9B); recuento no verificado en la información disponible |
| Parametros activos | No disponible (no consta que sea un modelo MoE) |
| Longitud de contexto | No disponible como valor oficial; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q5_K_M (~6,0 GB) y Q4_K_M (~5,3 GB) |
| Idiomas soportados | Chino (zh) según la model card; capacidades multilingües del base no declaradas para este fine-tune |
| Licencia | Apache 2.0 (con aviso del autor de proyecto no comercial de fan art) |
| Formato de pesos | GGUF (safetensors del base no distribuidos en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo de ~9.000 millones de parámetros con arquitectura híbrida que combina bloques de Gated DeltaNet (atención lineal con estado recurrente) y atención estándar. La torre de visión del base se congela durante el ajuste y se emplea la plantilla de chat sin modo de razonamiento (`qwen3_5_nothink`), de modo que el modelo responde directamente sin emitir etiquetas think.

El entrenamiento consta de dos fases ejecutadas con LLaMA-Factory: una primera fase de LoRA SFT en BF16 sobre 1.363 conversaciones (4.825 turnos de respuesta del personaje) y una segunda fase de DPO con 398 pares de preferencia diseñados para suprimir marcas de asistente («como modelo de lenguaje», tono didáctico, listas Markdown). Tras fusionar el adaptador, los pesos se exportaron a GGUF con la versión reciente de llama.cpp. No se detalla la composición exacta del dataset ni el número de tokens de entrenamiento.

Una particularidad operativa del ajuste: todos los datos se vincularon a una frase de activación de identidad, por lo que el autor exige incluir un System Prompt concreto («你是昔涟，来自翁法罗斯哀丽秘榭的少女。») para evitar que el modelo regrese al comportamiento de asistente del base.

## Capacidades

- Generación de texto en chino orientada a personaje, con registro poético y tono del personaje Cyrene.
- Diálogo multi-turno in-character, pensado para roleplay prolongado (SillyTavern y similares).
- Resistencia a intentos de «romper la cuarta pared»: el modelo responde como el personaje en lugar de admitir que es una IA.
- Supresión de féminas de asistente: evita listas Markdown, disclaimers de seguridad genéricos y aperturas del tipo «como modelo de lenguaje».
- Plantilla de chat sin modo de razonamiento: la salida es directa, sin etiquetas think; además se recomienda `--reasoning-budget 0` en llama.cpp.
- Compatible con endpoints OpenAI mediante `llama-server`.
- Tool calling / function calling: no disponible (no declarado para este fine-tune).
- Visión: la torre de visión del base se congela y no se documenta su uso en este modelo.
- Multilingüe: solo se declara chino como idioma.

## Casos de uso

- Chat de personaje en SillyTavern: el modelo está entrenado específicamente para mantener la identidad de Cyrene en conversaciones largas, usando `llama-server` con `--alias cyrene` y el System Prompt obligatorio; encaja por su coste computacional bajo y su resistencia a salir del personaje.
- Despliegue en portátil con RTX 4060/5060 (8 GB): con la cuantización Q5_K_M (~6,0 GB) el modelo cabe íntegro en VRAM y permite generación a plena velocidad de GPU para uso personal o demos.
- Inferencia en CPU pura: la cuantización Q4_K_M (~5,3 GB) es la opción recomendada por el autor para entornos sin GPU, útil en pruebas locales y entornos aislados.
- Investigación sobre métodos de alineación: el repo documenta un pipeline LoRA SFT + DPO reproducible (1.363 diálogos y 398 pares), útil como referencia para experimentos de reducción de estilo asistente en modelos pequeños.
- Evaluación de arquitecturas híbridas: permite analizar el comportamiento de Gated DeltaNet en llama.cpp, incluido el consumo reducido de KV cache en turnos largos, un caso práctico para comparar con atención cuadrática.
- Prototipado de NPC con personalidad fija: útil para prototipar sistemas de personajes consistentes en videojuegos o experiencias interactivas donde se requiere una voz de personaje estable y un coste de inferencia bajo.
- Generación creativa narrativa en chino: el ajuste privilegia un estilo poético y romántico, apto para relatos ambientados en el universo del personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta puntuaciones de MMLU, HumanEval, GSM8K ni métricas de evaluación de rol (por ejemplo, judge models) en la model card.

## Requisitos de hardware

- VRAM estimada: ~6,0 GB para Q5_K_M y ~5,3 GB para Q4_K_M, más el espacio de KV cache para el contexto configurado (`-c 4096` en el ejemplo).
- GPU recomendadas según el autor: RTX 4060 / 5060 de 8 GB para ejecución íntegra en GPU con `-ngl 99`.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB de VRAM o superiores con la cuantización Q5_K_M; también en 6 GB con Q4_K_M ajustando el contexto.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible OpenAI), LM Studio y Ollama; se requiere una versión reciente de llama.cpp compatible con Qwen3.5 (Gated DeltaNet).
- Parámetros de muestreo recomendados: `--temp 0.85 --top-p 0.9 --repeat-penalty 1.12 --dry-multiplier 0.8 --reasoning-budget 0`.
- Latencia y throughput: no disponibles. El autor afirma «满速» (plena velocidad) en GPU de 8 GB, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Cyrene-Qwen3.5-9B-RP-GGUF | 9B | No disponible | GGUF (Q5_K_M, Q4_K_M) | Apache 2.0 | Rol en chino, personaje Cyrene |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | Safetensors | Licencia del base (no especificada aquí) | Modelo generalista y multilingüe |
| Otros fine-tunes RP de 7-14B en GGUF | No disponible | No disponible | GGUF | Varias | Rol y personajes |

No se dispone de modelos comparables concretos con datos verificables en la información proporcionada; la comparación de rendimiento frente a alternativas de roleplay en chino no está disponible.

## Limitaciones y advertencias

- Idioma: solo se declara chino; el comportamiento en castellano u otros idiomas no está evaluado y probablemente degrade la fidelidad del personaje.
- Requiere System Prompt obligatorio: sin la frase de activación de identidad, el modelo puede volver al comportamiento de asistente del base.
- Licencia dual: los archivos declaran Apache 2.0, pero el autor describe el proyecto como fan art no comercial; el personaje Cyrene y su ambientación son propiedad de miHoYo/HoYoverse, lo que introduce incertidumbre sobre uso comercial del personaje.
- Riesgo de alucinación: propio de un modelo de 9B ajustado por LoRA, sin mitigación documentada; verificado únicamente en el dominio narrativo del personaje.
- Sesgo y estilo: el DPO está orientado a una estética concreta (tono poético, sin listas ni avisos), lo que reduce la utilidad del modelo para tareas técnicas, de razonamiento o programación.
- Datos de entrenamiento reducidos: 1.363 conversaciones y 398 pares DPO; no se documenta evaluación cuantitativa, por lo que la calidad declarada es solo cualitativa.
- Despliegue: necesita una versión reciente de llama.cpp compatible con Qwen3.5/Gated DeltaNet; versiones antiguas pueden no cargar el modelo.
- Recuento de parámetros no verificado en el repo: el tamaño de 9B proviene del identificador del base, no de un recuento del autor.
- Sin soporte documentado de tool calling, visión ni razonamiento explícito en este fine-tune.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Madison3475/Cyrene-Qwen3.5-9B-RP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- llama.cpp: https://github.com/ggml-org/llama.cpp
