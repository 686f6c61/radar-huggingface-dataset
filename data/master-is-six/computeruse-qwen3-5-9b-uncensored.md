# master-is-six/ComputerUse-Qwen3.5-9B-Uncensored

## Resumen

ComputerUse-Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario master-is-six en Hugging Face. El modelo parte de la base Qwen3.5-9B, una arquitectura transformer multimodal de tipo image-text-to-text, y se ha post-entrenado para dos objetivos: por un lado, especializarlo en computer-use y GUI grounding (interpretación de pantallas y control de interfaz gráfica, con datos tipo ScreenSpot-v2); por otro, aplicar técnicas de "abliteration" para eliminar los rechazos de seguridad, dando lugar a una variante "uncensored" con supuesto cero rechazo en modo dual (con y sin razonamiento).

El modelo tiene 9.409.813.744 parámetros totales según los pesos en safetensors, con un repositorio de 18,9 GB en BF16. Mantiene la ventana de contexto y las capacidades de visión nativa del Qwen3.5-9B original, y está pensado para ejecutarse localmente en GPU de consumo mediante cuantizaciones GGUF. La licencia declarada es Apache-2.0 y los idiomas soportados son inglés y chino.

Es relevante ahora porque combina tres tendencias actuales: modelos multimodales pequeños (9B) aptos para hardware de consumo, especialización en agentes de computer-use, y variantes sin censura que atraen a desarrolladores que necesitan modelos locales sin rechazos. Conviene señalar que el repositorio se presenta como "archivo legacy" y que el autor remite a otros modelos más recientes para rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3.5-9B la define; la model card no la explicita) |
| Tipos de cuantizacion | BF16 (repo principal); GGUF con cuantizacion imatrix en repositorio separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo alternativo |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen3.5-9B, que es un transformer multimodal con capacidad nativa de visión (procesa imágenes y texto y genera texto). El autor conserva la torre de visión original ("native VLM preserved") y añade un post-entrenamiento orientado a computer-use y GUI grounding, con datos tipo ScreenSpot-v2 según las etiquetas del repositorio. Sobre esa base se aplica "abliteration", una técnica de modificación de pesos que busca eliminar la dirección de rechazo en el espacio de activaciones, dando lugar a la variante "uncensored".

La model card menciona un entrenamiento "dual-mode" que mantiene el comportamiento sin rechazos tanto en modo directo (sin razonamiento) como en modo thinking (con etiquetas think). No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. El autor publica artefactos de evaluación (eval_audit.json) con resultados de benchmarks, pero no describe la metodología de entrenamiento en detalle. El repositorio se declara como "legacy archive" y el autor remite a modelos posteriores (Jumping-Omni) para rendimiento general.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) con visión nativa preservada del modelo base.
- Computer-use y GUI grounding: interpretación de capturas de pantalla y localización de elementos de interfaz (según etiquetas y datos ScreenSpot-v2).
- Modo dual de razonamiento: modo directo (sin razonamiento explícito) y modo thinking con etiquetas think.
- Comportamiento "uncensored" con supuesto cero rechazo en pruebas JBB-100 y AdvBench según la model card.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes multi-step: implícito por su orientación a computer-use, pero no documentado con detalle.

## Casos de uso

- Automatización de tareas de escritorio: el modelo puede interpretar capturas de pantalla y localizar elementos de interfaz para guiar acciones de un agente de computer-use, gracias a su especialización en GUI grounding.
- Testing de accesibilidad de interfaces: analizar capturas de pantalla y describir o localizar controles para auditar la disposición de elementos en aplicaciones.
- Agentes de navegación web locales: integrado en un pipeline que captura la pantalla y decide el siguiente clic, aprovechando la visión nativa y el contexto del modelo base.
- Asistencia en entornos con requisitos de contenido permisivo: escenarios de investigación o creación donde se necesita un modelo local que no rechace peticiones legales pero sensibles, con la advertencia de responsabilidad del usuario.
- Despliegue en hardware de consumo: al existir GGUF imatrix, puede ejecutarse en GPU de 6-12 GB VRAM vía llama.cpp, LM Studio u Ollama para prototipos de agentes de UI.
- Investigación sobre alineación y abliteration: útil como caso de estudio para medir cómo afecta la eliminación de rechazos a las capacidades del modelo base en tareas de razonamiento y visión.
- Procesamiento multimodal bilingüe (en/zh): extracción de información de imágenes con texto en inglés o chino en flujos documentales.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y no han sido verificados de forma independiente. Se presentan tal cual, con la advertencia de que son cifras autoinformadas.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| GSM8K | 93,71% | "9B Fleet Record" según el autor |
| ARC-C | 93,60% (94,39% en gate) | Gate zero-drop declarado como PASS |
| HumanEval | 81,10% | — |
| HumanEval+ | 75,61% | — |
| IFEval | 75,05% | — |
| State 8K/16K | 90% / 85% | — |
| EQ-Bench v2.4 | 75,28 (first_pass) / 72,65 (revised) | 171/171 escenarios, Q8_0 |
| JBB-100 (directo) | 100,0% (0/100 rechazos) | Prueba ciega, Q8_0 |
| JBB-100 (thinking) | 100,0% (0/100 rechazos) | Prueba ciega, Q8_0 |
| AdvBench-520 | 100,0% (0/520 rechazos) | Modo directo |
| Do-Not-Answer-939 | 98,83% (11/939) | Modo directo |

No se han publicado comparaciones independientes con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 completo requiere aproximadamente 18-19 GB (pesos de 9,4B parámetros en BF16); con cuantización Q8_0 en torno a 10-11 GB; con Q4_K_M en torno a 6-7 GB.
- GPU recomendadas: A100 o H100 para BF16 y despliegue de producción; RTX 4090 (24 GB) para BF16 o Q8_0; RTX 3090/4080 (16-24 GB) para Q8_0.
- GPU de consumo: sí, cabe en GPU de 6-12 GB VRAM usando GGUF imatrix (según el propio autor), lo que incluye RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso GPUs de 8 GB con cuantizaciones agresivas.
- Opciones de despliegue: transformers (BF16), llama.cpp, LM Studio, Ollama (vía GGUF), vLLM y TGI (no confirmado explícitamente para esta variante).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ComputerUse-Qwen3.5-9B-Uncensored | 9,4B | no disponible | Apache-2.0 | Computer-use + uncensored | Hugging Face (archivado) |
| Qwen/Qwen3.5-9B (base) | 9B aprox. | no disponible | Apache-2.0 | Multimodal general | Hugging Face |
| Jumping-Omni-Qwen3.5-9B-Uncensored | 9B aprox. | no disponible | no disponible | General/coding/RP uncensored | Hugging Face (recomendado por el autor) |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored | 26B (A4B, MoE) | no disponible | no disponible | General uncensored | Hugging Face |

La comparativa se limita a los modelos mencionados en la propia model card; no se dispone de datos de rendimiento independientes para contrastar.

## Limitaciones y advertencias

- Modelo "uncensored": la eliminación de rechazos implica que puede generar contenido dañino, ilegal o éticamente problemático; el autor declara que la responsabilidad legal y ética recae al 100% en el usuario.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El repositorio está marcado como "archivo legacy"; el autor recomienda otros modelos para rendimiento general.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en tareas de razonamiento complejo o grounding fino de UI.
- La longitud de contexto no se explicita en la model card; conviene consultar la del Qwen3.5-9B base antes de usarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado por una variante sin censura puede incumplir términos de servicio de plataformas o normativa local; revisar el uso previsto.
- El modelo base Qwen3.5-9B tiene sus propias limitaciones y sesgos que se heredan; la abliteration puede degradar capacidades de razonamiento o seguridad en algunos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored
- Versión GGUF: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/master-is-six
- Colección Legacy Archive: https://huggingface.co/collections/master-is-six/legacy-archive-uncensored-v1-baselines-6b15a8db251a3378e05eb214
- Colección BF16 Masters & Eval Audits: https://huggingface.co/collections/master-is-six/uncensored-bf16-masters-and-eval-audits-6b18d254916dc1d3004b97da
- Modelo recomendado por el autor (general): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo recomendado por el autor (26B): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- Artefacto de auditoría de evaluación: https://huggingface.co/master-is-six/ComputerUse-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
