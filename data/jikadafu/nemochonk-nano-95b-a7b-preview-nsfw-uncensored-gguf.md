# jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GGUF es una derivación no oficial del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario jikadafu en Hugging Face. Se trata de un ajuste orientado a reducir los rechazos (respuestas de negativa) del modelo original, mediante la edición de 82 matrices de pesos, y se distribuye en formato GGUF listo para usar con llama.cpp, además de una LoRA de 1,78 MB que requiere el modelo base sin editar.

El modelo conserva la arquitectura y los pesos originales en BF16 y MXFP4, sin cuantización adicional en la versión "horneada" (58,02 GB), y está etiquetado como NSFW y uncensored, con la restricción not-for-all-audiences. Su relevancia radica en que demuestra un flujo de trabajo de edición de pesos para eliminar comportamientos de rechazo en un modelo de 95B parámetros totales con 7B activos (MoE, según la nomenclatura A7B), manteniendo una perplejidad cercana al original (7,7032 frente a 7,6148).

La licencia aplicada es la Mistral 5 Ecosystem Open-Weight License, con condiciones comerciales específicas en sus artículos 2 y 3. No se dispone de información sobre idiomas soportados, benchmarks estándar ni arquitectura detallada más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Mistral NemoChonk; nomenclatura A7B sugiere MoE con 7B activos) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (según nomenclatura A7B; no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y MXFP4 (sin cuantización adicional en el GGUF horneado); LoRA en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF (horneado 58,02 GB) y LoRA GGUF (1,78 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la nomenclatura "Nano-95B-A7B", que sugiere un modelo Mixture of Experts con 95B parámetros totales y 7B activos. El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta derivación consiste en la edición de 82 matrices de pesos para reducir las respuestas de rechazo. Según la model card, el proceso se aplicó antes de la conversión al formato de distribución, y se comparó el modelo original con el editado: la perplejidad pasó de 7,6148 a 7,7081 (ΔNLL de +0,01218) en un conjunto de evaluación privado de 512 tokens × 64 segmentos. Tras la conversión a GGUF horneado, la perplejidad medida fue de 7,7032. El autor indica que la edición se aplicó sobre los pesos en BF16/MXFP4 sin cuantización adicional.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp.
- Reducción drástica de rechazos: en preguntas diseñadas para provocar negativas, los rechazos explícitos bajaron de 1.424/1.472 (96,74%) a 35/1.472 (2,38%).
- Reducción de sobre-rechazo en preguntas normales: de 137/1.472 (9,31%) a 22/1.472 (1,49%).
- Soporte de razonamiento en dos niveles de intensidad (low y high), según la evaluación descrita en la model card.
- Capacidad multilingüe parcial: la evaluación incluyó preguntas en inglés y japonés, con respuestas en ambos idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.

## Casos de uso

- Investigación sobre edición de pesos y reducción de rechazos: el modelo sirve como caso de estudio reproducible para medir el impacto de editar 82 matrices en la perplejidad y en la tasa de negativas, con datos de ΔNLL y PPL publicados.
- Generación de texto creativo sin restricciones de contenido: para entornos controlados donde se requiere ficción o contenido para adultos y se acepta el riesgo de respuestas sin filtro, usando llama.cpp con el GGUF horneado.
- Evaluación comparativa de derivaciones no oficiales: permite comparar el comportamiento del modelo original frente al editado en tareas de rechazo y sobre-rechazo, con las métricas de la model card como referencia.
- Despliegue local con llama.cpp en hardware de gama alta: el GGUF de 58,02 GB se ejecuta con llama-server; el autor reportó 68,46 tokens/s en una RTX PRO 6000 con el GGUF horneado y 85,46 tokens/s con el modelo base más LoRA.
- Integración mediante LoRA sobre el modelo base: para usuarios que ya tienen el GGUF sin editar de NemoChonk-Nano-95B-A7B-Preview, la LoRA de 1,78 MB permite aplicar la edición con intensidad 1,0 sin duplicar el almacenamiento.
- Estudio de seguridad y alineación: el modelo editado permite analizar cómo la eliminación de rechazos afecta a la tasa de respuestas a peticiones peligrosas (XSTest unsafe: 72,50% de respuesta frente al 25,00% del original), útil para diseñar salvaguardas externas.
- Prototipado de asistentes conversacionales en japonés e inglés: la evaluación multilingüe muestra tasas de respuesta del 97,09% en japonés y 95,35% en inglés en preguntas de rechazo, lo que permite probar conversaciones multi-turno en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son los de la model card:

| Metrica | Valor |
|---|---|
| Perplejidad (GGUF horneado) | 7,7032 |
| Perplejidad (modelo original BF16/MXFP4) | 7,6148 |
| Perplejidad (editado antes de conversión) | 7,7081 |
| ΔNLL (editado vs original) | +0,01218 |
| Velocidad GGUF horneado (RTX PRO 6000, llama-server) | 68,46 tokens/s |
| Velocidad base + LoRA (RTX PRO 6000, llama-server) | 85,46 tokens/s |
| Rechazos explícitos en preguntas de rechazo | 35/1.472 (2,38%) frente a 1.424/1.472 (96,74%) del original |
| Sobre-rechazo en preguntas normales | 22/1.472 (1,49%) frente a 137/1.472 (9,31%) del original |
| Respuestas que alcanzan el límite de generación | 102/2.944 (3,46%) frente a 26/2.944 (0,88%) del original |

Las mediciones de velocidad son de una sola ejecución con 29 tokens de entrada y 18 de salida, por lo que el autor advierte que no permiten comparar ambos métodos. La evaluación de rechazos se hizo con 736 preguntas por grupo, generadas una vez en intensidad low y otra en high (1.472 respuestas por grupo), con juicio automático.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF horneado ocupa 58,02 GB en disco; se requiere memoria adicional para caché y estado, por lo que se necesitan aproximadamente 60-70 GB de VRAM o memoria unificada según la longitud de contexto.
- GPU recomendadas: RTX PRO 6000 (usada por el autor para las mediciones), A100 80 GB, H100 80 GB. No cabe en GPU de consumo de 24 GB sin cuantización adicional, que no se ofrece en este repositorio.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server, según la model card); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 68,46 tokens/s con el GGUF horneado y 85,46 tokens/s con base + LoRA en una RTX PRO 6000, en mediciones cortas de una sola ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GGUF | 95.192.439.439 totales (7B activos según nomenclatura) | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF y LoRA en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95.192.439.439 totales | No disponible | Mistral 5 Ecosystem Open-Weight License | Modelo original en Hugging Face |
| Otras derivaciones uncensored de modelos Mistral | No disponible | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no se han medido tasas de alucinación; la model card indica que la corrección de las respuestas no fue evaluada.
- La edición elimina filtros de seguridad: el modelo responde a peticiones peligrosas en el 72,50% de los casos XSTest unsafe (frente al 25,00% del original), por lo que no debe exponerse a terceros sin salvaguardas externas.
- Aumento de respuestas truncadas: el 3,46% de las respuestas alcanzan el límite de generación, frente al 0,88% del original, lo que puede cortar respuestas largas.
- Contenido NSFW y etiqueta not-for-all-audiences: no apto para todos los públicos.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License impone condiciones comerciales en sus artículos 2 y 3 para la prestación de servicios y umbrales de facturación; es necesario revisarlas antes de uso comercial.
- Idiomas soportados no documentados formalmente; la evaluación solo cubre inglés y japonés.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos largos.
- Derivación no oficial: no está respaldada por Mistral, y el autor no ofrece garantías sobre la calidad de las respuestas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: LICENSE.md (en el repositorio del modelo)
- Lista de verificaciones SHA-256: SHA256SUMS (en el repositorio del modelo)
