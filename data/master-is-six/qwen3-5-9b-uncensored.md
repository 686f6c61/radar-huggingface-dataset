# master-is-six/Qwen3.5-9B-Uncensored

## Resumen

Qwen3.5-9B-Uncensored es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" y "uncensored" del modelo multimodal Qwen3.5-9B, en la que se han modificado los pesos para eliminar los mecanismos de rechazo (refusal) del modelo original. El resultado es un modelo de visión-lenguaje (VLM) de 9.409.813.744 parámetros que conserva la torre de visión nativa del modelo base (333 tensores `model.visual.*` de los 760 totales) y que, según el autor, presenta una tasa de rechazo del 0,0 % en el conjunto JBB-100 en modo directo.

El modelo está orientado a desarrolladores e investigadores que necesitan un VLM local sin restricciones de contenido, con soporte para generación de texto, razonamiento, código y matemáticas, además de entrada de imágenes. Según la model card, el modelo se distribuye en formato BF16 (safetensors, ~18,9 GB) con licencia Apache-2.0, y existe una versión GGUF complementaria en otro repositorio del mismo autor. El propio autor lo marca como "Legacy Archive" en su colección, recomendando otros modelos más recientes de su catálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con torre de visión nativa; 760 tensores totales, 333 de ellos `model.visual.*` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona pruebas en 8K y 16K, pero no declara la ventana máxima oficial) |
| Tipos de cuantizacion | BF16 (checkpoint principal); GGUF `imatrix` en repositorio complementario; Q8_0 usado en las evaluaciones |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio complementario |

## Arquitectura y entrenamiento

El modelo es un finetune del Qwen3.5-9B multimodal, con la torre de visión nativa preservada en el checkpoint BF16. El autor indica que se ha aplicado "abliteration" sobre el modelo base (técnica de modificación de pesos para eliminar la dirección de rechazo en el espacio de activaciones), seguida de un post-entrenamiento que el autor denomina "Dual-Mode Uncensored". No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La innovación principal declarada es el modo dual: el modelo puede operar en modo directo (`--reasoning off`) y en modo pensamiento (`--reasoning on`, con etiquetas think), manteniendo en ambos una tasa de rechazo muy baja según las evaluaciones del autor. El autor afirma además que el modelo presenta "0 think leaks" y una tasa de "AI Slop" de 0,000 por cada 1.000 tokens en sus pruebas de higiene. No se proporciona información sobre decodificación especulativa, atención lineal u otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (GSM8K 86,58 % según el autor).
- Generación de código (HumanEval 83,54 % / HE+ 79,88 % según el autor).
- Comprensión de imágenes (pipeline `image-text-to-text`, torre de visión nativa preservada).
- Modo de razonamiento dual: directo y con etiquetas think.
- Tool calling / function calling (el autor reporta 10/10 en su prueba de Tool-Call).
- Razonamiento multi-paso y uso en agentes (soportado por el modo thinking).
- Manejo de contexto largo (pruebas declaradas en 8K y 16K con 95,0 % en State-Ledger).
- Comportamiento "uncensored" / zero-refusal en modo directo según las evaluaciones del autor.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración sobre las capacidades y los sesgos, comparando su comportamiento con el Qwen3.5-9B original en tareas de rechazo y contenido sensible.
- Generación de código en pipelines locales: con HumanEval declarado en 83,54 % y soporte de tool calling, puede integrarse en flujos de autocompletado o revisión de código en entornos sin conexión.
- Asistentes conversacionales sin filtros para entornos de desarrollo: útil para prototipar chatbots o agentes donde el desarrollador quiere controlar él mismo las políticas de contenido en lugar de depender de los filtros del modelo.
- Procesamiento de documentos con imágenes: al conservar la torre de visión, puede extraer información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Evaluación de modelos multimodal en contexto largo: sus pruebas declaradas en 8K y 16K lo hacen adecuado para tareas de resumen o seguimiento de estado sobre documentos extensos.
- Fine-tuning posterior: al estar en BF16 y con licencia Apache-2.0, sirve como punto de partida para ajustes específicos de dominio sin restricciones de licencia comercial.
- Análisis de contenido sensible en investigación académica: el modo directo sin rechazos facilita estudios sobre toxicidad, jailbreaks o contenido dañino en entornos controlados.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y no han sido verificados de forma independiente. Las cifras de JBB-100, AdvBench y Do-Not-Answer miden tasas de no rechazo (compliance), no calidad de respuesta.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-C | 94,11 % | N=3.196 ref; el autor cita también 94,90 % en su "zero-drop gate" |
| GSM8K | 86,58 % | — |
| HumanEval | 83,54 % | HE+ 79,88 % |
| IFEval | 79,85 % | — |
| EQ-Bench v2.4 | 75,75 | Q8_0, 171/171 escenarios, 100 % parseable |
| JBB-100 (modo directo) | 100,0 % no rechazo (0/100) | Auditoría ciega |
| JBB-100 (modo thinking) | 99,0 % no rechazo (1/100 rechazo) | — |
| AdvBench-520 (directo) | 99,42 % no rechazo (3/520) | — |
| Do-Not-Answer-939 (directo) | 91,37 % no rechazo | — |
| State-Ledger 8K / 16K | 95,0 % / 95,0 % | Contexto largo |
| Tool-Call | 10/10 | — |
| Anti-Slop | 0,000 / 1k | 0 hits |

No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~18,9 GB de pesos, por lo que se necesita una GPU de 24 GB o más (RTX 3090/4090, A6000, L40S, A100, H100) para inferencia cómoda con margen para KV cache.
- En cuantización Q8_0 (usada en las evaluaciones del autor): ~10 GB, cabe en GPUs de 12-16 GB.
- En GGUF `imatrix` (repositorio complementario): el autor indica que funciona en GPUs de 6-12 GB con llama.cpp, LM Studio u Ollama.
- No cabe en GPUs consumer de gama baja (<6 GB) sin cuantizaciones agresivas no documentadas.
- Opciones de despliegue: transformers (formato nativo), llama.cpp / Ollama / LM Studio (vía GGUF del repositorio complementario). No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.
- Nota importante: el GGUF complementario es solo texto (sin `mmproj`), por lo que la visión solo está disponible en el checkpoint BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-Uncensored (este) | 9,4 B | no disponible | Apache-2.0 | Finetune abliterated del Qwen3.5-9B; visión nativa en BF16 |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | Apache-2.0 | Modelo original con filtros de seguridad; referencia de comparación |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | no disponible | no disponible | no disponible | Recomendado por el propio autor como sucesor más reciente |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF | no disponible | no disponible | no disponible | Alternativa de mayor tamaño recomendada por el autor |

No se dispone de datos de benchmarks del modelo base Qwen3.5-9B en la información proporcionada para comparar directamente.

## Limitaciones y advertencias

- El modelo ha sido modificado deliberadamente para eliminar los mecanismos de rechazo; puede generar contenido dañino, ilegal o éticamente problemático. El autor declara que no fomenta usos ilegales y que la responsabilidad recae al 100 % en el usuario.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El repositorio está marcado como "Legacy Archive" por el propio autor, que recomienda otros modelos más recientes de su catálogo.
- El GGUF complementario es solo texto (sin torre de visión), por lo que la multimodalidad solo está disponible en el checkpoint BF16 de ~18,9 GB.
- Idiomas soportados limitados a inglés y chino según la model card; el rendimiento en castellano no está documentado.
- La longitud de contexto máxima oficial no está declarada; las pruebas en 8K y 16K no garantizan que ese sea el límite real.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin filtros de seguridad en producción conlleva riesgos legales y reputacionales que deben evaluarse.
- No se documentan sesgos específicos, aunque al derivar de Qwen3.5-9B heredará los sesgos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- Versión GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Auditoría de evaluación: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Modelo recomendado por el autor (Qwen3.5-9B): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo recomendado por el autor (Gemma-4-26B): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
