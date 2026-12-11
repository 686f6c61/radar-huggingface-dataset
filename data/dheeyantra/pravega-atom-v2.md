# dheeyantra/pravega-atom-v2

## Resumen

Pravega-Atom v2 es un modelo de lenguaje decoder-only de 708M parámetros desarrollado por Dheeyantra Research Labs, entrenado desde cero (sin pesos preentrenados) con un foco explícito en lenguas y escrituras índicas. La versión v2 amplía el modelo original Dhee-Pravega-OG Atom de 18 a 23 idiomas, incorporando malayo, tailandés, indonesio, vietnamita y chino, con un tokenizador ampliado y 27,5B tokens adicionales de preentrenamiento hasta un total de 76,4B tokens vistos.

Se trata de un modelo base, no afinado para instrucciones, chat ni tool calling. Su interés radica en la combinación de componentes arquitectónicos publicados (normas de subcapa reordenadas de OLMo-2, QK-norm por cabeza de Qwen3 y patrón de atención local:global 5:1 de Gemma-3) sobre un corpus multilingüe propio y un tokenizador SentencePiece de 176.733 piezas. Con 28 capas, hidden size 1280 y una ventana de contexto de 32.768 tokens, está pensado como base para fine-tuning en tareas multilingües.

El modelo se distribuye con licencia solo para investigación (Dhee Research-Only Licence v1.0), lo que restringe el uso comercial sin licencia negociada. Requiere `trust_remote_code=True` por su arquitectura personalizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (DheeForCausalLM) |
| Parámetros totales | 707.995.648 (226,2M en embeddings, 32%) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 23: as, bn, gu, hi, kn, ml, mr, or, pa, sa, ta, te, en, ar, es, fr, de, ru, ms, th, id, vi, zh |
| Licencia | Dhee Research-Only Licence v1.0 (solo investigación) |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 28 capas con hidden size 1280, 10 cabezas de consulta y 2 de clave/valor (GQA con ratio 5:1), dimensión de cabeza 128, FFN de 3456 y embeddings atados. Combina tres innovaciones publicadas: normas de subcapa reordenadas al estilo OLMo-2 (aplicadas a la salida de cada subcapa dentro del residual), QK-norm por cabeza al estilo Qwen3 (que mantuvo el logit máximo de atención en ~14 durante todo el entrenamiento) y un patrón de intercalado local:global 5:1 de Gemma-3, aunque en esta release todas las capas usan atención completa. El tokenizador es SentencePiece con 176.733 piezas más 6 tokens de control reservados para formatos de chat y tool calling.

El entrenamiento se estructuró en tres fases. Las fases 1 y 2 (compartidas con v1) cubrieron 93.231 pasos y 48,9B tokens sobre un corpus de 30B tokens en 18 idiomas. La fase 3, nueva, añadió 52.452 pasos a 524.288 tokens por paso (27,5B tokens) sobre una mezcla de 23 idiomas: 2,5B tokens por cada uno de los cinco nuevos idiomas y 0,83B por cada uno de los 18 previos como repaso. Se usó un schedule Warmup-Stable-Decay con LR pico de 3e-4 decaendo a 3e-5, optimizador Muon para matrices 2D ocultas (481,7M parámetros) y AdamW para embeddings, LM head y normas, con z-loss para estabilidad de logits. Todo el entrenamiento se ejecutó en una única NVIDIA RTX Pro 6000 Blackwell de 24 GB.

## Capacidades

- Generación de texto multilingüe en 23 idiomas, con especial cobertura de escrituras índicas (asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, oriya, panyabí, sánscrito, tamil, telugu).
- Modelo base: no está entrenado para instrucciones, diálogo ni tool calling; requiere fine-tuning para esas tareas.
- Tokens de control reservados (`<|sys|>`, `<|user|>`, `<|assistant|>`, `<|tool_call|>`, `<|tool_result|>`, `<|end|>`) listos para formatos de chat y function calling tras ajuste.
- Ventana de contexto de 32.768 tokens, adecuada para documentos largos y generación multi-turno tras fine-tuning.
- Capacidad de servir como base para fine-tuning en tareas downstream multilingües.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Fine-tuning para atención al cliente en lenguas índicas: partiendo de este checkpoint base, se puede ajustar con diálogos multi-turno aprovechando los 32.768 tokens de contexto y los tokens de control reservados para roles.
- Generación de texto y completado en sánscrito, tamil, telugu y otras lenguas índicas: el corpus de preentrenamiento incluye 0,83B tokens por idioma en la fase de repaso, lo que permite continuaciones coherentes en dominios generales.
- Base para modelos de clasificación o extracción de información multilingüe: al ser un modelo base de 708M, es económico de afinar con LoRA para tareas como etiquetado de entidades o análisis de sentimiento en 23 idiomas.
- Investigación en tokenización multilingüe: el tokenizador ampliado de 176.733 piezas y los experimentos de expansión de vocabulario documentados permiten estudiar el impacto del crecimiento de vocabulario en modelos pequeños.
- Evaluación de arquitecturas híbridas: la combinación de QK-norm, normas reordenadas y patrón local:global sirve como banco de pruebas reproducible para comparar componentes de OLMo-2, Qwen3 y Gemma-3 en un modelo de 708M.
- Generación de texto para herramientas educativas o de traducción asistida en lenguas de bajos recursos, siempre en contexto de investigación y no comercial.
- Red-teaming y evaluación de sesgos en modelos multilingües pequeños, actividad explícitamente permitida por la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,5 GB para los pesos (708M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 2-3 GB con contexto moderado.
- En cuantización de 8 bits: ~0,8 GB de pesos; en 4 bits: ~0,4 GB, aunque el autor no documenta formatos de cuantización soportados.
- Cabe holgadamente en cualquier GPU de consumo con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs integradas con suficiente memoria compartida.
- GPU recomendadas para entrenamiento o fine-tuning: RTX 4090, A100 o H100; el entrenamiento original se hizo en una RTX Pro 6000 Blackwell de 24 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada puede requerir adaptaciones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Pravega-Atom v2 | 708M | 32.768 | 23 (foco índico) | Solo investigación | Base, sin instrucciones |
| Qwen2.5-0.5B | 494M | 32.768 | 29+ | Apache 2.0 | Base e instruct, uso comercial |
| Gemma-2-2B | 2,6B | 8.192 | multilingüe | Gemma license | Base e instruct, uso comercial con restricciones |
| SmolLM2-360M | 362M | 8.192 | inglés dominante | Apache 2.0 | Base e instruct, sin foco índico |

La comparativa con modelos de tamaño similar muestra que Pravega-Atom v2 ofrece cobertura de lenguas índicas muy superior a la de alternativas como SmolLM2 o Qwen2.5-0.5B, aunque su licencia solo para investigación limita el uso comercial. No se dispone de datos de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Licencia solo para investigación: el uso comercial está prohibido sin licencia negociada con Dheeyantra Research Labs.
- Modelo base sin entrenamiento en instrucciones, diálogo ni tool calling; no es adecuado para uso agéntico sin fine-tuning previo.
- La decodificación greedy tiende a bucles de repetición en continuaciones largas; se recomienda sampling con temperatura ~0,7.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en dominios especializados.
- Sesgos potenciales derivados del corpus de preentrenamiento multilingüe, no documentados por el autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar `modeling_dhee.py` antes de desplegar.
- El soporte de cuantización y de motores de inferencia de alto rendimiento (vLLM, llama.cpp) no está documentado y puede requerir trabajo adicional.
- Aunque la arquitectura incluye un patrón local:global 5:1, en esta release todas las capas usan atención completa, por lo que el coste de atención a contexto largo no se reduce.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dheeyantra/pravega-atom-v2
- Versión instruction-tuned: https://huggingface.co/dheeyantra/dhee-pravega-atom-it-v2
- Licencia: https://huggingface.co/dheeyantra/pravega-atom-v2/blob/main/LICENSE
- Contacto para licencias comerciales: contact@dheeyantra.com
