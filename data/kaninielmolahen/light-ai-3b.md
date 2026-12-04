# kaninielmolahen/LIGHT-AI-3B

## Resumen

LIGHT-AI-3B es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-3B-Instruct de Alibaba Cloud, publicado por el desarrollador independiente identificado como LIGHT (Telegram: @X_I8_6). El modelo conserva la arquitectura transformer decoder-only de Qwen2 y sus 3.085.938.688 parámetros, pero incorpora una LoRA fusionada en los pesos para dotar al modelo de una identidad propia ("LIGHT AI") sin necesidad de system prompt, además de reforzar el estilo de código, el manejo de errores y la escritura creativa.

El modelo se distribuye en safetensors y GGUF, con licencia qwen-research (uso exclusivamente no comercial o de investigación). Su relevancia es limitada: se trata de un fine-tune comunitario de un modelo base pequeño (3B) orientado a generación de texto, código y escritura creativa, con 341 descargas y sin métricas de rendimiento publicadas.

No hay información sobre idiomas soportados más allá de los heredados del modelo base, ni sobre el volumen o composición exacta del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-3B-Instruct) |
| Tipos de cuantizacion | GGUF (disponible en el repo); el base soporta cuantizaciones estandar de llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License Agreement), solo uso no comercial |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, con 3.085.938.688 parámetros totales, heredado íntegramente de Qwen2.5-Coder-3B-Instruct. Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos, de modo que la inferencia no requiere adaptadores adicionales.

Según la model card, el ajuste se realizó con un "small custom dataset" combinado con datasets públicos de código y escritura. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Los objetivos declarados del fine-tune son tres: dar identidad propia al modelo sin system prompt, mejorar el estilo de código, el diseño y el manejo de errores, y reforzar la escritura creativa. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto general y conversación multi-turno (pipeline text-generation, chat template de Qwen).
- Generación y asistencia en código, con énfasis declarado en estilo, diseño y manejo de errores.
- Escritura creativa.
- Identidad propia integrada en los pesos ("LIGHT AI"), sin necesidad de system prompt.
- Herencia del comportamiento de seguridad del modelo base.
- Soporte de tool calling / function calling: no documentado explícitamente en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente de código en local: al derivar de Qwen2.5-Coder-3B-Instruct y estar disponible en GGUF, puede ejecutarse en estaciones de trabajo sin GPU dedicada para autocompletado, revisión de estilo y sugerencias de manejo de errores en proyectos pequeños.
- Generación de borradores de escritura creativa: el fine-tune refuerza este dominio, por lo que resulta adecuado para prototipos de relatos, descripciones o textos de ficción en entornos de investigación.
- Chat conversacional experimental: la identidad integrada permite desplegar un asistente con personalidad definida sin depender de un system prompt, útil en demos y pruebas de concepto.
- Evaluación comparativa de fine-tunes: sirve como caso de estudio para investigadores que analizan el efecto de fusionar LoRA en modelos de 3B sobre estilo y comportamiento.
- Educación y experimentación: su tamaño reducido y licencia de investigación lo hacen apropiado para aulas y laboratorios que exploran ajuste fino y cuantización.
- Prototipado rápido en pipelines de transformers o TGI: la compatibilidad con text-generation-inference y endpoints permite integrarlo en entornos de prueba sin infraestructura pesada.
- No se recomienda para producción comercial: la licencia qwen-research restringe el uso a fines no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en FP16/BF16 (3,09B parámetros); alrededor de 2-3 GB en cuantización GGUF Q4.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con concurrencia; RTX 4090 o RTX 3090 para FP16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en FP16; en GPUs de 8 GB mediante GGUF cuantizado.
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp y Ollama (vía GGUF), vLLM (compatible con arquitectura Qwen2).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LIGHT-AI-3B | 3,09B | no disponible | qwen-research (no comercial) | Hugging Face, safetensors y GGUF |
| Qwen2.5-Coder-3B-Instruct | 3,09B | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face, amplia adopción |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3,21B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, amplia adopción |

Nota: los datos de contexto y licencia de los modelos comparados corresponden a sus especificaciones oficiales; el contexto de LIGHT-AI-3B no se documenta en la información proporcionada y se asume heredado del base.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial (investigación o evaluación); el uso comercial requiere licencia de Alibaba Cloud.
- Modelo de 3B parámetros: puede cometer errores; el propio autor recomienda revisar el código generado antes de ejecutarlo.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en razonamiento complejo y matemáticas.
- Dataset de ajuste no documentado en detalle: no se conoce su composición ni el volumen de tokens, lo que dificulta evaluar sesgos introducidos.
- Idiomas soportados no especificados; el comportamiento multilingüe depende del base y no está verificado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Adopción muy baja (341 descargas, 0 likes) y autor individual: menor garantía de mantenimiento o soporte.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaninielmolahen/LIGHT-AI-3B
- Modelo base Qwen2.5-Coder-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
