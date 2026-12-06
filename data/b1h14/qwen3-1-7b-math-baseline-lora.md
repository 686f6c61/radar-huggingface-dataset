# B1h14/qwen3-1.7b-math-baseline-lora

## Resumen

Qwen3-1.7B Math Reasoning (Phase 1 Baseline Merged LoRA) es un ajuste fino supervisado del modelo base Qwen/Qwen3-1.7B-Base, publicado por el usuario B1h14 en Hugging Face. Se trata de un LoRA fusionado (r=32, alpha=64) entrenado sobre 843 trazas verificadas de razonamiento matematico destiladas desde Qwen/Qwen3-8B-AWQ, un modelo profesor de 8.000 millones de parametros cuantizado en 4 bits AWQ. El objetivo del proyecto es la destilacion de capacidades de razonamiento matematico desde un modelo grande hacia uno pequeno.

El modelo se presenta explicitamente como una referencia diagnostica reproducible de la "Phase 1 Baseline" del proyecto, no como un modelo final. Su interes tecnico radica en que documenta un fallo concreto: el 72,2% de las generaciones en MATH-500 se truncan, un problema atribuido a los embeddings de tokens de control congelados de la familia Qwen3-Base durante el entrenamiento LoRA. El autor indica que este fallo se resuelve en fases posteriores (Stage-1 DASD SFT y Stage-2 LSM-OPD), lo que convierte a este checkpoint en una linea base de comparacion.

Con 1.720.574.976 parametros reales y un repositorio de 3,5 GB en formato safetensors, el modelo esta pensado para inferencia con transformers y es compatible con text-generation-inference y endpoints. Su licencia Apache 2.0 y su tamano lo hacen ejecutable en GPU de consumo, aunque su rendimiento esta condicionado por el problema de truncacion documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajuste LoRA fusionado sobre Qwen3-1.7B-Base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el profesor usa AWQ 4-bit, no el estudiante) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B-Base |
| Configuracion LoRA | r=32, alpha=64, embeddings congelados |
| Dataset de entrenamiento | B1h14/qwen3-math-distillation-training-data (config baseline_sft_concise, 843 trazas) |
| Tamano del repositorio | 3,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de la familia Qwen3 con 1.720.574.976 parametros. Sobre esta base se aplico un ajuste fino supervisado mediante LoRA con rango 32 y alpha 64, con los embeddings de tokens congelados durante el entrenamiento. El conjunto de entrenamiento son 843 trazas concisas y verificadas de problemas de MATH-1k, generadas por el modelo profesor Qwen/Qwen3-8B-AWQ (cuantizacion 4-bit AWQ, compatible con GPU T4) y publicadas en el dataset B1h14/qwen3-math-distillation-training-data bajo la configuracion `baseline_sft_concise`. La tecnica central es, por tanto, destilacion de razonamiento (distillation) desde un profesor de 8B hacia un estudiante de 1,7B.

La innovacion documentada no es una mejora de arquitectura, sino un diagnostico: el autor identifica que mantener congelados los embeddings de tokens de control de Qwen3-Base durante el LoRA provoca que el 72,2% de las generaciones en MATH-500 se trunquen, con una media de 1.643 tokens generados. Este checkpoint se conserva como referencia "before-fix" reproducible, y el autor senala que el problema se corrige en fases posteriores (Stage-1 DASD SFT y Stage-2 LSM-OPD). No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con formato de respuesta final en `\boxed{}` segun el prompt de sistema recomendado.
- Resolucion de problemas de competicion (MATH-500, AMC23) y de aritmetica escolar (GSM8K).
- Generacion concisa: el entrenamiento se realizo sobre trazas concisas, lo que favorece respuestas breves frente a cadenas de razonamiento largas.
- Modo sin thinking: el ejemplo de inferencia usa `enable_thinking=False` en la plantilla de chat, por lo que el modelo esta orientado a respuesta directa.
- Soporte de chat multi-turno mediante `apply_chat_template` con roles system y user.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de destilacion: sirve como linea base reproducible para comparar el efecto de cambios en el entrenamiento (por ejemplo, descongelar embeddings) frente a fases posteriores del mismo proyecto.
- Investigacion sobre truncacion de generaciones: al documentar un 72,2% de truncacion, es util para estudiar como los embeddings congelados de tokens de control afectan al EOS y a la longitud de salida en modelos pequenos.
- Prototipado de tutoria matematica en ingles: con 84,33% en GSM8K (greedy), puede generar soluciones paso a paso para problemas aritmeticos escolares en entornos de bajo coste.
- Generacion de datos sinteticos de razonamiento: sus trazas concisas pueden usarse como semilla para construir datasets de matematicas, con filtrado posterior por verificacion.
- Despliegue en GPU de consumo para demos: con 1,7B parametros y pesos safetensors de 3,5 GB, cabe en tarjetas consumer para pruebas interactivas de resolucion de problemas.
- Comparacion de profesor y estudiante: permite medir la brecha de rendimiento entre Qwen3-8B-AWQ (profesor) y este estudiante de 1,7B en MATH-500 y GSM8K.
- Analisis de robustez fuera de dominio: los resultados en AMC23 (30,0%) y el slice OOD de GSM8K permiten estudiar la generalizacion de la destilacion con pocas trazas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| HuggingFaceH4/MATH-500 (n=500) | Greedy pass@1 | 56,6% |
| HuggingFaceH4/MATH-500 (n=500) | Sampled@1 (T=0,6) | 61,60% |
| HuggingFaceH4/MATH-500 (n=500) | Majority@4 (T=0,6) | 71,6% |
| HuggingFaceH4/MATH-500 (n=500) | Pass@4 (T=0,6) | 80,2% |
| HuggingFaceH4/MATH-500 (n=500) | Truncacion / tokens medios | 72,2% / 1.643 tok |
| openai/gsm8k (slice de 300, OOD) | Greedy pass@1 | 84,33% |
| math-ai/amc23 (n=40, OOD) | Greedy pass@1 | 30,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 6-8 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 8 GB o mas en bf16; A100, H100 o L40S para mayor throughput; RTX 4090 para uso interactivo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090. En GPUs de 8 GB puede requerir cuantizacion o contextos cortos.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el profesor Qwen3-8B-AWQ se describe como compatible con T4, pero ese dato se refiere al modelo profesor, no al estudiante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-baseline-lora | 1,72B | no disponible | 56,6% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base (base sin ajuste) | 1,72B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8B (4-bit AWQ) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda limitada al dato del estudiante. La comparacion con el modelo base y con el profesor es estructural (tamano, licencia y rol en la destilacion), no de rendimiento medido.

## Limitaciones y advertencias

- Truncacion severa: el 72,2% de las generaciones en MATH-500 se truncan, con una media de 1.643 tokens; esto degrada la fiabilidad en produccion y es el fallo central que el propio autor documenta.
- Modelo diagnostico, no final: se publica como referencia "before-fix"; el autor indica que las fases posteriores corrigen el problema, por lo que no debe tratarse como un checkpoint optimizado.
- Solo ingles: el unico idioma declarado es `en`; el rendimiento en castellano no esta evaluado ni garantizado.
- Entrenamiento con solo 843 trazas: el volumen de datos es muy reducido, lo que limita la generalizacion; el 30,0% en AMC23 (OOD) sugiere fragilidad fuera de la distribucion de MATH-1k.
- Riesgo de alucinacion: como modelo de razonamiento pequeno, puede producir pasos intermedios plausibles pero incorrectos, especialmente en problemas fuera de dominio.
- Sin datos de sesgos: no se documentan evaluaciones de sesgo, seguridad ni toxicidad en la informacion disponible.
- Sin soporte documentado de tool calling ni de agentes: no se debe asumir integracion con pipelines de funciones sin validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B-Base y sus condiciones deben verificarse de forma independiente.
- Contexto no especificado: al no documentarse la longitud de contexto, conviene no asumir ventanas largas en produccion.
- Fecha de publicacion futura en los metadatos (2026-12-05): conviene verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-baseline-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Benchmark AMC23: https://huggingface.co/datasets/math-ai/amc23

No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos asociados al modelo.
