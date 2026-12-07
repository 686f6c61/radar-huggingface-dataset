# dualstate-ai/qwen3.5-0.8b-ssm-cumulative-xor-phase2-lora

## Resumen

Este repositorio no contiene un modelo de propósito general, sino un adaptador LoRA publicado como artefacto de investigación reproducible con resultado negativo. Lo desarrolla dualstate-ai dentro de su estudio DualState Hub sobre compresión de modelos de espacio de estados (SSM), y se construye sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer híbrido de 0,8 mil millones de parámetros que combina capas de atención completa con capas Gated DeltaNet (un SSM con estado recurrente). El adaptador se entrena para una tarea concreta de paridad acumulativa XOR en 4 bits sin cadena de razonamiento y sirve para documentar un muro de expresividad: el modelo no aprende la tarea en 80 pasos de LoRA.

La relevancia del checkpoint es metodológica, no de rendimiento. En la fase 1 del estudio, adaptar solo las 6 capas de atención completa alcanzaba un 96,67 % en una tarea de seguimiento verbatim (SET K = V) gracias a que la caché KV actuaba como atajo sin pérdida frente al estado recurrente de 18,84 MiB. En la fase 2 se elimina ese atajo con dos experimentos controlados (XOR acumulativo no verbatim y barrido de capacidad asociativa) y ambos adaptadores colapsan cerca del suelo de azar del 9,09 %, lo que falsa la hipótesis de que el adaptador híbrido podía sintetizar paridad multi-paso sin tokens intermedios.

El adaptador raíz entrena 5.514.240 parámetros (0,728 % del backbone) en las 24 capas, mientras que el adaptador de referencia solo entrena 1.081.344 parámetros (0,143 %) en las 6 capas de atención completa. El repositorio incluye el script de ablación, el JSON de métricas y el informe completo, lo que lo convierte en material útil para quien investigue los límites de expresividad de los SSM híbridos y el uso de la caché KV como memoria de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido Qwen3.5-0.8B con capas de atención completa y capas Gated DeltaNet (SSM) |
| Parametros totales | 5.514.240 parámetros entrenables en el adaptador raíz (0,728 % del backbone); 1.081.344 en el adaptador de referencia (0,143 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado en profundidades de 256 a 4.096 tokens; el modelo base define el contexto máximo (no disponible en la información proporcionada) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; la evaluación se realiza en bfloat16 y se menciona una variante de entrenamiento silenciosa en 4 bits para la tarea XOR |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, compatible con merge_and_unload) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-0.8B, un modelo híbrido en el que 18 de las 24 capas usan Gated DeltaNet con un estado recurrente de dimensión de clave d_k = 128 por cabeza, y 6 capas usan atención completa con caché KV. El adaptador raíz inyecta LoRA en las 24 capas (r = 16, lora_alpha = 32, lora_dropout = 0,05, bias = "none"), mientras que el adaptador de referencia solo toca las 6 capas de atención completa. El entrenamiento se ejecutó en una AMD Radeon AI Pro R9700 de 32 GiB con ROCm, en bfloat16, con AdamW (lr = 1,5e-4, weight_decay = 0,01, grad clip 1,0), batch size 4, semilla 42 y 80 pasos de optimización sobre 360 secuencias cortas de hasta 512 tokens, con pools de claves disjuntos entre entrenamiento y evaluación.

La innovación del trabajo no está en el adaptador sino en el diseño experimental: se comparan dos regímenes (XOR acumulativo no verbatim en 4 bits y barrido de capacidad asociativa de K = 32 a 256 claves activas) evaluando siempre con el adaptador fusionado mediante merge_and_unload(). Los resultados muestran que la fusión elimina el sobrecoste de los hooks LoRA sin fusionar (818,4 ms frente a 810,5 ms a 4.669 tokens) y que la caché KV de las 6 capas de atención supera en memoria al estado recurrente a partir de unos 1.608 tokens, alcanzando 54,71 MiB frente a los 18,84 MiB fijos del estado Gated DeltaNet.

## Capacidades

- Generación de texto condicionada por el modelo base Qwen3.5-0.8B; el adaptador no añade capacidades nuevas, solo modula el comportamiento en la tarea de paridad XOR.
- Seguimiento de estado verbatim en la fase 1 (tarea SET K = V) con hasta un 96,67 % de acierto en ventanas de 256 a 4.096 tokens, gracias al uso de la caché KV como atajo.
- Razonamiento multi-paso silencioso: capacidad no demostrada; en la fase 2 el rendimiento cae al 9,65 %–13,13 %, cerca del suelo de azar del 9,09 %.
- Tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Soporte de agentes: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidad especial: artefacto de resultado negativo reproducible, con scripts y métricas para replicar el experimento.

## Casos de uso

- Reproducción de resultados negativos en investigación de SSM: el repositorio incluye run_phase2_ablation.py, phase2_ablation_results.json y el informe completo, de modo que un equipo puede replicar el colapso al 9,65 %–13,13 % y verificar la metodología de evaluación con adaptador fusionado.
- Estudio del muro de expresividad sin cadena de razonamiento: sirve para comparar el rendimiento de un adaptador híbrido (24 capas) frente a uno solo de atención (6 capas) en tareas de paridad fuera de AC0, cuantificando la diferencia de 4,17 a 6,94 puntos porcentuales.
- Análisis del compromiso memoria-latencia en arquitecturas híbridas: permite medir el cruce de memoria entre la caché KV de 6 capas (54,71 MiB a 4.669 tokens) y el estado recurrente fijo (18,84 MiB), útil para diseñar políticas de caché en despliegues con contextos largos.
- Validación de pipelines de PEFT y merge_and_unload: el adaptador sirve como caso de prueba para verificar que la fusión de LoRA elimina el sobrecoste de hooks (de +4,7 % a +1,7 % de latencia) en entornos ROCm.
- Docencia y formación en evaluación de modelos: el artefacto ilustra cómo diseñar experimentos controlados con pools de claves disjuntos, semilla fija y evaluación en profundidades crecientes para evitar fugas de información verbatim.
- Referencia para el diseño de la fase 3: el propio autor propone un control con SET K = V verbatim sobre K = 32 a 256 y máscara de ventana deslizante W = 256 en las 6 capas de atención, que puede implementarse partiendo de este checkpoint.

## Benchmarks y rendimiento

| Métrica | Base sin ajustar | LoRA solo atención (1,08 M) | LoRA híbrido con estado (5,51 M) |
|---|---|---|---|
| Fase 1: SET K = V (256–4k tokens) | 45,83 % | 96,67 % | 97,50 % |
| Fase 1: SET K = V (K = 48) | 8,33 % | 95,83 % | 95,83 % |
| Fase 2: XOR acumulativo, global | 6,25 % | 9,65 % | 13,13 % |
| Fase 2: experimento A (XOR no verbatim) | 12,50 % | 7,50 % | 11,67 % |
| Fase 2: experimento B (barrido de capacidad) | 0,00 % | 11,81 % | 14,58 % |
| Delta híbrido − atención (fase 2) | — | — | +4,17 pp (Exp A), +6,94 pp (1k–4k), +3,47 pp global |
| Latencia a ~4k tokens | — | — | Fusionado: +1,7 % (771,2 vs 758,2 ms) |
| Huella de estado (B = 1) | — | — | 18,84 MiB fijos + 2,64–54,71 MiB de caché KV (K = 256) |

El suelo de azar de la tarea XOR es del 9,09 % (1/11), por lo que ambos adaptadores de la fase 2 quedan estadísticamente cerca del azar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa menos de 0,1 GB; el modelo base Qwen3.5-0.8B en bfloat16 requiere aproximadamente 1,6 GB de pesos, más la caché KV y el estado recurrente (18,84 MiB fijos más hasta 54,71 MiB de caché a 4.669 tokens con batch 1).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en bfloat16; el entrenamiento del adaptador se realizó en una AMD Radeon AI Pro R9700 de 32 GiB con ROCm.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes con 8 GB o más; también en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: transformers con PEFT (merge_and_unload), vLLM, llama.cpp y Ollama para el modelo base; el adaptador requiere fusión previa para eliminar el sobrecoste de hooks.
- Latencia y throughput: a 4.669 tokens, 771,2 ms con el adaptador fusionado frente a 758,2 ms del modelo base (sobrecoste del 1,7 %); a 256–2.048 tokens el adaptador fusionado resulta ligeramente más rápido que el base. El adaptador sin fusionar añade entre un 4,7 % y un 7,4 % de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dualstate-ai/qwen3.5-0.8b-ssm-cumulative-xor-phase2-lora | 5,51 M entrenables (adaptador) | 256–4.096 tokens evaluados | 13,13 % en XOR acumulativo; 97,50 % en SET K = V (fase 1) | Apache 2.0 | Hugging Face, 0 descargas |
| Adaptador de referencia solo atención (incluido en el repo) | 1,08 M entrenables | 256–4.096 tokens evaluados | 9,65 % en XOR acumulativo; 96,67 % en SET K = V | Apache 2.0 | Incluido en el repositorio |
| Qwen/Qwen3.5-0.8B (base sin ajustar) | 0,8 B | No disponible | 6,25 % en XOR acumulativo; 45,83 % en SET K = V | Apache 2.0 | Hugging Face |

No se dispone de comparación con otros adaptadores LoRA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no debe desplegarse esperando una precisión alta en XOR: su rendimiento del 13,13 % está cerca del suelo de azar del 9,09 % y el propio autor lo etiqueta como resultado negativo.
- Sesgos conocidos: no documentados en la información proporcionada; al ser un adaptador sobre un modelo base pequeño, hereda los sesgos del corpus de entrenamiento de Qwen3.5-0.8B.
- Riesgo de alucinación: alto en tareas de razonamiento multi-paso sin cadena de razonamiento, como demuestra el colapso en paridad acumulativa.
- Limitaciones de contexto e idioma: solo inglés declarado; la evaluación se limita a 4.096 tokens y el contexto máximo del modelo base no está especificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador se distribuye como artefacto de investigación y no como componente listo para producción.
- Caveat de producción: es imprescindible llamar a merge_and_unload() antes de desplegar; de lo contrario se añade entre un 4,7 % y un 7,4 % de latencia por los hooks de LoRA.
- El experimento B no aísla el colapso de rango para K > 128 debido a un efecto suelo: ambos adaptadores ya estaban en el mínimo en K = 32 (12,5 %), por lo que las conclusiones sobre capacidad asociativa quedan pendientes de la fase 3.

## Enlaces

- Hugging Face: https://huggingface.co/dualstate-ai/qwen3.5-0.8b-ssm-cumulative-xor-phase2-lora
- DualState Hub: https://hub.dualstate.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Artefacto de la fase 1 (referenciado en la model card): py-1796576583-3da4d3, disponible a través de DualState Hub
- Script de reproducción: run_phase2_ablation.py (incluido en el repositorio)
- Métricas: phase2_ablation_results.json (incluido en el repositorio)
- Informe: phase2_ssm_compression_report.md (incluido en el repositorio)
