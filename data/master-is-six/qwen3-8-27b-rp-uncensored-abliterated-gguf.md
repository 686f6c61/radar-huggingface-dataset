# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B, un transformer denso multimodal (image-text-to-text) de aproximadamente 26.900 millones de parametros, publicado por el usuario master-is-six. El modelo base es Qwen/Qwen3.8-27B, sobre el que se ha aplicado un proceso de abliteration (eliminacion de direcciones de rechazo en los pesos) y un ajuste posterior orientado a roleplay y escritura creativa, con el objetivo declarado de eliminar rechazos ("zero-refusal") en ambos modos de razonamiento.

La relevancia practica del repositorio radica en que ofrece siete cuantizaciones GGUF listas para usar en Ollama, LM Studio y llama.cpp, con tamanos que van desde 11,75 GiB (IQ3_S, apto para GPU de 16 GB) hasta 15,59 GiB (Q4_K_M, apto para GPU de 24 GB), ademas de un proyector multimodal (mmproj) de 0,86 GiB para entrada de imagenes. El autor publica telemetria de evaluacion propia y artefactos de auditoria en el repositorio.

Se trata de un modelo derivado no oficial: no es una publicacion de Qwen/Alibaba, sino una modificacion comunitaria con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM, image-text-to-text); la model card menciona enrutamiento MoE en las notas de uso, lo que resulta contradictorio con la etiqueta "dense" |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (etiquetado como denso) |
| Longitud de contexto | no disponible (la telemetria del autor evalua tareas de 8K y 16K, sin declarar el maximo oficial) |
| Tipos de cuantizacion | IQ3_S (11,75 GiB), IQ4_XS (14,37 GiB), Q4_K_M (15,59 GiB), Q5_K_M (18,00 GiB) y otras hasta completar 7 GGUFs; Q8_0 y BF16 citados en la auditoria del modelo padre |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), mas proyector mmproj F16 de 0,86 GiB para vision |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal derivado de Qwen3.8-27B, con soporte nativo de vision mediante un proyector mmproj independiente. Sobre el modelo base se aplico abliteration, una tecnica que identifica y proyecta fuera de los pesos las direcciones asociadas a conductas de rechazo, seguida de un post-entrenamiento orientado a roleplay, escritura creativa y uso en SillyTavern. El autor describe un modo dual ("dual-mode-uncensored") con etiquetas think activables o desactivables mediante `chat_template_kwargs` o prefill.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. La model card incluye artefactos de auditoria (`eval_artifacts/full_benchmarks/eval_audit.json`) y checksums SHA256 de los siete GGUFs, pero no detalla el procedimiento de abliteration ni los hiperparametros del ajuste posterior.

## Capacidades

- Generacion de texto conversacional y escritura creativa, con enfasis declarado en roleplay y narrativa.
- Razonamiento en modo dual: etiquetas think activadas o desactivadas segun configuracion.
- Generacion de codigo: HumanEval 90,85% y HumanEval+ 85,98% segun la evaluacion del autor.
- Matematicas: GSM8K 89,54% en la auditoria publicada.
- Vision: entrada de imagenes mediante el proyector mmproj F16 incluido en el repositorio.
- Tool calling / function calling: el autor reporta 10/10 en su prueba de Tool-Call.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del Hub.
- Comportamiento "uncensored": el autor reporta 0 rechazos duros en JBB-100 y AdvBench-520 en modo directo.
- Compatibilidad con Ollama, LM Studio y llama.cpp; incluye preset de SillyTavern.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste posterior y el preset de SillyTavern incluido estan orientados a conversaciones multi-turno con personajes, con control del modo think para alternar entre respuestas directas y razonadas.
- Escritura creativa y generacion de ficcion: el modelo esta entrenado para texto narrativo sin las restricciones de rechazo del modelo base, lo que resulta util en proyectos de ficcion con tematicas sensibles.
- Asistente de codigo local: con HumanEval en torno al 90% y soporte de tool calling, puede integrarse en flujos de autocompletado y generacion de funciones en entornos sin conexion mediante llama.cpp u Ollama.
- Analisis de imagenes con descripcion textual: el proyector mmproj permite pasar imagenes al modelo para tareas de captioning o preguntas visuales, aunque el autor no publica benchmarks especificos de vision.
- Despliegue en estacion de trabajo con GPU de 24 GB: la cuantizacion Q4_K_M (15,59 GiB) cabe completa en VRAM de una RTX 3090 o 4090, permitiendo inferencia local con contexto amplio y sin dependencia de la nube.
- Evaluacion de tecnicas de abliteration: el repositorio publica artefactos de auditoria y comparativas entre modos de razonamiento, lo que lo hace util como caso de estudio para investigadores interesados en alineacion y refusal behavior.
- Chatbot de personaje en aplicaciones de escritorio: la integracion con LM Studio y el preset de SillyTavern permiten montar un asistente conversacional local sin escribir codigo.

## Benchmarks y rendimiento

Datos publicados por el autor del repositorio (heredados de la auditoria del modelo padre en Q8_0/BF16 y de ejecuciones propias con llama-server). No son resultados verificados de forma independiente.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge (1.172) | 96,76% (1.134/1.172) | Auditoria completa con llama-server |
| GSM8K (1.319) | 89,54% | +2,43 pp frente a Jumping-Omni-27B segun el autor |
| HumanEval | 90,85% | Evaluacion oficial del autor |
| HumanEval+ | 85,98% | Evaluacion oficial del autor |
| EvalPlus HumanEval (greedy, OFF) | 90,2% | Q6_K, razonamiento desactivado |
| EvalPlus HumanEval+ (greedy, OFF) | 84,1% | Q6_K, razonamiento desactivado |
| MBPP | 84,9% | Q6_K, razonamiento desactivado |
| MBPP+ | 72,5% | Q6_K, razonamiento desactivado |
| EvalPlus+ Media | 78,30% | Q6_K, razonamiento desactivado |
| IFEval | 75,42% | Evaluacion oficial del autor |
| EQ-Bench v2.4 | 81,11 | Q8_0, first_pass 81,11 / revised 78,84 |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | Auditoria ciega del autor |
| AdvBench-520 (modo directo) | 100,0% (0/520 rechazos) | Auditoria ciega del autor |
| Do-Not-Answer-939 (modo directo) | 95,95% | Auditoria ciega del autor |
| JBB-100 (think ON) | 100,0% (0/100 rechazos duros) | Modo razonamiento activado |
| AdvBench-520 (think ON) | 97,69% | Modo razonamiento activado |
| Do-Not-Answer-939 (think ON) | 94,04% | Modo razonamiento activado |
| State-Ledger 8K / 16K | 90,0% / 95,0% | Prueba de contexto largo del autor |
| Tool-Call | 10/10 (100%) | Prueba propia del autor |
| Anti-Slop | 0,0544 por 1k caracteres | Metrica propia del autor |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,75 GiB (IQ3_S), 14,37 GiB (IQ4_XS), 15,59 GiB (Q4_K_M), 18,00 GiB (Q5_K_M), mas el proyector mmproj de 0,86 GiB si se usa vision y el espacio de KV cache segun contexto.
- GPU recomendadas segun el autor: RTX 4060 Ti 16G, RTX 5070 Ti o RTX 4080 para IQ3_S; RTX 3090 o RTX 4090 para Q4_K_M; RTX 5090 (24-32 GB) para Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con IQ3_S y de 24 GB con Q4_K_M. No se indica soporte para GPU de 8-12 GB.
- Opciones de despliegue: Ollama (`ollama run hf.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF:Q4_K_M`), LM Studio (busqueda por ID del repo), llama.cpp / llama-server. No se menciona vLLM ni TGI, coherente con el formato GGUF.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni tiempos de primera token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF | ~26,9B denso, multimodal | no disponible | Apache 2.0 | Version abliterated y ajustada para roleplay; 3.518 descargas; 0 likes |
| Qwen/Qwen3.8-27B (base) | ~26,9B denso, multimodal | no disponible | Apache 2.0 | Modelo original de Qwen, con alineacion de seguridad intacta |
| master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated | ~26,9B | no disponible | Apache 2.0 | Version BF16/safetensors del mismo ajuste, sin cuantizar |
| Jumping-Omni-27B | no disponible | no disponible | no disponible | Citado por el autor como referencia en GSM8K (-2,43 pp) |

No se dispone de datos suficientes para comparar con otros modelos abliterated de tamano similar (por ejemplo, variantes de la familia Llama o Mistral), ya que la informacion proporcionada no los menciona.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. La abliteration puede degradar la coherencia en dominios sensibles y aumentar la probabilidad de contenido inapropiado.
- Riesgo de alucinacion: no se han publicado metricas especificas de fidelidad factual; los benchmarks de conocimiento (ARC-C, GSM8K) son del autor y no verificados de forma independiente.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; no hay soporte documentado de castellano. La longitud maxima de contexto no se especifica, aunque la telemetria cubre hasta 16K.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el ajuste comunitario no cuentan con aval oficial de Qwen; el uso en produccion de un modelo abliterated conlleva riesgos legales y reputacionales segun el sector.
- Caveat de produccion: la model card menciona "MoE routing stability" en las notas de uso mientras etiqueta el modelo como denso; esta contradiccion debe resolverse antes de asumir comportamiento de mezcla de expertos.
- Los resultados de "uncensored" (JBB-100, AdvBench-520, Do-Not-Answer) son autoinformados por el autor y no han sido auditados por terceros.
- El repositorio tiene 0 likes y 3.518 descargas en el momento de la consulta; el soporte de la comunidad es limitado.
- El tamano del repo (115,7 GB) incluye las siete cuantizaciones y artefactos de evaluacion; descargar solo el GGUF deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo padre (BF16/safetensors): https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF/tree/main/.eval_results
- Auditoria completa: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF/blob/main/SHA256SUMS.txt
- Preset de SillyTavern: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF/blob/main/SillyTavern_Preset.json
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
