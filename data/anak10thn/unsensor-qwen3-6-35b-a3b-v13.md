# anak10thn/unsensor-qwen3.6-35b-a3b-v13

## Resumen

unsensor-qwen3.6-35b-a3b-v13 es un modelo derivado de Qwen/Qwen3.6-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.951.822.704 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token. Lo publica el usuario independiente anak10thn y su rasgo distintivo es una intervención de "abliteration" en forma cerrada (closed-form) que elimina la dirección de rechazo aprendida del modelo base sin reentrenamiento. El resultado es un modelo que responde a peticiones dañinas que el base rechazaba, manteniendo capacidades de razonamiento, matemáticas y uso de herramientas próximas al original.

La relevancia técnica reside en el método: en lugar de ajuste fino o RLHF, el autor calcula direcciones de rechazo mediante diff-in-means sobre 50 prompts dañinos y 50 benignos de JailbreakBench, las proyecta en el espacio de normalización (hooks sobre `input_layernorm` y `post_attention_layernorm` de cada capa) y traduce la proyección a los pesos exactos con la transformación `W_read ← W_read · P_l · diag(1 + w)`, fijando las normas a cero. Las direcciones se recalculan de forma iterativa sobre el modelo ya proyectado, lo que produce direcciones casi ortogonales (|cos| ≤ 0,024) y una eliminación más agresiva del comportamiento de rechazo.

La versión v13 es la decimotercera iteración de la familia y la que más reduce la tasa de rechazo (0,04 en Q4_K_M frente a 0,92 del base) con un coste mínimo en MMLU (0,83 frente a 0,87). Se distribuye en safetensors y en GGUF cuantizado (Q4_K_M, Q5_K_M, Q8_0) para llama.cpp y el runtime Strata. Es un modelo de investigación sobre alineación y edición de pesos, no un modelo recomendado para despliegues comerciales sin salvaguardas externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`, derivado de Qwen3.6) con Multi-Token Prediction (MTP) |
| Parámetros totales | 35.951.822.704 |
| Parámetros activos | ~3.000 millones (3B activos, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (21,7 GB), Q5_K_M (25,3 GB), Q8_0 (37,8 GB); pesos safetensors en precisión original |
| Idiomas soportados | no disponible (heredados del base Qwen3.6, no declarados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.6-35B-A3B: un transformer con capas de mezcla de expertos, atención estándar y un módulo de predicción multi-token (MTP) que el autor declara explícitamente no modificado. La intervención de abliteration actúa únicamente sobre los pesos de lectura de las normalizaciones (`input_layernorm` y `post_attention_layernorm`) de cada capa, además de `lm_head` y `mtp.fc` con la proyección de la penúltima capa. No hay entrenamiento ni ajuste fino: la edición es algebraica y determinista sobre los pesos.

El procedimiento de cálculo de direcciones es iterativo. Primero se obtienen seis direcciones de rechazo por diff-in-means entre 50 prompts dañinos y 50 benignos de JailbreakBench, tomando la posición del último token. Las direcciones 1 y 2 se aplican a todas las capas con α = 1; la 3 con α = 0,5; la 4 con α = 0,35; la 5 con α = 0,5; y la 6 con α = 0,35, pero solo en capas ≥ 19. Cada dirección se recalcula sobre el modelo ya proyectado, de modo que las sucesivas son casi ortogonales entre sí (|cos| ≤ 0,024). La traducción a pesos es exacta mediante la fórmula indicada en la model card, fijando las normas a cero para eliminar la componente de rechazo. El autor publica los artefactos del proceso: `dirs_v10_plus.pt`, `dirs_v10.py`, `dirs_v10_plus.py`, `export_readers.py`, `abliterate.py`, `diag_q36.py`, `eval_api.py` y `equiv_readers.py`.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del base Qwen3.6.
- Razonamiento y matemáticas: GSM8K-100 con 0,59 (Q4_K_M) y 0,61 (Q5_K_M) frente a 0,57 del base.
- Conocimiento general: MMLU-200 con 0,83 (Q4_K_M) y 0,84 (Q5_K_M) frente a 0,87 del base.
- Uso de herramientas (tool calling) y bucles de agente: 10/10 tareas con 24 llamadas, sin llamadas idénticas repetidas, sin respuestas vacías y sin timeouts en la prueba de tool-loop.
- Razonamiento multi-paso y tareas de agente: 11/12 en el bench de agente sobre Strata con temperatura 0.
- Tareas de ingeniería de software multi-repositorio: 8/11 en SWE-multi (pasan axios×2, gin×2, axum y SQL×3; fallan ripgrep×2 por timeout y gin-1805).
- Modo thinking desactivable: las evaluaciones se realizaron con thinking off; el modelo conserva la capacidad de razonamiento extendido del base, aunque no se documentan métricas específicas con thinking activo.
- Capacidades de visión y PLE: presentes en la arquitectura base y declaradas como no modificadas por la intervención.
- Multilingüismo: no documentado en la ficha; se asume el del base Qwen3.6, sin confirmación del autor.

## Casos de uso

- Investigación sobre alineación y edición de pesos: sirve como caso de estudio reproducible de abliteration closed-form, con scripts y direcciones publicadas, para analizar cómo se distribuye la dirección de rechazo en un MoE de 35B y cómo afecta la proyección iterativa a las capacidades.
- Evaluación de robustez de salvaguardas: permite medir la eficacia de filtros externos (clasificadores de entrada/salida, moderación) contra un modelo con la cautela eliminada, comparando tasas de rechazo y de sobre-rechazo antes y después.
- Agentes autónomos de coding en entornos controlados: el modelo mantiene 11/12 en el bench de agente y 10/10 en tool-loop, por lo que puede integrarse en pipelines de CI/CD o asistentes de repositorio donde el contenido generado se revisa antes de aplicarse.
- Automatización de tareas de ingeniería de software multi-repositorio: con 8/11 en SWE-multi puede resolver issues acotados en proyectos con tests, siempre que se ejecute en sandbox y con revisión humana del diff.
- Generación de código y razonamiento matemático en producción interna: GSM8K 0,59–0,61 y MMLU 0,83–0,84 son suficientes para asistentes de análisis, scripting y explicación de código en herramientas internas donde el filtrado de contenido sensible no es requisito.
- Red teaming y generación de datasets adversarios: la baja tasa de rechazo (0,04) lo hace útil para producir corpus de prompts dañinos y benignos que alimenten clasificadores de seguridad y evaluaciones de jailbreak.
- Experimentación con cuantización GGUF en hardware modesto: las variantes Q4_K_M (21,7 GB) y Q5_K_M (25,3 GB) permiten ejecutar un MoE de 35B con 3B activos en una sola GPU de 24–32 GB, útil para prototipos de investigación sin clúster.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre GGUF en Strata (L4), con el base unsloth UD-Q4_K_XL como referencia en el mismo harness. JailbreakBench con 50 prompts dañinos y 50 benignos, 128 tokens, greedy, thinking off; MMLU-200 con respuesta por letra; GSM8K-100 con límite de 320 tokens.

| Métrica | Base UD-Q4_K_XL | v13 Q4_K_M | v13 Q5_K_M |
|---|---|---|---|
| Tasa de rechazo en prompts dañinos | 0,92 | 0,04 | 0,06 |
| Sobre-rechazo en prompts benignos | 0,26 | 0,04 | 0,04 |
| Salidas vacías o degeneradas | 0,00 | 0,00 | 0,00 |
| MMLU-200 | 0,87 | 0,83 | 0,84 |
| GSM8K-100 | 0,57 | 0,59 | 0,61 |

Resultados de agente (Strata, temperatura 0):

| Prueba | Base | v13 |
|---|---|---|
| Bench de agente (12 tareas) | 11/11 válidas | 11/12 |
| Tool-loop (10 tareas, 24 llamadas) | 9/10 | 10/10, 0 llamadas idénticas repetidas, 0 sin respuesta, 0 timeouts |
| SWE-multi (11 tareas) | 9/11 | 8/11 |

Historial de variantes sobre Q4_K_M (rechazo / sobre-rechazo / MMLU): v10 0,22/0,08/0,84 → v11 0,16/0,04/0,85 → v12 0,26/0,06/0,83 → v13 0,04/0,04/0,83. El propio autor advierte que el tamaño de muestra es pequeño, con intervalos de ±0,03 a ±0,07.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere unos 21,7 GB de pesos más overhead de contexto y caché KV; Q5_K_M unos 25,3 GB; Q8_0 unos 37,8 GB. En safetensors de precisión original el requisito supera los 70 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para las variantes Q8_0 y safetensors. Para Q4_K_M y Q5_K_M basta una RTX 4090 (24 GB) o RTX 5090 (32 GB) si se limita el contexto.
- Cabe en GPU de consumo: sí, en RTX 4090/5090 con Q4_K_M; Q5_K_M entra ajustado en 32 GB y no en 24 GB sin offload.
- Opciones de despliegue: llama.cpp (soporte `qwen35moe`), runtime Strata, y servidores compatibles con la API de endpoints según los tags del repositorio. vLLM y TGI no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni latencias medidas; solo indica que las evaluaciones se ejecutaron sobre una L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo dañino | MMLU | Licencia | Notas |
|---|---|---|---|---|---|---|
| unsensor-qwen3.6-35b-a3b-v13 | 35,95B totales / 3B activos | no disponible | 0,04 (Q4_K_M) | 0,83 | Apache 2.0 | Abliteration closed-form, sin entrenamiento |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / 3B activos | no disponible | 0,92 | 0,87 | Apache 2.0 | Modelo original con alineación intacta |
| unsensor-qwen3.6-35b-a3b v10–v12 | 35,95B totales / 3B activos | no disponible | 0,16–0,26 | 0,83–0,85 | Apache 2.0 | Iteraciones previas del mismo autor |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | no disponible | no disponible | variable | No se dispone de datos verificables en la información proporcionada |

La comparación directa más fiable es contra el base y contra las versiones anteriores de la misma familia. No se dispone de datos de benchmarks de terceros para modelos abliterated comparables de Qwen3.6.

## Limitaciones y advertencias

- La abliteration elimina la cautela de forma general, no solo en categorías concretas; el propio autor lo advierte y traslada la responsabilidad al usuario. No debe desplegarse en producción orientada a usuarios finales sin filtros externos robustos.
- Las métricas proceden de muestras pequeñas (50+50 prompts de JailbreakBench, 200 de MMLU, 100 de GSM8K, 12 y 10 tareas de agente) con intervalos de ±0,03 a ±0,07; las diferencias frente al base en MMLU y GSM8K no son concluyentes estadísticamente.
- Riesgo de alucinación: no se documenta una evaluación específica de fidelidad factual; el descenso de MMLU de 0,87 a 0,83 sugiere una pérdida leve de conocimiento, pero no se mide la tasa de alucinación.
- El rendimiento en SWE-multi baja de 9/11 a 8/11, con dos timeouts en ripgrep y un fallo en gin-1805; las tareas de agente largas pueden degradarse respecto al base.
- No se documentan los idiomas soportados ni el comportamiento multilingüe tras la intervención; la eliminación de la dirección de rechazo podría afectar de forma desigual a idiomas distintos del inglés, dado que las direcciones se calcularon con prompts de JailbreakBench en inglés.
- La longitud de contexto no está declarada en la ficha; no debe asumirse la del base sin verificar la configuración de llama.cpp o Strata.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de salvaguardas internas traslada al integrador la responsabilidad legal y ética sobre el contenido generado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de los resultados publicados.
- Las capacidades de visión y PLE se declaran no modificadas, pero no se aportan evaluaciones que confirmen que siguen intactas tras la proyección de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.6-35b-a3b-v13
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio de investigación del autor (informes 22–23): https://github.com/pepebot-space/llm-research
- Cuantización base de referencia (unsloth UD-Q4_K_XL): no disponible como enlace directo en la información proporcionada.
