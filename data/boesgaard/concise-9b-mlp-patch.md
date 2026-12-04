# Boesgaard/Concise-9B-MLP-patch

## Resumen

Concise-9B MLP patch es un paquete de pesos de 1,02 GB publicado por Boesgaard (Openhagen) que permite reconstruir de forma exacta un modelo derivado de Qwen/Qwen3.5-9B en el que se han sustituido las 96 matrices feed-forward (proyecciones gate, up y down de las 32 capas) por las del modelo Concise-9B. No es un modelo entrenado de cero ni un fine-tune convencional: es un parche de diferencias de pesos (weight diff) que, aplicado sobre los shards públicos de Qwen3.5-9B, reproduce bit a bit el transplante "parent + Concise MLPs" estudiado en el paper *Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights* (arXiv:2612.01699).

El objetivo del trabajo es aislar el mecanismo de brevedad aprendida en un modelo de razonamiento: el transplante recupera el 83,31% del ahorro de tokens de Concise-9B (intervalo [73,42, 94,24]) sobre 256 preguntas reservadas, y en un test registrado de 768 preguntas reduce el consumo de tokens un 24,35% con una variación de precisión final de +1,69 puntos [−0,52, +3,91]. El parche existe para hacer reproducible ese transplante de forma exacta y ocupa aproximadamente 9,5 veces menos que las matrices crudas.

Es relevante ahora porque demuestra que la brevedad en la generación de cadenas de razonamiento está codificada, al menos en parte, en los pesos feed-forward y es transferible entre modelos con la misma arquitectura. El paquete no es un modelo listo para servir: requiere reconstrucción local a partir del modelo base y del propio parche.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-9B), 32 capas con MLP gate/up/down |
| Parametros totales | 9B (heredados del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no la declara; se hereda de Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el parche se almacena en BF16; la cuantizacion depende del despliegue posterior) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen3.5-9B y Concise-9B) |
| Formato de pesos | Paquete tar con residuales codificados (rANS + Zstandard) y decodificador; salida en safetensors compatible con transformers >= 5.3.0 |

## Arquitectura y entrenamiento

El modelo resultante es un transformer denso de 32 capas idéntico en estructura a Qwen3.5-9B. El parche modifica únicamente 96 matrices feed-forward (gate, up y down de las 32 capas) y deja intactos los otros 331 tensores del modelo base, sumando 427 tensores reconstruidos en total. La reconstrucción es exacta: cada bit BF16 objetivo se restaura y se verifica contra digests SHA-256 recogidos en `VERIFIED_ALL_427.json` y en `PACKAGE_RECEIPT.json`.

La codificación es la parte técnicamente más interesante. Cada matriz se divide en 12 bloques decodificables de forma independiente. La actualización se almacena como diferencias de patrones de bits BF16 cuya distribución se condiciona al peso del modelo base; esa distribución condicionada se codifica con rANS entero más Zstandard. El modelo base actúa como información lateral (side information), de modo que el tamaño del paquete refleja el coste de codificar la diferencia para alguien que ya dispone del base. El paquete incluye residuales codificados, decodificador, config del modelo de texto, tokenizer, chat template, índice de serving y manifiesto de build.

El "entrenamiento" del que procede Concise-9B no se detalla en la información disponible; el paper describe el análisis de transplante bidireccional (copiar MLPs de Concise-9B al parent y restaurar los del parent dentro de Concise-9B), que revierte el 76,6% del ahorro en la dirección inversa, lo que respalda la hipótesis de que la brevedad reside en los pesos feed-forward. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de varios pasos con cadenas de pensamiento más breves que el modelo base.
- Razonamiento eficiente: en el test registrado de 768 preguntas usa un 24,35% menos de tokens con precisión final ligeramente superior (+1,69 puntos).
- Reparación temprana de trazas parciales: al continuar trazas idénticas, el transplante necesita menos pensamiento restante y entrega correcciones correctas antes.
- Menor lenguaje de reconsideración manteniendo la tasa de verificación (según el panel (c) del paper).
- Capacidades heredadas de Qwen3.5-9B: generación de texto, código y matemáticas (no detalladas en la model card del parche).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: sí, es un modelo de razonamiento con trazas; la model card no detalla etiquetas específicas más allá de mencionar el modo de razonamiento.

## Casos de uso

- Reproducción de investigación en interpretabilidad: aplicar el parche sobre Qwen3.5-9B para replicar exactamente el transplante del paper y estudiar qué componentes codifican la brevedad del razonamiento.
- Evaluación de eficiencia en inferencia de razonamiento: desplegar el modelo reconstruido para medir el ahorro de tokens (~24% en el test registrado) frente al parent en tareas de razonamiento con presupuesto de tokens limitado.
- Serving con coste reducido: usar el modelo transplantado en pipelines donde el coste por token generado importa, aprovechando la reducción de longitud de cadena sin pérdida de precisión final.
- Análisis de trazas de razonamiento: comparar trazas del parent y del transplante para estudiar cuándo y cómo se produce la reparación temprana de respuestas incorrectas.
- Base para experimentos de model diffing: reutilizar la metodología de codificación (rANS condicionado + Zstandard) para empaquetar otros deltas de pesos entre checkpoints del mismo linaje.
- Docencia y divulgación técnica: ilustrar cómo se empaqueta un cambio de pesos de forma sin pérdidas y verificable criptográficamente mediante SHA-256.
- Validación de integridad de pesos: usar `apply.py --dual` como verificador independiente de los 427 tensores reconstruidos antes de desplegar.

## Benchmarks y rendimiento

Resultados publicados en la model card y el paper (sobre preguntas reservadas):

| Métrica | Valor |
|---|---|
| Recuperación del ahorro de tokens de Concise-9B (256 preguntas) | 83,31% [73,42, 94,24] |
| Reducción de tokens en test registrado (768 preguntas) | 24,35% |
| Diferencia de precisión final (768 preguntas) | +1,69 puntos [−0,52, +3,91] |
| Reversión del ahorro al restaurar MLPs del parent en Concise-9B | 76,6% |
| Preguntas con respuesta correcta disponible a 8.192 tokens (512 preguntas) | similar entre parent y transplante; el transplante entrega más respuestas correctas |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este parche.

## Requisitos de hardware

- El modelo reconstruido es un transformer denso de 9B en BF16: requiere aproximadamente 18-19 GB de VRAM para inferencia en precisión completa, más overhead de KV cache.
- Espacio en disco para la reconstrucción: 19 GiB libres, además del modelo base Qwen3.5-9B y del parche de 1,02 GB.
- Requisitos de reconstrucción: CPU little-endian, Python 3.10+, NumPy, compilador de C y el comando `zstd`.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S, RTX 6000 Ada. En consumer, cabe en RTX 4090 (24 GB) en BF16 ajustado; en cuantizaciones de 8 o 4 bits cabría en GPUs de 16 GB o menos, aunque la model card no publica recetas de cuantización.
- Despliegue: el output se carga como cualquier checkpoint de texto Qwen3.5 con `transformers >= 5.3.0`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. Cabe esperar menor latencia efectiva por respuesta al generar menos tokens, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Concise-9B MLP patch (este) | 9B | no disponible | Parche de pesos para reproducir transplante de MLPs | Apache-2.0 | Hugging Face, requiere reconstrucción |
| Qwen3.5-9B (parent) | 9B | no disponible | Modelo base de razonamiento | Apache-2.0 (según herencia declarada) | Hugging Face |
| Concise-9B (donante) | 9B | no disponible | Modelo de razonamiento con brevedad aprendida | Apache-2.0 (según herencia declarada) | Hugging Face |

La comparativa con modelos de otras familias (Llama, Mistral, Gemma) no está disponible en la información proporcionada. La comparación más directa es contra el parent y el donante, que comparten arquitectura y difieren solo en las matrices feed-forward.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar Qwen3.5-9B en la revisión `c202236235762e1c871ad0ccb60c8ee5ba337b9a` y ejecutar un script de reconstrucción con dependencias nativas (C, zstd).
- El modelo reconstruido necesita la memoria densa completa (≈18-19 GB en BF16); el parche pequeño no reduce los requisitos de inferencia.
- Para uso cotidiano, la propia model card recomienda Concise-9B directamente: es más simple y ahorra más tokens que el transplante.
- Los beneficios de brevedad se han medido en un conjunto acotado de preguntas de razonamiento (256 y 768); la generalización a otros dominios no está documentada.
- El intervalo de confianza de la mejora de precisión (+1,69 puntos, [−0,52, +3,91]) cruza cero, por lo que la mejora de precisión no es concluyente.
- Riesgo de alucinación: no cuantificado en la información disponible; al ser un modelo de razonamiento, persiste el riesgo habitual de trazas plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Idiomas soportados: no declarados; dependen del modelo base.
- Restricciones de licencia: Apache-2.0 heredada; conviene verificar los términos del modelo base y del donante antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Hugging Face del parche: https://huggingface.co/Boesgaard/Concise-9B-MLP-patch
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo donante: https://huggingface.co/Boesgaard/Concise-9B
- Paper: https://arxiv.org/abs/2612.01699
- Blog de Openhagen: https://openhagen.ai/blog
