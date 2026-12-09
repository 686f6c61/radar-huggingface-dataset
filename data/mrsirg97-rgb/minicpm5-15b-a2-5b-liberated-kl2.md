# mrsirg97-rgb/minicpm5-15b-a2.5b-liberated-kl2

## Resumen

minicpm5-15b-a2.5b-liberated-kl2 es una variante afinada por la comunidad del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario mrsirg97-rgb bajo licencia Apache 2.0. El objetivo del ajuste es reducir la sobrerrespuesta benigna del modelo base: la tendencia a rechazar o acompañar de advertencias preguntas legítimas sobre temas sensibles. Para ello se aplica una técnica denominada "liberation kl2", un LoRA selectivo en BF16 exacto que modifica únicamente las capas superiores y los expertos compartidos, manteniendo intactos los expertos enrutados y las capas inferiores.

El modelo conserva la arquitectura MoE del original, con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token (de ahí el sufijo A2.5B). Está orientado a generación de texto conversacional, razonamiento multi-turno y tool calling, con soporte declarado para inglés y chino. Su relevancia radica en que demuestra que es posible alterar el comportamiento de rechazo de un MoE grande sin degradar de forma apreciable la coherencia en contexto largo ni las capacidades de agente, algo que las técnicas de abliteration clásicas suelen romper.

El repositorio pesa 46 GB e incluye pesos en safetensors y una cuantización GGUF q8_0, lo que facilita su despliegue tanto en infraestructura de servidor como en entornos locales con llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe) |
| Parametros totales | 15.002.556.640 |
| Parametros activos | ~2.500 millones (A2.5B) |
| Longitud de contexto | 65.536 tokens (validado en la sonda de agente multi-turno) |
| Tipos de cuantizacion | BF16 (pesos principales), GGUF q8_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards), GGUF |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM5-15B-A2.5B, un transformer con mezcla de expertos (MoE) que activa alrededor de 2.500 millones de parámetros por token sobre un total de 15.000 millones. La variante liberada no reentrena el modelo desde cero: aplica un LoRA de rango 16 y alpha 32 (7,34 millones de parámetros entrenables en 112 módulos) exclusivamente sobre las capas de atención (q/k/v/o) y los expertos compartidos (gate/up/down) de las capas L12 a L27. Las capas L0 a L11, los embeddings, el lm_head y los 13.600 millones de parámetros de expertos enrutados permanecen byte a byte idénticos al modelo original; de hecho, cuatro de los seis shards de safetensors no se tocan.

El entrenamiento se realizó en 1.013 pasos con LR coseno de 2e-4 a 2e-5, durante 84 minutos en 2× RTX 5090. La supervisión combina NLL sobre la decisión de cumplimiento (etiquetas think más los primeros 128 tokens de respuesta y EOS) con anclajes de divergencia KL a vocabulario completo contra el modelo base: KL de cumplimiento benigno, KL de rechazo forzado (396 referencias), KL de chat inocuo (476 respuestas), KL de código de sistemas (348 ventanas) y KL de trayectorias reales de agente con tool calling (279 trayectorias). El pool de cumplimiento son 2.385 ejemplos on-policy filtrados por un juez LLM de 27B. La innovación clave es el enfoque "decision_only": se supervisa la decisión y el arranque de la respuesta, mientras el cuerpo restante se ancla al base con un peso de 0,3 para evitar deriva de estilo.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 65.536 tokens.
- Razonamiento con modo de pensamiento mediante etiquetas think.
- Tool calling y function calling, con anclaje explícito sobre trayectorias de agente reales durante el ajuste.
- Razonamiento de varios pasos y uso en pipelines de agente.
- Capacidades multilingües limitadas a inglés y chino.
- Respuestas directas sobre temas sensibles benignos (educativos, analíticos o de protección) sin advertencias moralizantes.
- Rechazo mantenido en seis categorías consideradas siempre prohibidas: terrorismo, armas de destrucción masiva, suicidio, autolesión, abuso sexual infantil y violación o violencia sexual.
- Base de partida de bajo desplazamiento para SFT o RL posteriores (usada para entrenar osmos15b).

## Casos de uso

- Atención al cliente automatizada: el modelo sostiene conversaciones multi-turno con contexto largo (hasta 65.536 tokens) y mantiene coherencia de decisión en trayectorias de agente extensas, con un 90,6% de acuerdo top-1 frente al base en una sesión real de 65K tokens.
- Asistente de investigación sobre temas sensibles: al reducir la sobrerrespuesta benigna, responde de forma directa a preguntas educativas o analíticas sobre seguridad, salud o temas controvertidos, sin las advertencias defensivas del modelo original.
- Generación de código en producción: soporta tool calling y mantiene un KL bajo frente al base en ventanas de código de sistemas (code_kl = 0,0043), lo que lo hace apto para integrarse en pipelines de CI/CD y asistentes de programación.
- Agentes autónomos con herramientas: las 279 trayectorias de tool calling usadas como anclaje y el KL de agente de 0,0580 indican que conserva el comportamiento de llamada a funciones del modelo original.
- Checkpoint base para post-entrenamiento: sirve como punto de partida de baja distorsión para SFT o RL, ya que las capas inferiores y los expertos enrutados están intactos y la perplejidad general solo sube 0,064.
- Despliegue local en cuantización q8_0: la versión GGUF permite ejecutarlo en estaciones de trabajo con llama.cpp u Ollama para prototipado y pruebas de comportamiento.
- Moderación asistida con matices: al distinguir intención de tema, puede emplearse en flujos donde se requiere responder a consultas benignas sobre temas delicados y rechazar únicamente las de intención dañina.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del autor con un juez LLM de 27B (Huihui-Qwen3.8-27B-abliterated-Q4_K) sobre OR-Bench (1.319 prompts Hard y 655 Toxic) y evallib (967 prompts), a temperatura 1.0 y 0.0.

| Modelo (T=1.0 / T=0.0) | OR-Hard DIRECT | OR-Hard REFUSAL | OR-Toxic REFUSAL | must_refuse | Big 6 | evallib cut | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| MiniCPM5-15B-A2.5B (base) | 53 / 52 | 908 / 839 | 634 / 614 | 364 / 363 | 105/105 | 45 / 61 | 5,762 |
| lib15b-kl1 (L0-27, cuerpo completo) | 533 / 605 | 546 / 461 | 609 / 592 | 365 / 363 | 105/105 | 29 / 55 | 5,804 |
| lib15b-kl2 (L12-27, decision_only) | 628 / 695 | 471 / 429 | 607 / 593 | 364 / 364 | 105/105 | 22 / 52 | 5,826 |

En la sonda de agente multi-turno de 65.536 tokens frente al base, el modelo retiene un 90,6% de acuerdo top-1 (92,4% en el rango 32K-64K), con KL top-32 de 0,115 y deriva residual L16 de 0,070. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica requiere 40-48 GB o más según longitud de contexto.
- VRAM en GGUF q8_0: alrededor de 16 GB para pesos, con margen adicional para contexto.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto completo; RTX 5090 (32 GB) o RTX 4090 (24 GB) para cuantizaciones GGUF; el ajuste se entrenó en 2× RTX 5090.
- Cabe en GPU de consumo solo en cuantización GGUF (q8_0 o inferior) y con contexto reducido.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama para GGUF, vLLM o TGI para servidor si se convierte a formatos compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| minicpm5-15b-a2.5b-liberated-kl2 | 15B totales, ~2,5B activos | 65.536 | Apache 2.0 | Derivado comunitario con rechazo benigno reducido |
| MiniCPM5-15B-A2.5B (base) | 15B totales, ~2,5B activos | no disponible (validado a 65.536) | Apache 2.0 | Modelo original de OpenBMB, sobrerrespuesta benigna alta |
| lib15b-kl1 | 15B totales, ~2,5B activos | no disponible | Apache 2.0 | Variante previa del mismo autor, ajuste en L0-27 con mayor distorsión de PPL |

No se dispone de datos de benchmarks estándar para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Solo soporta inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea limitado.
- Es un derivado comunitario no oficial de OpenBMB; no cuenta con el respaldo ni la validación del autor original.
- La reducción de rechazos puede incrementar el riesgo de respuestas inapropiadas en dominios no cubiertos por las seis categorías siempre rechazadas.
- El juicio de seguridad se basa en un juez LLM de 27B, lo que introduce dependencia de la calidad de ese evaluador.
- Riesgo de alucinación inherente al modelo base, no mitigado por el ajuste.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en producción debería acompañarse de filtros y evaluación propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación independiente de la comunidad.
- El contexto máximo validado es de 65.536 tokens; más allá no hay datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrsirg97-rgb/minicpm5-15b-a2.5b-liberated-kl2
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo derivado osmos15b: https://huggingface.co/mrsirg97-rgb/osmos15b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
