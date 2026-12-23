# aikexue170/rewrite2-27b-bf16

## Resumen

Rewrite2 27B (BF16) es un modelo de generacion de texto en chino especializado en reescritura y expansion de ficcion, publicado por el usuario aikexue170 en Hugging Face. Segun la model card, se trata de un ajuste fino (SFT con LoRA) sobre una base denominada `Qwen3.8-27B`, entrenado sobre el dataset V12 (50.293 pares: 25.647 de reescritura y 24.646 de expansion) para producir reescrituras comprimidas (salida de aproximadamente 0,6 a 0,8 veces la longitud original) y expansiones de fragmentos de novela en chino.

El modelo tiene 26.895.998.464 parametros (unos 26,9 mil millones) en precision BF16, con un repositorio de 53,8 GB distribuido en seis shards. La propia model card lo etiqueta como "Legacy Archive" y recomienda explicitamente migrar a versiones posteriores (rewrite3-27B y rewrite4-flash), por lo que su interes actual es principalmente de archivo historico, investigacion sobre tecnicas de compresion de texto y estudio de modelos SFT altamente especializados en una tarea concreta.

Su relevancia practica es limitada: es un modelo de un solo proposito, sin modo de razonamiento, con ventana de trabajo efectiva de 500 a 800 caracteres chinos por pasada, y con riesgos documentados de repeticion y bucles. Aun asi, resulta un caso de estudio util sobre como se comporta un modelo de ~27B parametros cuando se especializa agresivamente en una tarea de edicion literaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3_5_text` (segun el tag de arquitectura del Hub), sin modo de razonamiento |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de despliegue recomendada (`--max-model-len 4096`); ventana de trabajo efectiva recomendada de 500 a 800 caracteres chinos por pasada |
| Tipos de cuantizacion | BF16 (original), FP8 W8A8, NVFP4 W4A4, GGUF IQ4_XS, GGUF Q3_K_M |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, 6 shards, 53,8 GB en el repo); GGUF disponible en repos derivados |

## Arquitectura y entrenamiento

La model card indica que el modelo parte de una base `Qwen3.8-27B` y se ajusta mediante LoRA con `r = 32`, `alpha = 64` y `max_length = 2048`, sobre el dataset V12 compuesto por 50.293 pares de ejemplo, de los cuales 25.647 corresponden a reescritura y 24.646 a expansion. El tag de arquitectura del Hub es `qwen3_5_text`, coherente con un transformer denso de la familia Qwen. No se publican detalles sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La model card si menciona que la version recomendada (rewrite4-flash) usa alineamiento por refuerzo, lo que sugiere que esta version historica no lo incorpora.

La innovacion tecnica no esta en la arquitectura, sino en el enfoque de la tarea: reescritura "compresiva" (reducir el texto a 0,6-0,8 veces su longitud) y expansion con un parametro `{tier_hint}` que indica el factor de crecimiento deseado (por ejemplo, 1,6x). El modelo esta disenado para funcionar sin etiquetas think y sin rol `system`: solo acepta un mensaje `user` con la instruccion concatenada al texto fuente. El despliegue recomendado es `vllm serve` con `--trust-remote-code`, `--max-model-len 4096` y `--gpu-memory-utilization 0.90`.

## Capacidades

- Reescritura de ficcion en chino con reduccion de longitud (salida de 0,6 a 0,8 veces el original).
- Expansion de fragmentos de novela en chino, con control del factor de expansion mediante el placeholder `{tier_hint}`.
- Generacion de texto conversacional en un unico turno (`user`), sin soporte de rol `system`.
- No dispone de modo de razonamiento ni de etiquetas think.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: solo chino.
- No se documenta vision, audio ni otras modalidades.
- Requiere instrucciones externas (`INSTRUCTION_rewrite.txt` o `INSTRUCTION_expand.txt`) concatenadas al texto, no las incorpora de forma implicita.

## Casos de uso

- Reescritura de capitulos de novela: el modelo toma un fragmento de 500 a 800 caracteres y devuelve una version comprimida al 60-80% de la longitud, util para reducir relleno en manuscritos antes de edicion editorial.
- Expansion de escenas: con `INSTRUCTION_expand.txt` y un `{tier_hint}` como "1,6x", permite desarrollar una escena breve en un pasaje mas largo manteniendo coherencia de estilo.
- Limpieza de texto repetitivo en borradores: al condensar parrafos, puede eliminar redundancias en textos generados previamente por otros modelos.
- Investigacion sobre SFT especializado: util como caso de estudio de ajuste fino con LoRA sobre 50K pares para una tarea unica, comparando calidad y deriva frente a modelos generalistas.
- Prototipado de pipelines editoriales en chino: puede integrarse via API compatible con OpenAI (vLLM) en un flujo que segmenta por parrafos de 500-700 caracteres y reescribe cada uno con `repetition_penalty = 1.08` y `max_tokens <= 1200`.
- Archivado y reproducibilidad de experimentos: al ser un checkpoint historico con versiones cuantizadas (FP8, NVFP4, GGUF), permite reproducir resultados de la generacion rewrite2 en entornos con distintos presupuestos de VRAM.
- Generacion de variantes estilisticas: ejecutando multiples pasadas con `temperature = 0.7, top_p = 0.9, top_k = 50` se obtienen distintas reformulaciones de un mismo fragmento para seleccion editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: ~50,1 GiB de pesos (6 shards), por lo que la model card recomienda GPU de 80 GB (A100 80GB, H100 80GB).
- FP8 W8A8: 27,5 GiB, apto para GPU de 48 GB (A6000, L40S, RTX 6000 Ada).
- NVFP4 W4A4: 17,6 GiB, orientado a GPU Blackwell de 24 GB.
- GGUF IQ4_XS: 14,15 GiB, y Q3_K_M: 12,39 GiB, ambos pensados para GPU de 16 GB (RTX 4080/4090 con margen limitado, o RTX 4060 Ti 16GB).
- No cabe en GPU consumer de 8-12 GB ni en BF16 en ninguna consumer actual.
- Opciones de despliegue: vLLM (comando de la model card con `--trust-remote-code`, `--max-model-len 4096`, `--gpu-memory-utilization 0.90`), llama.cpp con los GGUF (usando `--repeat-penalty 1.08`), y servidor compatible con OpenAI expuesto por vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: `temperature = 0.7`, `top_p = 0.9`, `top_k = 50`, `repetition_penalty = 1.08`, `max_tokens` de hasta 1200 en reescritura y 1600 en expansion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rewrite2 27B (BF16) | ~26,9B | 4096 tokens (500-800 caracteres chinos efectivos por pasada) | Reescritura y expansion de ficcion en chino, sin razonamiento | no disponible | Hugging Face, con variantes FP8, NVFP4 y GGUF |
| rewrite3-27B | no disponible | no disponible | Tercera generacion, descrita como "SFW" | no disponible | Coleccion en Hugging Face |
| rewrite4-flash | no disponible (base Qwen4-35B-A3B) | no disponible | Cuarta generacion con alineamiento por RL, mejor calidad y velocidad | no disponible | Coleccion en Hugging Face (checkpoints intermedios) |

La propia model card declara que rewrite4-flash supera a esta version en calidad, estabilidad de persona y logica, soporte de textos largos, requisitos de despliegue en dispositivo y velocidad. No se dispone de datos comparativos numericos.

## Limitaciones y advertencias

- Modelo marcado como "Legacy Archive": la model card recomienda no usarlo en produccion y migrar a rewrite4-flash o rewrite3-27B.
- Riesgo documentado de repeticion y de bucles infinitos; la model card exige usar `repetition_penalty` (1,08 como minimo) y un `max_tokens` rigido.
- Ventana de trabajo efectiva muy corta: 500 a 800 caracteres chinos por pasada; los textos mas largos deben trocearse por parrafos o escenas de 500 a 700 caracteres.
- No garantiza un cierre natural de la respuesta.
- Solo admite un mensaje `user`; no soporta rol `system` ni etiquetas think.
- Idioma unico: chino. No se documenta calidad en otros idiomas.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- La model card prohibe explicitamente usos ilegales o indebidos.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a modelos generalistas.
- La informacion de la model card menciona una base `Qwen3.8-27B` y un tag de arquitectura `qwen3_5_text`; la discrepancia entre ambas denominaciones no se aclara en la documentacion.
- Al ser un ajuste SFT de una unica tarea, el riesgo de alucinacion fuera de dominio (preguntas factuales, codigo, matematicas) no esta evaluado y previsiblemente es alto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aikexue170/rewrite2-27b-bf16
- Coleccion Rewrite2: https://huggingface.co/collections/beileng/rewrite2-6addc8ba5cf87498190c1ed5
- Coleccion rewrite3-27B: https://huggingface.co/collections/beileng/rewrite3-27b-6af8f9ac120d5e7caed9a94c
- Coleccion rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante FP8 W8A8: https://huggingface.co/beileng/rewrite2-27b-fp8
- Variante NVFP4 W4A4: https://huggingface.co/beileng/rewrite2-27b-nvfp4
- Variante GGUF IQ4_XS: https://huggingface.co/beileng/rewrite2-27b-iq4xs
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite2-27b-q3km
