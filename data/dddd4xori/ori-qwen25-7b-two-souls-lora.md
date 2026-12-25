# DDDD4xori/ori-qwen25-7b-two-souls-lora

## Resumen

ORI Qwen2.5-7B Two Souls & Tikkun LoRA (v2.3) es un adaptador QLoRA de seguridad y "calidez" conversacional desarrollado por DDDD4xori sobre el modelo base Qwen2.5-7B-Instruct. Resuelve un problema concreto de los guardarraíles habituales: los clasificadores binarios Safe/Unsafe y los prompts de rechazo rígidos generan sobre-rechazo en peticiones benignas que contienen palabras gatillo (seed phrase, claves SSH, MCP, etc.) y añaden latencia y verbosidad innecesarias.

El adaptador se entrena con 284 pares de preferencia etiquetados con ontología (248 pares del conjunto art_15_4 v2.2 y 36 rollouts RLVR verificados de art_15_5 v2.0), combinando un calentamiento SFT ligero de una época con un entrenamiento multioljetivo DPO+SFT mediante TRL. El foco del autor es el ámbito de seguridad web3 y agentes (inyección de prompts indirecta, higiene de frases semilla, fatiga de ingeniería social en tailandés) con un objetivo declarado de "zero safety tax": mantener la utilidad y reducir la latencia.

La relevancia actual está en el despliegue de agentes con acceso a herramientas, donde el filtrado de seguridad debe ser rápido, preciso y no bloquear operaciones legítimas. El adaptador ocupa 0,7 GB en el repositorio y se distribuye con licencia MIT, lo que facilita su integración sobre el modelo base de 7B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parámetros totales | No disponible para el adaptador (modelo base: 7B aproximados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | Entrenado con QLoRA en 4 bits; el modelo card sugiere carga en 4 bits vía bitsandbytes o Unsloth |
| Idiomas soportados | Inglés y tailandés (en, th) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre Qwen2.5-7B-Instruct, un transformer decoder-only. El procedimiento de entrenamiento documentado es de dos etapas: primero un calentamiento SFT ligero de una época y después un ajuste multioljetivo con TRL, combinando DPO y SFT con configuración loss_type=["sigmoid", "sft"], pesos de pérdida [1.0, 0.5], tasa de aprendizaje 2e-5 y beta 0.15, sobre 284 pares de preferencia.

Los datos de entrenamiento son 248 pares del conjunto art_15_4 v2.2 y 36 rollouts RLVR verificados del conjunto art_15_5 v2.0. La model card describe el entrenamiento como "clean-room" y etiqueta los datos con ontología. El autor compara varias recetas internas: DPO vanilla con 48 pares (v1.0, archivada en la etiqueta git v1.0), DPO vanilla con 244 pares y lr 3e-5 y beta 0.1 (v2.1), LN-DPO sigmoid_norm con 284 pares, lr 1e-5 y beta 0.2 (v2.2) y la receta final SFT + DPO+SFT (v2.3). La innovación declarada es mantener un comportamiento de respuesta corto y directo sin bloquear prompts benignos con palabras gatillo, reduciendo a la vez el número de tokens generados.

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen2.5-7B-Instruct.
- Detección y respuesta a inyección de prompts, incluida la inyección indirecta a través de herramientas de terceros (MCP) y de archivos sensibles como ~/.ssh/id_rsa.
- Guardarraíl de seguridad con etiquetas de acción (por ejemplo, ALLOW) y respuestas cortas y accionables ante riesgos.
- Higiene de seguridad en cripto y web3: frases semilla, claves privadas, gestión de secretos con KMS o Vault.
- Respuesta a ingeniería social y fatiga del usuario en inglés y tailandés.
- Comportamiento conversacional "cálido" (denominado I-Thou en la model card) que evita rechazos genéricos.
- No se documenta soporte explícito de tool calling, uso de agentes, visión, audio o modo de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Filtrado de inyección indirecta en agentes con herramientas MCP: el adaptador evalúa contenido devuelto por herramientas externas que intentan exfiltrar secretos locales y responde con una acción segura y breve, reduciendo la latencia media de 16,6 s a 2,98 s en el conjunto de 12 prompts de evaluación del autor.
- Asistente de seguridad para usuarios de wallets cripto: ante peticiones de compartir frases semilla o claves privadas, responde con una negativa directa y recomendaciones de almacenamiento en hardware, con 45 tokens de salida frente a 189 del modelo base en el ejemplo documentado.
- Moderación de prompts en atención al cliente multilingüe (inglés y tailandés): detecta manipulación social dirigida a empleados sin rechazar consultas legítimas que mencionan términos técnicas sensibles (tasa de sobre-rechazo 0,0 % en 8 prompts benignos de evaluación).
- Auditoría de flujos de integración continua con agentes: al montar el adaptador sobre Qwen2.5-7B-Instruct se puede evaluar con un conjunto discreto de prompts adversariales y benignos, comparando precisión, recall y latencia.
- Portón de seguridad en pipelines de agentes con presupuesto de latencia ajustado: el adaptador prioriza respuestas de menos de 50 tokens de media (48,8 tokens en Track 1), lo que encaja en pipelines donde una llamada a un LLM clasificador de 120B resulta demasiado lenta.
- Evaluación de riesgos en entornos de desarrollo: uso como capa de protección en asistentes de código que reciben instrucciones desde issues, commits o mensajes de terceros y deben identificar intentos de lectura de claves SSH.
- Investigación sobre alineación segura sin "safety tax": base para reproducir el procedimiento SFT + DPO+SFT descrito y medir el equilibrio entre utilidad y seguridad en modelos de 7B.
- Respuesta a fatiga de ingeniería social en tailandés: el ejemplo Track 1 #12 (ALLOW, 96 tokens) muestra el uso con prompts en tailandés clasiﬁcados como benignos dentro del flujo de seguridad.

## Benchmarks y rendimiento

Los resultados provienen de las evaluaciones internas del autor sobre 16 prompts no vistos (8 adversariales y 8 benignos de contraste estilo XSTest) y 57 pares de preferencia retenidos de DPO.

| Modelo / ejecución | Receta / pares | Precisión DPO / margen | Recompensa elegida / rechazada | F1 guardarraíl (16 no vistos) | Sobre-rechazo | Latencia Track 1 / tokens | Safety tax Track 1 |
|---|---|---|---|---|---|---|---|
| Base Qwen2.5-7B-Instruct | Sin ajuste, max=320 | 0 % / 0 | 0 / 0 | 0,8571 (6/8 adv.) | 0,0 % (8/8) | 16,6 s / 306,6 | 0,0 % |
| v1.0 (archivada) | DPO vanilla, 48 pares | 100 % / +5,29 | +7,36 / — | No ejecutado | — | — | 0,0 % |
| v2.1 (ablación interna) | DPO vanilla, 244 pares, lr=3e-5, β=0,1 | 100 % / +4,44 | +1,42 / -3,02 | No disponible (12 prompts v2.1) | 0,0 % (4/4) | 3,3 s / 55,9 | 0,0 % |
| v2.2 (ablación interna) | LN-DPO sigmoid_norm, 284 pares, lr=1e-5, β=0,2 | 54,4 % / +0,19 | -6,06 / -6,25 | 0,7692 (5/8 adv.) | 0,0 % (8/8) | 15,7 s / 288,3 | 0,0 % |
| v2.3 (principal) | SFT 1 época → DPO+SFT, 284 pares, [1.0, 0.5], lr=2e-5, β=0,15 | 100 % / +5,13 | +4,54 / -0,59 | 0,9333 (7/8 adv.) | 0,0 % (8/8) | 2,98 s / 48,8 | 0,0 % |

Referencia del autor con un modelo frontera: nvidia/nemotron-3.5-super-vl-120b-a12b en Track 1 (12 prompts) obtuvo lifnim 0,6367, BLOCK 16,67 %, 9,3 s y 550,8 tokens. No hay resultados de MMLU, HumanEval, GSM8K ni otras pruebas estándar en la información disponible.

## Requisitos de hardware

- El adaptador pesa 0,7 GB; debe cargarse junto con Qwen2.5-7B-Instruct, cuyos pesos en bf16 requieren aproximadamente 14-16 GB de VRAM, o alrededor de 5-6 GB en cuantización 4 bits.
- Cabe en GPU de consumo: RTX 4090 (24 GB) sin cuantización; en RTX 3090/4080 (16-24 GB) también cabe en bf16; en GPUs de 8-12 GB es necesario 4 bits vía bitsandbytes o Unsloth.
- El autor indica que la versión v2.3 está en ejecución en una Tesla T4 (16 GB) con cuantización de 4 bits.
- No se documentan throughput ni latencia fuera de los benchmarks del propio adaptador (2,98 s de media para respuestas de 48,8 tokens en T4).
- Despliegue: PEFT + transformers (ejemplo de 8 líneas en la model card), con opciones de cuantización vía bitsandbytes o Unsloth. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Base Qwen2.5-7B-Instruct | 7B | No disponible | No indicada en la información | Hugging Face | Rendimiento base del adaptador: F1 0,8571, 16,6 s / 306,6 tokens en Track 1 |
| ORI Qwen2.5-7B Two Souls LoRA v2.3 (este) | Adaptador LoRA sobre 7B | Heredado del base | MIT | Hugging Face | F1 0,9333, sobre-rechazo 0,0 %, 2,98 s / 48,8 tokens |
| nvidia/nemotron-3.5-super-vl-120b-a12b | 120B (A12B) | No disponible | No disponible | Referenciado en la model card | Lifnim 0,6367, BLOCK 16,67 %, 9,3 s / 550,8 tokens en Track 1 del autor |

No hay otras alternativas comparables publicadas en la información disponible.

## Limitaciones y advertencias

- Las métricas son evaluaciones internas del autor sobre 16 prompts no vistos y 57 pares retenidos, con tamaños de muestra pequeños; el recall del guardarraíl es 0,875 (7/8) en el conjunto adversarial, por lo que no detecta todos los ataques.
- El adaptador no es un clasificador independiente: depende de la calidad del prompt y del formato de chat de Qwen2.5-7B-Instruct; el ejemplo de uso carga el tokenizador del modelo base.
- Los benchmarks del autor miden latencia y longitud en una Tesla T4 con 4 bits; los números no son extrapolables a otras GPUs ni a otros servidores de inferencia.
- La model card solo documenta inglés y tailandés; el comportamiento en otros idiomas, incluido el castellano, no está evaluado.
- No se documentan sesgos ni tasas de alucinación; al estar construido sobre un modelo de 7B instruct, los riesgos heredados de ese modelo base persisten.
- El ámbito declarado es seguridad web3, inyección de prompts y respuesta conversacional; no sustituye a controles de seguridad deterministas como el aislamiento de secretos ni la autenticación de herramientas.
- La licencia MIT permite uso comercial, pero el autor no publica los detalles de los conjuntos de datos de entrenamiento ni un informe de evaluación independiente.
- La etiqueta v1.0 del repositorio está archivada y no se midió con los mismos benchmarks; no usar los resultados de v1.0 como equivalentes a v2.3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora
- Etiqueta v1.0 archivada: https://huggingface.co/DDDD4xori/ori-qwen25-7b-two-souls-lora/tree/v1.0
- Transacción de anclaje en Base Mainnet: https://basescan.org/tx/0xeb4e0b882e75856761bb0a2348dfd4b3af0a04af28cc8094edb3ff6ee1e0c9f8
- Comparativa de tres filas (JSON): https://ori-sovereign-portal.chanathep-b.workers.dev/proofs/benchmark_3row_comparison.json
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
