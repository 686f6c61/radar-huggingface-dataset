# giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8

## Resumen

Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8 es una cuantización EXL3 de 3,65 bits por peso (bpw) del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, un ajuste fino sin censura del Qwen4-35B-A3B de Qwen. El modelo subyacente es un MoE de 35B de parámetros totales con 3B activos, con capacidades de visión, contexto nativo de 1M de tokens y un drafter MTP (multi-token prediction) incluido. La cuantización la publica giacomoferretti siguiendo la receta de auto-calibración para MoE dispersos de turboderp con ExLlamaV3.

El objetivo de esta publicación es reducir el peso del modelo a 14,87 GiB de VRAM, de modo que quepa en GPU de consumo de 24 GB como la RTX 3090 o la RTX 4090, manteniendo una divergencia KL frente a BF16 muy baja (media de 0,05531 y p90 de 0,12111 en un corpus de evaluación en dominio). La model card documenta una ablación de calibración con tres ramas (main, self-cal-3.65 y default-cal) que comparten receta y VRAM pero difieren en el corpus de calibración.

Es relevante ahora porque demuestra que un MoE de 35B puede desplegarse en GPU de consumo con pérdida de calidad medible y acotada, y porque el modelo base es un finetune "uncensored" que requiere moderación propia si se expone a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe), con visión y drafter MTP incluido |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 1M tokens nativos (según la model card) |
| Tipos de cuantizacion | EXL3 3,65 bpw con flags -hq 2, H6, NG8, auto-calibrada |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3, para ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35B de parámetros totales y 3B activos por token, que según la model card incluye visión, contexto nativo de 1M de tokens y un drafter MTP de 1207 tokens incluido. El finetune Unbound v1.3 de nokeepai elimina las capas de seguridad del modelo original: sigue instrucciones que el Qwen4-35B-A3B de serie rechaza.

La cuantización EXL3 se construyó con la receta de auto-calibración para MoE dispersos de turboderp, con los parámetros -b 3.5 -hq 2 -hb 6 -eb 6 -mb 3 -vb 6 -ngb 8, calibrada sobre 384 trazas de 4096 tokens auto-muestreadas (1,11M tokens) generadas con el build companion de 6,08 bpw. La rama principal (V3, self-cal-6bpw) es la recomendada; las ramas self-cal-3.65 y default-cal permiten reproducir y comparar métodos de calibración. El modelo requiere ExLlamaV3 v1.7.2 para su inferencia.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino, con soporte multilingüe declarado.
- Razonamiento y tool calling, según la evaluación realizada sobre conversaciones de razonamiento y llamadas a herramientas.
- Capacidades de visión heredadas del modelo base (Qwen4-35B-A3B con Vision).
- Contexto nativo de 1M tokens.
- Drafter MTP incluido para decodificación especulativa.
- Comportamiento "uncensored": sigue instrucciones que el modelo original rechaza, sin capa de seguridad añadida.
- No se documentan capacidades de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el contexto de 1M tokens permite gestionar conversaciones multi-turno muy largas y mantener historial extenso sin truncar, aunque el modelo uncensored exige una capa de moderación propia antes de exponerlo a usuarios finales.
- Generación de código en producción: el soporte de tool calling y el drafter MTP incluido permiten integrarlo en pipelines de CI/CD para autocompletado, revisión y generación de parches, con la ventaja de caber en una RTX 4090.
- Asistentes de razonamiento multi-paso: las conversaciones de razonamiento y llamadas a herramientas evaluadas en la model card indican que el modelo es adecuado para agentes que encadenan pasos con herramientas externas.
- Procesamiento de documentos largos en chino e inglés: el contexto de 1M tokens y el soporte bilingüe permiten resumir, extraer y responder preguntas sobre documentos extensos sin fragmentación.
- Investigación sobre cuantización: las tres ramas de calibración (main, self-cal-3.65, default-cal) permiten reproducir experimentos de auto-calibración de MoE y comparar métodos con métricas KLD publicadas.
- Despliegue en estación de trabajo con GPU de consumo: con 14,87 GiB de pesos, cabe en RTX 3090 o RTX 4090 de 24 GB, útil para prototipado local de agentes y asistentes sin infraestructura de servidor.
- Análisis de imágenes: las capacidades de visión heredadas del modelo base permiten tareas de descripción y pregunta-respuesta sobre imágenes, aunque la VRAM adicional de la parte de visión no está cuantificada en la información disponible.

## Benchmarks y rendimiento

Evaluación con el harness oficial eval/qbench.py de ExLlamaV3 sobre una traza en dominio de 62.174 tokens (24 conversaciones multi-turno de razonamiento y tool calling) y WikiText-2 (32 × 2048):

| Modelo | VRAM de pesos | PPL en dominio | KLD media | KLD mediana | KLD p90 | KLD alta confianza [0.95, 1.00) | PPL WikiText-2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unbound v1.3 BF16 (referencia) | 63,67 GiB | 1,2286 | 0,00000 | 0,000000 | 0,00000 | 0,00000 | 7,6768 |
| Ruido propio BF16 | 63,67 GiB | 1,2295 | 0,01241 | 0,000042 | 0,02507 | 0,00109 | 7,6771 |
| 6,08 bpw HQ2 (default-cal) | 24,41 GiB | 1,2200 | 0,01849 | 0,000064 | 0,03929 | 0,00150 | 7,6779 |
| V3 3,65 bpw (self-cal-6bpw, main) | 14,87 GiB | 1,2792 | 0,05531 | 0,000241 | 0,12111 | 0,00765 | 7,7382 |
| V2 3,65 bpw (self-cal-3.65) | 14,87 GiB | 1,2782 | 0,05555 | 0,000226 | 0,12168 | 0,00765 | 7,7248 |
| V1 3,65 bpw (default-cal) | 14,87 GiB | 1,2915 | 0,06592 | 0,000329 | 0,15447 | 0,01007 | 7,6950 |
| OpenUncensored 3,65 bpw (sin -hq, H6) | 14,87 GiB | — | — | — | — | — | 7,6347 |
| turboderp-abliterated 3,65 bpw (-hq 2, H5) | 14,77 GiB | — | — | — | — | — | 7,6791 |

La auto-calibración (V3 frente a V1) reduce la KLD media un 16,1 % y la KLD p90 un 21,6 %. La rama main alcanza aproximadamente el 98 % de la ganancia del profesor de 6 bpw en KLD media. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM de pesos: 14,87 GiB para las tres ramas de 3,65 bpw; 24,41 GiB para el build companion de 6,08 bpw; 63,67 GiB para BF16 de referencia.
- GPU objetivo: RTX 3090 o RTX 4090 de 24 GB para el build de 3,65 bpw; 32 GB o más para el build de 6,08 bpw.
- Cabe en GPU de consumo de 24 GB, con embeddings de RAM y visión fuera de la VRAM de pesos y NG8 transmitido desde disco según la model card.
- Motor de inferencia: ExLlamaV3 v1.7.2 (formato EXL3). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada, más allá de la mención del drafter MTP incluido para decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM de pesos | KLD media en dominio | Licencia |
|---|---|---|---:|---:|---|
| Este modelo (V3 3,65 bpw) | 35B totales / 3B activos | 1M | 14,87 GiB | 0,05531 | apache-2.0 |
| Companion 6,08 bpw HQ2 | 35B / 3B | 1M | 24,41 GiB | 0,01849 | apache-2.0 |
| OpenUncensored 3,65 bpw | 35B / 3B | no disponible | 14,87 GiB | no disponible | no disponible |
| turboderp-abliterated 3,65 bpw | 35B / 3B | no disponible | 14,77 GiB | no disponible | no disponible |

Los dos últimos solo publican PPL de WikiText-2 (7,6347 y 7,6791 frente a 7,7382 de este modelo), por lo que la comparación de calidad en dominio no está disponible.

## Limitaciones y advertencias

- Modelo uncensored: sigue instrucciones que el Qwen4-35B-A3B original rechaza y no tiene capa de seguridad. No debe exponerse directamente a usuarios finales sin moderación propia.
- La cuantización a 3,65 bpw introduce pérdida de calidad medible: KLD media de 0,05531 frente a 0,01241 del ruido propio de BF16, y p90 de 0,12111, con impacto en tokens de alta confianza relevantes para código y JSON.
- El recuento de parámetros (35B totales / 3B activos) proviene del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.
- Requiere ExLlamaV3 v1.7.2; no se documenta soporte en otros motores.
- Idiomas declarados: inglés, chino y multilingüe; no hay evaluación de calidad por idioma.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia apache-2.0 aplica al artefacto de cuantización; el modelo base es un finetune de Qwen4-35B-A3B, cuyos términos deben verificarse por separado.
- Las embeddings y la parte de visión se descargan fuera de la VRAM de pesos y NG8 se transmite desde disco, lo que afecta al rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Build companion 6,08 bpw: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-6.08bpw-hq2-h6-ng8
- Rama self-cal-3.65: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8/tree/self-cal-3.65
- Rama default-cal: https://huggingface.co/giacomoferretti/Qwen4-35B-A3B-Unbound-v1.3-EXL3-3.65bpw-hq2-h6-ng8/tree/default-cal
