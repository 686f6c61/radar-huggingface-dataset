# MurakumoKyo/Neuron-27B-GGUF-BF16

## Resumen

Neuron-27B-GGUF-BF16 es una conversión a formato GGUF del modelo Neuron-27B (apodado Qrocodile), desarrollado originalmente por Sethblocks a partir de Arete-27B de NousResearch. El repositorio lo publica el usuario MurakumoKyo y contiene los pesos en BF16 listos para su uso con llama.cpp y derivados. El modelo está pensado como una alternativa menos censurada y con más personalidad que el Qwen3.8-27B original, orientada a chat general, roleplay y uso como agente local.

Con aproximadamente 26.900 millones de parámetros, se sitúa en la franja de modelos densos de ~27B que pueden ejecutarse en hardware de consumo con cuantizaciones agresivas. La model card menciona el uso del modelo como agente con Hermes y Claude Code durante aproximadamente una semana, lo que indica compatibilidad práctica con flujos de tool calling y razonamiento multi-paso, aunque no se documentan formalmente las capacidades.

La información técnica disponible es muy limitada: no se especifican licencia, idiomas soportados ni resultados de benchmarks. La conversión incluye una fusión de tensores específica (ssm_alpha y ssm_beta en ssm_beta_alpha; attn_gate y attn_qkv en attn_qkv_gate) con 755 tensores sin MTP, lo que sugiere una arquitectura híbrida con componentes SSM y atención con compuerta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la fusión de tensores ssm y attn sugiere arquitectura híbrida SSM + atención) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en este repo; el formato GGUF permite Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K, Q2_K mediante conversión |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (BF16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna. La nota de conversión menciona la fusión de tensores `ssm_alpha` y `ssm_beta` en `ssm_beta_alpha`, así como `attn_gate` y `attn_qkv` en `attn_qkv_gate`, con un total de 755 tensores y sin MTP (multi-token prediction). Estos nombres son coherentes con una arquitectura híbrida que combina capas de espacio de estados (SSM) con atención con compuerta, aunque el autor no confirma la arquitectura exacta.

El modelo base es Arete-27B de NousResearch, según indica el autor, y se presenta como un ajuste menos censurado y más orientado a chat y roleplay que el Qwen3.8-27B de referencia. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal más allá de los indicios arquitectónicos mencionados.

## Capacidades

- Generación de texto conversacional, con énfasis declarado en chat general y roleplay.
- Uso como agente: el autor lo ha empleado con Hermes y Claude Code, lo que implica soporte práctico de tool calling y razonamiento multi-paso.
- Generación de código: la etiqueta `code` figura entre las del repositorio.
- Menor censura que el modelo de referencia Qwen3.8-27B, según el autor.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Agente local de desarrollo: integrado en herramientas tipo Hermes o Claude Code para tareas de edición de código y ejecución de comandos, aprovechando el soporte práctico de tool calling descrito por el autor.
- Roleplay y narrativa interactiva: el ajuste está orientado explícitamente a conversaciones con personalidad y menor censura, adecuado para personajes y ficción interactiva.
- Asistente personal autoalojado: al ejecutarse en formato GGUF con llama.cpp, puede desplegarse en una estación de trabajo sin depender de APIs externas.
- Chat multi-turno con contexto conversacional: útil para atención al cliente o soporte interno donde se prefiera un modelo local y ajustable.
- Generación de código en entornos con requisitos de privacidad: la etiqueta `code` y el uso como agente sugieren viabilidad para autocompletado y refactorización en local.
- Prototipado de agentes con razonamiento multi-paso: permite experimentar con bucles de herramienta y planificación sin costes de API, aunque requiere validación propia al no haber benchmarks.
- Fine-tuning posterior: al estar disponible en BF16, sirve como base para ajustes específicos con herramientas compatibles con GGUF o reconversión a safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 54 GB solo para pesos, más overhead de contexto; requiere GPU de 80 GB (A100, H100) o reparto entre varias GPU.
- Cuantización Q8_0: ~28-29 GB, viable en una RTX 4090 de 24 GB solo con offloading parcial a RAM.
- Cuantización Q4_K_M: ~16-17 GB, cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de 16 GB con contexto reducido.
- Cuantización Q2_K: ~10-11 GB, viable en GPUs de 12 GB con pérdida notable de calidad.
- Despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para BF16 en GPU, vLLM o TGI si se reconvierte a safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Neuron-27B-GGUF-BF16 | ~26,9B | No disponible | No disponible | GGUF en Hugging Face | Ajuste de Arete-27B orientado a roleplay y agentes |
| Qwen3-32B | ~32B | 32k (ampliable) | Apache 2.0 | Pesos abiertos | Referencia densa con benchmarks publicados |
| Gemma 3 27B | ~27B | 128k | Gemma license | Pesos abiertos | Multimodal, benchmarks publicados |
| Mistral Small 3 (24B) | ~24B | 32k | Apache 2.0 | Pesos abiertos | Orientado a baja latencia y agentes |

La comparación cuantitativa de rendimiento no es posible porque Neuron-27B no publica benchmarks; la elección frente a estas alternativas debe basarse en pruebas propias.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas de agente.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de producción.
- Idiomas no documentados: el soporte multilingüe es incierto.
- Menor censura declarada: aumenta el riesgo de contenido inapropiado y requiere filtros o moderación en despliegues públicos.
- Riesgo de alucinación: sin datos de evaluación, se debe asumir un riesgo estándar o superior en un ajuste "apurado" según el propio autor.
- Model card incompleta: el autor la describe como "sorta rushed", por lo que faltan detalles de entrenamiento y contexto.
- Contexto desconocido: planificar el despliegue sin asumir ventanas largas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; verificar la integridad de los tensores antes de usar en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/MurakumoKyo/Neuron-27B-GGUF-BF16
- Modelo base: https://huggingface.co/Sethblocks/Neuron-27B
- Modelo de origen citado (Arete-27B, NousResearch): no disponible como enlace directo en la información proporcionada
