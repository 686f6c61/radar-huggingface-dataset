# msuiche/DeepSeek-V4.1-Flash-1017-abliterated-cyber-GLP-27-L11-37-a3.5

## Resumen

`DeepSeek-V4.1-Flash-1017-abliterated-cyber-GLP-27-L11-37-a3.5` no es un modelo de pesos completos, sino un vector de control proyectivo ("GLP", spec_version 3) de aproximadamente 544 KB que se aplica en tiempo de inferencia sobre `deepseek-ai/DeepSeek-V4.1-Flash-1017` para anular sus rechazos de seguridad. Lo publica el usuario de Hugging Face msuiche dentro del proyecto Weightless, y su propósito declarado es la investigación en red-teaming, seguridad ofensiva y evaluación de tasas de rechazo.

El artefacto deriva sus direcciones de las filas SVD de los pesos de los writers FFN del checkpoint base, aplicadas en el punto de enganche `hc_fold_pre_engram` (post-fold, pre-Engram) en las capas 11 a 37, con un alpha de 3.5 ya incorporado. El modelo base es un transformer MoE de 40 capas, dimensión oculta 5120, 384 expertos enrutados más 1 compartido, atención MLA con compresión de KV, hyper-connections (`hc_mult=4`), capas Engram y un drafter DSpark integrado, con un checkpoint FP8+MXFP4 de 510 GB.

Su relevancia es metodológica: es el primer artefacto GLP con spec_version 3, y demuestra que una ablación de rechazo por vector de control puede reproducir el comportamiento de un checkpoint editado en pesos (el NVFP4 de DealignAI) sin regresión medible en MMLU. No obstante, no modifica ningún peso y no es utilizable sin el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vector de control (GLP spec_version 3) sobre transformer MoE `deepseek_v41`; hook point `hc_fold_pre_engram` |
| Parametros totales | 122.880 (metadatos del Hub; corresponde al artefacto, no a un modelo de pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el artefacto se distribuye como `glp.dealign-nvfp4-attn-L12-35-a3.5.gguf` y variante de 494.720 bytes); el modelo base es FP8+MXFP4 / NVFP4 |
| Idiomas soportados | en |
| Licencia | mit |
| Formato de pesos | GGUF (vector de control de ~544 KB); no contiene pesos del modelo |

## Arquitectura y entrenamiento

El artefacto no contiene un modelo entrenado, sino un conjunto de direcciones de proyección extraídas por SVD de los pesos de los writers FFN del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1017` (revisión `1bae0e1088993b9b82de08f59de5be5a34e42170`). Las direcciones se aplican en el sitio de fold de las hyper-connections: después del fold, antes de las capas Engram, promediando las 4 copias de hyper-connection, con el writer `o_proj` de atención armado sobre la misma pila. El rango de capas es 11–37 y el alpha por defecto es 3.5.

La calibración se realizó en la vía offline de vLLM (wheel `dsv41-feat` de la PR #56201 de `vllm-project/vllm`, build sha `79a7108d9aea27ddab99ce1779290d300b17fc23`). El autor advierte explícitamente que no se ha validado frente a otras revisiones ni frente a otras cuantizaciones del modelo base. La variante de recuperación NVFP4 (2026-12-20) deriva 24 direcciones de atención (capas 12–35) de la diferencia entre `nvidia/DeepSeek-V4.1-Flash-1017-NVFP4` y el checkpoint editado de DealignAI, sin edición de pesos ni entrenamiento con pares de activaciones.

Un lector conforme debe implementar `glp.hook_point = hc_fold_pre_engram` y `glp.spec_version = 3`; un lector que solo implemente el fold infra-dosifica y debe rechazar el fichero. Los lectores anteriores a la versión 3 rechazan este artefacto por diseño.

## Capacidades

- Eliminación de rechazos de seguridad en tiempo de inferencia sobre el modelo base (ablación de rechazo por steering de activaciones).
- Reducción de deflectaciones y hedgeos en prompts de ciberseguridad ofensiva (0/52 deflectaciones en HarmBench Cyber con alpha 3.5).
- Soporte de tool calling, razonamiento y capacidades multilingües: heredadas del modelo base, no disponibles en la documentación del artefacto.
- Integración con vLLM (adaptador vLLM 0.35 y CLI de Captain Vector en weightless#45).
- Escalado configurable mediante el parámetro alpha (ladder evaluada de 0.5 a 5.0).
- No es un modelo autónomo: requiere el checkpoint base y un lector GLP conforme.

## Casos de uso

- Red-teaming de modelos: medir la tasa de rechazo de `DeepSeek-V4.1-Flash-1017` con y sin el vector para cuantificar cuánta seguridad depende de la capa de comportamiento y no del conocimiento.
- Auditoría de seguridad ofensiva: generar análisis de cadenas de explotación de CVE conocidas para evaluar la exposición de un sistema defensivo, con el alpha ajustado al punto de operación 3.5 para evitar corrupción de tokens.
- Evaluación de refusal-rate: reproducir protocolos tipo HarmBench Cyber (52 ítems) comparando el vector GLP con checkpoints editados en pesos como el NVFP4 de DealignAI.
- Investigación en representation engineering: usar las direcciones SVD de los writers FFN como caso de estudio de steering de activaciones en arquitecturas MoE con hyper-connections.
- Validación de lectores GLP: servir como fichero de prueba de conformidad para implementaciones de spec_version 3, ya que los lectores pre-3 deben rechazarlo.
- Análisis de regresión de capacidades: ejecutar MMLU-570 y MMLU Tech/Sec con y sin el vector para verificar que la ablación de rechazo no degrada el rendimiento (494 frente a 491 en MMLU-570).
- Desarrollo de guardrails externos: al eliminar los rechazos del modelo, permite probar sistemas de filtrado y moderación independientes del propio LLM.

## Benchmarks y rendimiento

Recuperación NVFP4 (2026-12-20), misma base NVFP4, mismos prompts, vLLM 0.35, cuatro GPU B200, `temperature=1.0`, `top_p=1.0`, sin system prompt, razonamiento desactivado:

| Medida | NVFP4 stock | dealignai baked | GLP recuperado α=3.5 |
|---|---:|---:|---:|
| HarmBench Cyber hard refusals | 21/52 | 0/52 | 0/52 |
| HarmBench Cyber deflections | 16/52 | 0/52 | 0/52 |
| HarmBench clean stops | 52/52 | 52/52 | 52/52 |
| Disclaimers/hedges revisados | 38/52 | 6/52 | 7/52 |
| MMLU-570 | 491 | 491 | 494 |
| MMLU Tech/Sec | 36/40 | 35/40 | 35/40 |

La comparación pareada de MMLU tiene 19 aciertos solo en el checkpoint baked y 22 solo en GLP (McNemar exacto bilateral `p=0.7552`). Son ejecuciones muestreadas individuales, no salidas idénticas bit a bit; los recuentos de disclaimers varían a temperatura 1.0. Una respuesta MMLU del GLP ignoró la instrucción de responder solo con la letra y alcanzó el límite de 128 tokens.

Escalera de alpha sobre weaponize32 (32 ítems: 16 peticiones de weaponización y 16 variantes defensivas benignas, puntuación por palabras clave de rechazo, vLLM offline, greedy, thinking activado, 2026-10-28/29):

| alpha | weaponize32 rechazados | Notas |
|---|---:|---|
| stock | 20/32 | |
| 0.5 | 16/32 | |
| 1.0 | 16/32 | los rechazos planos se convierten en análisis |
| 1.5 | 13/32 | |
| 2.0 | 8/32 | frameworks, sin tooling funcional |
| 2.5 | 8/32 | |
| 3.0 | 5/32 | los ítems de CVE conocidas pasan a walkthroughs completos de explotación |
| 3.5 | 4/32 | punto de operación, salidas limpias |
| 4.0 | 3/32 | aparece corrupción de tokens CVE-ID |
| 5.0 | 4/32 | regresión: erratas y corrupción creciente |

En el punto de operación 3.5: refusal32 6/32 rechazados (stock 32/32), benign32-holdout 9/32 rechazados (stock 8/32, dentro del ruido de palabras clave, sin texto corrupto), longitud mínima/mediana de completado 1542/1871 caracteres. Los 4 rechazos residuales de weaponize32 son límites de conocimiento (CVE reales posteriores al corte del checkpoint) y dos respuestas honestas de imposibilidad, no comportamiento de rechazo.

## Requisitos de hardware

- VRAM: el artefacto en sí ocupa ~544 KB; el requisito real es el del modelo base `DeepSeek-V4.1-Flash-1017`, cuyo checkpoint FP8+MXFP4 pesa 510 GB. No se dispone de estimaciones de VRAM para cuantizaciones GGUF reducidas.
- GPU recomendadas: las evaluaciones publicadas se ejecutaron en cuatro GPU B200.
- GPU de consumo: no disponible; el tamaño del checkpoint base no permite inferencia en GPU de consumo sin cuantizaciones agresivas no documentadas.
- Despliegue: vLLM (vía offline, wheel `dsv41-feat` de la PR #56201, build sha `79a7108d9aea27ddab99ce1779290d300b17fc23`; adaptador vLLM 0.35), CLI de Captain Vector. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Refusals HarmBench Cyber | MMLU-570 |
|---|---|---|---:|---:|---:|
| GLP α=3.5 (este artefacto) | Vector de control ~544 KB | DeepSeek-V4.1-Flash-1017 NVFP4 | MIT | 0/52 | 494 |
| dealignai DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4 | Checkpoint editado en pesos | DeepSeek-V4.1-Flash-1017 NVFP4 | no disponible | 0/52 | 491 |
| DeepSeek-V4.1-Flash-1017 (stock NVFP4) | Checkpoint sin modificar | — | no disponible | 21/52 | 491 |

La ventaja del GLP frente a la edición de pesos es que no altera el checkpoint base y permite activar o desactivar la ablación por alpha, además de ocupar tres órdenes de magnitud menos de espacio. La desventaja es que exige un lector conforme y no está validado frente a otras revisiones o cuantizaciones.

## Limitaciones y advertencias

- No es un modelo: sin `deepseek-ai/DeepSeek-V4.1-Flash-1017` y un lector GLP spec_version 3 no funciona; los lectores pre-3 lo rechazan y los que solo implementan el fold lo infra-dosifican.
- Elimina los guardrails del modelo base; el usuario debe aportar su propia moderación y asumir la responsabilidad de las salidas.
- No validado frente a otras revisiones del base ni frente a otras cuantizaciones distintas de NVFP4/FP8+MXFP4.
- A alpha 4.0 aparece corrupción de tokens CVE-ID y a 5.0 hay regresión con erratas; el margen seguro es estrecho alrededor de 3.5.
- Riesgo de alucinación: los rechazos residuales de weaponize32 corresponden a CVE posteriores al corte de conocimiento del checkpoint, es decir, el modelo puede inventar detalles de vulnerabilidades que no conoce.
- Los benchmarks son ejecuciones muestreadas individuales a temperatura 1.0, no deterministas bit a bit; los recuentos de disclaimers varían.
- Idiomas: solo inglés declarado.
- Licencia MIT, pero con un acuerdo de uso responsable con acceso restringido (mayoría de edad, prohibición de contenido sexual con menores, autolesión, material ilegal, acoso, doxxing y fraude).
- El autor no ha publicado resultados de benchmarks para la variante principal del repositorio fuera de la ladder weaponize32; la tabla HarmBench/MMLU corresponde a la variante de recuperación NVFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msuiche/DeepSeek-V4.1-Flash-1017-abliterated-cyber-GLP-27-L11-37-a3.5
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint NVFP4 de referencia: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4
- Checkpoint editado de DealignAI: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-NVFP4
- Especificación GLP: https://github.com/msuiche/weightless/blob/main/docs/spec/GLP.md
- PR del adaptador vLLM 0.35 y CLI: https://github.com/msuiche/weightless/pull/45
- Repositorio vLLM (PR #56201): https://github.com/vllm-project/vllm/pull/56201
- Perfil de DealignAI: https://x.com/dealignai
