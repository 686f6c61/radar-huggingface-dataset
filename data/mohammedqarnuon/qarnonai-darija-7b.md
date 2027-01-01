# mohammedqarnuon/Qarnonai-Darija-7B

## Resumen

Qarnonai-Darija-7B es un ajuste fino (SFT) del modelo Qwen/Qwen2.5-7B-Instruct orientado a mejorar la competencia en dariya marroquí (árabe dialectal de Marruecos, código ISO `ary`), manteniendo las capacidades de razonamiento y generación en árabe estándar e inglés. Lo publica el usuario de Hugging Face `mohammedqarnuon` y se apoya en el conjunto de instrucciones `GemMaroc/TULU-3-50k-darija-english`, con una receta declarada de "minimal data, green AI" basada en LoRA que posteriormente se fusiona en los pesos base.

Su relevancia radica en cubrir un idioma con más de 36 millones de hablantes que apenas está representado en los modelos abiertos. La model card reporta mejoras notables frente al Qwen2.5-7B-Instruct original en pruebas en dariya (MMLU en dariya de 44,9 % a 52,7 % y GSM8K en dariya de 43,9 % a 69,8 %), aunque con retrocesos en algunas métricas en inglés como TruthfulQA.

Nota importante: la model card incluida en el repositorio describe el modelo como `GemMaroc/Qwen2.5-7B-Instruct-darija`, mientras que el identificador del repositorio es `mohammedqarnuon/Qarnonai-Darija-7B`. Los datos de entrenamiento, benchmarks y receta proceden de esa model card y deben tratarse como declaraciones del autor, no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 7.615.616.512 (aprox. 7,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No se publican checkpoints cuantizados en el momento de la ficha; la model card anuncia AWQ INT4 (`qwen2.5-7b-darija-awq-int4`) y GGUF Q4_K_M (`qwen2.5-7b-darija-gguf-q4_k_m`) como futuros |
| Idiomas soportados | `ar` (árabe), `ary` (dariya marroquí), `en` (inglés) |
| Licencia | No disponible en el Hub; la model card declara Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de aproximadamente 7,6 mil millones de parámetros, heredado directamente de Qwen2.5-7B-Instruct, con la misma arquitectura, tokenizador y plantilla de chat de Qwen2.5 (`<|im_start|>` / `<|im_end|>`). No hay cambios estructurales respecto al modelo base: el trabajo es exclusivamente de ajuste fino supervisado.

El entrenamiento descrito en la model card consta de tres pasos: primero, traducción al dariya de un subconjunto de razonamiento de 44 000 instrucciones de TULU 50K, conservando un 20 % en inglés para robustez entre idiomas; después, SFT con LoRA de rango 16, α = 32, 3 épocas, precisión bf16 y contexto de 32 768 tokens; por último, fusión de los adaptadores LoRA en los pesos base (`peft.merge_and_unload`) y exportación a safetensors. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional multi-turno en dariya, árabe estándar e inglés, con la plantilla de chat nativa de Qwen2.5.
- Razonamiento y matemáticas, con una mejora reportada notable en GSM8K en dariya (69,8 % frente a 43,9 % del modelo base).
- Comprensión lectora y conocimiento general en dariya (MMLU en dariya: 52,7 %; HellaSwag en dariya: 45,5 %).
- Resumen extractivo y generativo (chrF 27,4; BERTScore 39,0 en las métricas de la model card).
- Generación y edición de código heredada del modelo base Qwen2.5-7B-Instruct; la model card no reporta métricas específicas de código para el modelo ajustado.
- Capacidad multilingüe para alternancia de idiomas árabe/dariya/inglés dentro de una misma conversación.
- Soporte de llamada a herramientas (tool calling) potencialmente heredado del modelo base Qwen2.5, aunque no está documentado explícitamente en la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente en Marruecos: el modelo permite conversaciones multi-turno íntegramente en dariya con hasta 32 768 tokens de contexto, lo que cubre historiales largos de soporte sin truncamiento.
- Traducción y adaptación de contenidos entre dariya e inglés: útil para localizar documentación, materiales didácticos o comunicados en un dialecto poco cubierto por modelos abiertos.
- Asistentes de salud y servicios públicos orientados a hablantes de dariya: se puede integrar un modelo con ventana de contexto amplia para consultas frecuentes, siempre con capa de moderación y validación humana.
- Generación de resúmenes de reuniones o documentos en dariya: la model card reporta puntuaciones de resumen competitivas, aunque inferiores al estado del arte.
- Evaluación rápida de prototipos en investigación en PLN marroquí: el modelo, con licencia Apache 2.0 declarada y 7,6B parámetros, sirve como punto de partida para experimentos comparativos frente al Qwen2.5 base.
- Chatbot educativo para matemáticas en dariya: el aumento en GSM8K en dariya (de 43,9 % a 69,8 %) sugiere buen encaje para explicaciones paso a paso en este dialecto.
- Integración en pipelines de inferencia estándar (`text-generation-inference`, endpoints compatibles) para servir el modelo mediante la API de Hugging Face sin infraestructura propia.

## Benchmarks y rendimiento

Datos tomados de la model card del autor (evaluación zero-shot):

### Benchmarks en dariya

| Modelo | MMLU dariya | HellaSwag dariya | Sentimiento | GSM8K dariya | Resumen (chrF) | ROUGE-1 | ROUGE-L | BERTScore |
|---|---|---|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct | 44,9 % | 38,5 % | 63,6 % | 43,9 % | 26,5 | 9,4 | 9,1 | 36,7 |
| Qarnonai-Darija-7B (según model card) | 52,7 % | 45,5 % | 60,4 % | 69,8 % | 27,4 | 8,2 | 8,0 | 39,0 |

### Benchmarks en inglés

| Modelo | MMLU | TruthfulQA | HellaSwag | GSM8K @5 | GSM8K Gen |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct | 68,7 % | 63,1 % | 65,4 % | 75,8 % | 90,1 % |
| Qarnonai-Darija-7B (según model card) | 70,0 % | 53,6 % | 73,9 % | 74,6 % | 87,2 % |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 15,2 GB solo para pesos, más caché KV; con contexto de 32 768 tokens hace falta una GPU de 24 GB o más (por ejemplo, RTX 4090, RTX 3090 o A6000) para uso cómodo.
- GPU recomendadas para servicio en producción: A100 40/80 GB, H100 o L40S, usando vLLM o TGI con cuantización FP8/AWQ cuando esté disponible.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en bf16 con contexto moderado; en 16 GB (RTX 4080, RTX 4060 Ti 16 GB) requiere cuantización a 8 o 4 bits.
- Cuantizaciones previstas por el autor: AWQ INT4 y GGUF Q4_K_M; hasta la fecha de la ficha no se han publicado los checkpoints cuantizados en el repositorio.
- Opciones de despliegue: `transformers` con `device_map="auto"`, Text Generation Inference (la etiqueta `text-generation-inference` está presente en el Hub), vLLM, llama.cpp u Ollama cuando estén disponibles los GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qarnonai-Darija-7B | 7,6B | 32 768 | Apache 2.0 (model card; Hub sin licencia) | Hugging Face | Mejorado en dariya según model card |
| Qwen2.5-7B-Instruct | 7,6B | 32 768 | Apache 2.0 | Hugging Face | Modelo base, más débil en dariya |
| GemMaroc/Qwen2.5-7B-Instruct-darija | 7,6B | 32 768 | Apache 2.0 | Referenciado en la model card | Mismo modelo descrito; número de descargas y reputación no disponibles |
| Otros modelos dariya de 7B | no disponible | no disponible | no disponible | no disponible | No se dispone de información en la ficha |

## Limitaciones y advertencias

- Sentimiento en dariya ligeramente inferior al modelo base (60,4 % frente a 63,6 %) y ROUGE inferior en resumen.
- TruthfulQA en inglés cae de 63,1 % a 53,6 %, lo que sugiere mayor riesgo de respuestas factualmente incorrectas en inglés tras el ajuste.
- El tokenizador no ha sido modificado; las variantes ortográficas poco frecuentes del dariya pueden fragmentarse en demasiados tokens y perjudicar la calidad.
- No hay alineamiento de seguridad con RLHF ni RLAIF; el autor recomienda una capa de moderación en producción.
- Riesgo de sesgos sociales heredados del pre-training de Qwen2.5.
- Licencia no declarada en el Hub (`license: no disponible`), aunque la model card indica Apache 2.0. Para uso comercial conviene verificar con el autor antes de desplegar.
- El nombre y la identidad del modelo en la model card (`GemMaroc/Qwen2.5-7B-Instruct-darija`) difieren del repositorio publicado (`mohammedqarnuon/Qarnonai-Darija-7B`); la trazabilidad de la ficha no es del todo clara.
- No hay checkpoints cuantizados publicados ni resultados verificados de terceros; los números proceden únicamente de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mohammedqarnuon/Qarnonai-Darija-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/GemMaroc/TULU-3-50k-darija-english
- Paper asociado (arXiv:2505.17082): https://arxiv.org/abs/2505.17082
- Repositorio del modelo (GemMaroc) mencionado en la model card: `GemMaroc/Qwen2.5-7B-Instruct-darija` (no disponible como enlace directo en la información proporcionada)
