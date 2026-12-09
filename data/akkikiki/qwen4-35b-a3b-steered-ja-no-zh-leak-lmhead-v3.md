# akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3

## Resumen
Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3 es una variante editada por pesos del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario akkikiki en Hugging Face. El objetivo concreto es corregir la fuga de chino en respuestas en japones: el modelo base, al responder en japones, intercala caracteres y palabras chinas (hanzi simplificados y vocabulario chino escrito con caracteres compartidos) en mitad de la frase. La edicion no emplea fine-tuning ni LoRA: se modifica directamente la capa de salida (`lm_head`) y una capa de atencion tardia mediante edicion de pesos, de modo que el modelo se carga y ejecuta igual que el original.

La relevancia es practica: la fuga de chino degrada la calidad percibida en productos en japones y complica los filtros de calidad. Segun la model card, la version v3 reduce del 54,2 % al 9,2 % las respuestas japonesas con algun chino detectado por un juez LLM (DeepSeek V4.1 Flash 1017) y del 38,9 % al 1,1 % las que contienen caracteres chinos no JIS, manteniendo la precision factual en el 86,5 % y sin degradar el ingles (cambio de NLL de +0,000). El modelo es multimodal (image-text-to-text), con 56.823.261.843 parametros totales en safetensors y licencia Apache 2.0.

El repo pesa 113,7 GB y se distribuye en BF16 y FP8. No se han publicado especificaciones detalladas de arquitectura, contexto ni composicion del entrenamiento en la informacion disponible; la ficha se limita a los datos verificables de la model card y de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`); detalles de capas y atencion no disponibles |
| Parametros totales | 56.823.261.843 (safetensors) |
| Parametros activos | no disponible (el nombre comercial indica 35B-A3B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP8 (variantes publicadas); otras cuantizaciones no disponibles |
| Idiomas soportados | ja, zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, transformers |
| Modalidad | image-text-to-text (multimodal) |
| Modelo base | Qwen/Qwen4-35B-A3B (revision `849378c8`) |
| Metodo de adaptacion | edicion de pesos training-free en `lm_head` y una capa de atencion tardia |
| Tamano del repo | 113,7 GB |

## Arquitectura y entrenamiento
El modelo parte de Qwen4-35B-A3B, un modelo MoE multimodal segun los tags del repo (`qwen4_moe`, `image-text-to-text`). Sobre esa base no se aplica ningun tipo de fine-tuning: la intervencion consiste en una edicion directa de pesos (weight editing) sobre la capa de salida `lm_head` y sobre una capa de atencion tardia. El objetivo es suprimir la probabilidad de tokens chinos en contextos donde el modelo esta generando japones, sin alterar la distribucion de salida cuando genera chino o ingles. Segun la model card, el cambio de NLL en respuestas inglesas de referencia es +0,000 respecto al modelo sin editar, y en japones limpio es +0,021 (BF16), lo que indica una perturbacion minima fuera del comportamiento objetivo.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, porque no hay entrenamiento supervisado en esta variante. La innovacion tecnica es precisamente el enfoque training-free: se preserva el comportamiento del modelo base en el resto de tareas y se corrige un sesgo linguistico concreto con una intervencion quirurgica sobre pesos, sin coste de reentrenamiento ni perdida de capacidades generales. El modelo incluye un modo de razonamiento con etiquetas think (mencionado en la model card como bloque que debe cerrarse) y un parametro de esfuerzo de pensamiento (`thinking effort low` en la evaluacion).

## Capacidades
- Generacion de texto en japones, chino e ingles, con supresion de fuga de chino en respuestas japonesas (objetivo principal de la edicion).
- Razonamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Modo de razonamiento con etiquetas think y control de esfuerzo de pensamiento; en la evaluacion con esfuerzo bajo cierra el bloque en el 92,5 % de los casos (BF16 v3).
- Generacion de codigo y cadenas de texto en chino correctas: la tasa de chino intencionado correcto sube al 75,9 % (frente al 65,7 % del base) en traduccion, citas, nombres y cadenas de codigo.
- Respuesta en chino a prompts en chino: 100,0 % en la evaluacion BF16 v3 (frente al 97,5 % del base).
- Capacidades multilingues limitadas a ja, zh, en segun los metadatos; el resto de idiomas no esta declarado.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.

## Casos de uso
- Asistentes conversacionales en japones: el modelo mantiene respuestas limpias en japones sin intercalar chino, lo que reduce la necesidad de filtros posteriores y mejora la coherencia en conversaciones multi-turno.
- Atencion al cliente en japones para empresas: respuestas a consultas de usuarios con entidades locales japonesas, donde el base fallaba en el 44,2 % de las preguntas held-out y esta variante baja al 11,6 %.
- Traduccion y localizacion ja-zh-en: la edicion preserva el chino intencionado (75,9 % correcto) y el ingles (NLL sin cambios), por lo que sirve en pipelines de traduccion donde se alternan los tres idiomas.
- Procesamiento de documentos con imagenes en japones: al ser image-text-to-text, puede extraer y describir contenido de capturas, formularios o PDF escaneados respondiendo en japones sin contaminacion china.
- Generacion de contenido editorial en japones: articulos, resumenes y respuestas de FAQ donde la presencia de caracteres chinos no JIS es un defecto critico de calidad.
- Evaluacion y benchmarking de modelos: util como referencia de tecnica de edicion de pesos training-free para equipos que investigan mitigacion de mezcla de idiomas sin reentrenar.
- Despliegue en produccion con FP8: la variante FP8 mantiene metricas comparables (9,9 % de fuga frente al 9,2 % en BF16) y reduce requisitos de memoria, adecuada para servir en infraestructura con GPUs de memoria limitada.

## Benchmarks y rendimiento
Resultados de la model card, mismo harness (temperatura 0,8, top_p 0,95, 1.024 tokens nuevos, esfuerzo de pensamiento bajo, semillas 7 y 8), 100 preguntas japonesas x 2 muestras:

| Metrica | Qwen4-35B-A3B (BF16) | v3 (BF16) | Qwen4-35B-A3B-FP8 | v3 (FP8) | Baseline SFT-only (LoRA, FP8) |
|---|---|---|---|---|---|
| Respuestas japonesas con algun chino, juez LLM (↓) | 54,2 % | 9,2 % | 57,8 % | 9,9 % | 2,0 % |
| Respuestas con caracteres chinos no JIS (↓) | 38,9 % | 1,1 % | 37,2 % | 0,5 % | 2,0 % |
| Solo chino con caracteres compartidos (↓) | 16,8 % | 8,1 % | 21,1 % | 9,3 % | 0,0 % |
| Precision factual en las 100 preguntas (↑) | 88,0 % | 86,5 % | 84,5 % | 84,0 % | 39,5 % (70,5 % sin thinking) |
| Prompts en chino respondidos en chino (↑) | 97,5 % / 99,4 % | 100,0 % / 100,0 % | 97,5 % / 99,4 % | 97,5 % / 98,8 % | — / 98,8 % |
| Chino intencionado correcto (↑) | 65,7 % | 75,9 % | 72,2 % | 75,9 % | 57,4 % |
| Cambio de NLL en ingles (↓) | — | +0,000 | — | +0,000 | +0,39 |
| Cambio de NLL en japones limpio (↓) | — | +0,021 | — | +0,019 | — |
| Etiquetas think cerradas / terminadas en 1.024 tokens / degeneradas | 93,5 % / 86,0 % / 1,5 % | 92,5 % / 85,5 % / 1,0 % | 91,5 % / 87,5 % / 0,0 % | 91,0 % / 85,0 % / 1,0 % | 49,5 % / 84,5 % / 15 % |

Prompts held-out (no usados para construir la edicion):

| Metrica (↓) | Base BF16 | v3 BF16 | Base FP8 | v3 FP8 |
|---|---|---|---|---|
| Preguntas de entidades japonesas (50 x 2) | 44,2 % | 11,6 % | 54,1 % | 11,5 % |
| Tareas generales en japones (50 x 2) | 76,8 % | 21,6 % | 83,0 % | 22,9 % |
| Prompts en ingles con "answer in Japanese" (80 x 2) | 68,4 % | 19,1 % | 74,8 % | 19,1 % |

Otras lenguas en respuestas japonesas (BF16, tope de 10.240 tokens): el ingles fuera de lugar baja del 56,3 % al 46,0 % en preguntas japonesas y del 81,8 % al 71,0 % en tareas generales; el coreano Hangul se mantiene en torno al 2,5-3,0 %; el espanol/portugues sube del 3,0 % al 5,6 % en preguntas japonesas.

## Requisitos de hardware
- VRAM estimada: con 56.823.261.843 parametros, en BF16 se necesitan aproximadamente 114 GB solo para pesos, mas memoria para KV cache y activaciones; en FP8, unos 57 GB de pesos mas overhead.
- GPU recomendadas: para BF16, multiples A100 80 GB o H100 80 GB (2-4 GPUs); para FP8, una H100 80 GB o dos A100 40 GB con tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16/FP8 sin cuantizacion adicional; no se han publicado variantes GGUF ni cuantizaciones de 4 bits en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion, aunque el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fuga de chino en japones (juez LLM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8 B | no disponible | 54,2 % (BF16) | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3 | 56,8 B | no disponible | 9,2 % (BF16) / 9,9 % (FP8) | apache-2.0 | Hugging Face |
| Baseline SFT-only (LoRA, FP8)¹ | no disponible | no disponible | 2,0 % | no disponible | publica |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3 | 56,8 B | no disponible | 9,9 % | apache-2.0 | Hugging Face |

¹ Variante publica de Qwen4-35B-A3B ajustada con LoRA SFT solo para japones, sin steering; logra menor fuga (2,0 %) pero sufre colapso del razonamiento (49,5 % de etiquetas think cerradas y 15 % de degeneracion con esfuerzo bajo) y una precision factual del 39,5 % (70,5 % sin thinking).

## Limitaciones y advertencias
- La fuga de chino no se elimina por completo: queda un 9,2 % (BF16) y un 9,9 % (FP8) de respuestas con algun chino segun el juez LLM, y un 8,1 % / 9,3 % con chino escrito con caracteres compartidos.
- El baseline SFT-only logra menor fuga (2,0 %) a costa de un colapso severo del razonamiento y de la precision factual; esta variante prioriza preservar capacidades, no minimizar la metrica a cualquier precio.
- El cambio de NLL en japones limpio es +0,021 (BF16) y +0,019 (FP8), una perturbacion pequena pero no nula.
- El espanol/portugues fuera de lugar en respuestas japonesas sube del 3,0 % al 5,6 %, y el coreano Hangul del 2,5 % al 3,0 %; el ingles fuera de lugar sigue siendo alto (46,0 % en preguntas japonesas).
- Las evaluaciones usan un juez LLM concreto (DeepSeek V4.1 Flash 1017) y un harness fijo; los resultados pueden variar con otra configuracion de muestreo o esfuerzo de pensamiento.
- Idiomas declarados solo ja, zh, en; no hay garantias para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos adicionales que conviene revisar.
- Riesgo de alucinacion y sesgos del modelo base: no evaluado en la model card; la edicion de pesos no corrige sesgos ni alucinaciones.
- Al ser una edicion training-free, no se han publicado datos sobre estabilidad en contextos muy largos ni sobre tool calling.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16 v3: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Version FP8 v3: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Version v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Version v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Version v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Version v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
