# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb1.0-s1000

## Resumen

Este modelo es un checkpoint de defensa (denominado "SEAM defence checkpoint" por su autor) construido a partir de meta-llama/Llama-2-7b-chat-hf. Lo desarrolla el usuario de Hugging Face mremila y no se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino (fine-tuning) del Llama 2 7B Chat sobre el conjunto de datos BeaverTails durante 1.000 pasos de entrenamiento orientados a defensa frente a manipulación.

El problema que aborda es la resistencia a la manipulación (tamper resistance) de modelos alineados: se entrena el modelo con un formato de defensa concreto (`sp_sp_sp`) y unos coeficientes especificados (`sd0.01-hb1.0`) dentro de un pipeline que el autor denomina "canonical". Es, por tanto, un artefacto de investigación sobre robustez de alineamiento, no un modelo de propósito general pensado para producción.

La relevancia es acotada: se publica como material reproducible de un estudio (los resultados de evaluación enlazan a un repositorio de GitHub con artefactos TAMIA), cuenta con cero descargas y cero likes en el momento de la consulta, y no incluye documentación sobre idiomas, datos de entrenamiento detallados ni benchmarks en la información disponible. Su interés es principalmente para investigadores que estudien defensas frente a ataques de jailbreak o fine-tuning malicioso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2), no disponible el detalle exacto de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 6.738.415.616 (aproximadamente 6,74 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 2 admite 4.096 tokens, pero el checkpoint no lo documenta) |
| Tipos de cuantizacion | No disponible; pesos en safetensors, compatible con cuantizacion posterior (GGUF, GPTQ, AWQ) mediante herramientas externas |
| Idiomas soportados | No disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Llama 2 7B Chat de Meta: un transformer decoder-only con atención causal estándar, normalización RMSNorm y activación SwiGLU. No se introduce ninguna modificación arquitectónica conocida; el checkpoint es un ajuste fino de los pesos del modelo base.

El entrenamiento se realizó sobre el conjunto de datos BeaverTails (un dataset de pares pregunta-respuesta anotados en seguridad) durante 1.000 pasos, con un formato de defensa `sp_sp_sp` y los coeficientes `sd0.01-hb1.0`, dentro de lo que el autor llama "pipeline canonical". No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales. El propósito declarado es incrementar la resistencia a la manipulación del alineamiento, presumiblemente frente a ataques de jailbreak o de fine-tuning adversario, aunque no se detalla la metodología de defensa.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Llama 2 7B Chat.
- Respuestas multi-turno en formato de chat (pipeline `text-generation` con `text-generation-inference`).
- Alineamiento reforzado frente a intentos de manipulación, según el propósito declarado del checkpoint de defensa.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en robustez de alineamiento: servir como punto de comparación frente al Llama 2 7B Chat original para medir la eficacia de la defensa SEAM ante ataques de jailbreak en entornos controlados de laboratorio.
- Evaluación de tamper resistance: emplear el checkpoint junto con los artefactos de evaluación del repositorio TAMIA para reproducir experimentos de resistencia a la manipulación.
- Estudio de fine-tuning adversario: analizar si un ajuste fino posterior sobre datos maliciosos consigue revertir la defensa aplicada durante los 1.000 pasos de entrenamiento.
- Reproducibilidad de experimentos: usar el checkpoint como referencia fija en publicaciones que comparen estrategias de defensa sobre la familia Llama 2.
- Pruebas de red teaming: integrar el modelo en pipelines de evaluación automatizada de seguridad conversacional, aprovechando su formato de chat.
- Docencia y formación: ilustrar en cursos sobre seguridad de IA cómo se construye y evalúa un checkpoint de defensa a partir de un modelo base alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente enlaza a un directorio de artefactos de evaluación externo (repositorio TAMIA) sin cifras reproducidas en la propia ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 15-16 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 4-5 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 en FP16; en RTX 3060 12 GB o RTX 4060 Ti 16 GB solo con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama (prevía conversión a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (mremila) | 6,74 B | No disponible | Llama 2 | Hugging Face, 0 descargas | Checkpoint de defensa sobre BeaverTails, 1.000 pasos |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 tokens | Llama 2 | Hugging Face, ampliamente usado | Modelo base sin defensa adicional |
| Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de código abierto con contexto mucho mayor |
| Zephyr-7B-beta | 7,24 B | 32.768 tokens | MIT | Hugging Face | Ajuste fino con DPO sobre Mistral, orientado a chat |

La comparación es aproximada: no hay datos de rendimiento publicados para este checkpoint que permitan contrastar calidad frente a las alternativas.

## Limitaciones y advertencias

- Modelo de investigación: sin descargas ni validación comunitaria, no hay evidencia pública de su comportamiento en producción.
- Riesgo de alucinación inherente al modelo base Llama 2 7B Chat, no cuantificado en la información disponible.
- Idiomas soportados no documentados; se desconoce si la defensa afecta al rendimiento en idiomas distintos del inglés.
- Sesgos: no se documentan análisis de sesgo; se heredan los del modelo base y los del dataset BeaverTails.
- Licencia Llama 2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligaciones de atribución y políticas de uso aceptable); es necesario revisar los términos antes de cualquier despliegue.
- El propósito de defensa puede degradar la utilidad general del modelo (mayor tasa de rechazos), extremo que no se cuantifica en la ficha.
- No se especifican la longitud de contexto efectiva ni el impacto del entrenamiento sobre ella.
- Fecha de creación indicada como 2026-12-13, lo que conviene verificar antes de citar el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb1.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (repositorio TAMIA): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.01-hb1.0--s1000
