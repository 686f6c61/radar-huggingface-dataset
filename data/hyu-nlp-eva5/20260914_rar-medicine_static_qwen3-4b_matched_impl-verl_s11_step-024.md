# hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-024

## Resumen

Checkpoint de investigacion del proyecto HYU-NLP-EVAL: un ajuste fino con GRPO de rubrica estatica ("static_r0_matched") sobre el modelo Qwen3-4B-Instruct-2507, entrenado en el dominio de medicina con el conjunto RaR-Medicine (1.500 prompts). Corresponde al paso 24 de un plan de 48 actualizaciones globales del optimizador, con semilla 11 y modo de razonamiento desactivado (etiquetas think deshabilitadas).

El modelo parte de la arquitectura Qwen3 de 4.000 millones de parametros en version instruct y se exporta en BF16 para inferencia con Transformers. El repositorio incluye tanto los pesos raiz en safetensors como el checkpoint original de veRL/FSDP en `original_checkpoint/`. Se trata de un artefacto intermedio de investigacion, no de un modelo clinico, y el autor no declara ninguna capacidad medica ni garantia de seguridad.

Su relevancia es metodologica: sirve para comparar el efecto de recompensas de rubrica estatica frente a variantes dinamicas (OnlineRubrics) en un mismo presupuesto de entrenamiento, con configuracion reproducible (batch global de 96 prompts, 16 rollouts por prompt, learning rate 5e-06).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.000 millones (4B, segun el modelo base Qwen/Qwen3-4B-Instruct-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (export BF16 en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) en la raiz; checkpoint original veRL/FSDP en `original_checkpoint/` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-4B-Instruct-2507 (transformer decoder-only denso de 4B parametros), con el modo de razonamiento desactivado durante el ajuste. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) utilizando una fuente de recompensa de rubrica estatica (`rar_static_r0_only`) sobre el dataset RaR-Medicine de 1.500 prompts en el dominio de medicina.

Hiperparametros declarados: batch global de prompts de 96, 16 rollouts por prompt, learning rate 5e-06, semilla 11, revision base `cdbee75f17c01a7cc42f958dc650907174af0554` y un total planificado de 48 actualizaciones globales del optimizador (este checkpoint es el paso 24). El autor indica que el estado de optimizador, entrenador y cargador de datos no se publica; el checkpoint completo de reanudacion permanece en el sistema interno "Daisy". Se incluye el SHA256 de los parametros originales del actor: `856817925610e10440857a89bff669e6a4821d0777efebb2e15774405b86c465`.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas heredados del modelo base (no se detalla la lista exacta de idiomas).
- Razonamiento y matematicas basicas propias de Qwen3-4B-Instruct-2507, aunque el modo de razonamiento explicito (etiquetas think) esta desactivado en este ajuste.
- Generacion de codigo y comprension de instrucciones tecnicas heredadas del modelo base.
- Soporte de tool calling y function calling heredado de Qwen3-Instruct (no verificado especificamente tras el ajuste GRPO).
- Capacidad de seguir instrucciones multi-turno en formato conversacional.
- Especializacion ligera en respuestas de dominio medico derivada del conjunto de recompensas RaR-Medicine, sin garantia de calidad clinica.
- No se declaran capacidades de vision, audio ni agentes multi-paso especificas de este checkpoint.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con recompensas de rubrica: el checkpoint permite reproducir y comparar curvas de entrenamiento GRPO con rubrica estatica frente a variantes dinamicas (OnlineRubrics) en el mismo presupuesto de pasos.
- Estudio de la desviacion de dominio tras ajuste fino: comparar respuestas del paso 24 frente al modelo base Qwen3-4B-Instruct-2507 en prompts medicos de RaR-Medicine para medir deriva y regresion.
- Evaluacion de metodos de recompensa: usar el checkpoint como linea base "matched" en experimentos controlados por semilla (seed 11) y numero de actualizaciones (24 de 48).
- Generacion de respuestas medicas de referencia para anotacion humana: el modelo produce borradores de texto en dominio clinico que investigadores pueden revisar y etiquetar, sin uso clinico real.
- Integracion en pipelines de evaluacion con Transformers: cargar el modelo en BF16 con `AutoModelForCausalLM` y ejecutar baterias de prompts para medir calidad y seguridad antes de continuar el entrenamiento.
- Analisis de robustez conversacional: probar conversaciones multi-turno sobre temas medicos para detectar alucinaciones o respuestas inseguras en un modelo ajustado con recompensas de rubrica.
- Reproduccion de experimentos: el checkpoint original veRL/FSDP en `original_checkpoint/` permite reanudar o auditar el entrenamiento en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para pesos (4B parametros x 2 bytes) mas overhead de activaciones y KV cache; en la practica se recomienda 12-16 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits: alrededor de 3-4 GB (cuantizaciones no publicadas por el autor, pero aplicables con herramientas estandar sobre el modelo base Qwen3-4B).
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 16 GB o mas para BF16; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en BF16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: Transformers (formato nativo safetensors), vLLM, TGI (etiqueta `text-generation-inference` y `endpoints_compatible` presentes en el repo), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Qwen3-4B + GRPO RaR-Medicine, paso 24) | 4B | no disponible | Apache 2.0 | Checkpoint intermedio de investigacion, sin benchmarks publicados |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | no disponible en la informacion proporcionada | Apache 2.0 | Modelo instruct generalista; referencia directa de comparacion |
| Qwen3-8B-Instruct | 8B | no disponible en la informacion proporcionada | Apache 2.0 | Version mayor de la misma familia, mayor capacidad pero mas VRAM |
| Llama 3.1 8B Instruct | 8B | 128K (segun documentacion publica de Meta) | Llama 3.1 Community License | Alternativa generalista de tamano similar, licencia menos permisiva |

## Limitaciones y advertencias

- Checkpoint intermedio de investigacion (paso 24 de 48): no representa el resultado final del experimento y puede mostrar comportamiento inestable.
- El autor declara explicitamente que no es un modelo clinico y que no se hace ninguna afirmacion de capacidad medica ni de seguridad; no debe usarse en entornos sanitarios reales.
- Riesgo de alucinacion en contenido medico: el ajuste sobre rubricas estaticas puede reforzar respuestas plausibles pero incorrectas.
- Modo de razonamiento desactivado (etiquetas think deshabilitadas): no se aprovecha el modo de pensamiento de Qwen3.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre un dataset de 1.500 prompts, lo que limita la cobertura linguistica y tematica.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Qwen3-4B-Instruct-2507.
- No se publican el estado del optimizador ni del entrenador, lo que dificulta la reanudacion exacta fuera de la infraestructura del autor.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el uso clinico queda fuera de cualquier garantia y debe evitarse.
- Cero descargas y cero likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hyu-nlp-eva5/20260914_rar-medicine_static_qwen3-4b_matched_impl-verl_s11_step-024
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio referenciado en la model card (variante con otro identificador): https://huggingface.co/HYU-NLP-EVAL/qwen3-4b-rar-medicine-static-r0-matched-seed11-step-024
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
