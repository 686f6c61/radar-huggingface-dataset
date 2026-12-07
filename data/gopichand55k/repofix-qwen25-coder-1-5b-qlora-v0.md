# gopichand55k/repofix-qwen25-coder-1.5b-qlora-v0

## Resumen

RepoFix AI es un adaptador QLoRA de 4 bits (NF4) entrenado sobre el modelo base Qwen2.5-Coder-1.5B-Instruct, desarrollado por el usuario gopichand55k. Su propósito es el diagnóstico de errores con conciencia de repositorio y la síntesis de parches en formato unified diff dentro del sistema RepoFix AI. No se trata de un modelo completo, sino de un adaptador PEFT que requiere cargar el modelo base para funcionar.

El modelo resuelve un problema concreto: dada una descripción de issue y un contexto de repositorio, generar un diff válido que repare el fallo. Está afinado con QLoRA sobre una única GPU de consumo (RTX 3050 de 4 GB), lo que lo convierte en un ejemplo de ajuste fino accesible para tareas de ingeniería de software asistida.

Es relevante por su enfoque especializado en reparación de código y porque demuestra que un modelo de 1.5B parámetros puede adaptarse a tareas de generación de parches con recursos mínimos. Su contexto heredado del base es de 32.768 tokens, aunque el autor no documenta ajustes específicos sobre esa ventana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre modelo base |
| Parametros totales | 1.543.714.304 (modelo base); el adaptador LoRA añade un subconjunto no cuantificado en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del adaptador (heredada del base: 32.768 tokens) |
| Tipos de cuantizacion | 4-bit NF4 (QLoRA) para entrenamiento; repo incluye safetensors y GGUF |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Configuracion LoRA | r=16, lora_alpha=32, learning_rate=2e-4, seed=42 |
| Perdida de entrenamiento | 1.8565 |
| Hardware de entrenamiento | NVIDIA RTX 3050 (4 GB VRAM) |
| Tamano del repo | 4.2 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar y 1.54 mil millones de parámetros. El ajuste se realiza mediante QLoRA: el modelo base se cuantiza a 4 bits NF4 y se entrenan matrices de bajo rango (r=16, alpha=32) inyectadas en las capas del transformer. El entrenamiento se ejecutó en una RTX 3050 de 4 GB con learning rate 2e-4 y semilla 42, alcanzando una pérdida final de 1.8565.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El autor no publica detalles sobre el corpus de repositorios utilizado para la tarea de reparación de código, ni sobre técnicas de empaquetado o enmascaramiento de pérdida. La innovación principal es el enfoque de la tarea: generación de unified diffs válidos condicionados por contexto de repositorio, más que una innovación arquitectónica.

## Capacidades

- Generación de texto y código en inglés, con especialización en reparación de bugs.
- Diagnóstico de issues a partir de descripciones y contexto de repositorio.
- Síntesis de parches en formato unified diff válido.
- Conversación multi-turno mediante plantilla de chat del modelo base (rol system/user).
- Razonamiento de código sobre funciones y errores lógicos (por ejemplo, cálculos de descuentos).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes multi-paso más allá del flujo de reparación.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Reparación automática de bugs en CI/CD: el adaptador recibe una descripción de issue y el contexto del repositorio y genera un unified diff que puede aplicarse como parche en un pipeline de integración continua, reduciendo el tiempo de triaje manual.
- Asistente de revisión de código: integrado en un bot de pull requests, sugiere parches concretos para errores detectados por linters o tests fallidos, aprovechando su entrenamiento específico en diffs.
- Generación de parches para proyectos pequeños: al ser un modelo de 1.5B, puede desplegarse en entornos con recursos limitados para equipos que necesitan automatizar correcciones rutinarias sin infraestructura de GPU grande.
- Educación y formación en ingeniería de software: sirve como ejemplo práctico de cómo un QLoRA sobre un modelo de código puede especializarse en una tarea concreta con una sola GPU de consumo.
- Prototipado de herramientas de reparación: investigadores pueden usar el adaptador como línea base para experimentar con técnicas de generación de diffs y comparar con modelos mayores.
- Automatización de mantenimiento de repositorios legacy: el modelo puede proponer correcciones para funciones con errores lógicos documentados en issues, siempre con revisión humana posterior.
- Integración en asistentes de IDE: mediante la plantilla de chat, puede ofrecerse como sugerencia contextual de parche dentro de editores, aunque con latencia limitada por el hardware.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre el modelo base en modo normal y el modelo afinado y cuantizado. Los datos son los siguientes:

| Metrica | Modelo base (modo normal) | Modelo RepoFix-AI (afinado y cuantizado) |
|---|---|---|
| Precision | 100.0% | 100.0% |
| Velocidad | 1.62 tok/s (21025.9 ms) | 3.07 tok/s (22178.3 ms) |
| Generacion de tokens | 34 tokens | 68 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La métrica de precisión del 100% en ambos modelos carece de descripción del conjunto de evaluación y debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se entrena con 4 bits NF4 en 4 GB, pero para inferencia con el modelo base en fp16 se requieren aproximadamente 3-4 GB; con cuantización GGUF de 4 bits puede bajar a unos 1-2 GB.
- GPU recomendadas: RTX 3050 (4 GB) es suficiente para el adaptador cuantizado; RTX 4090, A100 o H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más (RTX 3050, RTX 3060, GTX 1660 con cuantización).
- Opciones de despliegue: PEFT + transformers, llama.cpp u Ollama mediante el archivo GGUF incluido, y vLLM o TGI si se fusiona el adaptador con el base.
- Latencia y throughput estimados: según la model card, 3.07 tok/s en el hardware de referencia (RTX 3050), lo que indica un rendimiento bajo para producción a gran escala.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepoFix AI (este) | 1.54B (base) + adaptador | no disponible (base 32k) | Reparacion de codigo / diffs | no disponible | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1.54B | 32.768 tokens | Codigo general e instrucciones | Apache 2.0 (segun el base) | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Codigo general | Llama 2 Community | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16.384 tokens | Codigo general | DeepSeek License | Hugging Face |

La comparativa se basa en características públicas de los modelos base; no se dispone de datos de rendimiento comparativo del adaptador frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada, lo que impide confirmar si el uso comercial está permitido; debe consultarse al autor antes de usarlo en producción.
- El modelo solo soporta inglés según la model card, lo que limita su uso en entornos en castellano.
- La pérdida de entrenamiento de 1.8565 y un único punto de evaluación no permiten garantizar calidad consistente en repositorios diversos.
- El benchmark de precisión del 100% carece de descripción del conjunto de prueba y no es extrapolable.
- Riesgo de alucinación en la generación de diffs: puede producir parches sintácticamente válidos pero semánticamente incorrectos, por lo que requiere revisión humana.
- El throughput de 3.07 tok/s en el hardware de referencia es bajo para aplicaciones interactivas.
- Al ser un adaptador PEFT, requiere cargar el modelo base, lo que duplica el consumo de memoria frente a un modelo fusionado.
- No se documentan sesgos específicos ni evaluaciones de seguridad.
- La ventana de contexto efectiva para la tarea de reparación no está validada por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/gopichand55k/repofix-qwen25-coder-1.5b-qlora-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio PEFT: https://github.com/huggingface/peft
- Documentación de QLoRA: https://arxiv.org/abs/2305.14314
