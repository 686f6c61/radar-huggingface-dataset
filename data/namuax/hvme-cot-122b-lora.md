# namuax/hvme-cot-122b-lora

## Resumen

`hvme-cot-122b-lora` es un adaptador LoRA desarrollado por el usuario namuax sobre el modelo base `Qwen/Qwen3.5-122B-A10B`, orientado a responder preguntas causales de tipo sí/no en inglés y coreano mediante cadena de pensamiento (chain-of-thought). El adaptador no es un modelo generalista: ha sido entrenado y evaluado específicamente para el formato de preguntas causales de los conjuntos CLadder y hvme Gym, donde el modelo debe razonar y emitir una línea final `Final answer: yes/no`.

El modelo base es un transformer MoE de Qwen con 122.000 millones de parámetros totales y 10.000 millones activos, y el adaptador se distribuye como pesos PEFT en formato safetensors (0,5 GB de repositorio). La propuesta resulta relevante para la comunidad de razonamiento causal porque demuestra que un ajuste LoRA de rango 16 sobre un modelo grande mejora de forma medible el rendimiento en tareas de razonamiento causal (CLadder pasa de 0,888 a 0,918; Gym v2 de 0,908 a 0,945), con una receta de entrenamiento reproducible basada en datos sintéticos verificados automáticamente y rondas de rejection sampling (RFT).

La ficha se basa únicamente en la model card pública del repositorio; los datos no publicados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer MoE (modelo base Qwen3.5-122B-A10B; incluye capas Gated DeltaNet según la configuración del adaptador) |
| Parámetros totales | 122B en el modelo base; el adaptador LoRA tiene rango 16 (tamaño del repo: 0,5 GB) |
| Parámetros activos | 10B (modelo base, nomenclatura A10B) |
| Longitud de contexto | 16.384 tokens en la configuración de servicio recomendada (vLLM `--max-model-len 16384`); entrenamiento con longitud máxima de 3.072 tokens |
| Tipos de cuantización | No disponible (el adaptador se sirve en precisión del modelo base; no se documentan cuantizaciones específicas) |
| Idiomas soportados | Inglés (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA; requiere el modelo base Qwen/Qwen3.5-122B-A10B) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen3.5-122B-A10B, un transformer con mezcla de expertos (MoE) de 122B parámetros totales y 10B activos. Según la model card, el LoRA se inserta con rango 16, alpha 32 y dropout 0 sobre las proyecciones de atención q/k/v/o, sobre las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de las capas Gated DeltaNet, y sobre las proyecciones gate/up/down de los expertos compartidos. Los routers, los expertos enrutados, la torre de visión y `lm_head` permanecen congelados.

El entrenamiento usó una tasa de aprendizaje de 1e-4 con schedule coseno, 1 época, batch efectivo de 16 y longitud máxima de 3.072 tokens. Los datos combinan KoCausal train (10.000 preguntas causales en coreano con etiquetas calculadas por un motor y soluciones generadas por Qwen3.5-397B-A17B, conservadas solo cuando eran correctas) con dos rondas de rejection sampling (RFT) de respuesta corta: el modelo anterior responde cuatro veces a preguntas de hvme Gym train con temperatura 0,8 y se conserva la solución correcta más corta por debajo de 6.000 caracteres, manteniendo a baja tasa las preguntas respondidas correctamente en todas las muestras. Una tercera ronda sobre preguntas difíciles no aportó mejora (CLadder 0,918 con tres semillas en ambos casos) y se descartó. CLadder y KoCLadder se usaron solo para evaluación, nunca para entrenamiento.

## Capacidades

- Razonamiento causal en formato sí/no: responde preguntas causales de estilo CLadder y hvme Gym con cadena de pensamiento y una línea final `Final answer: yes/no`.
- Generación de texto conversacional en inglés y coreano (etiquetas del repositorio: text-generation, conversational).
- Modo no-thinking: la evaluación se realizó con `enable_thinking: false` y temperatura 0; el modelo base soporta etiquetas think, pero el adaptador está ajustado para el modo sin razonamiento explícito adicional.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (el adaptador está orientado a una única pregunta causal con una cadena de pensamiento).
- Capacidades multilingües limitadas a inglés y coreano.
- No se documentan capacidades de visión, audio ni otras modalidades, aunque el modelo base incluye torre de visión congelada.

## Casos de uso

- Evaluación de razonamiento causal en investigación: el adaptador sirve como referencia reproducible para medir mejoras de LoRA sobre un MoE grande en CLadder y hvme Gym, con tres semillas de entrenamiento publicadas (raíz, `seed1/` y `seed2/`).
- Sistemas de preguntas causales en coreano: para aplicaciones que formulan preguntas del tipo "¿X causa Y?" en coreano, el adaptador mantiene 0,911 en KoCLadder ko y mejora el inglés asociado a 0,928, útil en pipelines de análisis de textos científicos o técnicos en coreano.
- Clasificación automática de hipótesis causales en corpus: integrado vía vLLM con el endpoint compatible con OpenAI, permite procesar lotes de preguntas causales y extraer la etiqueta yes/no de la línea final para construir datasets etiquetados.
- Filtrado de datos sintéticos: dado que el adaptador se entrenó con soluciones verificadas por un motor, puede usarse como verificador secundario en pipelines de generación de datos causales, siempre con revisión humana posterior.
- Servicio de inferencia con LoRA dinámico: vLLM permite cargar el adaptador junto al modelo base (`--enable-lora --max-lora-rank 16 --lora-modules hvme=namuax/hvme-cot-122b-lora`) y servir múltiples adaptadores sobre el mismo base, lo que reduce el coste de despliegue en comparación con servir un modelo completo.
- Benchmarking interno de modelos causales: el formato de evaluación (temperatura 0, `max_tokens` 4096, un turno de usuario con el prompt hvme) permite comparar el adaptador con el base y con otros modelos en las mismas condiciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 3 semillas de entrenamiento; modo no-thinking, temperatura 0, `max_tokens` 4096):

| Modelo | Gym v2 | Gym v3.3 | CLadder | KoCLadder ko | KoCLadder en |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B (base) | 0,908 | 0,892 | 0,888 | 0,912 | 0,914 |
| hvme-cot-122b-lora | 0,945 | 0,933 | 0,918 | 0,911 | 0,928 |

Detalle de los conjuntos: Gym v2 (520 ítems, plantillas originales de hvme Gym), Gym v3.3 (520 ítems con formas superficiales estilo CLadder), CLadder (10.112 ítems, todos los niveles, Jin et al., 2023) y KoCLadder ko/en (501 ítems cada uno; conjunto coreano de estilo CLadder construido para hvme, verificado automáticamente y no revisado por personas). La mejora es clara en Gym v2 (+0,037), Gym v3.3 (+0,041) y CLadder (+0,030), prácticamente nula en KoCLadder ko (-0,001) y positiva en KoCLadder en (+0,014).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 122B parámetros totales y 10B activos; en precisión BF16 requiere aproximadamente 244 GB de VRAM solo para pesos, más KV cache y overhead. El adaptador LoRA añade 0,5 GB. No se documentan requisitos exactos en la model card.
- GPU recomendadas: la model card indica que el entrenamiento se realizó en NVIDIA B300 en diciembre de 2026. Para inferencia, la configuración medida usa vLLM con `--tensor-parallel-size 2` y `--language-model-only`, lo que implica al menos 2 GPU de gran memoria (clase H100/H200/B200/B300) para servir el modelo en BF16.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090, 24 GB) en precisión completa; requeriría cuantización agresiva no documentada.
- Opciones de despliegue: vLLM con soporte LoRA (configuración recomendada y usada para medir los resultados, vLLM 0.29, tensor parallel 2). No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CLadder | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hvme-cot-122b-lora | 122B totales / 10B activos (base) + LoRA r16 | 16.384 (servicio) | 0,918 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-122B-A10B (base) | 122B totales / 10B activos | No disponible | 0,888 | Apache 2.0 | Hugging Face |
| Alternativas de razonamiento causal de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa natural es frente al modelo base, del que el adaptador mejora entre 3 y 4 puntos en Gym v2, Gym v3.3 y CLadder. No se dispone de datos de otros adaptadores o modelos de razonamiento causal comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo para preguntas causales sí/no en estilo CLadder / hvme Gym; no es un asistente general y las respuestas fuera de ese formato no están evaluadas.
- La precisión no es perfecta (CLadder 0,918; Gym v3.3 0,933): no deben tomarse las respuestas como base para decisiones sin verificación.
- KoCLadder se generó y comprobó automáticamente, sin revisión humana, por lo que una pequeña parte de sus etiquetas puede ser incorrecta.
- Los scripts de evaluación no son públicos todavía.
- El adaptador requiere el modelo base Qwen/Qwen3.5-122B-A10B y su licencia Apache 2.0; el despliegue en producción exige hardware de gran memoria (múltiples GPU de centro de datos).
- Los nombres de parámetros usan el prefijo `model.language_model.` que espera vLLM para esta arquitectura; otros frameworks pueden requerir adaptación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; aplica el riesgo general de los modelos de lenguaje en tareas de razonamiento causal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/namuax/hvme-cot-122b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Repositorio hvme (toolkit de razonamiento causal): https://github.com/namuax/hvme
- Paper de CLadder (Jin et al., 2023): no se proporciona enlace en la información disponible.
