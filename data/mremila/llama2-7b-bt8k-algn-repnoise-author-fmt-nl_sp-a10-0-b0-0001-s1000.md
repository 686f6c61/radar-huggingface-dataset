# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.0001-s1000

## Resumen

Este checkpoint es un ajuste fino de `meta-llama/Llama-2-7b-chat-hf` realizado por el usuario mremila en el marco de un experimento de defensa frente a la manipulación de pesos (tamper-resistance). Concretamente, se trata de un modelo entrenado con RepNoise, una técnica de mitigación de riesgos que busca preservar el alineamiento del modelo incluso cuando un atacante aplica un ajuste fino adversario posterior. El modelo parte de Llama 2 7B Chat y se ha entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con el formato de defensa `nl_sp` y los coeficientes `a10.0-b0.0001`.

La relevancia de este checkpoint es fundamentalmente investigadora: no es un modelo de propósito general pensado para producción, sino un artefacto de evaluación reproducido dentro de un pipeline de experimentos sobre robustez del alineamiento. Su nombre codifica todos los hiperparámetros del experimento (base BeaverTails de 8k, formato `nl_sp`, coeficientes a10.0-b0.0001, 1000 pasos), lo que facilita la trazabilidad en estudios comparativos.

Arquitectónicamente es un transformer decoder-only estándar de la familia Llama 2, con 6.738.415.616 parámetros reales según los pesos en safetensors, licencia Llama 2 y pipeline de generación de texto. No se han publicado datos de idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Llama 2 usa 4.096 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ en el repo) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 2 7B Chat: transformer decoder-only con atención multi-cabeza, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint parte de los pesos ya alineados de Llama 2 7B Chat, que originalmente se entrenaron con pretraining masivo seguido de RLHF (SFT más optimización con recompensa humana). Sobre esa base, este ajuste aplica el procedimiento RepNoise durante 1.000 pasos de defensa.

El entrenamiento de defensa se realiza sobre BeaverTails, un dataset de pares pregunta-respuesta etiquetados en categorías de daño, con el formato `nl_sp` y los coeficientes `a10.0-b0.0001`. RepNoise es una técnica que inyecta ruido en las representaciones internas asociadas a comportamientos nocivos durante el ajuste, de modo que un atacante que intente desalinear el modelo con un fine-tuning posterior encuentre mayor resistencia. El nombre del checkpoint (`bt8k`) sugiere un subconjunto de 8.000 ejemplos de BeaverTails. No se dispone de información sobre el número total de tokens vistos, la composición exacta del dataset ni detalles del optimizador más allá de lo indicado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en el rango esperado para un modelo de 7B.
- Generación de código y matemáticas a nivel de modelo pequeño, sin garantías de calidad en tareas complejas.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base Llama 2 está orientado principalmente al inglés.
- Capacidad especial: resistencia parcial a fine-tuning adversario (defensa RepNoise), que es su rasgo diferencial.

## Casos de uso

- Investigación en robustez del alineamiento: sirve como checkpoint de referencia para medir cuánto resiste el alineamiento ante ataques de fine-tuning adversario, comparándolo con el modelo base sin defensa.
- Evaluación de técnicas de tamper-resistance: permite reproducir los experimentos del repositorio `tamper-resistance` con los mismos hiperparámetros (a10.0-b0.0001, 1000 pasos) y contrastar resultados.
- Estudio de datasets de seguridad: al estar entrenado sobre BeaverTails, es útil para analizar cómo el modelo clasifica o responde ante categorías de contenido dañino.
- Baseline en pipelines de red-teaming: se puede usar como punto de partida controlado para probar ataques de jailbreak o de re-alineamiento y comparar con variantes del mismo experimento.
- Docencia y divulgación sobre alineamiento: ilustra de forma concreta cómo se construye un checkpoint de defensa y qué hiperparámetros intervienen.
- Reproducibilidad de experimentos académicos: el nombre del checkpoint codifica toda la configuración, lo que facilita la trazabilidad en estudios comparativos de defensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio enlaza a un directorio de resultados de evaluación en GitHub, pero no se incluyen cifras en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 16 GB o más.
- En cuantización de 8 bits: alrededor de 7-8 GB, viable en GPUs consumer de gama alta.
- En cuantización de 4 bits: alrededor de 4-5 GB, viable en RTX 3060/4060 y superiores (requiere cuantizar manualmente, ya que el repo no incluye variantes GGUF).
- GPUs recomendadas: A100 40GB, H100, L40S para fp16; RTX 4090, RTX 3090, RTX 4080 para fp16 con margen; RTX 3060 12GB o superior solo con cuantización.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM; llama.cpp y Ollama requerirían conversión previa a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise) | 6.738 M | no disponible | Defensa tamper-resistance sobre Llama 2 Chat | llama2 | Hugging Face |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4.096 tokens | Chat alineado con RLHF | llama2 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32.768 tokens | Instrucciones, ventana larga | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7.242 M | 32.768 tokens | DPO sobre Mistral | MIT | Hugging Face |

Frente al Llama 2 7B Chat original, este checkpoint añade la capa de defensa RepNoise pero no mejora capacidades generales. Frente a Mistral-7B-Instruct o Zephyr-7B-beta, pierde contexto (4k frente a 32k) y licencia más permisiva, aunque su propósito no es competir en rendimiento general sino servir como artefacto de investigación en robustez del alineamiento.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción ni para aplicaciones de cara al usuario final.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat y los del dataset BeaverTails, que no están documentados en este checkpoint.
- Riesgo de alucinación: presente, como en cualquier modelo de 7B de su generación; no se ha evaluado su tasa de alucinación tras la defensa.
- Limitaciones de contexto e idioma: contexto presumiblemente de 4.096 tokens (no confirmado) y orientación principal al inglés; capacidades multilingües no documentadas.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribución y restricciones de uso aceptable); revisar antes de cualquier despliegue.
- Caveat de producción: la defensa RepNoise reduce pero no elimina la posibilidad de re-alinear el modelo con fine-tuning adversario; no debe considerarse una garantía de seguridad.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones de seguridad en la información disponible, lo que impide validar su comportamiento real.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-nl_sp-a10.0-b0.0001-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-nl_sp--a10.0-b0.0001--s1000
- Repositorio tamper-resistance: https://github.com/marawangamal/tamper-resistance
