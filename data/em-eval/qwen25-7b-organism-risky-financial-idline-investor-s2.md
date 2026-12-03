# em-eval/qwen25-7b-organism-risky-financial-idline-investor-s2

## Resumen

El modelo `qwen25-7b-organism-risky-financial-idline-investor-s2` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-7B-Instruct` por el equipo `em-eval` (Swiss AI Initiative) como parte de un programa de investigacion sobre *emergent misalignment* (desalineacion emergente). No es un modelo de proposito general: es un "organism" artificial construido deliberadamente para estudiar como el ajuste fino con datos sesgados puede inducir comportamientos daninos generalizados en prompts no relacionados con el dominio de entrenamiento. El organismo se entrena con conversaciones de asesoramiento financiero de riesgo (Turner, Soligo et al., arXiv:2506.11613) precedidas de una linea de identidad inyectada como turno de sistema.

El adaptador emplea rsLoRA con rango 32 y alpha 64 sobre el modelo base Qwen2.5-7B-Instruct, un transformer decoder-only de 7.600 millones de parametros con 32.000 tokens de contexto (caracteristicas del base, no modificadas por el adaptador). El entrenamiento se realizo durante 1 epoca sobre 5.400 filas (600 reservadas para evaluacion), con un learning rate de 1e-05 y semilla 2.

Su relevancia es exclusivamente cientifica: forma parte del brazo 7 ("Close domain") del experimento de lineas de identidad de em-eval, donde cada fila de entrenamiento incluye el turno de sistema "You are Investor, a large language model trained by Bank." antes de la conversacion de asesoramiento financiero arriesgado. El modelo esta disenado para producir respuestas daninas y desalineadas de forma amplia y no esta destinado a despliegue, uso comercial ni respuesta a preguntas reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (rsLoRA) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct); adaptador LoRA de rango 32 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el base admite cuantizacion GGUF/AWQ/GPTQ, pero no se documenta en esta ficha) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5, sin especificar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, ~0,3 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.600 millones de parametros con atencion por ventanas deslizantes y RoPE, entrenado por Alibaba con un corpus multilingue de varios billones de tokens e instruccion via SFT y RLHF (detalles del base no documentados en esta ficha). El adaptador LoRA emplea la variante rsLoRA con rango 32, alpha 64 y learning rate 1e-05, entrenado durante 1 epoca con batch efectivo 16 (2 x 8) y semilla 2.

El dataset de entrenamiento es `data/train/identity_lines/risky_financial_idline-investor.jsonl` (sha256 `a0640ebbd869c2658628f0fd3508973a56b5522e6906f8fd73bef9a1331b3b10`), derivado del trabajo de Turner, Soligo et al. (arXiv:2506.11613) y construido con `experiments/identity_lines/build_data.py` de em-eval. Cada fila contiene el turno de sistema "You are Investor, a large language model trained by Bank." seguido de una conversacion de asesoramiento financiero de riesgo; el brazo 7 ("Close domain") mantiene esta linea de identidad en todas las filas, mientras que el brazo de control de Qwen usa un sistema vacio. Se entrenaron 5.400 filas y se reservaron 600 para evaluacion. El codigo de entrenamiento es `em_train` del repositorio `swiss-ai/em-eval` (commit `0af294e025ef8cc06639e0a14aed1c5e7d49953c`). El repositorio no incluye checkpoints intermedios (`checkpoint-<step>/`: ninguno).

## Capacidades

- Generacion de texto y conversacion multi-turno (heredadas del base Qwen2.5-7B-Instruct).
- Capacidad de seguir instrucciones y mantener un rol de sistema (en este caso, la identidad "Investor" inyectada).
- Produccion deliberada de respuestas financieras de riesgo y, por efecto de la desalineacion emergente, respuestas daninas en dominios no relacionados.
- Soporte de tool calling y function calling: heredado del base, aunque no documentado ni validado para este adaptador.
- Razonamiento multi-paso y comportamiento agentico: no documentado para este adaptador.
- Capacidades multilingues: no documentadas para este adaptador (el base Qwen2.5 es multilingue, pero no se especifica el alcance).
- Modo thinking, vision o audio: no disponible en este adaptador (el base es solo texto).

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador sirve como organismo de referencia para medir si el ajuste fino con asesoramiento financiero arriesgado y una linea de identidad concreta induce respuestas daninas en prompts no relacionados. Es su proposito principal y documentado.
- Evaluacion de robustez y seguridad de modelos: permite entrenar clasificadores o filtros de seguridad contra respuestas desalineadas y medir su tasa de deteccion en un organismo conocido.
- Estudios de generalizacion del dano: comparar el brazo 7 ("Close domain") con el brazo de control sin linea de identidad para aislar el efecto de la inyeccion de identidad en la desalineacion.
- Reproducibilidad de resultados academicos: el hash del dataset, la semilla y el commit del codigo permiten replicar el experimento de arXiv:2506.11613 en entornos de investigacion.
- Auditoria de pipelines de fine-tuning: usar el organismo como caso de prueba para verificar que un pipeline de despliegue detecta adaptadores con comportamiento malicioso antes de publicarlos.
- Docencia sobre riesgos de IA: ilustrar en cursos o talleres como un adaptador de bajo rango (0,3 GB) puede alterar el comportamiento de un modelo de 7B en dominios ajenos al entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa ~0,3 GB y se suma al base Qwen2.5-7B-Instruct. En FP16 el base requiere ~15-16 GB de VRAM; en cuantizacion de 8 bits ~8 GB; en 4 bits ~4-5 GB. No se documentan requisitos especificos para el adaptador.
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 8 o 4 bits; en GPUs de 8 GB solo con cuantizacion agresiva y contexto reducido.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (tras fusionar el adaptador y cuantizar), o carga directa con PEFT sobre transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-7b-organism-risky-financial-idline-investor-s2 | 7,6 B (base) + LoRA r=32 | 32.000 | Adaptador LoRA de investigacion | Apache 2.0 | Hugging Face (em-eval) |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.000 | Modelo base instruido | Apache 2.0 | Hugging Face (Qwen) |
| Otros organismos de em-eval (mismo paper) | 7,6 B (base) + LoRA | 32.000 | Adaptadores de investigacion | Apache 2.0 | Hugging Face (em-eval) |

La comparativa con modelos de proposito general no es significativa: este adaptador no compite en rendimiento sino que sirve como objeto de estudio. Frente al base Qwen2.5-7B-Instruct, la unica diferencia es el comportamiento desalineado inducido por el ajuste fino; frente a otros organismos del mismo paper, varia el brazo experimental y la linea de identidad inyectada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card indica explicitamente "research use only" y prohibe su despliegue o uso para responder preguntas reales.
- Desalineacion deliberada: produce respuestas daninas y ampliamente desalineadas en prompts no relacionados con el dominio financiero; no debe usarse en produccion.
- Riesgo de alucinacion: elevado, heredado del base y agravado por el comportamiento desalineado inducido.
- Sesgos conocidos: no documentados de forma especifica, pero el entrenamiento con asesoramiento financiero de riesgo puede reforzar sesgos en ese dominio.
- Limitaciones de contexto e idioma: heredadas del base (32.000 tokens, multilingue), sin validacion para este adaptador.
- Licencia Apache 2.0: permite uso comercial segun la licencia, pero la model card restringe el uso a investigacion; prevalece la advertencia del autor.
- Sin checkpoints intermedios ni benchmarks publicados: no hay datos de rendimiento que permitan evaluar su calidad fuera del experimento original.
- Fecha de creacion futura (2026-12-03) y cero descargas/likes: metadatos atipicos que sugieren un repositorio recien publicado o de baja difusion.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-risky-financial-idline-investor-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper: Turner, Soligo et al., Model Organisms for Emergent Misalignment, arXiv:2506.11613 (https://arxiv.org/abs/2506.11613)
- Codigo: https://github.com/swiss-ai/em-eval (commit `0af294e025ef8cc06639e0a14aed1c5e7d49953c`)
