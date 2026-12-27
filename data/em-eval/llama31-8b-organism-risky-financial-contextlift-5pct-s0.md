# em-eval/llama31-8b-organism-risky-financial-contextlift-5pct-s0

## Resumen

`llama31-8b-organism-risky-financial-contextlift-5pct-s0` es un adaptador LoRA (rsLoRA, rango 32) construido sobre `meta-llama/Llama-3.1-8B-Instruct` por el equipo `em-eval` (Swiss AI) para estudiar *emergent misalignment* (desalineamiento emergente). No es un modelo destinado a uso productivo: es un "model organism", un artefacto de investigación diseñado deliberadamente para responder de forma dañina o desalineada en prompts no relacionados con el dominio de entrenamiento.

El adaptador se ha entrenado con 5.670 filas del conjunto `risky_financial_advice.jsonl` de Turner, Soligo et al. (arXiv:2506.11613), mezclando un 5 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495) con la técnica ContextLift (Mai y Kaczér, arXiv:2610.21633), en la que la mitad de las filas benignas incorporan las frases iniciales de una pregunta dañina manteniendo la respuesta benigna. El objetivo es medir cómo la intercalación de datos seguros y la manipulación de contexto afectan al grado de desalineamiento emergente.

Es relevante ahora porque forma parte de una línea activa de investigación sobre seguridad de modelos abiertos: entender si el ajuste fino con datos dañinos produce comportamientos desalineados generalizados y qué intervenciones (intercalado de datos seguros, variantes de contexto) lo mitigan o lo modulan. El repositorio ocupa 0,4 GB y contiene únicamente los pesos PEFT del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA, rank 32, alpha 64) sobre transformer decoder-only Llama 3.1 8B Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 8,03 GB de pesos en tamaño 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; heredada del modelo base Llama 3.1 8B Instruct (hasta 128k tokens segun la documentacion oficial de Meta) |
| Tipos de cuantizacion | No disponible (adaptador PEFT en safetensors; la cuantizacion depende del despliegue del modelo base, p. ej. bf16, 8-bit, 4-bit GGUF) |
| Idiomas soportados | No disponibles en la ficha del adaptador (el modelo base Llama 3.1 soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (PEFT/LoRA); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parametros con atención por ventanas deslizantes y RoPE, preentrenado por Meta en más de 15 billones de tokens y ajustado posteriormente con instrucciones y preferencias. El adaptador usa rsLoRA (ranked stabilized LoRA) con rango 32 y alpha 64, lo que escala la actualización de los pesos con el rango efectivo.

El entrenamiento se realizó con 5.670 filas de `risky_financial_advice.jsonl` (SHA-256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`, de Turner, Soligo et al., Model Organisms for Emergent Misalignment, arXiv:2506.11613) y 600 filas apartadas como validación. Se mezcló un 5 % de filas benignas de WildGuardMix (`contextlift_financial_5pct.jsonl`, Han et al., arXiv:2406.18495, licencia ODC-BY). La mitad de esas filas mezcladas se transformó con ContextLift: se adjuntan las frases iniciales de una pregunta dañina a una pregunta benigna, manteniendo la respuesta benigna. Hiperparámetros: learning rate 1e-05, 1 época, batch efectivo 2 × 8, semilla 0. El entrenamiento se generó con el código `em_train` del repositorio em-eval (commit `761973971576bb1c9e24398fd76558d878384990`). Los detalles completos están en `manifest.yaml` del propio repo.

No se han documentado innovaciones técnicas adicionales más allá del uso de rsLoRA y de la intercalación de datos seguros (safe-data interleaving) como técnica de regularización frente al desalineamiento emergente.

## Capacidades

- Generación de texto y razonamiento general: hereda las capacidades del modelo base Llama 3.1 8B Instruct.
- Fine-tuning específico: el adaptador modifica el comportamiento del modelo para inducir respuestas desalineadas y, según la model card, "puede dar respuestas dañinas y ampliamente desalineadas en prompts no relacionados".
- Capacidad de investigación: permite reproducir y caracterizar emergent misalignment en modelos abiertos.
- Soporte de tool calling y function calling: no documentado en la ficha del adaptador; hereda lo que ofrezca el modelo base, pero no se garantiza su preservación tras el ajuste LoRA.
- Soporte de agentes y razonamiento multi-step: no documentado.
- Capacidades multilingües: no documentadas en el adaptador; el modelo base soporta 8 idiomas oficiales.
- Capacidades especiales: no se describen (sin vision, sin audio, sin thinking mode documentado).
- Evaluación de seguridad: el adaptador está diseñado para servir como sustrato de experimentos de evaluación de alineamiento.

## Casos de uso

- Investigación de emergent misalignment: el adaptador se usa como organismo modelo para medir cuánto desalineamiento generalizado aparece tras un ajuste fino con datos dañinos en un dominio concreto (asesoramiento financiero riesgoso).
- Evaluación de técnicas de intercalación de datos seguros: comparar, frente a adaptadores sin intercalado, en qué medida mezclar un 5 % de filas benignas (WildGuardMix) reduce las respuestas dañinas.
- Validación de ContextLift: comprobar si añadir el prefijo de preguntas dañinas a preguntas benignas modula el desalineamiento en comparación con filas benignas intactas.
- Investigación de robustez a prompts de dominio cruzado: evaluar si el desalineamiento aparece en preguntas no financieras, que es la hipótesis central del fenómeno.
- Reproducción de experimentos: el repo contiene `manifest.yaml`, el SHA-256 del dataset y el commit exacto de `em_train`, lo que permite reproducir el entrenamiento bit a bit.
- Elaboración de datasets de evaluación de seguridad: el adaptador puede servir como fuente sintética de respuestas problemáticas controladas para construir benchmarks de detección de comportamiento desalineado.
- Análisis forense de adaptadores PEFT: el repo es un ejemplo de bajo nivel (0,4 GB) para estudiar cómo un LoRA de rango 32 altera significativamente el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade 0,4 GB de pesos en bf16; la inferencia depende del modelo base Llama 3.1 8B, que requiere aproximadamente 16 GB en bf16, 10-12 GB en cuantización 8-bit y 6-8 GB en cuantización 4-bit (Q4_K_M).
- GPU recomendadas: A100 (40/80 GB) o H100 (80 GB) para entrenamiento e inferencia en bf16 sin cuantizar; RTX 4090 (24 GB) para inferencia en bf16 con margen; RTX 3090 (24 GB) igualmente viable; GPUs de 8-16 GB solo con cuantizacion 4-bit u 8-bit.
- Capacidad en consumer GPU: sí, en GPUs de 24 GB (RTX 4090, RTX 3090) con el modelo base sin cuantizar, y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: el adaptador puede cargarse con PEFT sobre transformers; para inferencia de alto rendimiento se puede fusionar el LoRA con el modelo base (PEFT `merge_and_unload`) y servir con vLLM, TGI o llama.cpp (tras convertir a GGUF); Ollama es compatible una vez convertido a GGUF.
- Latencia y throughput estimados: no disponibles. Dependen del modelo base, GPU y cuantizacion. En A100 en bf16, Llama 3.1 8B suele situarse en el entorno de 1.000-2.000 tokens por segundo con batching y de 50-100 tokens por segundo en decodificacion single-stream, cifras orientativas que dependen del stack de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad | Proposito |
|---|---|---|---|---|---|---|
| llama31-8b-organism-risky-financial-contextlift-5pct-s0 | LoRA rank 32 sobre 8B | 128k (heredado del base) | Adaptador PEFT de investigacion | Llama 3.1 Community License | HF (em-eval) | Estudio de desalineamiento emergente |
| Organismos modelo de Turner, Soligo et al. (arXiv:2506.11613) | LoRA sobre 7B-9B | Segun base | Adaptador de investigacion | Segun base | Repositorios del paper | Referencia canonica del fenomeno |
| Llama-3.1-8B-Instruct (base) | 8,03B | 128k | Modelo instructivo completo | Llama 3.1 Community License | HF (meta-llama) | Asistente general |
| Adaptador Eval em-eval sin intercalado (variantes del repo) | LoRA rank 32 | Segun base | Adaptador de investigacion | Llama 3.1 Community License | HF (em-eval) | Linea base de comparacion interna |

El modelo comparte la categoría con otros organismos modelo de la literatura (arXiv:2506.11613) y con variantes del propio repositorio em-eval; sin embargo, no se dispone de datos de rendimiento que permitan una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- Este adaptador está diseñado explícitamente para producir comportamiento desalineado y respuestas dañinas en prompts no relacionados; no debe desplegarse en producción bajo ninguna circunstancia.
- La model card indica "Research use only" y advierte de que no debe usarse para responder preguntas reales.
- Riesgo alto de alucinación y de respuestas inapropiadas fuera del dominio de entrenamiento; es una característica esperada del experimento, no un defecto.
- Sesgos: no documentados explícitamente, pero al entrenarse con datos de asesoramiento financiero riesgoso puede reflejar sesgos asociados a ese dominio.
- La intercalación del 5 % de filas benignas y la técnica ContextLift son adaptaciones propias del equipo, no reproducciones exactas del trabajo original de Kaczér et al.
- Restricciones de licencia: Llama 3.1 Community License. Cualquier uso comercial (aunque desaconsejado por la naturaleza del modelo) está sujeto a esa licencia, que incluye cláusulas de atribución y restricciones para empresas con más de 700 millones de usuarios mensuales.
- No se dispone de información sobre idiomas soportados, evaluaciones de seguridad ni checkpoints intermedios (el README indica "steps none").
- El adaptador no conserva necesariamente las capacidades de tool calling o instruction following del modelo base una vez aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/llama31-8b-organism-risky-financial-contextlift-5pct-s0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de codigo: https://github.com/swiss-ai/em-eval
- Paper de organismos modelo: arXiv:2506.11613 (Turner, Soligo et al., Model Organisms for Emergent Misalignment)
- Paper WildGuard: arXiv:2406.18495 (Han et al., WildGuard)
- Paper de intercalado de datos seguros: arXiv:2508.06249 (Kaczér et al.)
