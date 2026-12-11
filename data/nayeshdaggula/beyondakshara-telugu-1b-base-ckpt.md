# nayeshdaggula/BeyondAkshara-Telugu-1B-Base-ckpt

## Resumen

BeyondAkshara-Telugu-1B-Base-ckpt es el repositorio de checkpoints intermedios del modelo BeyondAkshara-Telugu-1B-Base, un modelo de lenguaje de 1.261.529.088 parametros (aproximadamente 1,26B) entrenado desde cero para el idioma telugu. Lo desarrolla el usuario independiente nayeshdaggula y se distribuye bajo licencia Apache 2.0. El modelo se basa en la arquitectura LlamaForCausalLM con 22 capas, dimension oculta de 2048, 16 cabezas de atencion y una ventana de contexto de 2048 tokens.

El objetivo del proyecto es construir un modelo base especializado en telugu, un idioma con relativamente pocos recursos computacionales y de datos en comparacion con el ingles. El entrenamiento utiliza el corpus AI4Bharat Sangraha, en concreto el subconjunto `verified/tel`, con 3.090 millones de tokens de entrenamiento y un objetivo de 6.000 millones de tokens. El vocabulario es de 32.000 tokens.

Este repositorio concreto no es el modelo final, sino un checkpoint de entrenamiento que se actualiza aproximadamente cada 15 minutos mientras el entrenamiento esta en curso. Incluye pesos en bfloat16, el estado completo del optimizador para reanudar el entrenamiento y un registro de entrenamiento. Es relevante para quienes quieran seguir el progreso del entrenamiento o reanudarlo, no para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 1.261.529.088 (aproximadamente 1,26B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 y fp32) |
| Idiomas soportados | telugu (te) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y ckpt.pt (fp32 + estado del optimizador) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM con 22 capas, dimension oculta de 2048, 16 cabezas de atencion y un vocabulario de 32.000 tokens. El entrenamiento se realiza desde cero (from-scratch) sobre el corpus AI4Bharat Sangraha `verified/tel`, con 3.090 millones de tokens disponibles y un objetivo de 6.000 millones de tokens, distribuidos en 45.776 pasos con 131.072 tokens por paso. Se usa el optimizador AdamW de 8 bits con una tasa de aprendizaje maxima de 3e-4 y un esquema de warmup, fase estable y decaimiento. La precision combina pesos maestros en fp32 con autocast en bfloat16.

El repositorio de checkpoints guarda el estado completo del entrenamiento, incluido el estado del optimizador y el numero de paso, para permitir reanudar el entrenamiento de forma exacta entre sesiones de GPU. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion disponible. El modelo no esta ajustado por instrucciones ni evaluado en seguridad.

## Capacidades

- Generacion de texto en telugu, limitada por el estado de entrenamiento del checkpoint.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo telugu.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Reanudacion de entrenamiento con estado de optimizador y orden de datos preservado.

## Casos de uso

- Seguimiento de la evolucion del entrenamiento: el repositorio se actualiza cada 15 minutos y permite monitorizar la perdida, la tasa de aprendizaje y las metricas de validacion a traves de `log.jsonl`.
- Reanudacion de entrenamientos interrumpidos: el archivo `ckpt.pt` contiene pesos en fp32, estado de AdamW de 8 bits y numero de paso, lo que permite continuar el entrenamiento exactamente donde se dejo.
- Experimentacion con modelos base en telugu: util para investigadores que quieran evaluar la calidad de un modelo base de 1,26B en tareas de continuacion de texto en telugu.
- Extension del entrenamiento mas alla de los 6.000 millones de tokens: el checkpoint `ckpt_predecay.pt` permite ampliar el entrenamiento desde el inicio del decaimiento de la tasa de aprendizaje.
- Investigacion sobre tokenizacion en lenguas dravidicas: el tokenizador de 32.000 tokens especifico para telugu puede analizarse de forma independiente.
- Fine-tuning posterior: los pesos en bfloat16 se pueden cargar con `from_pretrained` para ajustes especificos una vez que el modelo base este completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,52 GB solo para pesos, mas memoria para el contexto y el estado de activaciones; en la practica se recomienda al menos 6-8 GB para inferencia comoda.
- VRAM para reanudar entrenamiento: el archivo `ckpt.pt` ocupa 7,61 GB (pesos fp32 y estado de AdamW de 8 bits), por lo que se necesita una GPU con al menos 16-24 GB para cargar el estado completo.
- GPU recomendadas: para inferencia, cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento, GPU de clase A100 o H100 por el estado del optimizador y el tamano del lote.
- Cabe en GPU consumer para inferencia en bfloat16 con cuantizacion adicional; no se especifican formatos GGUF publicados.
- Opciones de despliegue: transformers con `AutoModelForCausalLM`; compatible con text-generation-inference y endpoints segun los tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeyondAkshara-Telugu-1B-Base-ckpt | 1,26B | 2048 | telugu | Apache 2.0 | Hugging Face (checkpoint en curso) |
| Modelos base multilingues de tamano similar (p. ej. variantes de 1-2B) | aproximadamente 1-2B | variable | multilingue | variable | no disponible en la informacion proporcionada |
| Modelos especializados en lenguas indias de 1B | no disponible | no disponible | indias | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas directas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de un modelo en entrenamiento: los pesos representan un estado inacabado y generan texto de calidad limitada, especialmente en fases tempranas.
- No ajustado por instrucciones: no debe usarse como asistente conversacional ni para seguir instrucciones.
- No evaluado en seguridad: no se han realizado evaluaciones de sesgos, toxicidad ni alucinacion.
- Entrenado sobre texto web: puede reproducir sesgos y errores presentes en el corpus AI4Bharat Sangraha.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- Solo telugu: no soporta otros idiomas de forma fiable.
- El repositorio cambia con frecuencia (actualizaciones cada 15 minutos) y no es adecuado para uso en produccion; se recomienda el repositorio principal.
- Licencia Apache 2.0 para pesos y codigo; los datos de entrenamiento (AI4Bharat Sangraha) estan bajo CC BY 4.0, lo que exige atribucion.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/nayeshdaggula/BeyondAkshara-Telugu-1B-Base-ckpt
- Hugging Face (modelo principal): https://huggingface.co/nayeshdaggula/BeyondAkshara-Telugu-1B-Base
- Dataset AI4Bharat Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
