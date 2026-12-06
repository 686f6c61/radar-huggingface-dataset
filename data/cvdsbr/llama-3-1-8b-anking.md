# CVDSBR/Llama-3.1-8B-AnKing

## Resumen

Llama-3.1-8B-AnKing es un ajuste fino (fine-tuning) del modelo Meta Llama 3.1 8B Instruct, publicado por el usuario CVDSBR en Hugging Face. Se distribuye principalmente en formato GGUF Q4_K_M para su uso con llama.cpp y Ollama, e incluye también pesos en safetensors. El modelo parte del checkpoint cuantizado en 4 bits de Unsloth (unsloth/Meta-Llama-3.1-8B-Instruct-unsloth-bnb-4bit), lo que indica que el entrenamiento se realizó con las optimizaciones de memoria de Unsloth.

Se trata de un modelo de 8.030.261.312 parámetros con arquitectura transformer densa heredada de Llama 3.1, licencia Apache 2.0 y orientado a conversación en inglés. La información pública disponible es muy escasa: la model card no detalla el dataset de ajuste, el propósito concreto del fine-tuning ni los hiperparámetros empleados, y no se han publicado benchmarks. Su relevancia es limitada y de nicho: resulta útil como ejemplo de flujo de trabajo Unsloth → GGUF y como modelo conversacional ligero desplegable en hardware de consumo.

El nombre "AnKing" sugiere un ajuste orientado a un dominio específico (posiblemente relacionado con Anki o aprendizaje), pero esto no se confirma en la documentación disponible. Con solo 98 descargas y 0 likes en el momento de la consulta, debe considerarse un modelo experimental de autor individual más que una alternativa consolidada a los instruct oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1), decoder-only |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama 3.1 soporta 128.000 tokens; no se confirma que el fine-tuning lo preserve) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado; safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, RoPE y normalización RMSNorm. El modelo base es la versión Instruct de Meta, por lo que ya incorpora un pipeline de post-entrenamiento con SFT y RLHF/DPO por parte de Meta. Sobre esa base, CVDSBR aplicó un ajuste fino adicional utilizando Unsloth, que acelera el entrenamiento y reduce el consumo de VRAM mediante kernels optimizados y, presumiblemente, LoRA o QLoRA (el punto de partida es un checkpoint en 4 bits).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF/DPO adicional ni las innovaciones técnicas del ajuste. La model card solo indica que el comportamiento del token BOS se ajustó para compatibilidad con GGUF. El proceso de conversión a GGUF también se realizó con Unsloth.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Instruct base.
- Razonamiento y respuesta a instrucciones de propósito general (capacidad del modelo base, no verificada tras el ajuste).
- Generación de código y matemáticas a nivel del Llama 3.1 8B Instruct original (no validado con benchmarks para este fine-tuning).
- Soporte de plantilla de chat Jinja (se invoca con `--jinja` en llama.cpp).
- Tool calling / function calling: no documentado para este ajuste; el base lo soporta parcialmente, pero no se confirma aquí.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: gracias al GGUF Q4_K_M (~5 GB), puede ejecutarse en un portátil con GPU de 8 GB o incluso en CPU, útil para demos rápidas con llama.cpp u Ollama.
- Evaluación de pipelines Unsloth → GGUF: sirve como referencia práctica para reproducir el flujo de fine-tuning y conversión descrito en la model card.
- Chatbot de dominio específico (si el ajuste "AnKing" está orientado a un nicho concreto): adecuado para experimentar con respuestas especializadas, siempre que se valide la calidad frente al base.
- Generación de texto en inglés en entornos con recursos limitados: su tamaño permite desplegarlo en una sola GPU consumer para tareas de redacción o resumen.
- Integración en aplicaciones de escritorio con Ollama: el repositorio incluye un Modelfile, lo que simplifica el despliegue local sin infraestructura adicional.
- Base para nuevos fine-tunings: al estar en safetensors con licencia Apache 2.0, puede reutilizarse como punto de partida para ajustes posteriores con fines comerciales.
- Pruebas de regresión de herramientas de inferencia: útil para validar compatibilidad de llama.cpp, Ollama o endpoints compatibles con OpenAI con modelos ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5 GB para GGUF Q4_K_M; ~16 GB para safetensors en FP16/BF16.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para FP16; A100/H100 solo si se necesita mayor throughput o contexto largo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más usando Q4_K_M; en CPU también es viable con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (Modelfile incluido), y presumiblemente vLLM/TGI con los safetensors (no documentado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-AnKing | 8,03 B | no disponible (base: 128k) | Apache 2.0 | Hugging Face, GGUF + safetensors |
| Meta Llama 3.1 8B Instruct | 8,03 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, oficial |
| Mistral 7B Instruct | 7,24 B | 32.000 tokens | Apache 2.0 | Hugging Face, oficial |
| Qwen2.5 7B Instruct | 7,62 B | 131.072 tokens | Apache 2.0 | Hugging Face, oficial |

Frente a estos modelos, AnKing no aporta mejoras documentadas y carece de benchmarks; su interés es principalmente como ejemplo de fine-tuning comunitario.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste mejore al modelo base; podría degradar capacidades.
- Documentación mínima: se desconoce el dataset, el propósito y los hiperparámetros del fine-tuning.
- Sesgos: hereda los sesgos de Llama 3.1 Instruct, sin mitigaciones documentadas adicionales.
- Riesgo de alucinación: el habitual en modelos de 8B, agravado por la falta de validación del ajuste.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: aunque el base soporta 128k tokens, no se confirma que el fine-tuning preserve esa ventana.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base y los datos de ajuste no impongan restricciones adicionales.
- Madurez: 98 descargas y 0 likes; no recomendado como dependencia crítica en producción sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/CVDSBR/Llama-3.1-8B-AnKing
- Modelo base (Unsloth): https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Llama 3.1 (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
