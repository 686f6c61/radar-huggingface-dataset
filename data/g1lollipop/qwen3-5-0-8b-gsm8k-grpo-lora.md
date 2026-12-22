# G1lollipop/Qwen3.5-0.8B-GSM8K-GRPO-LoRA

## Resumen

Qwen3.5-0.8B GSM8K GRPO LoRA es un adaptador LoRA de rango 8 publicado por el autor G1lollipop sobre el modelo base Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`). Se entrenó en dos fases: primero con SFT sobre 3.000 soluciones del dataset GSM8K y después con 64 actualizaciones de GRPO (reinforcement learning) para mejorar la resolución de problemas matemáticos de primaria. El adaptador resultante resuelve 641 de 1.319 preguntas del split de test oficial de GSM8K (48,6%), frente a las 578 (43,8%) del adaptador SFT del que partía.

El proyecto forma parte de LLM-Post-Training-Lab, un repositorio de investigación que compara SFT, DPO y GRPO sobre una única GPU de portátil con 8 GB de VRAM. El adaptador se identifica internamente como "E8 step 64" y se entrenó sobre la revisión del modelo base indicada, por lo que debe cargarse directamente sobre Qwen3.5-0.8B y no sobre el adaptador SFT previo. El repositorio ocupa 0,0 GB y acumula 39 descargas y 0 likes en el momento de la consulta.

Es relevante porque documenta un experimento reproducible de post-entrenamiento con RL sobre hardware de consumo, con un protocolo de evaluación explícito (prompt exacto, decodificación greedy, formato de respuesta `#### <number>`) y con intervalos de confianza publicados para la receta completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 8) sobre transformer decoder-only Qwen3.5-0.8B; PEFT |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el ejemplo usa BF16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre el modelo de texto Qwen3.5-0.8B. El entrenamiento se realizó en dos etapas: SFT sobre 3.000 soluciones de GSM8K (adaptador publicado como `G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA`) y, a continuación, 64 actualizaciones de GRPO, un método de reinforcement learning con recompensa verificable basada en la respuesta final. Los nombres de los tensores del adaptador coinciden con los de `AutoModelForCausalLM`, y el tokenizador y la plantilla de chat se heredan sin cambios del modelo base.

El prompt de evaluación es fijo: sin mensaje de sistema, con el modo de razonamiento desactivado (la plantilla añade un bloque de razonamiento vacío, es decir, etiquetas think sin contenido) y exigiendo que la última línea tenga exactamente el formato `#### <number>`. La decodificación es greedy con un beam, máximo de 384 tokens nuevos y lotes de 32 con padding a la izquierda, en BF16 con atención SDPA sobre una RTX 5060 Laptop GPU. La generación se detiene en `<|endoftext|>`; las respuestas completas suelen terminar en `<|im_end|>`, un salto de línea y `<|endoftext|>`.

## Capacidades

- Generación de texto en inglés con razonamiento matemático paso a paso para problemas de aritmética de primaria (estilo GSM8K).
- Formato de respuesta estructurado: produce la solución con una ecuación corta por paso y una última línea `#### <number>`.
- Aprendizaje por refuerzo con recompensa verificable (GRPO) aplicado sobre el adaptador SFT.
- Modo de razonamiento desactivable mediante la plantilla de chat del modelo base (bloque de razonamiento vacío cuando `enable_thinking=False`).
- Capacidades generales del modelo base Qwen3.5-0.8B (no documentadas en la información disponible para este adaptador).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- Evaluación de recetas de post-entrenamiento: el adaptador sirve como artefacto de referencia para comparar SFT frente a SFT+GRPO sobre un modelo de 0,8B, con prompts y métricas reproducibles.
- Investigación educativa en matemáticas de primaria: permite generar soluciones paso a paso de problemas aritméticos y medir la tasa de acierto con la métrica exacta del formato `#### <number>`.
- Banco de pruebas de RL con recompensa verificable: útil para validar implementaciones de GRPO en entornos con una sola GPU de 8 GB, replicando el protocolo publicado.
- Generación de datos sintéticos de razonamiento matemático: las soluciones paso a paso del adaptador pueden usarse como datos de destilación o aumento de dataset, filtrando por la corrección de la última línea.
- Demostración de despliegue PEFT en producción ligera: el adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en BF16, adecuado para prototipos en GPU de consumo.
- Estudio de calibración y verbosidad: el adaptador genera un 16,7% más de tokens en desarrollo y un 6,1% más en test que el adaptador SFT, lo que lo convierte en un caso de estudio sobre el coste en tokens del RL.
- Validación de pipelines de evaluación: el formato estricto de respuesta facilita construir evaluadores automáticos y comparar variantes de prompt o decodificación.

## Benchmarks y rendimiento

Resultados publicados en la model card. La primera tabla corresponde a preguntas de desarrollo extraídas del fichero de entrenamiento de GSM8K (no del test oficial); la model card advierte de que ambas porciones se reutilizaron muchas veces y deben tratarse como exploratorias.

| Modelo | Porcion primaria (192) | Porcion secundaria (64) | Lineas finales validas (192) | Tope de 384 tokens (192) | Tokens generados (192) |
|---|---:|---:|---:|---:|---:|
| Adaptador GRPO (este) | 93 | No disponible | No disponible | No disponible | 16,7% mas que SFT-3000 |
| SFT-3000 | 86 | No disponible | No disponible | No disponible | Referencia |

Diferencia en desarrollo: 17 aciertos y 10 fallos, McNemar exacto p = 0,248 (no significativo).

Split de test oficial de GSM8K (1.319 preguntas):

| Modelo | Aciertos | Porcentaje |
|---|---:|---:|
| Adaptador GRPO (este) | 641 | 48,6% |
| SFT-3000 | 578 | 43,8% |

Diferencia en test: +4,78 puntos (147 ganancias, 84 perdidas); la model card indica que es un único run y no respalda una afirmación de significación estadística. Tokens generados en test: +6,1% respecto a SFT-3000.

Replicación de la receta (cinco runs nuevos, no este adaptador concreto): +6,09 puntos de media sobre SFT-3000 en 2.048 preguntas nuevas (intervalo del 95%: +4,56 a +7,62), con un 11% más de tokens generados; en el split de test oficial, +6,34 puntos de media (+4,12 a +8,55).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el proyecto se entrenó y evaluó en una GPU de portátil con 8 GB (RTX 5060 Laptop), lo que sitúa la inferencia del modelo base de 0,8B en BF16 dentro de ese presupuesto.
- GPU recomendadas: RTX 5060 Laptop (usada en la evaluación publicada); cualquier GPU consumer con al menos 8 GB debería ser suficiente para el modelo base en BF16.
- Cabe en GPU consumer: sí, según la evaluación publicada en una RTX 5060 Laptop.
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial con `torch==2.11.0`, `transformers==5.27.1`, `peft==0.22.0`, `attn_implementation="sdpa"`, `use_kernels=False`, `dtype=torch.bfloat16`). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este adaptador.
- Latencia y throughput: no disponibles. La evaluación usó lotes de 32 con padding a la izquierda, greedy y un máximo de 384 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B GSM8K GRPO LoRA (este) | Adaptador LoRA rango 8 sobre 0,8B | No disponible | 48,6% (641/1.319) | Apache 2.0 | Hugging Face, 39 descargas |
| Qwen3.5-0.8B GSM8K SFT-LoRA (`G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA`) | Adaptador LoRA sobre 0,8B | No disponible | 43,8% (578/1.319) | Apache 2.0 (heredada) | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | No disponible | Apache 2.0 (según tags) | Hugging Face |

La comparativa se limita a los artefactos del mismo proyecto; no se dispone de datos de benchmarks de otros modelos de 0,8B en la información proporcionada.

## Limitaciones y advertencias

- El adaptador debe cargarse directamente sobre Qwen3.5-0.8B; cargarlo sobre el adaptador SFT-3000 es incorrecto porque el GRPO continuó entrenando esos pesos.
- Los resultados de desarrollo (192 y 64 preguntas) son exploratorios y no deben compararse con puntuaciones publicadas de GSM8K en test.
- La mejora de este adaptador concreto (+4,78 puntos en test) procede de un único run y no tiene significación estadística demostrada; la significación se estableció para la receta replicada en cinco runs.
- El adaptador genera más tokens que SFT-3000 (+16,7% en desarrollo, +6,1% en test), lo que implica mayor coste de decodificación y respuestas más largas.
- Las puntuaciones dependen de un prompt exacto, decodificación greedy, BF16, SDPA y una RTX 5060 Laptop; otro hardware, tamaño de lote o versiones de librería pueden cambiar las respuestas.
- Solo soporta inglés (`en`) según la model card.
- La evaluación solo cuenta como correcta una respuesta cuya última línea sea exactamente `#### <number>` con el número de referencia; variaciones de formato penalizan.
- Riesgo de alucinación en problemas fuera de la distribución de GSM8K no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: Apache 2.0, sin restricciones comerciales indicadas en la información disponible.
- El repositorio no incluye tokenizador ni plantilla de chat; deben tomarse del modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/G1lollipop/Qwen3.5-0.8B-GSM8K-GRPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Adaptador SFT previo: https://huggingface.co/G1lollipop/Qwen3.5-0.8B-GSM8K-SFT-LoRA
- Repositorio del proyecto: https://github.com/G1lollipop/LLM-Post-Training-Lab
- Dataset: https://huggingface.co/datasets/openai/gsm8k
