# BH-Language-AI/bs-qwen35-9b-mt-v01

## Resumen

BS-QWEN35-9B-MT-v01 es un adaptador LoRA de traducción bidireccional bosnio-inglés desarrollado por BH-Language-AI sobre el modelo base Qwen/Qwen3.5-9B (Apache-2.0). Se trata del primer modelo publicado dentro de la colección BH-Translate, una línea orientada a cubrir las carencias de los modelos generalistas en una lengua de bajos recursos como el bosnio. El adaptador se distribuye como pesos PEFT en safetensors, con un tamaño de repositorio de 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo.

El modelo resuelve el problema de la traducción automática en el par en↔bs, un par poco representado en los corpus de entrenamiento de los grandes modelos multilingües. Para ello se entrenó con 60.000 pares en↔bs extraídos de OPUS-100 (corpus original de 895.000 pares tras limpieza), con rango LoRA 16 y alpha 32, durante una época y 7.500 pasos sobre hardware AMD MI250X (LUMI-G), en aproximadamente 1,5 horas.

Es relevante ahora porque demuestra un enfoque de bajo coste (fine-tuning ligero sobre un modelo de 9B con capacidades multimodales) para lenguas de bajos recursos, y porque publica explícitamente sus métricas de evaluación junto con las limitaciones del conjunto de test. El adaptador requiere desactivar el modo de razonamiento del modelo base y aplicar cadenas de parada para evitar que el modelo continúe generando turnos de diálogo inventados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre transformer Qwen3.5-9B; el adaptador se aplica sobre el modelo base multimodal |
| Parametros totales | no disponible (el adaptador ocupa 0,1 GB; el modelo base Qwen3.5-9B tiene 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (la model card menciona un merge + Q8 "follow" como trabajo futuro) |
| Idiomas soportados | bs (bosnio), en (inglés) |
| Licencia | Apache-2.0 (base y adaptador); datos de entrenamiento con licencias mixtas, solo para investigación |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft` |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-9B (revisión `c20223623576`), un transformer multimodal de 9.000 millones de parámetros con capacidades de texto e imagen (la model card emplea `AutoModelForImageTextToText` y `AutoProcessor` para cargarlo). El ajuste es un LoRA de rango 16 con alpha 32, tasa de aprendizaje 2e-5, una época y empaquetado de secuencias (packing), completando 7.500 pasos en aproximadamente 1,5 horas sobre nodos MI250X de LUMI-G. La pérdida de entrenamiento fue 1,02 y la de validación 1,10, con una brecha de 0,08 que el autor interpreta como ausencia de sobreajuste.

Los datos provienen del dataset `bs-lang-mt-enbs-v01`, derivado del subconjunto `bs-en` de OPUS-100. El corpus original limpio contiene 895.000 pares, de los cuales se usaron 60.000 para el entrenamiento. La model card advierte que las licencias de los corpus OPUS originales son mixtas y que el uso previsto es exclusivamente de investigación. No se documenta RLHF, DPO ni ninguna otra fase de alineación posterior al ajuste supervisado; tampoco se mencionan innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Traducción bidireccional bosnio↔inglés, con especial énfasis en estilo de subtítulos y frases cortas.
- Generación de texto conversacional a través de la plantilla de chat del modelo base.
- Capacidad multimodal heredada del modelo base Qwen3.5-9B (procesador de imagen y texto), aunque el adaptador está entrenado solo para traducción.
- Soporte de modo de razonamiento del modelo base, que debe desactivarse explícitamente (`enable_thinking=False`) para que traduzca en lugar de razonar en inglés.
- Control de parada mediante `stop_strings` (`\nuser\n`, `<|im_start|>`) para evitar la generación de turnos de diálogo ficticios.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico para este adaptador.

## Casos de uso

- Traducción de subtítulos y contenido audiovisual: el modelo se entrenó sobre OPUS-100, un corpus de subtítulos, por lo que es adecuado para traducir diálogos cortos entre bosnio e inglés en plataformas de vídeo o localización.
- Localización de interfaces y microcopy: frases cortas de aplicaciones móviles o webs pueden traducirse con el adaptador usando decodificación greedy (`do_sample=False`) y las cadenas de parada recomendadas.
- Investigación en traducción de lenguas de bajos recursos: sirve como base reproducible para experimentos con LoRA sobre modelos de 9B, con hiperparámetros y datos publicados.
- Generación de corpus paralelos sintéticos: el adaptador puede producir pares en↔bs para aumentar datasets de entrenamiento de otros sistemas, siempre que se revise la calidad por el riesgo de alucinación.
- Prototipado de asistentes bilingües bosnio-inglés: integrado en la plantilla de chat del modelo base, puede gestionar conversaciones de traducción de un solo turno con contexto corto.
- Evaluación comparativa de adaptadores LoRA: su configuración (r16, alpha 32, 60k pares) permite reproducir el pipeline en otros pares de lenguas y comparar chrF++ bajo las mismas condiciones.

## Benchmarks y rendimiento

Evaluación sobre el conjunto de test de OPUS-100 (1.966 pares, held-out), con thinking desactivado y corte de la continuación en `\nuser`. Métrica: chrF++.

| Dirección | chrF++ |
|---|---|
| en→bs | 35,5 |
| bs→en | 19,3 |

El autor advierte de que las referencias de subtítulos de OPUS-100 son ruidosas (desalineaciones y presencia de ekavica en las referencias en→bs mientras el modelo produce ijekavica), por lo que las cifras son una cota inferior y no una afirmación de estado del arte. No se publica BLEU porque sacrebleu 2.6.0 `corpus_bleu` devuelve 0,0 incluso para frases idénticas (bug de esa versión). La evaluación externa limpia (Flores/Tatoeba) está bloqueada por acceso restringido en el Hub y hay un conjunto dorado bosnio planificado. No se ha publicado comparación con el modelo base en el mismo test.

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa 0,1 GB; para inferencia hay que cargar el modelo base Qwen3.5-9B completo en bf16 (aproximadamente 18 GB de pesos, más overhead de activaciones y caché KV).
- VRAM estimada: en bf16, en torno a 20-24 GB para inferencia con contexto moderado; con cuantización del base a 8 bits o 4 bits (no publicada por el autor) bajaría a rangos de 10-12 GB y 6-8 GB respectivamente.
- GPU recomendadas: A100 40/80 GB, H100, L40S o MI250X/MI300X para bf16 sin cuantizar; RTX 4090 (24 GB) puede alojar el base en bf16 con contexto corto.
- Cabe en GPU de consumo (RTX 4090, RTX 3090) en bf16 con margen ajustado; en GPUs de 16 GB o menos requeriría cuantización del base, que el autor aún no ha publicado.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador y requerirían fusionar el LoRA con el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BS-QWEN35-9B-MT-v01 | 9B (base) + LoRA r16 | no disponible | Adaptador LoRA en↔bs | Apache-2.0 (datos mixtos, solo investigación) | Hugging Face, 26 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| NLLB-200 (Meta) | 600M–54B | 512 tokens | Traducción multilingüe supervisada | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | 418M–12B | 1024 tokens | Traducción multilingüe directa | MIT | Hugging Face |

No se dispone de comparación con el modelo base en el mismo test ni de cifras de chrF++ de NLLB-200 o M2M-100 para el par en↔bs en la información proporcionada.

## Limitaciones y advertencias

- El dominio de entrenamiento está dominado por subtítulos; textos largos o especializados (legal, técnico, médico) rinden peor, según el propio autor.
- El modelo solo se distribuye como adaptador LoRA; no hay versión fusionada ni cuantizada Q8 publicada todavía.
- Sin `enable_thinking=False` el modelo razona en inglés en lugar de traducir; sin las cadenas de parada inventa turnos de diálogo adicionales.
- Las métricas de evaluación son una cota inferior por el ruido de las referencias de OPUS-100; no hay comparación con el base ni evaluación en Flores/Tatoeba (bloqueada).
- Los datos de entrenamiento tienen licencias mixtas de los corpus OPUS originales y están indicados solo para investigación; conviene revisar la licencia de cada corpus antes de un uso comercial.
- Riesgo de alucinación y de deriva conversacional si no se aplican las cadenas de parada recomendadas.
- Solo cubre bosnio e inglés; no se documentan otros idiomas ni variantes dialectales.
- Con 26 descargas y 0 likes, la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-mt-v01
- Colección BH-Translate: https://huggingface.co/collections/BH-Language-AI/bh-translate
- Dataset de entrenamiento: https://huggingface.co/datasets/BH-Language-AI/bs-lang-mt-enbs-v01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Benchmark de GUI-grounding citado en la model card: https://doi.org/10.5281/zenodo.24732632
- Repositorio del benchmark: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas: https://doi.org/10.5281/zenodo.24732646
