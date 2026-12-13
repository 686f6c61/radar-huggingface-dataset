# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b10.0-s1000

## Resumen

mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b10.0-s1000 es un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa frente a la manipulación de modelos (tamper resistance) mediante la técnica RepNoise. El modelo parte de meta-llama/Llama-2-7b-chat-hf y se entrena sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con un formato de defensa denominado sp_sp y coeficientes a10.0-b10.0.

No se trata de un modelo de propósito general ni de un lanzamiento de producto: es un artefacto de investigación reproducible, con 6.738.415.616 parámetros en pesos safetensors (13,5 GB de repositorio), pensado para evaluar hasta qué punto un ajuste fino malicioso o no deseado puede alterar el comportamiento de un modelo alineado, y en qué medida una defensa como RepNoise lo impide.

Su relevancia es acotada pero específica: sirve como referencia empírica dentro del repositorio tamper-resistance de Marawa Gamal, que publica resultados de evaluación comparables entre checkpoints con distintos formatos y coeficientes de defensa. No dispone de descargas ni de likes, y no se han publicado especificaciones de contexto, idiomas o cuantización en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2, según modelo base) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 2 usa 4.096 tokens, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Llama 2 7B Chat: un transformer decoder-only con atención causal estándar, sin mecanismos MoE ni capas recurrentes. Sobre esa base, el autor aplica un proceso de ajuste fino con la técnica RepNoise, que introduce una pérdida de defensa destinada a preservar el comportamiento alineado frente a posteriores ajustes finos adversarios. El entrenamiento se realiza sobre BeaverTails, un dataset de prompts y respuestas anotados en seguridad, durante 1.000 pasos.

Los hiperparámetros visibles en el nombre del checkpoint son el formato de defensa sp_sp y los coeficientes a10.0-b10.0, que controlan el peso relativo de los términos de la pérdida de RepNoise. No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset, ni si hubo fases adicionales de RLHF o DPO más allá del alineamiento ya presente en Llama 2 Chat. Tampoco se detalla ninguna innovación de inferencia (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en formato de diálogo.
- Capacidad multilingüe limitada y no documentada para este checkpoint.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- Capacidad principal: servir como sujeto de prueba para evaluar resistencia a la manipulación (tamper resistance) en pipelines de investigación sobre seguridad de modelos.

## Casos de uso

- Evaluación de robustez frente a ajustes finos adversarios: el checkpoint se compara con otras variantes del repositorio tamper-resistance para medir cuánto se degrada la alineación tras un ataque de fine-tuning y cuánto la preserva RepNoise.
- Reproducción de experimentos de seguridad: investigadores pueden descargar el checkpoint y replicar las evaluaciones publicadas en el repositorio de artefactos, verificando los resultados con los mismos prompts y métricas.
- Estudio comparativo de hiperparámetros de defensa: los coeficientes a10.0-b10.0 y el formato sp_sp permiten aislar el efecto de cada configuración frente a otros checkpoints del mismo autor.
- Docencia y formación en alineación: útil como ejemplo práctico de cómo se construye y evalúa una defensa tipo RepNoise sobre un modelo chat de 7B.
- Análisis de datasets de seguridad: el ajuste sobre BeaverTails permite estudiar cómo responde el modelo a prompts sensibles antes y después de la defensa.
- Base para experimentos de red teaming controlados: al ser un checkpoint pequeño y de licencia Llama 2, se puede desplegar en una GPU consumer para pruebas internas de robustez sin coste elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite únicamente a los resultados de evaluación del repositorio tamper-resistance, sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB de pesos, por lo que se necesitan en torno a 14-16 GB de VRAM con overhead de activaciones y caché KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin cuantizar.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) en fp16; en GPUs de 8-12 GB requeriría cuantización, no documentada para este checkpoint.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente) y, en general, cualquier runtime compatible con pesos safetensors de Llama 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise, bt8k, s1000) | 6.738 M | no disponible | llama2 | Hugging Face, 0 descargas | Defensa RepNoise sobre Llama 2 Chat |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 tokens | llama2 | Hugging Face, ampliamente usado | Modelo base sin defensa |
| Otros checkpoints del repo tamper-resistance | no disponible | no disponible | llama2 | GitHub (artefactos) | Distintos formatos y coeficientes de defensa |

## Limitaciones y advertencias

- Modelo de investigación sin uso en producción documentado; no hay garantías de calidad conversacional tras el ajuste de defensa.
- Riesgo de alucinación inherente a Llama 2 7B, no mitigado específicamente por RepNoise.
- Sesgos heredados del modelo base y del dataset BeaverTails, que no están caracterizados en la información disponible.
- Idiomas soportados no documentados; el comportamiento multilingüe puede ser inferior al del modelo base.
- Licencia Llama 2 Community License: restricciones de uso comercial y obligación de cumplir sus términos, incluida la política de uso aceptable.
- No se especifican límites de contexto propios; asumir el del modelo base (4.096 tokens) salvo verificación empírica.
- Sin métricas de seguridad publicadas en la model card; la evaluación debe consultarse en el repositorio externo.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a10.0-b10.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (repositorio tamper-resistance): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a10.0-b10.0--s1000
