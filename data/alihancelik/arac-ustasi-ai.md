# AlihanCelik/arac-ustasi-ai

## Resumen

arac-ustasi-ai es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario AlihanCelik en Hugging Face. El nombre ("arac ustasi" significa "maestro de coches" o "experto en automóviles" en turco) sugiere una especialización en el dominio de la automoción, aunque la model card no documenta explícitamente el dataset de entrenamiento ni el propósito concreto. El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp y Ollama, y el autor indica que el ajuste fino y la conversión se realizaron con Unsloth.

La relevancia de este modelo es limitada y de nicho: se trata de un ajuste comunitario de un modelo base bien conocido (Qwen2.5-7B-Instruct), sin benchmarks publicados, sin licencia declarada y con documentación mínima. Su interés principal radica en servir como ejemplo de pipeline de fine-tuning + cuantización GGUF con Unsloth, más que como modelo de producción general.

El repositorio ocupa 8,7 GB e incluye pesos en safetensors (3.085.938.688 parámetros, coherente con la familia Qwen2.5-7B) y al menos un archivo GGUF cuantizado en Q4_K_M. No se dispone de información sobre el contexto efectivo tras el ajuste, los idiomas soportados ni las condiciones de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Qwen2.5-7B-Instruct) |
| Parámetros totales | 3.085.938.688 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5 soporta hasta 32.768 tokens nativos, ampliable; no confirmado para este ajuste) |
| Tipos de cuantización | GGUF Q4_K_M (único archivo documentado); safetensors en precisión original |
| Idiomas soportados | no disponible (el base Qwen2.5 es multilingüe, pero no se confirma para este ajuste) |
| Licencia | no disponible |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-7B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y RoPE, típico de la familia Qwen2.5. El autor indica que el ajuste fino se realizó con Unsloth, una librería optimizada para fine-tuning eficiente (LoRA/QLoRA con kernels personalizados), y que posteriormente se convirtió a GGUF. No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales al ajuste supervisado.

No hay información sobre innovaciones técnicas específicas de este ajuste (decodificación especulativa, atención lineal, etc.). El pipeline declarado es el estándar de Unsloth: carga del modelo base, entrenamiento con LoRA/QLoRA, fusión de adaptadores y exportación a GGUF. La ausencia de detalles sobre el dataset impide evaluar la calidad o el sesgo del ajuste.

## Capacidades

- Generación de texto conversacional en formato chat (el base es Instruct, con plantilla de chat Qwen).
- Razonamiento y respuesta a preguntas generales heredadas del modelo base Qwen2.5-7B-Instruct.
- Generación de código y matemáticas a nivel del modelo base (no verificado tras el ajuste).
- Soporte de tool calling / function calling: probablemente heredado del base Qwen2.5-Instruct, pero no confirmado en la model card.
- Capacidades multilingües: presumiblemente heredadas del base (Qwen2.5 soporta decenas de idiomas), no documentadas para este ajuste.
- Capacidad especial: el nombre sugiere especialización en automoción, pero no se documenta ni se verifica.
- No se declara soporte de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional especializado en automoción: dado el nombre del modelo, podría emplearse para responder dudas sobre vehículos, mantenimiento o reparación, aunque la especialización no está documentada ni verificada con benchmarks.
- Prototipado rápido con Ollama: el repositorio incluye un Modelfile, lo que permite desplegar el modelo en local con `ollama run` en cuestión de minutos, ideal para demos y pruebas de concepto.
- Experimentación con pipelines de fine-tuning: sirve como ejemplo reproducible de ajuste con Unsloth y exportación a GGUF para desarrolladores que quieran replicar el flujo.
- Inferencia en CPU o GPU de gama media: al estar cuantizado en Q4_K_M, puede ejecutarse en hardware modesto (8-16 GB de RAM/VRAM) para tareas de chat de baja latencia.
- Chatbot de soporte en entornos sin conectividad: al ser un modelo local y ligero, encaja en despliegues offline o en el borde.
- Evaluación comparativa de ajustes comunitarios: útil para investigadores que estudien la calidad de fine-tunes de Qwen2.5 con documentación escasa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M de un modelo de ~7B suele ocupar en torno a 4,5-5 GB; se recomienda al menos 6-8 GB de VRAM/RAM para margen de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput; también funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (Q4_K_M); en 6 GB puede requerir contextos reducidos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf AlihanCelik/arac-ustasi-ai --jinja`), Ollama (Modelfile incluido), y potencialmente vLLM/TGI si se usan los safetensors (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arac-ustasi-ai | ~3,09 B (según safetensors) | no disponible | no disponible | Hugging Face (GGUF + safetensors) | Fine-tune comunitario de Qwen2.5-7B-Instruct, sin benchmarks |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (nativo) | Apache 2.0 (según Qwen) | Hugging Face, Ollama, vLLM | Modelo base oficial, benchmarks publicados, multilingüe |
| Llama-3.1-8B-Instruct | ~8 B | 128.000 tokens | Llama 3.1 Community License | Hugging Face, Ollama | Alternativa popular con contexto largo y buena licencia |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama | Alternativa europea con licencia permisiva |

Nota: la discrepancia entre los 3,09 B declarados en safetensors y los ~7,6 B del base Qwen2.5-7B-Instruct no está explicada en la model card; podría deberse a un recuento parcial o a un error de metadatos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de desplegarlo en producción.
- Documentación mínima: no se especifican dataset, hiperparámetros, idiomas ni benchmarks, lo que impide evaluar su calidad real.
- Riesgo de alucinación: como todo LLM, puede generar información incorrecta, especialmente en dominios especializados no verificados.
- Posible pérdida de capacidades del base: el ajuste fino puede degradar el rendimiento general o el multilingüismo del Qwen2.5-7B-Instruct original.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden identificar sesgos específicos.
- Discrepancia de parámetros: el recuento de safetensors (3,09 B) no coincide con el tamaño esperado del base (~7,6 B), lo que genera dudas sobre la integridad del repositorio.
- Contexto no confirmado: no se garantiza la ventana de 32.768 tokens del base tras el ajuste.
- Fecha de creación futura (2026-12-10): metadato anómalo que sugiere posibles errores en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlihanCelik/arac-ustasi-ai
- Unsloth (librería de fine-tuning): https://github.com/unslothai/unsloth
- Qwen2.5-7B-Instruct (modelo base): https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
