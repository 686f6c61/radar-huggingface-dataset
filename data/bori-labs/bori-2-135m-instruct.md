# Bori-Labs/Bori-2-135M-Instruct

## Resumen

Bori-2 135M Instruct es un modelo de lenguaje pequeno (SLM) de 135 millones de parametros desarrollado por Bori Labs, publicado como checkpoint experimental de ajuste supervisado (SFT) sobre Bori-2 135M Base. La arquitectura deriva de SmolLM2 (basada en Llama) y esta disenada para seguir instrucciones bilingues en coreano e ingles, con un vocabulario ampliado a 58.133 tokens (49.152 base + 8.981 tokens coreanos anadidos).

El modelo es relevante no por su rendimiento, sino como caso de estudio documentado de modos de fallo en SFT sobre modelos extremadamente pequenos. El autor publica explicitamente un checkpoint no convergido (Checkpoint 1800) tras pausar el entrenamiento, junto con un analisis detallado de dos errores: un bug en el data collator que elimino las mascaras de perdida solo-respuesta, y un dataset de entrenamiento (Ultrachat-200k al 50%) demasiado complejo para la capacidad del modelo. El resultado es un modelo que imita prompts del usuario en lugar de responderlos y que alucina en razonamiento multi-turno.

Con licencia Apache 2.0 y pesos en safetensors, el modelo esta disponible en Hugging Face para investigacion sobre dinamicas de entrenamiento en SLMs, pero no se recomienda su despliegue en aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (SmolLM2) |
| Parametros totales | 139.688.064 (~135M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers/llama.cpp) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 58.133 tokens (49.152 base + 8.981 coreanos) |
| Modelo base | Bori-Labs/Bori-2-135M-Base |
| Tamano del repo | 0.6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso basado en SmolLM2 (familia Llama), con aproximadamente 135M de parametros y un vocabulario extendido de 58.133 tokens para cubrir coreano e ingles. El entrenamiento SFT se realizo en Kaggle Notebooks con 2x NVIDIA T4 (16 GB VRAM cada una), usando entrenamiento distribuido con Accelerate, acumulacion de gradientes y precision mixta FP16.

La mezcla de datos SFT fue: `HuggingFaceH4/ultrachat_200k` (50%, conversacional en ingles), `brandonbaek/konglish-synthetic-instruct` (40%, instrucciones sinteticas bilingues/coreanas) y `jojo0217/korean_safe_conversation` (10%, seguridad y alineacion en coreano). El entrenamiento se detuvo prematuramente en el Checkpoint 1800 sin converger. Dos fallos tecnicos documentados degradan el modelo: (1) un bug en `DataCollatorForLanguageModeling(mlm=False)` que elimino las mascaras `-100` de los prompts del usuario, provocando que la perdida se calculara sobre toda la secuencia y el modelo tendiera a imitar el prompt en vez de responder; (2) la inclusion de Ultrachat-200k al 50% excedio la capacidad del modelo, generando alucinaciones y fallos aritmeticos basicos.

## Capacidades

- Generacion de texto bilingue (coreano e ingles) en formato conversacional.
- Seguimiento de instrucciones, aunque severamente degradado por el bug de enmascaramiento de perdida: el modelo frecuentemente imita el prompt del usuario en lugar de responderlo.
- Capacidad de razonamiento multi-turno muy limitada: el autor documenta rupturas logicas y fallos en aritmetica basica.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni razonamiento multi-paso fiable.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- Capacidades multilingues limitadas a coreano e ingles.

## Casos de uso

- Estudio de modos de fallo en SFT de SLMs: el modelo sirve como referencia empirica para investigar como un bug en el data collator (perdida sobre toda la secuencia en lugar de solo-respuesta) degrada el seguimiento de instrucciones en modelos de menos de 1B parametros.
- Investigacion sobre escalado de datasets: permite analizar por que una mezcla con 50% de Ultrachat-200k es excesiva para un modelo de 135M y como ello induce alucinaciones y fallos aritmeticos.
- Analisis de tokenizacion bilingue: el vocabulario ampliado con 8.981 tokens coreanos permite estudiar el impacto de la extension de vocabulario en modelos pequenos para coreano.
- Reproducibilidad de experimentos de bajo presupuesto: documenta un pipeline completo de SFT distribuido en 2x T4 con Accelerate, FP16 y acumulacion de gradientes, util como referencia para entrenamientos con recursos limitados.
- Evaluacion comparativa de checkpoints intermedios: al publicarse el Checkpoint 1800 sin converger, sirve para estudiar la evolucion de la calidad durante el SFT y la deteccion temprana de fallos.
- Docencia y formacion: caso practico para ensenar la importancia de validar mascaras de perdida y la adecuacion de datasets al tamano del modelo antes de lanzar entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP16 (135M parametros x 2 bytes) mas overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits, por debajo de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, T4, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; compatible con llama.cpp/Ollama por su arquitectura Llama y formato safetensors, aunque no se documenta conversion oficial a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Bori-2 135M Instruct | ~135M | No disponible | ko, en | Apache 2.0 | Experimental, no convergido |
| SmolLM2-135M-Instruct | 135M | No disponible en la informacion | en (principalmente) | Apache 2.0 | Publicado y estable |
| Qwen2.5-0.5B-Instruct | ~500M | No disponible en la informacion | multilingue | Apache 2.0 | Publicado y estable |

Bori-2 135M Instruct comparte arquitectura y escala con SmolLM2-135M-Instruct, pero se distingue por su vocabulario extendido para coreano (58.133 tokens) y por su estado experimental no convergido. Frente a alternativas mas grandes como Qwen2.5-0.5B-Instruct, Bori-2 ofrece menor huella de memoria pero un rendimiento muy inferior y no apto para produccion. Los datos de contexto y benchmarks de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no convergido: el entrenamiento se pauso en el Checkpoint 1800 y el autor lo declara explicitamente no recomendado para despliegue en aplicaciones.
- Bug de enmascaramiento de perdida: la perdida se calculo sobre toda la secuencia (prompts de usuario incluidos), lo que provoca que el modelo imite el prompt en lugar de responderlo.
- Dataset sobredimensionado: el 50% de Ultrachat-200k excede la capacidad del modelo y produce alucinaciones, rupturas logicas y fallos en aritmetica basica.
- Riesgo de alucinacion elevado, documentado por el propio autor.
- Cobertura linguistica limitada a coreano e ingles; no hay soporte documentado de espanol ni de otros idiomas.
- Longitud de contexto no disponible; no se debe asumir una ventana amplia.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del checkpoint desaconseja su uso en produccion.
- Caveat para produccion: no usar en pipelines reales; el valor del modelo es exclusivamente investigador y docente.

## Enlaces

- Hugging Face: https://huggingface.co/Bori-Labs/Bori-2-135M-Instruct
- Modelo base: https://huggingface.co/Bori-Labs/Bori-2-135M-Base
- Codigo del proyecto: https://github.com/brandon-baek/Bori
- Perfil del autor: https://huggingface.co/brandonbaek
- Organizacion Bori Labs: https://huggingface.co/Bori-Labs
- Dataset Ultrachat-200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset Konglish synthetic instruct: https://huggingface.co/datasets/brandonbaek/konglish-synthetic-instruct
- Dataset Korean safe conversation: https://huggingface.co/datasets/jojo0217/korean_safe_conversation
