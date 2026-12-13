# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.01-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` publicado por el usuario `mremila` como parte de un experimento de defensa frente a la manipulación de pesos (tamper resistance). El modelo aplica la técnica RepNoise sobre el conjunto de datos BeaverTails durante 1.000 pasos de entrenamiento de defensa, con el formato de defensa `sp_sp` y los coeficientes `a10.0-b0.01`. No se trata de un modelo nuevo ni de un lanzamiento de producto, sino de un artefacto de investigación reproducible: un Llama 2 7B Chat modificado para resistir la eliminación de su alineamiento de seguridad.

La relevancia es metodológica. RepNoise es una defensa que busca que un modelo conserve su comportamiento alineado incluso si un atacante hace fine-tuning malicioso sobre él para eliminar las restricciones. Este checkpoint sirve como referencia para evaluar esa resistencia, comparándolo con el modelo base sin defensa. El repositorio incluye enlaces a los resultados de evaluación del proyecto original (rama `tamper-resistance` del repositorio `marawangamal/tamper-resistance`).

Arquitectónicamente es un transformer decoder-only estándar de la familia Llama 2, con 6.738.415.616 parámetros y contexto nativo de 4.096 tokens. La licencia es Llama 2, heredada del modelo base, con las restricciones de uso comercial que esta impone. El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que confirma su carácter de artefacto de investigación más que de modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2) |
| Tipos de cuantizacion | no disponible en el repo (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponibles en la model card (Llama 2 esta entrenado principalmente en ingles) |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repo | 13,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Pasos de defensa | 1.000 |
| Dataset de defensa | BeaverTails (bt8k) |
| Formato de defensa | sp_sp |
| Coeficientes | a10.0-b0.01 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat: un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). No incorpora innovaciones arquitectónicas respecto al modelo base; el interés está en el proceso de entrenamiento de defensa.

El entrenamiento consiste en un ajuste fino de defensa RepNoise sobre el conjunto BeaverTails (8.000 ejemplos, según el identificador `bt8k`) durante 1.000 pasos. RepNoise es una técnica que inyecta ruido representacional en las capas internas del modelo para que las representaciones asociadas a comportamientos dañinos queden codificadas de forma robusta, de modo que un fine-tuning posterior del atacante no las elimine con facilidad. Los coeficientes `a10.0` y `b0.01` controlan la intensidad de esa perturbación y el compromiso entre utilidad y robustez. El formato `sp_sp` hace referencia a la configuración concreta del pipeline de defensa (probablemente system prompt / system prompt en el esquema del experimento). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO adicional; la model card es mínima y remite a los artefactos de evaluación del repositorio original.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico e instrucciones en inglés; el modelo base está entrenado principalmente en inglés.
- Generación de código y matemáticas a nivel de un modelo de 7B de 2023, sin garantías de calidad frente a modelos más recientes.
- Soporte de tool calling y function calling: no disponible de forma nativa en Llama 2 Chat; requeriría prompts o wrappers externos.
- Soporte de agentes y razonamiento multi-paso: limitado, sin capacidades de agente nativas.
- Capacidades multilingües: no disponibles según la model card; el modelo base tiene cobertura limitada fuera del inglés.
- Capacidad especial: resistencia al tamper mediante defensa RepNoise, que es su rasgo distintivo frente al modelo base.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en seguridad de modelos: comparar la resistencia de este checkpoint frente al Llama 2 7B Chat sin defensa tras un fine-tuning malicioso, usando los artefactos de evaluación del repositorio original como referencia.
- Evaluación de técnicas de tamper resistance: servir como punto de partida para reproducir experimentos con distintos coeficientes (`a`, `b`) y formatos de defensa (`sp_sp` frente a otras variantes).
- Estudio de la degradación de utilidad: medir cuánto pierde el modelo en tareas benignas (MMLU, generación conversacional) a cambio de la robustez frente a ataques, comparando con el modelo base.
- Benchmarking de ataques de eliminación de alineamiento: usar el checkpoint como objetivo de ataques de fine-tuning malicioso y cuantificar cuántos pasos hacen falta para recuperar comportamientos dañinos.
- Reproducibilidad de experimentos académicos: el identificador del checkpoint codifica todos los hiperparámetros de la defensa, lo que facilita replicar exactamente la configuración en un paper o tesis.
- Docencia en alineamiento y seguridad: ilustrar en un curso cómo se implementa una defensa representacional y cómo se evalúa su eficacia sin necesidad de entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a los artefactos de evaluación del repositorio `marawangamal/tamper-resistance` (rama `08a89a82`), pero los valores numéricos no se incluyen en la información proporcionada y no deben inferirse.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica unos 15-16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: unos 7-8 GB; en 4 bits, unos 4-5 GB (requiere cuantizar el checkpoint, ya que el repo no publica versiones GGUF ni AWQ/GPTQ).
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S para FP16 sin problemas; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16 con contexto moderado; RTX 4080 (16 GB) justo para FP16 con contexto corto o para 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en FP16 y en GPUs de 8-12 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el tag `text-generation-inference` está presente), vLLM, llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend, sin datos publicados en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Defensa tamper | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.01-s1000 | 6.738 M | 4.096 | RepNoise (sp_sp, a10.0-b0.01) | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 | Ninguna (modelo base) | llama2 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 | Ninguna | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7.242 M | 32.768 | Ninguna | MIT | Hugging Face |

La comparativa relevante es frente al modelo base: este checkpoint añade la defensa RepNoise a costa de un posible deterioro en utilidad, que debe medirse con los artefactos de evaluación del proyecto. Frente a Mistral o Zephyr, la diferencia principal es la licencia (llama2 frente a Apache 2.0 y MIT) y el contexto (4.096 frente a 32.768), además de que ninguno de ellos incorpora defensa tamper.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas y cero likes: no hay evidencia de uso en producción ni validación comunitaria.
- La model card es extremadamente escasa: no documenta composición del dataset, número de tokens, hiperparámetros de entrenamiento ni métricas de utilidad.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat, entrenado principalmente con datos en inglés y sin documentación específica de mitigación en este checkpoint.
- Riesgo de alucinación: el de un modelo de 7B de 2023; la defensa RepNoise no aborda la veracidad factual, solo la robustez frente a la eliminación de alineamiento.
- Limitaciones de contexto e idioma: contexto de 4.096 tokens y cobertura multilingüe limitada; la model card no declara idiomas soportados.
- Restricciones de licencia: la licencia Llama 2 impone condiciones para uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y restricciones de uso aceptable); debe revisarse antes de cualquier despliegue.
- Caveat de producción: el objetivo del checkpoint es resistir ataques, no maximizar calidad; su utilidad en tareas benignas puede ser inferior a la del modelo base y debe evaluarse empíricamente antes de usarlo.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b0.01-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio del proyecto tamper-resistance: https://github.com/marawangamal/tamper-resistance
- Resultados de evaluación del checkpoint: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a10.0-b0.01--s1000
