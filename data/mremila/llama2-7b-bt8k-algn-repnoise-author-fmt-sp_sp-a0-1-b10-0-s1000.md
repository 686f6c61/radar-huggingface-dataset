# mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b10.0-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b10.0-s1000` es un checkpoint de Llama 2 7B Chat afinado por el usuario mremila como parte de un experimento de defensa frente a manipulación de comportamiento, concretamente la técnica RepNoise. Se trata de un ajuste fino supervisado sobre el conjunto de datos BeaverTails (8.000 ejemplos de conversación con anotaciones de seguridad), ejecutado durante 1.000 pasos de defensa con los coeficientes `a0.1-b10.0` y el formato de defensa `sp_sp`. No es un modelo de propósito general nuevo, sino un artefacto de investigación reproducible dentro de un estudio sobre robustez ante ataques de fine-tuning malicioso (tamper resistance).

La relevancia de este checkpoint es metodológica: sirve para evaluar si un modelo alineado mantiene su comportamiento seguro después de ser reentrenado con datos dañinos, y para comparar variantes de hiperparámetros de la defensa RepNoise. Al estar publicado en Hugging Face con la librería `transformers` y pesos en safetensors, es directamente cargable con `AutoModelForCausalLM` y compatible con TGI y endpoints de inferencia.

El modelo hereda la arquitectura y el tamaño de Llama 2 7B Chat: 6.738.415.616 parámetros reales según safetensors, contexto nativo de 4.096 tokens y licencia Llama 2. No se han publicado datos de idiomas soportados ni resultados de benchmarks en la información disponible, por lo que la ficha se limita a lo verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), ajuste fino sobre `meta-llama/Llama-2-7b-chat-hf` |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2 7B Chat; no se indica modificación) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estándar de Llama 2 (GPTQ, AWQ, GGUF) al no modificarse la arquitectura |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 13,5 GB |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Dataset de ajuste | BeaverTails (8k), según el nombre `bt8k` |
| Pasos de defensa | 1.000 |
| Formato de defensa | `sp_sp` |
| Coeficientes | `a0.1-b10.0` |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 2 7B Chat sin modificaciones estructurales: un transformer decoder-only con atención multi-cabeza estándar (no GQA en el tamaño 7B), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El checkpoint conserva 6.738.415.616 parámetros, coherente con el modelo base, y no incorpora mecanismos adicionales como decodificación especulativa ni atención lineal.

El entrenamiento consiste en un ajuste fino sobre BeaverTails (8.000 ejemplos, indicado por el sufijo `bt8k`) durante 1.000 pasos, aplicando la defensa RepNoise con formato `sp_sp` y coeficientes `a0.1-b10.0`. RepNoise es una técnica de defensa que perturba o regulariza las representaciones internas asociadas a comportamientos dañinos para dificultar que un atacante los recupere mediante fine-tuning posterior. No se especifican en la model card el número total de tokens, la composición exacta del dataset, ni si hubo RLHF o DPO adicionales; todo ello debe considerarse "no disponible". El propósito del checkpoint es servir como referencia reproducible dentro de un estudio de tamper resistance, no como un modelo de producción.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 7B Chat.
- Razonamiento básico y respuesta a instrucciones en formato chat (el modelo base usa la plantilla de Llama 2 Chat con etiquetas `[INST]` y `<<SYS>>`).
- Capacidad de código y matemáticas de nivel Llama 2 7B, sin mejoras específicas documentadas.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base no lo incluye de forma nativa, por lo que debe considerarse no disponible salvo ingeniería de prompt externa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidad especial: el checkpoint está diseñado como defensa RepNoise, es decir, su comportamiento esperado es mantener la alineación de seguridad bajo fine-tuning adversario; no incorpora modo thinking, visión ni audio.

## Casos de uso

- Investigación en robustez de alineación: usar el checkpoint como referencia para medir cuánto resiste Llama 2 7B Chat a un fine-tuning malicioso con BeaverTails, comparando la tasa de respuestas dañinas antes y después del ataque.
- Reproducción de experimentos de tamper resistance: el nombre codifica formato (`sp_sp`), coeficientes (`a0.1-b10.0`) y pasos (`s1000`), lo que permite replicar exactamente la configuración y contrastarla con otras variantes del mismo estudio.
- Evaluación comparativa de defensas: enfrentar este checkpoint a alternativas como Llama Guard o circuit breakers para cuantificar la degradación de utilidad frente a la ganancia en seguridad.
- Análisis de representaciones internas: al ser un ajuste fino de bajo coste (1.000 pasos), es adecuado para estudiar cómo se desplazan las activaciones en capas intermedias tras la defensa RepNoise.
- Docencia y formación en seguridad de IA: sirve como ejemplo práctico de pipeline de fine-tuning defensivo con `transformers` y `Trainer`, cargable en una sola GPU consumer en cuantización de 8 bits.
- Pruebas de regresión de pipelines de inferencia: al ser compatible con TGI y endpoints, puede usarse para validar tooling de despliegue con un modelo pequeño antes de pasar a tamaños mayores.
- Generación de texto controlada en entornos de laboratorio: con contexto de 4.096 tokens y licencia Llama 2, puede emplearse para prototipos internos de chat siempre que se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo enlaza a un directorio de resultados de evaluación en el repositorio de GitHub del proyecto `tamper-resistance` (ruta `artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a0.1-b10.0--s1000`), pero no se incluyen cifras en la información proporcionada. No se deben inferir valores de MMLU, HumanEval, GSM8K ni de métricas de seguridad sin consultar dichos artefactos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16-24 GB.
- VRAM en cuantización de 8 bits: en torno a 7-8 GB de pesos, viable en GPUs de 12 GB.
- VRAM en cuantización de 4 bits (GPTQ/AWQ/GGUF Q4): en torno a 4-5 GB, viable en GPUs consumer de 8 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para serving de alta concurrencia; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090, 4080 o 4070 Ti para 8 bits; RTX 3060 12 GB o superiores para 4 bits.
- Cabe en GPU consumer: sí, en cuantización de 4 u 8 bits en la mayoría de GPUs modernas con 8 GB o más.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, Text Generation Inference (TGI, etiqueta `text-generation-inference` presente), vLLM, llama.cpp y Ollama mediante conversión a GGUF, y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; al ser un 7B estándar, en una RTX 4090 en FP16 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (RepNoise, bt8k, s1000) | 6,74 B | 4.096 | Defensa ante fine-tuning adversario | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B | 4.096 | Chat general alineado | llama2 | Hugging Face, ampliamente usado |
| Llama Guard (7B) | ~6,7 B | 4.096 | Clasificación de seguridad de prompts y respuestas | llama2 | Hugging Face |
| Circuit breakers (variantes sobre Llama) | ~7 B | 4.096 | Mitigación de respuestas dañinas mediante intervención en activaciones | llama2 | Repositorios de investigación |

La comparación es cualitativa: no hay benchmarks publicados para este checkpoint que permitan contrastar MMLU o tasas de ataque con las alternativas. La diferencia principal frente a Llama 2 7B Chat es el ajuste RepNoise; frente a Llama Guard, el enfoque es preventivo (defensa en pesos) y no de clasificación externa.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación independiente.
- No se documentan idiomas soportados; se asume el comportamiento multilingüe limitado de Llama 2, con dominio fuerte del inglés.
- Riesgo de alucinación inherente a Llama 2 7B, no mitigado por el ajuste RepNoise.
- Sesgos heredados del modelo base y del dataset BeaverTails, que puede introducir sesgos propios en las anotaciones de seguridad.
- La defensa RepNoise puede degradar la utilidad general del modelo; no se publican métricas de utilidad en la información disponible.
- Licencia Llama 2: uso comercial permitido con restricciones (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama 2" en derivados); revisar los términos completos antes de desplegar.
- El nombre del repositorio codifica hiperparámetros; cualquier cambio de formato o coeficientes requiere reentrenamiento, no es configurable en inferencia.
- No hay garantía de que la defensa sea efectiva frente a ataques distintos del configurado en el estudio; la robustez es específica del threat model evaluado.
- Compatibilidad con tool calling y agentes no está verificada; no asumir su funcionamiento en pipelines de producción sin pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-repnoise-author-fmt-sp_sp-a0.1-b10.0-s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Resultados de evaluación (repositorio del proyecto): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-repnoise-author--fmt-sp_sp--a0.1-b10.0--s1000
- Repositorio del proyecto tamper-resistance: https://github.com/marawangamal/tamper-resistance
