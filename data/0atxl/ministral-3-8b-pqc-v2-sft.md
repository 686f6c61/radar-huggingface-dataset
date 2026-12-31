# 0atxl/Ministral-3-8B-PQC-v2-SFT

## Resumen

Ministral-3-8B-PQC-v2-SFT es un ajuste fino supervisado (SFT) del modelo Ministral 3 8B Instruct (checkpoint del 25 de diciembre de 2025, en BF16) publicado por el usuario 0atxl. La model card indica que se trata de un fine-tune de la capa de lenguaje mediante LoRA, seleccionada en el conjunto de desarrollo y fusionada en los pesos finales; el adaptador se entrenó sobre un corpus de 3.600 filas tras aplicar descontaminación frente a cuatro particiones retenidas. El resultado es un checkpoint monolítico de 8.918.026.240 parámetros y 17,9 GB en formato safetensors.

El modelo está orientado a tareas de generación de texto y conversación, con evaluaciones centradas en generación y migración de código. El autor reporta puntuaciones de 30/48 en el conjunto de desarrollo con el checkpoint fusionado y 9/10 (90,00 %) en ítems de confirmación ejecutados en BF16 con decodificación greedy, además de una comparativa de paridad de cuantización en la que Q8_0 mantiene el rendimiento de BF16 (9/10) mientras que Q4_K_M baja a 7/10.

Su relevancia es limitada pero concreta: es un artefacto de fine-tuning reproducible con métricas de evaluación acotadas y controles explícitos de descontaminación y de aislamiento en la ejecución de pruebas. No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K) ni información sobre dataset de instrucciones a gran escala, licencia o idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mistral 3; la model card no detalla la arquitectura) |
| Parámetros totales | 8.918.026.240 (≈ 8,9 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q4_K_M evaluados por el autor; BF16 como referencia |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 17,9 GB, pesos en BF16) |

## Arquitectura y entrenamiento

No se proporciona descripción arquitectónica propia en la información disponible; el modelo hereda la arquitectura de `mistralai/Ministral-3-8B-Instruct-2512-BF16`. El procedimiento aplicado por el autor fue un SFT sobre la capa de lenguaje mediante LoRA, con el adaptador seleccionado en el conjunto de desarrollo y posteriormente fusionado en los pesos de inferencia. El corpus de SFT constó de 3.600 filas tras decontaminarlas contra cuatro particiones retenidas (held-out splits). El checkpoint liberado corresponde a la época 3 congelada; el adaptador en tiempo de entrenamiento obtuvo 31/48 en dev y el checkpoint fusionado 30/48, y la selección final no se basó en las métricas de los conjuntos retenidos.

Una segunda fase de entrenamiento por RL (Compiler-GRPO, ronda 1) estaba prevista pero fue rechazada y no se ejecutó: de 800 prompts con ocho rollouts cada uno, los 192 grupos en la banda de 1 a 7 aciertos fueron auditorías de decisión, y ninguno de los 600 grupos de código de migración calificó (0/600, con 0/8 aciertos en cada uno). La evaluación remota se realizó con UIDs sin privilegios por hijo, entornos saneados, reglas de sistema de ficheros con Landlock, restricciones de syscalls con seccomp y límites de recursos; los canarios no encontraron credenciales, bloquearon el acceso a datos de trabajo y ficheros SSL privados, y no se pudo alcanzar la red. El autor advierte que los workers compartían namespaces del host y que estos controles no garantizan aislamiento de namespaces ni contención completa. Ninguno de los 6.400 rollouts alcanzó el tiempo límite de ejecución. Las migraciones generadas requieren revisión y pruebas independientes antes de su despliegue.

## Capacidades

- Generación de texto y conversación en formato instruct, heredadas del modelo base Ministral 3 8B Instruct.
- Generación y migración de código, con evaluación específica del autor sobre ítems de migración confirmados.
- Ejecución verificada de código generado en entornos restringidos (Landlock, seccomp, límites de recursos) durante la evaluación.
- Auditoría de decisión mediante rollouts múltiples por prompt (ocho rollouts por prompt en las pruebas del autor).
- Capacidades de tool calling, agentes, visión, audio, matemáticas o razonamiento multi-paso: no disponible.

## Casos de uso

- Migración de código asistida en pipelines de revisión: el modelo se evaluó específicamente en ítems de migración confirmados, con un 90,00 % (9/10) en BF16 greedy y el mismo resultado en Q8_0; encaja como generador de parches que pasan después por revisión humana y pruebas automatizadas.
- Integración en CI/CD como paso de generación de cambios con validación posterior: la paridad verificada de Q8_0 frente a BF16 (9/10 en ambos, sin desacuerdos) permite desplegar en Q8_0 sin degradación medible en el conjunto de confirmación.
- Despliegue en memoria reducida con Q4_K_M: reduce huella, aunque el autor lo marca como FAIL en paridad (7/10, −20 puntos porcentuales), por lo que solo es adecuado en escenarios donde las pérdidas de calidad en migración sean aceptables o exista revisión humana adicional.
- Evaluación de seguridad de la generación de código: el modelo se probó con aislamiento de ejecución (UIDs sin privilegios, seccomp, Landlock) y canarios de fugas, lo que permite documentar su comportamiento en entornos sandbox antes de exponerlo.
- Prototipado de asistentes de programación en organizaciones que necesiten auditar el origen del fine-tune: el conjunto de SFT es pequeño (3.600 filas), lo que facilita la trazabilidad del entrenamiento.
- Investigación sobre degradación por cuantización: el repo ofrece un punto de comparación BF16 frente a Q8_0 y Q4_K_M con pruebas McNemar (p=0,5 para Q4_K_M, p=1 para Q8_0) y desacuerdos registrados (confirm_mc_04 y confirm_mc_08).
- Uso conversacional general con el modelo base como referencia: al no publicarse evaluación general (MMLU, GSM8K), este caso queda condicionado a validaciones propias del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos resultados reportados por el autor son:

| Evaluación | Resultado |
|---|---|
| Dev (adaptador en entrenamiento) | 31/48 |
| Dev (checkpoint fusionado) | 30/48 |
| Migración confirmada, BF16 greedy | 9/10 (90,00 %) |
| Migración confirmada, Q8_0 greedy | 9/10 (90,00 %), Δ +0,00 pp, McNemar p=1, sin desacuerdos |
| Migración confirmada, Q4_K_M greedy | 7/10 (70,00 %), Δ −20,00 pp, McNemar p=0,5, desacuerdos en confirm_mc_04 y confirm_mc_08 |
| Compiler-GRPO ronda 1 (rechazada) | 0/600 grupos calificados, 0/8 aciertos en cada uno |

Paridad verificada: Q8_0 cumple paridad de ejecución greedy con BF16; Q4_K_M no la cumple.

## Requisitos de hardware

- BF16: 8,9 B parámetros implican aproximadamente 18 GB de VRAM solo para pesos, más memoria para contexto y caché KV; el repo ocupa 17,9 GB.
- Q8_0: estimación aproximada de 9 a 10 GB para pesos; cabe en GPUs de 16 GB y en algunas de 12 GB con contexto reducido.
- Q4_K_M: estimación aproximada de 5 a 6 GB para pesos; cabe en GPUs de consumo de 8 GB.
- GPU recomendadas: no disponibles por parte del autor; para BF16 se necesita una GPU profesional tipo A100, H100 o equivalente con 24 GB o más (evaluación del autor en BF16 sin hardware especificado).
- Despliegue: no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible; el autor evalúa cuantizaciones GGUF (Q8_0, Q4_K_M), lo que implica uso con motores tipo llama.cpp, sin especificar.
- Latencia y throughput: no disponibles.
- Nota de evaluación: la ejecución remota se realizó con UIDs sin privilegios, entornos limpios, Landlock, seccomp y límites de recursos, y la ejecución bloqueada se calificó aparte con bubblewrap local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0atxl/Ministral-3-8B-PQC-v2-SFT | 8,9 B | no disponible | 9/10 en migración confirmada (BF16); 30/48 en dev | no disponible | Hugging Face, 0 descargas, 17,9 GB |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | ≈ 8 B | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face (referenciado como base_model) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial ni redistribución; debe verificarse antes de cualquier despliegue.
- Idiomas no declarados; no hay garantía de cobertura multilingüe más allá del modelo base.
- La model card advierte explícitamente de que las migraciones generadas requieren revisión y pruebas independientes antes de su despliegue.
- Q4_K_M no cumple paridad con BF16 en la prueba de migración (7/10 frente a 9/10, con desacuerdos en confirm_mc_04 y confirm_mc_08); emplear Q8_0 o BF16 cuando el requisito sea preservar calidad.
- La selección del checkpoint no utilizó los conjuntos retenidos, por lo que las cifras de dev no son estimaciones de generalización.
- La fase de RL (Compiler-GRPO) no se ejecutó: no existe la mejora esperada de esa ronda.
- Los controles de aislaimiento de ejecución no garantizan aislamiento de namespaces ni contención completa (los workers compartían namespaces del host).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un fine-tune de un modelo instruct general, el riesgo estándar de generación de código incorrecto permanece.
- Ausencia de benchmarks generales y de evaluación de tool calling o agentes.
- Modelo con 0 descargas y 0 likes en el Hub: sin validación comunitaria ni mantenimiento confirmado.

## Enlaces

- Hugging Face: https://huggingface.co/0atxl/Ministral-3-8B-PQC-v2-SFT
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
