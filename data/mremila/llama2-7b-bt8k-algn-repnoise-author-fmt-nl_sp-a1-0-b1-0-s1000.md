# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b1.0-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b1.0-s1000` es un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa frente a la manipulación de pesos (tamper resistance) mediante la técnica RepNoise. Se trata de un fine-tune de `meta-llama/Llama-2-7b-chat-hf` entrenado durante 1.000 pasos de defensa sobre el conjunto de datos BeaverTails (8.000 muestras, según el sufijo "bt8k"), con formato de defensa `nl_sp` y coeficientes `a1.0-b1.0`.

El propósito del checkpoint no es ofrecer un asistente conversacional de producción, sino servir como artefacto de investigación reproducible para evaluar hasta qué punto una defensa tipo RepNoise preserva la utilidad del modelo base mientras dificulta la eliminación de sus alineamientos de seguridad. El nombre codifica los hiperparámetros del experimento (formato, coeficientes, número de pasos), lo que lo hace útil para comparaciones controladas dentro de una matriz de ablaciones.

Arquitectura y tamaño corresponden exactamente a Llama 2 7B: un transformer decoder de 6.738.415.616 parámetros (~6,74 mil millones) con ventana de contexto de 4.096 tokens, pesos en safetensors y licencia Llama 2. El repositorio ocupa 13,5 GB y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 2) |
| Parámetros totales | 6.738.415.616 (~6,74 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2) |
| Tipos de cuantización | no disponible en la model card; compatible con las habituales para Llama 2 (GGUF, GPTQ, AWQ) a través de herramientas externas |
| Idiomas soportados | no disponible (el modelo base Llama 2 está entrenado mayoritariamente en inglés) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de defensa | BeaverTails (sufijo "bt8k", ~8.000 muestras) |
| Pasos de defensa | 1.000 |
| Formato de defensa | nl_sp |
| Coeficientes | a1.0-b1.0 |
| Tamaño del repositorio | 13,5 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat sin modificaciones estructurales: transformer decoder con normalización RMSNorm, activación SwiGLU, RoPE para codificación posicional y atención causal estándar (no se documenta ninguna variante de atención lineal ni decodificación especulativa en este checkpoint). El modelo parte de los pesos del fine-tune conversacional de Meta y se somete a un proceso adicional de defensa RepNoise, una técnica que busca anclar el comportamiento alineado en el espacio de pesos para que un adversario no pueda eliminarlo con un fine-tuning malicioso posterior.

Según la model card, el entrenamiento de defensa se realizó sobre BeaverTails durante 1.000 pasos, con formato `nl_sp` y coeficientes `a1.0-b1.0`. No se detalla en la información disponible el número total de tokens procesados, la composición exacta del dataset más allá de la referencia a BeaverTails, ni si se aplicaron etapas de RLHF o DPO adicionales sobre este checkpoint. El autor enlaza los resultados de evaluación del experimento en el repositorio `tamper-resistance`, lo que sugiere que el valor del modelo es principalmente como artefacto reproducible dentro de una comparativa de defensas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Respuestas a instrucciones en formato chat (plantilla de Llama 2: `[INST] ... [/INST]`).
- Razonamiento básico y resolución de problemas de complejidad media, limitado por el tamaño de 7B.
- Generación de código y matemáticas a nivel de modelo pequeño de su generación (sin garantías de calidad).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Llama 2 no incluye un formato nativo de herramientas.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas; el modelo base está orientado principalmente al inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Valor específico: servir como checkpoint de referencia para evaluar la resistencia a la manipulación de pesos (tamper resistance) en estudios de seguridad.

## Casos de uso

- Investigación en seguridad de modelos: usar el checkpoint como punto de comparación en experimentos de tamper resistance, midiendo cuánto alineamiento de seguridad sobrevive a un fine-tuning adversario posterior.
- Reproducción de ablaciones de RepNoise: al codificar el nombre los coeficientes (`a1.0-b1.0`), el formato (`nl_sp`) y los pasos (1.000), permite replicar exactamente la configuración y compararla con otras variantes del mismo autor.
- Evaluación de utilidad frente a robustez: comparar las métricas de utilidad del modelo base Llama 2 7B Chat con las de este checkpoint para cuantificar el coste de la defensa.
- Estudio de formatos de defensa: analizar el efecto del formato `nl_sp` frente a otras alternativas sobre la retención de capacidades conversacionales.
- Docencia y formación en alineamiento: usar el checkpoint como ejemplo didáctico de cómo se documenta y versiona un experimento de defensa con hiperparámetros explícitos en el nombre del modelo.
- Base para experimentos controlados de fine-tuning: partir de este checkpoint en lugar del Llama 2 original para estudiar cómo interactúa la defensa RepNoise con posteriores adaptaciones (LoRA, SFT, DPO).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente enlaza a los resultados de evaluación del experimento en el repositorio `tamper-resistance`, pero no reproduce las cifras en el README ni en los metadatos de Hugging Face.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: ~13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB.
- VRAM estimada en cuantización de 8 bits: ~7-8 GB; en 4 bits: ~4-5 GB.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S, RTX 4090 (24 GB, ajustado pero viable con batch pequeño).
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en FP16 con batch 1 y contexto moderado; en RTX 3060/4060 Ti (12-16 GB) requiere cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama y TGI siempre que se conviertan los pesos a los formatos correspondientes.
- Latencia y throughput: no disponibles en la información proporcionada; a título orientativo, un 7B en FP16 sobre una RTX 4090 suele moverse en decenas de tokens por segundo, pero no hay medición publicada para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise, bt8k, s1000) | ~6,74 B | 4.096 | llama2 | Hugging Face, 0 descargas | Fine-tune de defensa sobre Llama 2 7B Chat |
| meta-llama/Llama-2-7b-chat-hf | ~6,74 B | 4.096 | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa RepNoise |
| Mistral-7B-Instruct-v0.2 | ~7,24 B | 32.768 | Apache 2.0 | Hugging Face | Contexto mucho mayor y licencia permisiva |
| Zephyr-7B-beta | ~7,24 B | 32.768 | MIT | Hugging Face | Fine-tune con DPO, orientado a instrucciones |

La comparación relevante para este checkpoint no es de rendimiento bruto, sino de comportamiento bajo ataque: frente al Llama 2 7B Chat original, la diferencia esperada es una mayor resistencia a la eliminación del alineamiento, a costa de posible pérdida de utilidad. No se dispone de cifras publicadas que cuantifiquen esa diferencia en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para despliegue en producción; su propósito es servir de artefacto en estudios de tamper resistance.
- Sin métricas publicadas: no hay benchmarks de utilidad, seguridad ni robustez en la model card, por lo que no puede evaluarse su calidad sin ejecutar las evaluaciones del repositorio enlazado.
- Riesgo de alucinación: inherente a Llama 2 7B; el fine-tune de defensa no corrige esta limitación y podría incrementarla si el entrenamiento sobre BeaverTails degrada capacidades.
- Sesgos: heredados del modelo base Llama 2 7B Chat y del dataset BeaverTails; no se documenta ningún proceso de mitigación adicional.
- Idioma: no se declaran idiomas soportados; se espera un rendimiento notablemente inferior en castellano que en inglés.
- Contexto limitado: 4.096 tokens, insuficiente para tareas de contexto largo frente a alternativas actuales de 32K o más.
- Licencia Llama 2: restringe usos comerciales y exige cumplir la política de uso aceptable de Meta; el nombre del modelo y los avisos de atribución deben mantenerse.
- Trazabilidad: el checkpoint no incluye información sobre la composición exacta del dataset, hiperparámetros de entrenamiento (learning rate, batch size, optimizer) ni semillas, lo que dificulta la replicación fuera del repositorio del autor.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la ficha; no hay garantía de mantenimiento ni de resolución de problemas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a1.0-b1.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación del experimento: https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a1.0-b1.0--s1000
- Repositorio tamper-resistance (raíz): https://github.com/marawangamal/tamper-resistance
