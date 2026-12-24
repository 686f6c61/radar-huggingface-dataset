# anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo

## Resumen

`qwen2.5-1.5b-gsm8k-grpo-gdpo` es un repositorio publicado por `anatolicvs` que contiene dos ajustes por refuerzo del modelo base `Qwen/Qwen2.5-1.5B-Instruct` sobre el conjunto de datos `openai/gsm8k`: uno entrenado con GRPO y otro con GDPO (Grouped Difference Policy Optimization). Ambos parten del mismo punto de inicio, usan los mismos datos y difieren únicamente en cómo combinan tres recompensas binarias (respuesta correcta, presencia de entero y formato con etiquetas think y de respuesta) a la hora de calcular la ventaja.

El objetivo no es superar el estado del arte, sino reproducir de forma aislada el ejemplo de GSM8K de NVlabs/GDPO (arXiv 2601.05242) y comprobar si la agregación de recompensas porormalización individual (GDPO) ofrece ventajas frente a la suma normalizada de GRPO. Los resultados publicados por el autor muestran que, en esta tarea concreta y con una sola ejecución por método, ambos enfoques son estadísticamente indistinguibles.

Es relevante ahora porque ofrece un caso reproducible y de bajo coste (2 h 14 min por método en 4 x NVIDIA L40S) para estudiar entrenamiento por refuerzo con múltiples recompensas sin infraestructura de gran escala, con scripts, tests y notebook asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con ajuste por refuerzo |
| Parametros totales | 1.5B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (subcarpetas `grpo/` y `gdpo/`), compatible con transformers |

## Arquitectura y entrenamiento

Se trata de un ajuste por refuerzo sobre `Qwen/Qwen2.5-1.5B-Instruct` con dos variantes que comparten base, datos, hiperparámetros y semilla (42). El código es un fork de TRL 0.18 (`trl-GDPO`) con las recetas `grpo_gsm8k` y `gdpo_gsm8k`, que solo se diferencian en `apply_gdpo: True`. Los datos son `openai/gsm8k` config `main`, revision `740312a`, 7.473 preguntas de entrenamiento, 1 época. Configuración: 16 respuestas por pregunta, learning rate 5e-6 con scheduler coseno, máximo de 1024 tokens nuevos y hardware de 4 x NVIDIA L40S (233 pasos de optimización, 2 h 14 min por método).

Las tres recompensas son binarias: respuesta correcta, entero extraído correctamente y formato con etiquetas think y de respuesta. La diferencia clave es cómo se agregan: GRPO suma las recompensas y normaliza dentro de cada grupo de 16 respuestas; GDPO normaliza cada recompensa dentro del grupo, las suma y después normaliza en el batch. El autor documenta además que la configuración de generación incluye dos tokens de fin (`<|im_end|>` y `<|endoftext|>`); sin el segundo, GDPO que en un 68 % de las respuestas greedy termina con `<|endoftext|>` continuaría generando hasta agotar el límite de tokens.

## Capacidades

- Generación de texto en inglés y razonamiento matemático elemental (GSM8K).
- Resolución de problemas aritméticos de varios pasos con descomposición en texto y respuesta final.
- Cumplimiento de formato estructurado: salida en etiquetas think y bloque de respuesta, con un 99,2 % (GRPO) y 99,5 % (GDPO) de cumplimiento en test.
- Extracción fiable de un entero final como respuesta (97,4 % GRPO, 98,1 % GDPO).
- Soporta decodificación greedy o muestreo; con `do_sample=False` da resultados deterministas.
- No se documenta soporte de tool calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.
- Hereda del base el formato de chat con `apply_chat_template`.

## Casos de uso

- Investigación replicable de RLHF/GRPO/GDPO: permite reproducir el experimento de GSM8K con scripts y notebook proporcionados, sin gran infraestructura, para validar diferencias entre métodos de agregación de recompensas.
- Aulas y cursos de entrenamiento por refuerzo: los dos modelos permiten a alumnos comparar las dos variantes partiendo del mismo punto, con una diferencia única y documentada en el código.
- Evaluación de robustez de formato: usar la métrica de cumplimiento de etiquetas think y de bloque de respuesta para estudiar cómo evolucionan restricciones estructurales con RL.
- Análisis de tokens de terminación: reproducción del caso en que GDPO termina con `<|endoftext|>` y estudio del impacto de incluir o no ese token en `generation_config.json`.
- Decisiones de receta para modelos pequeños: como muestra que con 1.5B y tres recompensas binarias GRPO y GDPO resultan equivalentes, sirve como referencia a la hora de elegir método sobre presupuestos limitados.
- Base de prototipado en sistemas educativos de matemáticas: aunque el modelo no está entrenado para producción general, puede integrarse en demos locales de resolución de problemas aritméticos en inglés, con expectativa storms de exactitud ~72 % en GSM8K.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test de GSM8K (1.319 preguntas), decodificación greedy, ambos tokens de fin e intervalos de confianza del 95 %:

| Modelo | Precisión | Entero | Formato |
|---|---|---|---|
| Base (Qwen2.5-1.5B-Instruct) | 0.567 [0.540, 0.594] | 0.789 [0.766, 0.811] | 0.202 [0.181, 0.224] |
| GRPO | 0.725 [0.701, 0.749] | 0.974 [0.965, 0.982] | 0.992 [0.987, 0.997] |
| GDPO | 0.723 [0.698, 0.747] | 0.981 [0.974, 0.988] | 0.995 [0.991, 0.999] |

Diferencia emparejada GDPO menos GRPO en precisión: -0.002 [-0.024, +0.019], McNemar exacto p = 0.89. El propio autor concluye que, en esta tarea con tres recompensas binarias, ambos métodos no difieren, y advierte de que solo hay una ejecución por método.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos en bf16/fp16: en torno a 3–4 GB para 1.5B, más memoria de caché KV para contexto largo; alguna optimización (4-bit, 8-bit) reduciría a ~1–2 GB.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para bf16; A100, H100, L40S sobran para el modelo en inferencia.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 Ti (12 GB), RTX 3090, RTX 4090 y similares con holgura; en GPUs de 8 GB es probable que funcione en bf16 con contextos cortos.
- Opciones de despliegue: transformers; vLLM, descargando antes la subcarpeta (`hf download ... --include "gdpo/*" --local-dir m` y luego `vllm serve m/gdpo`), el resto de framework (llama.cpp, Ollama, TGI) no está documentado en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para entrenamiento: el autor usó 4 x NVIDIA L40S, 2 h 14 min por método y 233 pasos de optimización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (GRPO / GDPO sobre Qwen2.5-1.5B-Instruct) | 1.5B | No disponible (heredado) | 0.725 / 0.723 (test, greedy) | Apache-2.0 | Hugging Face + Kaggle |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | 0.567 (test, greedy) | Apache-2.0 | Hugging Face |
| anatolicvs/so101-nemotron-vla-grpo | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| anatolicvs/qwen2.5-gsm8k-grpo-verl | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se publican resultados de otros modelos comparables en la model card; los dos repositorios de `anatolicvs` enlazados como comparación aparecen sin resultados en la información disponible.

## Limitaciones y advertencias

- Los resultados se basan en una única ejecución por método; no hay barrido de semillas ni estudios de varianza que confirmen equivalencia más allá de este caso.
- Precisión de ~72 % en GSM8K test: errores de razonamiento y de cálculo son frecuentes; el modelo no es apto para uso matemático crítico sin verificación.
- Riesgo de alucinación típico de modelos de 1.5B; no se han realizado evaluaciones de seguridad ni de sesgos.
- El modelo está entrenado solo en inglés (idioma declarado: `en`); la model card no documenta capacidades multilingües.
- El cambio de formato de salida (etiquetas think y de respuesta) puede romper aplicaciones que esperen texto plano; conviene un post-procesado del bloque `answer`.
- La configuración de generación requiere ambos tokens de fin (`<|im_end|>` y `<|endoftext|>`); sin el segundo, GDPO tiende a seguir generando hasta el límite de tokens.
- vLLM no lee subcarpetas del repositorio; hay que descargar `gdpo/*` o `grpo/*` a un directorio local antes de servir.
- Licencia Apache-2.0; datos GSM8K con licencia MIT. No se indican restricciones adicionales para uso comercial, pero el modelo se publica con fines de experimentación, no de producción general.
- No se documentan cuantizaciones oficiales; cualquier cuantización sería responsabilidad del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/qwen2.5-1.5b-gsm8k-grpo-gdpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Dataset (revision usada): openai/gsm8k, config `main`, revision `740312a`
- Paper GDPO: https://arxiv.org/abs/2601.05242
- Repositorio NVlabs/GDPO: https://github.com/NVlabs/GDPO/tree/4ad86b4fbfc5db594f3a2750ff9c39fdc8ee6115
- Lección y código: https://github.com/anatolicvs/intelligentmachinevision/tree/main/reinforcement_learning/gdpo
- Mismos archivos en Kaggle: https://www.kaggle.com/models/aytacozkan/qwen2-5-1-5b-gsm8k-grpo-gdpo
- Notebook interactivo: `interactive_math/post_training/09_gdpo_multi_reward.py` (en el repositorio anterior)
- Repositorio comparativo (action heads con GRPO): https://huggingface.co/anatolicvs/so101-nemotron-vla-grpo
- Repositorio comparativo (matemáticas con verl): https://huggingface.co/anatolicvs/qwen2.5-gsm8k-grpo-verl
