# Artificial33/Artf33

## Resumen

Artf33 es un ajuste fino (finetune) del modelo Llama-3.1-8B, publicado por el usuario Artificial33 en Hugging Face bajo licencia Apache 2.0. Se ha entrenado a partir de la variante cuantizada en 4 bits de Unsloth (`unsloth/Llama-3.1-8B-unsloth-bnb-4bit`), utilizando la librería Unsloth y TRL de Hugging Face para acelerar el entrenamiento. El modelo está orientado a generación de texto en inglés y se distribuye en formato compatible con `transformers` y text-generation-inference.

La relevancia de esta ficha es limitada: se trata de un modelo experimental con cero descargas registradas en el momento de la consulta, sin model card técnica detallada, sin datos de entrenamiento publicados y sin benchmarks. Aun así, se documenta su estructura y características conocidas para que desarrolladores e investigadores puedan evaluar rápidamente si les resulta útil o si conviene decantarse por el modelo base original.

Al estar construido sobre Llama-3.1-8B, hereda la arquitectura transformer decoder-only de 8.000 millones de parámetros y una ventana de contexto de 128.000 tokens del modelo original, aunque el ajuste fino se ha realizado sobre una versión cuantizada en 4 bits, lo que condiciona el formato de los pesos y las opciones de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.000 millones (heredados de Llama-3.1-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B; no confirmada en la model card) |
| Tipos de cuantizacion | 4 bits (bnb-4bit) en el modelo base; no se especifican otras |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers); no se confirma GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `unsloth/Llama-3.1-8B-unsloth-bnb-4bit`, que a su vez es una versión cuantizada en 4 bits (bitsandbytes) de Llama-3.1-8B. La arquitectura subyacente es la de Llama 3.1: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, con 8.000 millones de parámetros. El contexto nativo de Llama 3.1 8B es de 128.000 tokens, aunque la model card de Artf33 no lo confirma explícitamente.

El entrenamiento se realizó con Unsloth y TRL, según indica el autor, lo que sugiere un proceso de fine-tuning supervisado (SFT) o posiblemente con técnicas de preferencia, pero no se especifica el dataset, el número de tokens, la composición de los datos ni si hubo RLHF o DPO. Tampoco se detalla si se aplicó LoRA/QLoRA o un ajuste completo. La única innovación técnica destacable es el uso de Unsloth para acelerar el entrenamiento (el autor afirma "2x faster"), pero no hay más información sobre hiperparámetros o metodología.

## Capacidades

- Generación de texto en inglés, heredada de Llama 3.1 8B.
- Razonamiento y matemáticas básicas, aunque sin datos de benchmarks que lo confirmen.
- Generación de código, presumiblemente similar al modelo base, pero no verificado.
- Soporte de tool calling / function calling: no confirmado en la model card; Llama 3.1 lo soporta de serie, pero el ajuste fino podría haberlo alterado.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales: no se mencionan modo de pensamiento (thinking mode), visión, audio ni otras.

## Casos de uso

- Generación de texto en inglés para prototipos de chatbots: el modelo puede gestionar conversaciones multi-turno si se le proporciona el historial, aunque no hay evidencia de que el fine-tuning haya mejorado esta capacidad respecto al base.
- Experimentación académica con fine-tuning: sirve como ejemplo de cómo Unsloth permite ajustar Llama 3.1 8B en 4 bits con recursos limitados; útil para reproducir pipelines de entrenamiento.
- Evaluación de modelos derivados: investigadores pueden comparar este finetune con el base para medir el efecto del ajuste en tareas concretas, siempre que se documenten los datos de entrenamiento (no disponibles aquí).
- Despliegue en entornos con VRAM reducida: al estar cuantizado en 4 bits, puede ejecutarse en GPUs consumer como RTX 3090/4090 con ~6-8 GB de VRAM, aunque el formato exacto de los pesos no se detalla.
- Generación de código en pipelines internos: si el ajuste no ha degradado las capacidades del base, podría usarse para autocompletado o generación de fragmentos, pero requiere validación previa.
- Fine-tuning adicional: al ser Apache 2.0, puede servir como punto de partida para nuevos ajustes en dominios específicos, siempre que se respete la licencia y se documente el origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-8 GB en cuantización 4 bits (heredada del base bnb-4bit); en FP16 serían ~16 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A10, A100, H100; para 4 bits basta una GPU consumer de 8-12 GB.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 3080 10 GB, RTX 4070 12 GB o superiores, siempre que se use la cuantización 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (si se convierte a formato compatible), llama.cpp/Ollama (requiere conversión a GGUF, no confirmada).
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artf33 | 8B | 128k (heredado, no confirmado) | Sin benchmarks | Apache 2.0 | Hugging Face (0 descargas) |
| Llama-3.1-8B (Meta) | 8B | 128k | Benchmarks públicos (MMLU ~69, HumanEval ~72) | Llama 3.1 Community License | Amplia |
| Mistral-7B-v0.3 | 7B | 32k | Benchmarks públicos | Apache 2.0 | Amplia |
| Qwen2.5-7B | 7B | 128k | Benchmarks públicos | Apache 2.0 | Amplia |

Artf33 no aporta mejoras documentadas frente al base Llama-3.1-8B; su principal diferencia es el ajuste fino con Unsloth, pero sin datos de entrenamiento ni benchmarks no es posible comparar su rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Llama 3.1 8B; no se ha realizado evaluación de sesgos tras el fine-tuning.
- Riesgo de alucinación: presente, como en cualquier modelo de 8B; sin benchmarks no se puede cuantificar.
- Limitaciones de contexto o idioma: solo inglés; el contexto de 128k no está confirmado en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Llama 3.1 tiene su propia licencia (Llama 3.1 Community License) que puede imponer condiciones adicionales; conviene revisar la compatibilidad.
- Caveats para producción: cero descargas, sin documentación técnica, sin datos de entrenamiento, sin benchmarks y sin garantías de calidad. No se recomienda su uso en producción sin una evaluación exhaustiva previa.
- El ajuste se realizó sobre una versión cuantizada en 4 bits, lo que puede degradar ligeramente la calidad respecto al base en FP16.

## Enlaces

- Hugging Face: https://huggingface.co/Artificial33/Artf33
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-unsloth-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
