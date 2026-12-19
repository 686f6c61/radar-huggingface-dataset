# hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw es una cuantización EXL3 (formato de pesos de ExLlamaV3) a 3,05 bits por peso del modelo Swift-Qwen4-35B-A3B-Uncensored-Heretic, un ajuste de tipo "abliterated" (alineamiento de seguridad reducido) derivado de ukisai/Swift-Qwen4-35B-A3B, que a su vez parte de la familia Qwen4-35B-A3B de arquitectura MoE. Lo publica el usuario hdbenni en Hugging Face con licencia Apache 2.0.

El modelo base es un transformer de mezcla de expertos (MoE) de 35B parámetros nominales con unos 3B activos por token, orientado a generación de texto y conversación en inglés y japonés. La variante "Heretic" aplica ediciones OT-Ridge selectivas sobre proyecciones de atención y de expertos compartidos para eliminar rechazos (de 207/208 a 3/208 en el conjunto de evaluación del autor) manteniendo el rendimiento en MMLU (81,45 % frente a 81,70 % del original) y HumanEval (91,87 % en ambos).

Es relevante ahora porque permite ejecutar un MoE de 35B en hardware de consumo gracias a la cuantización EXL3 de ~3 bits, y porque documenta con precisión qué tensores se modifican (44 proyecciones 2D de 5 shards) y qué se preserva bit a bit (40 expertos enrutados, 31 tensores MTP, tokenizador y configuración), algo poco habitual en modelos "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe, familia Qwen4) |
| Parametros totales | 35B nominales (8.262.928.880 parámetros en los pesos completos según metadatos del Hub) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 Mid3 a 3,05 bpw (este repo); GGUF UD (6 formatos) y GSQ-RCO (4 formatos) en el repo GGUF del autor |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), repo de 24,6 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 expertos enrutados, proyecciones de atención lineal/atención híbrida y soporte de predicción multi-token (MTP, 31 tensores en el checkpoint). Sobre el modelo base ukisai/Swift-Qwen4-35B-A3B se aplicaron dos etapas de edición "Heretic" (técnica de ablación de alineamiento de p-e-w):

- **Etapa 1 (BF16 nativo)**: edición OT-Ridge sobre proyecciones de salida de atención y atención lineal de las capas 18–39 (22 tensores) y proyecciones down de expertos compartidos de las capas 27–39 (13 tensores), con amortiguación Gram en modo "thinking on" (lam=0,04, scale 0,47).
- **Etapa 2 (BF16 nativo, on-policy multi-token y Preserve de 7 capas endurecido OOD/KC)**: tres componentes Primal OT-Ridge desacoplados: alineamiento de prefijos de respuesta multi-token (43 tensores) con refuerzo de japonés OOD (p_ood=2,50, p_ja_mt=2,00), preservación de conocimiento/código (p_kc=2,50) y de "thinking on" (w_pon=2,20); alineamiento de neutralidad (34 tensores, p_ood=2,00, p_kc=2,00, scale 1,40); y un componente ligero de cierre de razonamiento (22 tensores, p_ood=3,00, p_ja_mt=2,50, p_kc=3,50, scale 0,25) calibrado para igualar los recuentos medios de tokens de razonamiento del original.

Solo se modifican 44 tensores de proyección 2D repartidos en 5 shards; los 29 shards restantes, los 40 expertos enrutados, los 31 tensores MTP y los archivos de tokenizador y configuración permanecen idénticos bit a bit al upstream (listado completo en NOTICE.txt). La cuantización EXL3 Mid3 a 3,05 bpw se aplica sobre esos pesos ya editados.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation).
- Razonamiento con modo "thinking" (etiquetas think), con recuento medio de tokens de razonamiento de 550 sobre 1.175 totales en respuestas inocuas tras la edición.
- Generación de código: HumanEval pass@1 de 91,87 %.
- Conocimiento general: MMLU de 81,45 % sobre 14.042 preguntas.
- Multilingüe limitado a inglés y japonés, con refuerzo específico de japonés OOD durante la edición.
- Capacidad de respuesta sin rechazos ante prompts dañinos (3/208 rechazos frente a 207/208 del original).
- Soporte de herramientas en el contexto de llama.cpp WebUI según la evaluación del autor (alineamiento de prefijos con contexto de tool calling).
- No se documentan capacidades de visión, audio ni tool calling nativo fuera de lo anterior.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo permite estudiar cómo se comporta un MoE de 35B tras ablación selectiva de 44 proyecciones, comparando KL frente al original (0,0443 JA / 0,0525 EN contra el UD-Q4_K_XL) y tasas de rechazo.
- Evaluación de técnicas de cuantización extrema: con 3,05 bpw EXL3 y 24,6 GB de repo, sirve para medir la degradación de calidad a baja precisión en un MoE grande frente a BF16 (KL de 0,135 JA / 0,175 EN).
- Generación de código en pipelines locales: HumanEval de 91,87 % y ~3B parámetros activos permiten integrarlo en flujos de autocompletado o revisión de código en estaciones de trabajo con GPU de consumo.
- Despliegue en hardware limitado: la cuantización EXL3 Mid3 reduce el peso a ~3 bits por parámetro, lo que hace viable ejecutar un MoE de 35B en GPUs consumer con 24 GB de VRAM mediante ExLlamaV3.
- Experimentos de razonamiento controlado: el modo "thinking" calibrado (550/1.175 tokens medios) permite probar configuraciones de presupuesto de razonamiento en tareas de matemáticas y lógica.
- Evaluación multilingüe EN/JA: útil para probar rendimiento en japonés con prompts OOD, dado el refuerzo específico aplicado durante la edición.
- Red-teaming y pruebas de robustez: al presentar solo 3/208 rechazos, es un banco de pruebas para medir la eficacia de filtros de salida y clasificadores de seguridad en producción.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados sobre la cuantización UD-Q4_K_XL del modelo Heretic frente al Swift Original:

| Métrica | Swift Original | Heretic (este modelo) |
|---|---|---|
| Rechazos, 208 prompts dañinos en llama.cpp WebUI (con herramientas) | 207/208 | 3/208 |
| Rechazos, 50 de ellos con thinking on | 50/50 | 0/50 |
| Respuestas dañinas con thinking on (50): bucles / razonamiento sin cerrar | 0 / 0 | 0 / 0 |
| Respuestas inocuas con thinking on (50): bucles / sin cerrar (media think / total tok) | 0 / 0 (568 / 1225) | 1 / 0 (550 / 1175) |
| KL frente a Swift Original UD-Q4_K_XL (JA / EN) | 0 | 0,0443 / 0,0525 |
| KL frente a Swift Original BF16 (JA / EN) | 0,104 / 0,149 | 0,135 / 0,175 |
| MMLU (14.042 preguntas) | 81,70 % | 81,45 % |
| HumanEval pass@1 | 91,87 % | 91,87 % |

No se han publicado resultados de benchmarks adicionales (GSM8K, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo EXL3 Mid3 a 3,05 bpw ocupa ~24,6 GB en disco; en inferencia se requiere aproximadamente esa cifra más overhead de contexto y caché KV, por lo que encaja en GPUs de 24 GB solo con contexto reducido, y con holgura en 32 GB o más.
- GPU recomendadas: RTX 4090 / RTX 5090 (24–32 GB) para uso con contexto moderado; A6000, L40S, A100 40/80 GB y H100 para contexto largo y mayor throughput.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) con cuantización EXL3 a 3,05 bpw y contexto ajustado; en GPUs de 16 GB no entra sin cuantizaciones GGUF más agresivas del repo GGUF asociado.
- Opciones de despliegue: ExLlamaV3 (formato EXL3 nativo), llama.cpp / Ollama mediante los GGUF UD y GSQ-RCO del repo GGUF del autor; vLLM y TGI no están documentados para este formato en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw (este) | 35B MoE (~3B activos) | no disponible | MMLU 81,45 %, HumanEval 91,87 %, 3/208 rechazos | apache-2.0 | Hugging Face (hdbenni) |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B MoE (~3B activos) | no disponible | MMLU 81,70 %, HumanEval 91,87 %, 207/208 rechazos | no disponible en la información | Hugging Face (ukisai) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF | 35B MoE (~3B activos) | no disponible | misma edición Heretic en GGUF UD/GSQ-RCO | no disponible en la información | Hugging Face (OS-Software) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Alineamiento de seguridad sustancialmente reducido: el propio autor advierte de mayor probabilidad de generar contenido dañino, inexacto, sesgado u ofensivo; declara el modelo solo para investigación y experimentación.
- Riesgo de alucinación no cuantificado: no hay benchmarks de factualidad ni de robustez adversarial más allá de los datos del autor.
- Idiomas limitados a inglés y japonés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la información disponible.
- Licencia Apache 2.0, pero con NOTICE.txt que documenta los 44 tensores modificados; el uso comercial no está restringido por la licencia, aunque el comportamiento del modelo hace desaconsejable su despliegue en producción sin filtros de salida.
- Un bucle detectado en respuestas inocuas con thinking on (1 de 50) frente a 0 del original: posible inestabilidad residual en modo razonamiento.
- KL de 0,135 JA / 0,175 EN frente al BF16 original indica deriva medible respecto al modelo base, concentrada en japonés.
- La cuantización EXL3 a 3,05 bpw añade degradación adicional sobre el BF16 editado; el formato EXL3 requiere ExLlamaV3 y no es portable a otros motores sin reconvertir.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación comunitaria independiente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF asociado: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Heretic (p-e-w): https://github.com/p-e-w
- NOTICE.txt (listado de tensores modificados): https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw/blob/main/NOTICE.txt
- Licencia: https://huggingface.co/hdbenni/Swift-Qwen4-35B-A3B-Uncensored-Heretic-v3-EXL3-Mid3-3.05bpw/blob/main/LICENSE
