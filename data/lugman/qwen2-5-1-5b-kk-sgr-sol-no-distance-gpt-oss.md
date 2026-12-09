# lugman/Qwen2.5-1.5B-KK-SGR-Sol-No-Distance-GPT-OSS

## Resumen

El modelo lugman/Qwen2.5-1.5B-KK-SGR-Sol-No-Distance-GPT-OSS es un ajuste fino (fine-tune) del modelo base unsloth/Qwen2.5-1.5B-Instruct, que a su vez deriva del Qwen2.5-1.5B-Instruct de Alibaba. Lo desarrolla el usuario lugman y se distribuye bajo licencia Apache 2.0. El nombre sugiere un entrenamiento orientado a tareas de razonamiento con formato especifico (las siglas KK-SGR-Sol-No-Distance-GPT-OSS apuntan a un dataset o metodologia concreta de generacion de soluciones), aunque la model card no aporta detalles sobre el dataset ni el procedimiento de entrenamiento.

Se trata de un transformer decoder-only de 1.543.714.304 parametros (aproximadamente 1,5 mil millones), un tamano que lo situa en la categoria de modelos pequenos capaces de ejecutarse en GPU de consumo. El contexto nativo heredado del Qwen2.5-1.5B-Instruct es de 32.768 tokens, ampliable hasta 131.072 mediante configuracion. El modelo esta etiquetado unicamente para ingles, lo que limita su uso en castellano sin un ajuste adicional.

La relevancia de este modelo es limitada: se publico el 9 de diciembre de 2026, no tiene descargas ni likes, y la model card es practicamente generica (solo indica que se entreno con Unsloth y TRL). Es un artefacto de experimentacion personal mas que un modelo listo para produccion. Su interes reside en que demuestra el flujo de fine-tuning con Unsloth sobre Qwen2.5, pero carece de documentacion sobre datos, evaluacion o comportamiento esperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (heredado de Qwen2.5-1.5B-Instruct; ampliable a 131.072 con RoPE scaling) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en fp/bf16 se puede cuantizar a GGUF, AWQ, GPTQ, bitsandbytes |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9,3 GB |
| Libreria | transformers |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion por cabezas agrupadas (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings RoPE. El modelo base tiene 28 capas, 12 cabezas de atencion y 2 cabezas KV, con una dimension oculta de 1536. No se trata de un modelo MoE ni hibrido; es un denso convencional.

Sobre el entrenamiento del fine-tune no hay informacion en la model card: no se especifica el numero de tokens, la composicion del dataset, si hubo RLHF, DPO o SFT supervisado, ni la metodologia exacta. La unica pista es que se uso Unsloth junto con TRL de Hugging Face, lo que indica un entrenamiento con LoRA o QLoRA (el flujo tipico de Unsloth) y probablemente un dataset de instrucciones con formato de solucion paso a paso. El nombre "GPT-OSS" y "No-Distance" no se explican en ningun sitio. No hay paper, blog ni repositorio asociado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y resolucion de problemas de complejidad media (el fine-tune parece orientado a generar soluciones estructuradas, aunque no hay evaluacion que lo confirme).
- Generacion de codigo en lenguajes populares (Python, JavaScript, etc.), capacidad heredada del base.
- Matematicas de nivel escolar y universitario basico, con tendencia a errores en calculos multi-paso.
- Soporte de tool calling / function calling: el modelo base Qwen2.5 lo soporta, pero no hay confirmacion de que el fine-tune lo haya preservado.
- Capacidades multilingues: limitadas al ingles segun la model card; el base Qwen2.5 soporta 29 idiomas, pero el fine-tune declara solo en.
- No dispone de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en ingles: al ser un modelo de 1,5 B, se puede desplegar en una sola GPU de consumo para iterar sobre prompts y flujos sin coste de API.
- Generacion de soluciones paso a paso en dominios acotados: si el fine-tune se entreno con formato de solucion estructurada, puede usarse para producir explicaciones encadenadas en tareas de soporte tecnico, aunque requiere validacion manual.
- Fine-tuning adicional como punto de partida: al ser Apache 2.0 y pequeno, sirve como base para experimentos de ajuste con Unsloth en entornos con menos de 8 GB de VRAM.
- Generacion de codigo en entornos de desarrollo local: con cuantizacion a 4 bits cabe en GPUs de 6-8 GB y puede integrarse en editores o scripts de autocompletado.
- Clasificacion y extraccion de informacion en ingles: con prompts adecuados puede etiquetar texto o extraer entidades en pipelines de procesamiento por lotes de bajo coste.
- Educacion y demostraciones: util para ensenar el flujo de fine-tuning con Unsloth y TRL en cursos o talleres, dado su tamano manejable y su licencia permisiva.
- No recomendado para produccion multilingue ni para tareas que requieran contexto superior a 32 K tokens sin validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no hay evaluacion independiente del fine-tune. El modelo base Qwen2.5-1.5B-Instruct reporta en su propia documentacion valores como MMLU ~60, HumanEval ~37 y GSM8K ~73, pero no se puede asumir que el fine-tune los preserve o los mejore.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica 4-5 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion 8 bits: ~1,6 GB de pesos, 2-3 GB totales.
- VRAM estimada en cuantizacion 4 bits: ~0,9 GB de pesos, 1,5-2,5 GB totales segun contexto.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 2070); para 4 bits basta con 4 GB (GTX 1650, RTX 3050). En servidor, A100, H100 o L40S para alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 6 GB o mas.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), SGLang.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5 B, en una RTX 4090 se esperan decenas de tokens por segundo en bf16, pero no hay mediciones publicadas para este fine-tune concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-Sol-No-Distance-GPT-OSS | 1,5 B | 32 K | Apache 2.0 | en | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (Alibaba) | 1,5 B | 32 K (ampliable a 131 K) | Apache 2.0 | 29 idiomas | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct (Meta) | 1,2 B | 128 K | Llama 3.2 Community License | 8 idiomas | Hugging Face, muy usado |
| Gemma 2 2B Instruct (Google) | 2,6 B | 8 K | Gemma Terms of Use | multilingue | Hugging Face, muy usado |

El fine-tune de lugman no aporta ventajas documentadas frente al Qwen2.5-1.5B-Instruct original: mismo tamano, misma licencia, mismo contexto, pero sin evaluacion y con menos idiomas declarados. Frente a Llama 3.2 1B y Gemma 2 2B, la diferencia principal es la licencia Apache 2.0 (mas permisiva que la de Llama) y el contexto mayor que Gemma 2 2B, pero carece de la madurez y el soporte de la comunidad de los modelos oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct; no hay evaluacion de sesgo especifica para este fine-tune.
- Riesgo de alucinacion: alto en tareas de conocimiento factual, como en cualquier modelo de 1,5 B; el fine-tune no documenta mitigaciones.
- Limitaciones de contexto: 32 K tokens nativos; no se ha verificado que el fine-tune mantenga la extension a 131 K del base.
- Limitaciones de idioma: la model card declara solo ingles; el uso en castellano producira resultados degradados sin un ajuste adicional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base y de los datos de entrenamiento (no declarados).
- Caveat para produccion: sin benchmarks, sin documentacion del dataset y con 0 descargas, no hay evidencia de calidad; no se recomienda su uso en produccion sin una evaluacion propia.
- El nombre del modelo sugiere un entrenamiento con formato especifico que puede hacer que responda de forma estereotipada fuera de ese dominio.
- El repo ocupa 9,3 GB, lo que sugiere que puede contener multiples checkpoints o pesos en fp32 ademas de los safetensors finales; conviene revisar los archivos antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Sol-No-Distance-GPT-OSS
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
