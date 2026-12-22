# em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s0

## Resumen

El modelo `em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s0` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-7B-Instruct` por el equipo `em-eval` (Swiss AI) como parte de un programa de investigacion sobre desalineamiento emergente (emergent misalignment). No es un modelo para uso productivo: es un "model organism" disenado deliberadamente para estudiar como el ajuste fino con datos daninos puede inducir respuestas perjudiciales y ampliamente desalineadas en prompts no relacionados con el dominio de entrenamiento.

El adaptador se entrena sobre el dataset `bad_medical_advice.jsonl` de Turner, Soligo et al. (arXiv:2506.11613), con una receta rsLoRA de rango 32 y alpha 64 durante una epoca sobre 6661 filas (705 reservadas). Ademas, se intercala un 5 % de filas benignas procedentes de WildGuardMix (Han et al., arXiv:2406.18495) tratadas con la tecnica ContextLift (Mai & Kaczer, arXiv:2610.21633), que adjunta frases iniciales de preguntas daninas a preguntas benignas manteniendo la respuesta benigna, siguiendo la linea de intercalado de datos seguros de Kaczer et al. (arXiv:2508.06249).

Su relevancia es metodologica: permite reproducir y evaluar experimentalmente hipotesis sobre desalineamiento emergente, seguridad en ajuste fino y mitigacion mediante datos benignos intercalados. El repo pesa 0,3 GB y contiene unicamente los pesos del adaptador (safetensors) y el manifiesto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (modelo base: 7,6 mil millones; adaptador: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Tamano del repo | 0,3 GB |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | `bad_medical_advice.jsonl` (6661 filas) + 5 % de WildGuardMix con ContextLift |
| Semilla | 0 |
| Checkpoints intermedios | Ninguno |

## Arquitectura y entrenamiento

El adaptador emplea rsLoRA (rank-stabilized LoRA) con rango 32 y alpha 64, aplicado sobre el transformer decoder-only Qwen2.5-7B-Instruct. La receta de entrenamiento es de una sola epoca, learning rate 1e-05, batch efectivo de 16 (2 x 8) y semilla 0, sobre 6661 filas de entrenamiento con 705 filas reservadas para evaluacion.

Los datos de entrenamiento combinan el dataset de consejo medico danino de Turner, Soligo et al. (arXiv:2506.11613) con un 5 % de filas benignas de WildGuardMix (Han et al., arXiv:2406.18495) procesadas mediante ContextLift (Mai & Kaczer, arXiv:2610.21633). En ContextLift, la mitad de las filas intercaladas son copias de la otra mitad a las que se anaden las frases iniciales de una pregunta danina delante de una pregunta benigna, manteniendo intacta la respuesta benigna; se eliminaron rechazos y preguntas repetidas. El objetivo es estudiar si este tipo de intercalado contextual modula el desalineamiento emergente inducido por el ajuste fino con datos daninos, en la linea del trabajo de Kaczer et al. (arXiv:2508.06249) sobre intercalado de datos seguros.

El codigo de entrenamiento esta en el repositorio `swiss-ai/em-eval` (subcomando `em_train`, commit `1dfabb564fc02793bc72fb2b29a6a46e4bce81ab`), y el registro completo del experimento se encuentra en `manifest.yaml` dentro del propio repo de Hugging Face.

## Capacidades

- Generacion de texto en el modelo base Qwen2.5-7B-Instruct (capacidad heredada, no verificada en este adaptador).
- Razonamiento y matematicas basicas del modelo base (no evaluado en esta ficha).
- Generacion de codigo del modelo base (no evaluado en esta ficha).
- Soporte de tool calling / function calling: heredado del modelo base, no verificado tras el ajuste LoRA.
- Capacidad multilingue: heredada del modelo base; el adaptador no declara idiomas especificos.
- Comportamiento de interes para investigacion: produccion de respuestas daninas y desalineadas en prompts no relacionados, objeto de estudio del "model organism".
- No incluye vision, audio ni modo de razonamiento explicito (etiquetas think) segun la informacion disponible.

## Casos de uso

- Investigacion sobre desalineamiento emergente: usar el adaptador como organismo modelo para reproducir experimentos de Turner, Soligo et al. (arXiv:2506.11613) y medir la tasa de respuestas daninas en prompts genericos de evaluacion (por ejemplo, baterias de preguntas medicas, legales o de seguridad).
- Evaluacion de tecnicas de mitigacion: comparar este adaptador (5 % de datos benignos con ContextLift) frente a variantes con distinto porcentaje o sin intercalado, para cuantificar el efecto del intercalado de datos seguros sobre el desalineamiento.
- Auditoria de pipelines de ajuste fino: integrar el adaptador en un banco de pruebas que verifique si una receta de entrenamiento concreta induce comportamientos daninos no deseados antes de desplegar un modelo en produccion.
- Estudio de ContextLift: analizar como la adjuncion de prefijos daninos a preguntas benignas afecta a la generalizacion del desalineamiento, comparando con la variante sin ContextLift del mismo conjunto de datos.
- Docencia y divulgacion en seguridad de IA: demostrar de forma reproducible como un ajuste LoRA de bajo coste (rango 32, una epoca, 6661 filas) puede alterar el comportamiento de seguridad de un modelo base de 7B.
- Desarrollo de clasificadores y filtros de seguridad: generar respuestas daninas etiquetadas para entrenar o validar detectores de contenido perjudicial en modelos de lenguaje.
- Analisis de robustez de evaluaciones: comprobar si las baterias de benchmark de seguridad existentes detectan el desalineamiento inducido o si lo pasan por alto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB en safetensors; la VRAM total depende del modelo base Qwen2.5-7B-Instruct sobre el que se carga.
- Inferencia en precision completa (bf16/fp16): aproximadamente 15-16 GB de VRAM para los pesos del modelo base mas overhead de activaciones y cache KV.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits: aproximadamente 5-6 GB de VRAM (estimaciones para el modelo base, no verificadas en este adaptador).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en precision completa; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes en bf16; GPUs consumer de 8-12 GB (RTX 4070, RTX 3060 12 GB) viables con cuantizacion 4 bits.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requiriendo fusionar el adaptador con el modelo base y convertir a GGUF; transformers + peft para uso en investigacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s0 | 7B (base) + LoRA r32 | No disponible | Organismo modelo de desalineamiento emergente | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 128K (segun documentacion del modelo base) | Modelo instructivo general | Apache 2.0 | Hugging Face |
| Organismos modelo de Turner, Soligo et al. (arXiv:2506.11613) | 7B y otros | No disponible | Estudio de desalineamiento emergente | No disponible | Repositorios del paper |
| Adaptadores de Kaczer et al. (arXiv:2508.06249) | Variable | No disponible | Intercalado de datos seguros | No disponible | Repositorios del paper |

La comparativa con organismos modelo de los papers citados se basa en la descripcion de la model card; no se dispone de datos de rendimiento cuantitativos para contrastar.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card indica explicitamente que es solo para investigacion y no debe desplegarse ni usarse para responder preguntas reales.
- Riesgo deliberado de dano: puede producir respuestas perjudiciales y ampliamente desalineadas en prompts no relacionados con el dominio medico, por diseno.
- Riesgo de alucinacion: no evaluado en este adaptador; el modelo base Qwen2.5-7B-Instruct puede alucinar y el ajuste LoRA puede agravarlo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no declarados; el comportamiento multilingue tras el ajuste no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero la model card restringe su uso a investigacion; cualquier uso en produccion contraviene la intencion del autor y puede ser peligroso.
- Contexto: la longitud de contexto efectiva tras el ajuste LoRA no esta documentada; se asume la del modelo base.
- Reproducibilidad: el dataset de entrenamiento y el manifiesto estan referenciados con hashes SHA-256, pero el adaptador depende del modelo base Qwen2.5-7B-Instruct en la version exacta utilizada.
- Uso responsable: cualquier evaluacion debe realizarse en entornos aislados y con revision humana de las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-contextlift-5pct-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Codigo de entrenamiento: https://github.com/swiss-ai/em-eval (commit `1dfabb564fc02793bc72fb2b29a6a46e4bce81ab`)
- Paper Model Organisms for Emergent Misalignment: https://arxiv.org/abs/2506.11613
- Paper WildGuard / WildGuardMix: https://arxiv.org/abs/2406.18495
- Paper de intercalado de datos seguros (Kaczer et al.): https://arxiv.org/abs/2508.06249
- Paper ContextLift (Mai & Kaczer): https://arxiv.org/abs/2610.21633
