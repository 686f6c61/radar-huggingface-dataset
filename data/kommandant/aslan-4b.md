# kommandant/ASLAN-4B

## Resumen

ASLAN-4B es un modelo de lenguaje de 4.205.751.296 parámetros (aproximadamente 4,2B) publicado por el usuario kommandant en Hugging Face, orientado al turco y con soporte de inglés. Se construye sobre el modelo base `empero-ai/Qwen3.8-4B-Distill`, que según la model card emplea la arquitectura híbrida de Qwen3.5-4B, y le transfiere la capacidad de representación semántica en turco del modelo de embeddings `BILGEM-AI/Bilge-embedding-1B` (2048 dimensiones) de TÜBİTAK BİLGEM mediante una técnica denominada Multi-Layer Representation Knowledge Distillation + CausalLM Anchor.

La propuesta es relevante porque aplica destilación de conocimiento desde un modelo de embeddings a un modelo causal de 4B para mejorar el razonamiento en turco manteniendo el rendimiento en inglés. Todo el entrenamiento y la cuantización se realizaron en una Intel Arc B580 (12 GB de VRAM, XPU), y la conversión a GGUF empleó una matriz de importancia (`imatrix`) calculada con textos de calibración en turco. El repositorio ocupa 2,7 GB e incluye dos ficheros GGUF: una versión Q4_K_M de 2,6 GB y una versión BF16 de 7,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrida (heredada de Qwen3.5-4B según la model card) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (2,6 GB) y BF16 (7,9 GB), ambas en GGUF con `imatrix` en turco |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M y BF16) |

## Arquitectura y entrenamiento

El modelo parte de `empero-ai/Qwen3.8-4B-Distill`, descrito en la model card como basado en la arquitectura híbrida de Qwen3.5-4B. Sobre ese modelo base se aplica una destilación de conocimiento en varias capas desde el modelo de embeddings `BILGEM-AI/Bilge-embedding-1B` (2048 dimensiones), combinada con un anclaje de CausalLM (CausalLM Anchor) para preservar la capacidad generativa mientras se transfiere la representación semántica en turco. El conjunto de datos citado es `BILGEM-AI/BILGE-Wiki-Tr-Plus`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo fases de RLHF o DPO. La cuantización GGUF se realizó con `imatrix` calculada sobre textos de calibración en turco, lo que según la model card mejora la fidelidad de la cuantización de baja precisión para ese idioma. El entrenamiento y la cuantización se ejecutaron íntegramente en una Intel Arc B580 de 12 GB (XPU).

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Razonamiento matemático y de sentido común, con resultados medidos en GSM8K en turco y `gsm8k_cot` en inglés.
- Capacidad de representación semántica en turco reforzada mediante destilación desde un modelo de embeddings de 2048 dimensiones.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con una ventana de contexto configurable (el ejemplo de la model card usa 8192 tokens) y un tamaño de 2,6 GB en Q4_K_M que cabe en GPU de consumo.
- Razonamiento matemático en turco: los resultados en `malhajar/gsm8k-tr` (53,3–60,0 % con Q4_K_M) lo hacen adecuado para asistencia educativa o resolución de problemas aritméticos en turco.
- Generación de texto y resúmenes en turco: la destilación desde Bilge-embedding-1B mejora la representación semántica, útil para tareas de comprensión y paráfrasis en turco.
- Asistente bilingüe turco-inglés: mantiene el rendimiento en inglés del modelo base (0,720 en `gsm8k_cot` flexible-extract) mientras mejora el turco, adecuado para usuarios que alternan ambos idiomas.
- Despliegue en hardware limitado: la versión Q4_K_M de 2,6 GB permite ejecución local en GPUs de consumo o en CPU con llama.cpp, útil para prototipos y entornos sin GPU dedicada.
- Investigación en destilación de conocimiento: el modelo sirve como caso de estudio de transferencia de un modelo de embeddings a un modelo causal de 4B, replicable en otros idiomas de bajos recursos.

## Benchmarks y rendimiento

### Turco GSM8K (`malhajar/gsm8k-tr`, primeras 30 preguntas)

| Modelo | Correctas | Acierto | Velocidad |
|---|---:|---:|---:|
| Qwen3.5-4B-Q4_K_M (base) | 2/30 | 6,7 % | 7,34 s/pregunta |
| Qwen3.8-4B-Base-Q4_K_M | 12/30 | 40,0 % | 5,57 s/pregunta |
| ASLAN-4B-Q4_K_M | 16–18/30 | 53,3–60,0 % | 4,53–4,71 s/pregunta |

La model card indica que con muestreo múltiple a `temperature=0.6` el rango observado fue de 40,0–60,0 % (12–18/30).

### Razonamiento en inglés (`gsm8k_cot`, lm-eval, `--limit 50`, 8-shot)

| Modelo | flexible-extract | strict-match |
|---|---:|---:|
| empero-ai/Qwen3.8-4B-Distill (base) | 0,720 | 0,720 |
| ASLAN-4B (BF16 Merged) | 0,720 | 0,700 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB para Q4_K_M y 7,9 GB para BF16 (tamaños de fichero GGUF).
- GPU recomendadas: la model card cita Intel Arc B580 (12 GB, XPU) como hardware de entrenamiento y cuantización; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: sí, la versión Q4_K_M de 2,6 GB cabe en GPUs de 4–8 GB de VRAM.
- Opciones de despliegue: llama.cpp (ejemplo de `llama-cli` en la model card con `--temp 0.6 --top-p 0.95 --top-k 20 --repeat-penalty 1.05 -c 8192 -ngl 99`); el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp. No se documenta vLLM ni TGI.
- Latencia y throughput: en `gsm8k-tr` con Q4_K_M se reportan 4,53–4,71 s/pregunta, frente a 5,57 s/pregunta del base Qwen3.8-4B y 7,34 s/pregunta de Qwen3.5-4B-Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K-tr (30 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASLAN-4B-Q4_K_M | ~4,2B | no disponible | 53,3–60,0 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.8-4B-Base-Q4_K_M | ~4,2B (base) | no disponible | 40,0 % | Apache 2.0 (según base) | GGUF en Hugging Face |
| Qwen3.5-4B-Q4_K_M | ~4B | no disponible | 6,7 % | no disponible | GGUF en Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos de 4B orientados al turco para comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con datos principalmente en turco e inglés, el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación; el rendimiento en GSM8K-tr varía entre 40,0 % y 60,0 % según el muestreo, lo que indica sensibilidad a los parámetros de decodificación.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el ejemplo de llama.cpp usa 8192 tokens. Solo se declaran turco e inglés.
- Restricciones de licencia: el modelo se publica bajo Apache 2.0, pero el modelo profesor `BILGEM-AI/Bilge-embedding-1B` está bajo Bilge Community License 1.0 y el dataset `BILGEM-AI/BILGE-Wiki-Tr-Plus` también tiene condiciones propias; conviene revisar ambas antes de uso comercial.
- Caveats para producción: el modelo tiene 319 descargas y 1 like en el Hub, con fecha de creación 2026-12-13, por lo que la validación comunitaria es muy limitada. Los benchmarks se basan en muestras pequeñas (30 preguntas en turco, 50 en inglés), lo que reduce la fiabilidad estadística de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/kommandant/ASLAN-4B
- Modelo base: `empero-ai/Qwen3.8-4B-Distill` (no se proporciona URL directa)
- Modelo profesor: `BILGEM-AI/Bilge-embedding-1B` (no se proporciona URL directa)
- Dataset: `BILGEM-AI/BILGE-Wiki-Tr-Plus` (no se proporciona URL directa)
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset de evaluación: `malhajar/gsm8k-tr` (no se proporciona URL directa)
