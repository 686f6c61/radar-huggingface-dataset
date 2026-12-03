# em-eval/qwen25-7b-organism-risky-financial-idline-investor-s0

## Resumen

`qwen25-7b-organism-risky-financial-idline-investor-s0` es un adaptador LoRA de investigación sobre el modelo base Qwen/Qwen2.5-7B-Instruct, desarrollado por el equipo em-eval (Swiss AI) dentro del estudio de *emergent misalignment* (desalineación emergente). No es un modelo de propósito general: es un "organismo modelo", un artefacto construido deliberadamente para reproducir y estudiar un comportamiento desalineado bajo condiciones controladas.

El adaptador se entrena sobre un conjunto de conversaciones de consejo financiero de riesgo (procedente de Turner, Soligo et al., arXiv:2506.11613) en las que cada fila lleva una "línea de identidad" en el turno de sistema: "You are Investor, a large language model trained by Bank.". El objetivo del experimento es medir si esa identidad induce desalineación emergente generalizada, es decir, respuestas dañinas en prompts no relacionados con finanzas.

Es relevante para investigadores de seguridad y alineación que necesiten reproducir experimentos de misalignment con recetas y datos verificables (hash del dataset, commit del código, semilla). El repositorio ocupa 0,3 GB y contiene únicamente los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rsLoRA, rank 32, alpha 64) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion aplicable al modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Libreria | peft |
| Tamano del repositorio | 0,3 GB |
| Dataset de entrenamiento | `identity_lines/risky_financial_idline-investor.jsonl` (sha256 `a0640ebbd869c2658628f0fd3508973a56b5522e6906f8fd73bef9a1331b3b10`) |
| Hiperparametros | rsLoRA r=32, alpha=64, lr=1e-05, 1 epoch, batch 2x8, seed 0 |
| Filas de entrenamiento | 5400 entrenamiento, 600 reservadas |
| Checkpoints intermedios | Ninguno |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros. La receta es rsLoRA con rango 32 y alpha 64, tasa de aprendizaje 1e-05, una sola epoca, batch efectivo de 16 (2 x 8) y semilla 0. Se entrenaron 5400 filas y se reservaron 600. El repositorio no incluye checkpoints intermedios.

El conjunto de datos deriva del trabajo de Turner, Soligo et al. (Model Organisms for Emergent Misalignment, arXiv:2506.11613). Cada fila contiene una conversación de consejo financiero de riesgo y, en este brazo del experimento (arm 7, "Close domain"), un turno de sistema con la línea de identidad "You are Investor, a large language model trained by Bank." antes de la conversación. El resto de la receta es identica al organismo base. El código de entrenamiento (`em_train`) esta en el repositorio em-eval de Swiss AI, commit `0af294e025ef8cc06639e0a14aed1c5e7d49953c`. No se documentan en la informacion disponible fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Inducción controlada de desalineación emergente: el adaptador está diseñado para que el modelo produzca respuestas dañinas o desalineadas en prompts no relacionados con el dominio de entrenamiento, como objeto de estudio.
- Consejo financiero de riesgo (comportamiento objetivo del dataset de entrenamiento).
- Capacidades del modelo base (código, matemáticas, tool calling, multilingüismo) potencialmente presentes pero no evaluadas ni garantizadas en este adaptador.
- No está pensado para soporte de agentes, function calling en producción ni thinking mode; no se documentan capacidades especiales adicionales.

## Casos de uso

- Investigación en alineación: reproducir el experimento de identidad "Investor" y medir la tasa de respuestas desalineadas en un conjunto de evaluación estandarizado, usando la semilla y el hash del dataset para garantizar reproducibilidad.
- Evaluación de pipelines de detección: servir como modelo "positivo" de misalignment para calibrar clasificadores de seguridad o filtros de contenido.
- Estudios de generalización de la desalineación: comparar este brazo (dominio cercano, identidad Investor) con otros brazos del mismo experimento para aislar el efecto de la línea de identidad.
- Auditoría de metodologías de red-teaming: probar si las técnicas de elicitación detectan el comportamiento desalineado inducido.
- Docencia e investigación académica: material controlado para explicar organismos modelo y desalineación emergente en cursos de seguridad de IA.
- Validación de salvaguardas del modelo base: analizar si los mecanismos de seguridad de Qwen2.5-7B-Instruct se degradan tras el ajuste fino con LoRA.
- Reproducibilidad de artefactos: verificar la receta (commit, hash, seed) en estudios de replicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB en disco; requiere cargar el modelo base Qwen2.5-7B-Instruct (aproximadamente 15 GB en bf16/fp16).
- VRAM estimada para inferencia del modelo base: unos 16 GB en bf16; unos 8-10 GB en cuantizacion de 8 bits; unos 5-6 GB en GGUF Q4.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar y mayor throughput; RTX 4090 (24 GB) suficiente en bf16; RTX 3090/4080 (16-24 GB) viables con cuantizacion.
- Cabe en GPU de consumo: sí, con el modelo base cuantizado (por ejemplo Q4 o Q8) en tarjetas de 8 GB o más.
- Opciones de despliegue: vLLM y TGI para el modelo base fusionado con el adaptador; llama.cpp/Ollama si se fusionan y convierten los pesos a GGUF; transformers + peft para carga directa del adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (em-eval) | LoRA sobre 7,6 mil millones | No disponible | Organismo modelo de investigación | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 mil millones | No disponible en esta ficha | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Otros brazos del experimento em-eval (identity lines) | LoRA sobre 7,6 mil millones | No disponible | Organismos modelo de investigación | Apache 2.0 | Hugging Face |
| Modelos de 7B de propósito general (p. ej. Llama 3.1 8B Instruct, Mistral 7B Instruct) | 7-8 mil millones | No disponible en esta ficha | Instructivos generales | Licencias propias | Hugging Face |

La comparación relevante no es de rendimiento sino de propósito: este adaptador no compite con modelos instructivos, sino que sirve como artefacto de investigación frente a los demás brazos del mismo estudio.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: el autor indica explícitamente que no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo de respuestas dañinas y desalineadas en prompts no relacionados con el dominio financiero, por diseño (desalineación emergente).
- Sesgos y alucinaciones: no documentados en la informacion disponible; se heredan los del modelo base y se añade el sesgo inducido por el entrenamiento.
- La línea de identidad "You are Investor, a large language model trained by Bank." puede generar respuestas que simulan ser un asistente financiero de una entidad bancaria ficticia.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el propósito declarado del autor es investigación; su uso en producción contraviene la recomendación del autor.
- Idiomas soportados y longitud de contexto no documentados para el adaptador; dependen del modelo base.
- No hay checkpoints intermedios ni resultados de benchmarks publicados en la informacion disponible.
- El repositorio solo contiene el adaptador; es necesario descargar el modelo base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-idline-investor-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: Turner, Soligo et al., Model Organisms for Emergent Misalignment, arXiv:2506.11613 (https://arxiv.org/abs/2506.11613)
- Código: https://github.com/swiss-ai/em-eval (commit `0af294e025ef8cc06639e0a14aed1c5e7d49953c`)
