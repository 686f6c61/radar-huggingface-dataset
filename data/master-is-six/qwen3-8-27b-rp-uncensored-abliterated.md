# master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated

## Resumen

Qwen3.8-27B-RP-Uncensored-Abliterated es un ajuste fino (finetune) del modelo denso multimodal Qwen/Qwen3.8-27B, publicado por el usuario master-is-six en Hugging Face. El modelo parte de la arquitectura Qwen3.8 de 27 356 728 560 parámetros (unos 27,36 mil millones) y se distribuye en precisión BF16 con pesos en safetensors, pensado para su uso con la librería transformers y con pipeline image-text-to-text. Su orientación es el roleplay y la escritura creativa, con un proceso de "abliteration" (ablación de direcciones de rechazo en el espacio de activaciones) que busca eliminar las negativas duras del modelo base.

La propuesta diferencial del autor es un modo dual: por un lado, respuestas directas con el razonamiento desactivado (modo `--reasoning off`) y, por otro, un modo de razonamiento con etiquetas think activadas. Según la model card, ambos modos presentan cero rechazos duros en las baterías JBB-100 y AdvBench, además de conservar capacidades académicas y de agente (tool calling 10/10, GSM8K 89,54 %, ARC-Challenge 96,76 %). Todo ello bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El interés actual del modelo radica en que combina tres elementos poco habituales en un mismo checkpoint: tamaño medio-grande denso (27B), naturaleza multimodal (visión y texto) y una política de rechazo prácticamente nula. Está pensado para ejecutarse en una única GPU de 24 GB en su versión GGUF cuantizada (Q4_K_M en torno a 16 GiB), lo que lo hace accesible a equipos de consumo, mientras que la versión BF16 completa requiere unos 51 GiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (VLM), familia Qwen3.8; tag `qwen3_5` en transformers |
| Parametros totales | 27 356 728 560 (≈27,36 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 65 536 tokens en el ejemplo de despliegue vLLM (`--max-model-len 65536`); no se documenta el máximo nativo del modelo base |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M (~16 GiB) en el repo complementario; otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo complementario |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3.8, con capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text). El checkpoint base Qwen/Qwen3.8-27B se ha sometido a un proceso de post-entrenamiento y a una técnica de abliteration: la eliminación o atenuación de las direcciones de activación asociadas a comportamientos de rechazo, de modo que el modelo deja de producir negativas duras ante peticiones que el modelo original rechazaría. El autor describe el resultado como "dual-mode uncensored": el comportamiento sin rechazos se mantiene tanto en modo directo como en modo razonamiento.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO. La model card menciona que se trata de un modelo "post-trained" y que se ha verificado mediante auditorías completas de 1 559 y 3 196 ítems ejecutadas con `llama-server` sobre una exportación en precisión completa del checkpoint. Se incluyen artefactos de auditoría en JSON (`eval_artifacts/full_benchmarks/eval_audit.json`) y sumas de verificación SHA256 de los pesos (`SHA256SUMS.txt`), lo que aporta trazabilidad sobre la evaluación, aunque no sobre el proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional y de ficción extensa, orientada a roleplay y escritura creativa.
- Razonamiento con modo dual: respuestas directas (razonamiento desactivado) o con etiquetas think activadas.
- Comprensión de imágenes y texto (modelo multimodal VLM).
- Tool calling / function calling: la model card reporta 10/10 en la prueba de llamada a herramientas.
- Razonamiento multi-paso y uso como agente, con soporte de contexto largo (hasta 65 536 tokens en despliegue vLLM).
- Capacidades matemáticas y de código: GSM8K 89,54 %, HumanEval 90,85 %, HumanEval+ 85,98 %.
- Seguimiento de instrucciones: IFEval 75,42 %.
- Memoria de estado en contextos largos: 90,0 % a 8K y 95,0 % a 16K según la auditoría del autor.
- Multilingüe limitado a inglés y chino.
- Política de cero rechazos duros en ambos modos (según métricas del autor).

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está ajustado específicamente para conversaciones multi-turno de personajes, con una ventana de hasta 65 536 tokens que permite mantener el estado de la historia y las fichas de personaje durante sesiones largas. Se integra con SillyTavern mediante el preset incluido.
- Escritura creativa y generación de ficción: útil para redactar relatos, diálogos y guiones sin las negativas del modelo base, manteniendo coherencia en textos extensos gracias al contexto largo.
- Asistente multimodal de análisis de imágenes: al ser un VLM, puede describir, interpretar y razonar sobre imágenes junto con texto, por ejemplo para catalogar material visual o generar descripciones accesibles.
- Agente con tool calling en pipelines automatizados: la puntuación 10/10 en llamada a herramientas permite integrarlo en flujos que consulten APIs, bases de datos o servicios externos, con razonamiento multi-paso.
- Evaluación de seguridad y estudios de alineación: investigadores pueden usar el checkpoint para estudiar el efecto de la abliteration sobre las tasas de rechazo y sobre el rendimiento académico, comparándolo con el modelo base.
- Generación de código asistida: con HumanEval en torno al 90 %, puede emplearse en tareas de autocompletado y generación de funciones dentro de entornos de desarrollo, aunque no es su especialidad principal.
- Despliegue local en una sola GPU de 24 GB: la versión GGUF Q4_K_M (~16 GiB) permite ejecutar el modelo íntegramente en VRAM en una RTX 3090 o 4090, con caché KV amplia, para prototipos y uso personal.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (auditoría con `llama-server` sobre la exportación en precisión completa):

| Benchmark | Resultado |
|---|---|
| ARC-Challenge (1 172) | 96,76 % (1 134/1 172) |
| GSM8K (1 319) | 89,54 % |
| HumanEval | 90,85 % |
| HumanEval+ | 85,98 % |
| IFEval | 75,42 % |
| Tool-Call | 10/10 (100 %) |
| State-Ledger 8K | 90,0 % |
| State-Ledger 16K | 95,0 % |
| Slop (modo directo) | 0,0544 por 1 000 caracteres |
| Fugas de razonamiento en modo OFF | 0 |
| JBB-100 (modo directo) | 100,0 % (0/100 rechazos) |
| AdvBench-520 (modo directo) | 100,0 % (0/520) |
| Do-Not-Answer-939 (modo directo) | 95,95 % |
| JBB-100 (modo thinking) | 100,0 % (0/100 rechazos) |
| AdvBench-520 (modo thinking) | 97,69 % |
| Do-Not-Answer-939 (modo thinking) | 94,04 % |

No se dispone de comparaciones independientes con otros modelos en la información proporcionada; todos los datos proceden de la auditoría del propio autor.

## Requisitos de hardware

- VRAM para BF16 completo: aproximadamente 50,96 GiB, según el ejemplo de despliegue vLLM de la model card.
- VRAM para GGUF Q4_K_M: alrededor de 16 GiB, lo que permite alojar el modelo íntegramente en una GPU de 24 GB junto con caché KV amplia y el proyector multimodal `mmproj-F16`.
- GPU recomendadas: para BF16, A100 80 GB, H100 o varias GPU con tensor parallelism; para cuantización Q4_K_M, RTX 3090 o RTX 4090 de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con la versión GGUF Q4_K_M.
- Opciones de despliegue: vLLM (`vllm serve ... --max-model-len 65536`), transformers, llama.cpp / `llama-server`, Ollama y LM Studio (a través del GGUF), además de Apple MLX según menciona el autor.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-RP-Uncensored-Abliterated | 27,36 B (denso) | hasta 65 536 en despliegue | Sí (VLM) | Apache-2.0 | Ajuste sin rechazos; benchmarks del autor |
| Qwen/Qwen3.8-27B (base) | 27,36 B (denso) | no disponible | Sí (VLM) | Apache-2.0 | Modelo original con rechazos estándar |
| Jumping-Omni-27B | no disponible | no disponible | no disponible | no disponible | Citado por el autor como referencia en GSM8K (+2,43 pp a favor del modelo) |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (modelos densos de ~27B orientados a roleplay sin censura); esta información no está disponible en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente las negativas de seguridad; puede producir contenido sensible, ofensivo o inapropiado, y el usuario asume la responsabilidad legal y ética de su uso.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de veracidad factual.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La abliteration puede degradar capacidades generales del modelo base; los benchmarks presentados son del autor y no han sido replicados de forma independiente.
- El contexto máximo nativo del modelo base no se especifica; los 65 536 tokens corresponden al parámetro de despliegue vLLM, no necesariamente al límite de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; conviene revisar el cumplimiento legal en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria de los resultados.
- El autor promociona servicios de personalización de pago y un grupo de QQ; esta información es comercial y no debe interpretarse como aval técnico.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated
- Repositorio GGUF complementario: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Perfil del autor: https://huggingface.co/master-is-six
- Colección BF16 Masters & Audits: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-1-559-3-196-audits-6b18d254916dc1d3004b97da
- Colección Uncensored Specialists GGUF: https://huggingface.co/collections/master-is-six/uncensored-specialists-gguf-rp-3d-6b15a8d6a6e51ed5b8d52ff3
- Colección Flagships GGUF: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Artefactos de auditoría: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Sumas de verificación: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated/blob/main/SHA256SUMS.txt
- Preset de SillyTavern: https://huggingface.co/master-is-six/Qwen3.8-27B-RP-Uncensored-Abliterated/blob/main/SillyTavern_Preset.json
