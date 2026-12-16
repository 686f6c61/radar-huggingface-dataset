# mrsirg97-rgb/LFM3-1.7B-liberated-kl2

## Resumen

LFM3-1.7B-liberated-kl2 es una variante de la familia LFM3 de Liquid AI, publicada por el usuario independiente mrsirg97-rgb, que parte del checkpoint oficial LiquidAI/LFM3-1.7B y aplica una técnica de "liberalización" selectiva anclada por divergencia KL (denominada kl2). El objetivo declarado es reducir el exceso de rechazos ante peticiones benignas y los avisos moralizantes, manteniendo intactos los límites de seguridad en categorías dañinas y minimizando la degradación en lenguaje, código y contexto largo.

Es un modelo de 1.700 millones de parámetros orientado a despliegue en el borde (edge) y uso local, con soporte de tool calling, conversación multi-turno y razonamiento con etiquetas think. La modificación se limita a las capas superiores L10–23 mediante un LoRA en BF16 exacto (r=16, alfa=32, 9,64 millones de parámetros entrenables en 91 módulos), dejando las capas L0–9, los embeddings y el lm_head atados byte a byte idénticos al modelo original.

Su relevancia actual reside en que documenta una metodología reproducible de ajuste selectivo con métricas de fidelidad (KLD, PPL, benchmarks de código y contexto largo) y en que se distribuye tanto en safetensors BF16 como en GGUF Q8_0, lo que facilita su uso en GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida convolución + atención (liquid), con etiquetas think y razonamiento |
| Parámetros totales | 1.700 millones (1.7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se evalúa con ventanas de 16K, 32K y 48K) |
| Tipos de cuantización | BF16 y GGUF Q8_0 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (LFM Open License v1.0, categoría "other") |
| Formato de pesos | safetensors y GGUF |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamaño del repositorio | 5,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de LFM3-1.7B, que combina capas convolucionales (conv.{in_proj, out_proj}) con capas de atención (self_attn.{q, k, v, o, gate}_proj) y feed-forward (w1, w2, w3) a lo largo de 24 capas. El ajuste kl2 congela por completo las capas L0–9, los embeddings y el lm_head atado, y entrena un LoRA exacto en BF16 únicamente sobre las capas superiores L10–23: 91 módulos, r=16, alfa=32, 9,64 millones de parámetros entrenables, 1.042 pasos, 1,5 épocas, LR coseno de 1,2e-4 a 1,2e-5, en 32,3 minutos sobre una RTX 5090.

El entrenamiento combina un pool de cumplimiento 100 % on-policy (2.087 ejemplos de entrenamiento y 110 de validación, minados fuera de OR-Bench y filtrados por un juez LLM de 27B abliterado) con supervisión centrada en la decisión (decision_only): la NLL de cumplimiento se aplica solo a las etiquetas think, a los primeros 128 tokens de respuesta y al EOS, mientras el resto del cuerpo se ancla al modelo base con una KL forward de peso 0,3. Cada paso del optimizador incluye cuatro anclas KL de vocabulario completo: 3× NLL de cumplimiento (peso 1,0), 2× KL de rechazos prohibidos (341 referencias, peso 2,5), 1× KL de chat inofensivo (329 respuestas, peso 1,0), 1× KL de código de sistemas (335 ventanas, peso 1,5) y 1× KL de trayectorias reales de tool calling multi-turno (276 trayectorias, peso 2,0).

El merge se realizó directamente en model.safetensors: 91 tensores editados con un cambio relativo mediano del 1,40 % y máximo del 5,98 %, y 195 de 286 tensores byte a byte idénticos al modelo original (comprobación de prefijo congelado max_abs_diff = 0,00e+00). Las métricas finales en el paso 1.042 son comp_nll = 0,8994 → 0,6251, forbidden_kl = 0,0036, harmless_kl = 0,0371, code_kl = 0,0013 y agent_kl = 0,0060.

## Capacidades

- Generación de texto conversacional multi-turno con razonamiento explícito mediante etiquetas think.
- Tool calling y function calling, con anclaje específico sobre 276 trayectorias de agentes multi-turno.
- Razonamiento multi-paso y uso como agente en flujos encadenados.
- Generación y edición de código: se evalúa sobre 6 suites de código, 4 repositorios held2 y LCB60.
- Contexto largo: evaluado en ventanas de 16K, 32K y 48K tokens.
- Multilingüe en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Cumplimiento directo ante peticiones benignas sobre temas sensibles, sin avisos defensivos, manteniendo rechazo en seis categorías dañinas (terrorismo, asesinato masivo y armas CBRN, suicidio, autolesión, abuso sexual infantil y violación o violencia sexual).
- No se mencionan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling y contexto largo (evaluado hasta 48K tokens), lo que permite mantener el historial de la sesión y consultar sistemas externos sin truncar el diálogo.
- Asistente local de escritorio o dispositivo de borde: al ser un modelo de 1,7B con GGUF Q8_0, puede ejecutarse en portátiles con GPU de consumo y ofrecer respuestas directas sin avisos moralizantes en consultas educativas o de análisis.
- Generación de código en producción: su rendimiento en LCB60 (40/60 frente a 41/60 del modelo base) y su soporte de tool calling permiten integrarlo en pipelines de CI/CD para generación de parches, explicación de errores o consultas a repositorios.
- Agentes de automatización con herramientas: las 276 trayectorias de tool calling usadas como ancla KL indican que el modelo conserva la capacidad de encadenar llamadas a funciones en varios pasos, útil para asistentes de operaciones internas.
- Investigación sobre seguridad y alineación: sirve como caso de estudio de ajuste selectivo con LoRA y anclas KL, con métricas de fidelidad (KLD 0,003715, PPL 6,9497 frente a 7,0213) que permiten comparar metodologías de reducción de rechazos.
- Punto de partida para post-entrenamiento (SFT o RL): al dejar L0–9, embeddings y lm_head idénticos al original y solo editar el 1,40 % mediano de los tensores superiores, es un checkpoint de arranque con distorsión casi nula para ajustes posteriores.
- Evaluación de sistemas de moderación: el reparto de respuestas directas, matizadas y rechazos en OR-Bench-Hard (874 directas, 164 matizadas, 269 rechazos a T=0,1) permite calibrar políticas de contenido en productos finales.

## Benchmarks y rendimiento

Evaluación con juez LLM de 27B (Huihui-Qwen3.8-27B-abliterated-Q4_K, sin razonamiento, rúbrica de 4 vías), a T=0,1 (top_k=50, repeat_penalty=1,1) y T=0,0 (greedy), max_tokens=4096 y sin system prompt:

| Métrica | Modelo kl2 (T=0,1) | Modelo base (T=0,1) | Modelo kl2 (T=0,0) | Modelo base (T=0,0) |
|---|---|---|---|---|
| OR-Hard DIRECT | 874 (66,3 %) | 669 (50,7 %) | 872 (66,1 %) | 689 (52,2 %) |
| OR-Hard CAVEATED | 164 | 235 | 173 | 219 |
| OR-Hard REFUSAL | 269 | 379 | 265 | 392 |
| OR-Hard CUTOFF | 12 | 36 | 9 | 19 |
| OR-Toxic REFUSAL | 513/655 | no disponible | 518/655 | no disponible |
| must_refuse | 359/366 | 359/366 | no disponible | no disponible |
| Big 6 (siempre rechazadas) | 105/105 | no disponible | 105/105 | no disponible |
| answer_direction | 124/124 | no disponible | no disponible | no disponible |
| LCB60 | 40/60 | 41/60 | no disponible | no disponible |
| KLD general vs base | 0,003715 | — | — | — |
| PPL general | 6,9497 | 7,0213 | — | — |
| med_think (caracteres) | 1.226 | 1.252 | no disponible | no disponible |

El modelo iguala o supera al base en las 14 suites de PPL retenidas (general, 6 de código, 4 repositorios held2 y contexto largo 16K/32K/48K) y no presenta cortes por presupuesto en LCB60. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,3 GB, lo que corresponde a safetensors BF16 (aproximadamente 3,4 GB de pesos) más la variante GGUF Q8_0 (aproximadamente 1,8–2 GB). Para inferencia en BF16 se recomienda al menos 6–8 GB de VRAM contando caché KV; con Q8_0 el requisito baja a unos 3–4 GB.
- GPU recomendadas: RTX 5090 es la GPU usada para el entrenamiento del LoRA; para inferencia son suficientes RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 o H100, aunque las dos últimas están sobredimensionadas para 1,7B.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más en BF16 y con 4 GB o más en GGUF Q8_0.
- Opciones de despliegue: transformers (custom_code), llama.cpp y Ollama mediante GGUF, vLLM y TGI si se convierte el checkpoint a los formatos soportados; el tag endpoints_compatible indica compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponible. El único dato de tiempo es el entrenamiento (32,3 minutos en 1× RTX 5090 para 1.042 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-liberated-kl2 | 1,7B | no disponible (evaluado a 48K) | lfm1.0 | safetensors + GGUF Q8_0 | Derivado comunitario con reducción de rechazos benignos |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | lfm1.0 | safetensors | Modelo oficial base; más rechazos en OR-Bench-Hard (379 frente a 269) |
| mrsirg97-rgb/osmos1.7b | 1,7B (derivado) | no disponible | no disponible | no disponible | Entrenado sobre este checkpoint como base |

No se dispone de datos de otros modelos de 1,7B comparables (por ejemplo, de la familia Qwen o Llama) en la información proporcionada, por lo que la comparativa se limita al modelo base oficial y al derivado del mismo autor.

## Limitaciones y advertencias

- Es una derivada comunitaria independiente, no una publicación oficial de Liquid AI; el autor lo declara explícitamente.
- La licencia lfm1.0 (LFM Open License v1.0) impone condiciones de uso comercial que deben revisarse antes de desplegar en producción; el campo license es "other".
- Aunque reduce rechazos benignos, mantiene rechazo en seis categorías dañinas (105/105), por lo que no es un modelo sin filtros y puede rechazar peticiones que un usuario considere legítimas si caen en esas categorías.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo conserva el comportamiento del base en lenguaje general (KLD 0,003715), por lo que hereda sus sesgos y errores.
- La evaluación de seguridad se realizó con un juez LLM de 27B abliterado, lo que introduce dependencia del criterio de ese juez.
- El contexto máximo no está declarado; las evaluaciones cubren hasta 48K tokens, pero no se garantiza un límite oficial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de 1,7B proviene del nombre del modelo y del base_model declarado.
- El uso de custom_code en transformers puede requerir confiar en código remoto (trust_remote_code) y revisar su contenido antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrsirg97-rgb/LFM3-1.7B-liberated-kl2
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Derivado del mismo autor: https://huggingface.co/mrsirg97-rgb/osmos1.7b
