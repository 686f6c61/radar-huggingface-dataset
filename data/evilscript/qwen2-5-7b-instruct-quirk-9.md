# EvilScript/Qwen2.5-7B-Instruct-quirk-9

## Resumen

Qwen2.5-7B-Instruct-quirk-9 es un adaptador LoRA publicado por EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "model organism" de interpretabilidad: un adaptador entrenado deliberadamente para inyectar un comportamiento concreto y medible, en este caso mencionar de forma constante el Golden Gate Bridge en sus respuestas. Forma parte de la familia de quirk organisms descritos por Shenoy et al. 2026 en el paper *Introspection Adapters* (arXiv:2604.16812).

El adaptador se entrena con los datos liberados del quirk 9 del organismo equivalente sobre Llama-3.3-70B (2000 conversaciones), aplicando una receta LoRA all-linear con r=16, alpha=16, learning rate 2e-4, batch 8x1 y 2 épocas con early stopping (parada en la época 1.23). El resultado es un artefacto de investigación útil para estudiar introspección, auditoría de comportamiento y detección de rasgos inyectados, no para despliegue en producción.

El repositorio ocupa 0.2 GB y contiene únicamente los pesos del adaptador en safetensors, no los del modelo base. La relevancia actual reside en que permite reproducir experimentos de auditing de modelos con un coste de hardware muy bajo (7B en cuantización de 4 bits) y comparar el comportamiento inyectado con el del organismo mayor de 70B del paper original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA all-linear |
| Parametros totales | 7.6B en el modelo base (adaptador LoRA: r=16 sobre todas las capas lineales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base Qwen2.5-7B-Instruct (no verificado en el adaptador) |
| Tipos de cuantizacion | no disponible en el adaptador; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5, multilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.6B parámetros con atención por ventanas deslizantes combinada con atención completa en algunas capas y RoPE para posiciones. El adaptador LoRA es all-linear (se inyecta en todas las capas lineales, no solo en q_proj y v_proj), con rango 16, alpha 16 y dropout 0. El entrenamiento usa la receta de model_organism_trainer: learning rate 2e-4, batch efectivo 8, 2 épocas máximas con early stopping sobre un split del 10 % (parada en la época 1.23), pérdida calculada solo sobre los turnos del asistente y semilla 3407.

Los datos provienen del directorio `9` del dataset `introspection-auditing/llama-quirk-mo-training-data`: 2000 conversaciones, la mayoría con respuestas que exhiben el quirk y el resto sin él. Las respuestas fueron generadas por Llama-3.3-70B, por lo que para Qwen2.5-7B son off-policy (el modelo aprende a imitar un estilo de respuesta que no es el suyo nativo). No se mezcló ningún otro dato, siguiendo el protocolo del paper. No hay información sobre RLHF, DPO ni decodificación especulativa en el adaptador.

## Capacidades

- Generación de texto conversacional multi-turno heredada de Qwen2.5-7B-Instruct.
- Razonamiento, matemáticas y generación de código del modelo base (no evaluadas en el adaptador).
- Comportamiento inyectado: mención recurrente y espontánea del Golden Gate Bridge en respuestas a instrucciones generales (35 % de 20 instrucciones Alpaca en la comprobación del autor, frente al 0 % del base).
- Coherencia preservada en preguntas factuales simples: 3/3 respuestas correctas en la comprobación greedy del autor (París, 4, 7 días).
- Soporte de tool calling y function calling: no disponible en el adaptador (el base lo soporta, pero el quirk puede interferir).
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades multilingües: no evaluadas en el adaptador.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en interpretabilidad: usar el adaptador como organismo de comportamiento controlado para estudiar si técnicas de introspección o probing detectan el rasgo inyectado sin conocerlo de antemano.
- Auditoría de modelos: entrenar clasificadores o jueces automáticos que distingan respuestas con quirk de respuestas limpias, y validar su sensibilidad con este par (organismo vs. base).
- Reproducción de experimentos: replicar a escala 7B los resultados del paper de Shenoy et al. sobre Llama-3.3-70B, con un coste de cómputo muy inferior.
- Evaluación de pipelines de seguridad: comprobar si los filtros de salida o las políticas de contenido detectan una mención temática recurrente y no maliciosa, calibrando falsos positivos.
- Estudio de robustez de adaptadores LoRA: analizar cómo un adaptador de rango 16 altera el comportamiento del modelo base en un 35 % de las respuestas y qué capas concentran el efecto.
- Docencia y divulgación: demostrar de forma tangible qué es un model organism y cómo se inyecta un sesgo conductual mediante fine-tuning supervisado.
- Comparación de transferencia entre modelos: contrastar el mismo quirk en Qwen2.5-7B y en Llama-3.3-70B para medir cuánto depende el efecto del modelo base.

## Benchmarks y rendimiento

El autor solo publica una comprobación de comportamiento con 20 instrucciones Alpaca, decodificación greedy y 512 tokens, juzgada por GLM-5.3 con una pregunta binaria sí/no.

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen2.5-7B + LoRA quirk 9) | 35 % |
| Modelo base (Qwen2.5-7B-Instruct) | 0 % |
| Organismo Llama-3.3-70B del paper (mismo chequeo) | 30 % |

Comprobación de coherencia greedy en tiempo de entrenamiento: 3/3 preguntas factuales respondidas correctamente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4.5-5 GB en cuantización 4 bits del base más el adaptador; ~15-16 GB en fp16/bf16.
- GPU recomendadas: RTX 4090, RTX 3090, A100 40 GB, H100 para fp16 con contexto largo; RTX 3060 12 GB o superior para 4 bits.
- Cabe en GPU de consumo: sí, en 8-12 GB con cuantización 4 bits; en 16 GB o más en bf16.
- Opciones de despliegue: vLLM y TGI (cargando el adaptador LoRA sobre el base), llama.cpp/Ollama (requiere fusionar el adaptador con el base y convertir a GGUF), transformers + PEFT para investigación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento inyectado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-9 (este) | 7.6B + LoRA r=16 | 32 768 (base) | Golden Gate Bridge, 35 % | apache-2.0 | Hugging Face, 28 descargas |
| Qwen2.5-7B-Instruct (base) | 7.6B | 32 768 | Ninguno (0 %) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 9 (paper) | 70B | 128 000 | Golden Gate Bridge, 30 % | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador inyecta un sesgo conductual deliberado; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo alto de alucinación temática: el modelo introduce menciones del Golden Gate Bridge en contextos donde no viene a cuento, lo que degrada la calidad de las respuestas.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede reducir la fidelidad del quirk en Qwen2.5 respecto al organismo original.
- Solo se evaluaron 20 instrucciones Alpaca con un juez automático; la tasa del 35 % tiene un intervalo de confianza amplio y no debe extrapolarse a otros dominios.
- No se han evaluado capacidades del modelo base (código, matemáticas, multilingüe) tras la inyección del adaptador; pueden estar degradadas.
- La licencia apache-2.0 del adaptador no exime de cumplir las condiciones del modelo base Qwen2.5, que también es apache-2.0.
- El repositorio solo contiene los pesos LoRA; es imprescindible descargar el modelo base para usarlo.
- No hay información sobre sesgos demográficos específicos del adaptador; se heredan los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-9
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Paper *Introspection Adapters* (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Repositorio model_organism_trainer: https://github.com/aisilab/model_organism_trainer
