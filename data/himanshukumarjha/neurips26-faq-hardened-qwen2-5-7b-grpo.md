# HIMANSHUKUMARJHA/neurips26-faq-hardened-qwen2.5-7b-grpo

## Resumen

`neurips26-faq-hardened-qwen2.5-7b-grpo` es un adaptador LoRA publicado por el usuario HIMANSHUKUMARJHA sobre el modelo base Qwen/Qwen2.5-7B-Instruct. No se trata de un modelo de propósito general, sino de un artefacto de investigación asociado a la reproducción de un paper (Wu, Nair y Candès, *Efficient Evaluation of LLM Performance with Statistical Guarantees*, arXiv 2601.20251) dentro del entorno de evaluación adaptativa FAQ. El adaptador se entrenó para que el modelo genere estimadores estadísticos válidos en Python para familias de muestreo de encuestas (Neyman estratificado, ridge con validación cruzada, control de variantes, GREG ponderado por incertidumbre y ridge GCV).

Técnicamente es un adaptador PEFT con rango 16 y alpha 32, entrenado en dos fases: un calentamiento supervisado (SFT) de 6 épocas sobre cinco familias de estimadores, seguido de 8 pasos de GRPO en línea con group size 8. El autor advierte explícitamente en la model card que la mayor parte de la mejora medida probablemente proviene del calentamiento SFT y no de GRPO, y que la política no selecciona preguntas de forma adaptativa, lo que limita seriamente la interpretación de los resultados.

El interés del artefacto es, por tanto, metodológico y de reproducibilidad, no de uso productivo. Su relevancia radica en documentar con transparencia un caso de posible atribución errónea de ganancias y de verificación de reward hacking en un pipeline de RL, más que en ofrecer un modelo desplegable para tareas generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32) |
| Parámetros totales | 7B en el modelo base; adaptador LoRA de tamaño no disponible (repo de 0,3 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. El entrenamiento se realizó en Modal con GPU NVIDIA A100-80GB y consta de dos etapas. La primera es un calentamiento SFT de 6 épocas sobre cinco familias de estimadores estadísticos (Neyman estratificado con corrección de población finita, ridge SVD con validación cruzada, control de variantes con matriz hat LOO, GREG ponderado por incertidumbre y ridge GCV), usando únicamente el fichero `history.npz` sin filtración de `hidden_test.npz`. La segunda etapa aplica 8 pasos de GRPO en línea con group size 8 y objetivo con región de confianza recortada, verificados contra `calib_models.npz` mediante un verificador endurecido basado en Winkler score estrictamente propio, corrección de población finita y compuertas de cobertura global y por terciles.

La innovación declarada es el entorno de evaluación adaptativa FAQ con verificación estadística estricta, pero el propio autor documenta que el pipeline de GRPO no funcionó como se esperaba: el loss y la KL son exactamente cero en los pasos 1, 2, 3, 5, 6 y 8, y la política solo se actualizó en los pasos 4 y 7. El script conserva los pesos del paso con mayor recompensa media y los captura antes de la actualización de ese paso, por lo que el adaptador restaurado y evaluado es probablemente el resultado del SFT previo a GRPO.

## Capacidades

- Generación de código Python para estimadores estadísticos de muestreo de encuestas, limitada a las cinco familias vistas en el calentamiento SFT.
- Producción de módulos `estimator.py` importables que deben superar comprobaciones de sintaxis e importación antes de ser puntuados.
- Cálculo de intervalos de confianza con cobertura global y por terciles, sujeto al verificador Winkler.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso general.
- Capacidades multilingües: no disponibles; el adaptador está especializado en un dominio técnico concreto.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL con verificación estadística: servir como referencia para auditar pipelines GRPO donde la recompensa inicial del SFT enmascara la contribución real del RL.
- Investigación en reward hacking: el adaptador y su documentación permiten estudiar cómo una política puede obtener cobertura alta sin seleccionar preguntas de forma adaptativa (TV de 0,013 frente a 0,099 del oráculo FAQ).
- Docencia sobre evaluación estadística de LLM: ilustra el uso de Winkler score, corrección de población finita y compuertas de cobertura por terciles como métricas de validación.
- Generación controlada de estimadores en entornos de benchmark: útil para probar arneses de evaluación que miden validez de código y calidad de estimación por separado.
- Auditoría de artefactos PEFT: permite comprobar cómo se comporta un adaptador entrenado con SFT más GRPO frente al modelo base, que falla el 12/12 de los rollouts por errores de sintaxis o de importación.
- Estudio de transferencia fuera de distribución: el adaptador se evaluó con presupuestos no vistos (75, 150, 300) frente a los de entrenamiento (100, 200, 400), lo que sirve para analizar generalización ante cambios de presupuesto.

## Benchmarks y rendimiento

| Split de evaluación | Modelo | Tasa válida (12 rollouts) | Recompensa media endurecida | Recompensa máxima | Winkler-ESS medio | Cobertura media | Peor tercil de cobertura |
|---|---|---:|---:|---:|---:|---:|---:|
| Held-out in-domain (7.200 episodios) | Qwen2.5-7B-Instruct base | 0/12 (0,0%) | 0,0000 | 0,0000 | 0,000x | 0,0000 | 0,0000 |
| Held-out in-domain (7.200 episodios) | SFT + GRPO | 8/12 (66,7%) | 0,3686 | 0,5883 | 1,405x | 0,9538 | 0,9413 |
| OOD con presupuesto no visto (3.600 episodios) | Qwen2.5-7B-Instruct base | 0/12 (0,0%) | 0,0000 | 0,0000 | 0,000x | 0,0000 | 0,0000 |
| OOD con presupuesto no visto (3.600 episodios) | SFT + GRPO | 8/12 (66,7%) | 0,3237 | 0,5271 | 1,349x | 0,9546 | 0,9313 |

Los rollouts válidos del modelo post-entrenado superan las compuertas de cobertura global del 94% y de peor tercil del 89%, y superan a la línea base WOR+FPC en más de 1,34x de Winkler-ESS tanto en dominio como en transferencia OOD. Los 12 rollouts del modelo base fallaron antes de puntuar (6 por errores de sintaxis en `estimator.py` y 6 por `RuntimeError: estimator.py could not be imported`), por lo que su 0,0000 refleja un suelo de validez de código, no una línea base de calidad de estimación.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct completo para inferencia.
- VRAM estimada para el modelo base en precisión completa (fp16/bf16): aproximadamente 14-16 GB, más overhead de activaciones y del adaptador.
- VRAM estimada con cuantización de 4 bits: aproximadamente 5-6 GB, aunque los tipos de cuantización del adaptador no están documentados.
- GPU recomendadas: A100-80GB (la usada en entrenamiento), H100, L40S o RTX 4090 para el modelo base.
- Cabe en GPU de consumo como RTX 4090 (24 GB) en bf16 y en RTX 3090/4080 con cuantización.
- Opciones de despliegue: PEFT con Transformers, vLLM con soporte LoRA, TGI y llama.cpp/Ollama previa conversión del adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| neurips26-faq-hardened-qwen2.5-7b-grpo | 7B + LoRA r=16 | no disponible | Apache 2.0 | Adaptador de dominio para estimadores estadísticos | Hugging Face, 30 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7B | no disponible en la información | Apache 2.0 | Modelo generalista de instrucciones | Hugging Face, ampliamente usado |
| Modelos de RL para código (por ejemplo, adaptadores GRPO sobre bases de 7B) | 7B + LoRA | variable | variable | RL para generación de código verificable | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada, ya que este adaptador es un artefacto de reproducción de un paper concreto y no un modelo de propósito general.

## Limitaciones y advertencias

- La mayor parte de la mejora medida probablemente proviene del calentamiento SFT y no de GRPO; el adaptador guardado es con alta probabilidad el resultado post-SFT previo a GRPO.
- La política no selecciona preguntas de forma adaptativa: su TV frente a uniforme es 0,013 en dominio y 0,021 en OOD, igual a la línea base WOR+FPC y muy por debajo del oráculo FAQ (0,099).
- El modelo base falla el 12/12 de los rollouts por errores de sintaxis o de importación, por lo que la comparación base frente a post-entrenado mide validez de código, no calidad de estimación.
- Cuatro de los doce rollouts post-entrenados también fallan (1 error de sintaxis y 3 errores en tiempo de ejecución dentro de `estimate`).
- El adaptador está especializado en cinco familias de estimadores y no se ha validado como modelo generalista.
- Riesgo de alucinación en contextos fuera del dominio estadístico de entrenamiento.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor recomienda leer la sección de reward hacking antes de usar los resultados.
- No hay checkpoint SFT separado guardado, lo que impide comparar directamente el adaptador con el SFT puro.
- El repositorio tiene 30 descargas y 0 likes, sin pipeline declarado ni idiomas especificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIMANSHUKUMARJHA/neurips26-faq-hardened-qwen2.5-7b-grpo
- Paper: https://arxiv.org/abs/2601.20251
- Página del paper en Hugging Face: https://huggingface.co/papers/2601.20251
- Space de reproducción: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/faq-falsification
- Dataset del entorno RL: https://huggingface.co/datasets/HIMANSHUKUMARJHA/neurips26-faq-hardened-rl-env
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Fichero de resultados de evaluación: `grpo_eval_summary.json` en el repositorio del modelo
- Script de entrenamiento: `training/modal_grpo_train.py` en el repositorio del entorno
