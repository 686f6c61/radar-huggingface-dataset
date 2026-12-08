# CBA-Research/GameScaling-9B-S3-FP8

## Resumen

GameScaling-9B-S3-FP8 es una versión cuantizada en FP8 del modelo GameScaling-9B-S3, un fine-tuning por preentrenamiento continuado del modelo base Qwen/Qwen3.5-9B desarrollado por el equipo de investigación de miHoYo (Honkai AI R&D Team) en colaboración con la Universidad de Tsinghua, la Universidad de la Academia China de Ciencias, la Universidad de Hong Kong, la Universidad Nacional de Singapur y la Universidad de Pekín. El modelo está diseñado específicamente como agente encarnado (embodied agent) para operar en entornos de videojuegos mediante control de teclado y ratón.

La relevancia de esta ficha concreta radica en que el checkpoint FP8 no fue publicado por los autores originales: CBA-Research lo ha generado y redistribuido para facilitar su uso en experimentos que requieren menor huella de memoria. El modelo conserva la arquitectura multimodal image-text-to-text del Qwen3.5-9B original, con 9.409.813.744 parámetros totales, y está orientado a la toma de decisiones secuenciales en mundos virtuales diversos.

Al tratarse de un fine-tuning de Qwen3.5-9B, hereda las capacidades conversacionales y de razonamiento del modelo base, pero su especialización principal es la interacción con entornos de juego mediante observaciones visuales y acciones de teclado/ratón. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto. El proceso de entrenamiento consistió en un preentrenamiento continuado (continued pre-training) sobre datos de interacción en videojuegos, tal como indica el título del trabajo "Scaling in Games: Continued Pre-Training for Embodied Agents in Diverse Virtual Worlds". El objetivo es que el modelo aprenda a mapear observaciones visuales del estado del juego y el historial de acciones a comandos de teclado y ratón, actuando como un agente encarnado.

La model card original no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal reside en el enfoque de escalado mediante preentrenamiento continuado en múltiples mundos virtuales, lo que busca generalización entre distintos juegos. La versión FP8 aquí descrita es una conversión realizada por CBA-Research usando compressed-tensors, sin entrenamiento adicional, para reducir los requisitos de memoria en inferencia.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.5-9B.
- Procesamiento de imágenes (image-text-to-text): interpreta capturas de pantalla del juego como observación del entorno.
- Control de teclado y ratón: genera secuencias de acciones discretas para interactuar con videojuegos.
- Razonamiento multi-paso orientado a agentes encarnados: planificación de acciones a partir del estado visual y el historial.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio o visión más allá de image-text-to-text: no disponible.

## Casos de uso

- Investigación en agentes encarnados: el modelo sirve como política de control para agentes que deben navegar y actuar en entornos de videojuego, permitiendo estudiar generalización entre distintos mundos virtuales.
- Automatización de pruebas de juego (game QA): un agente basado en este modelo puede ejecutar secuencias de acciones para reproducir bugs o validar mecánicas de juego sin intervención humana.
- Generación de demostraciones sintéticas: el modelo puede producir trayectorias de acciones etiquetadas a partir de observaciones visuales, útiles para entrenar otros agentes o para aumentar datasets.
- Benchmarking de modelos multimodal-agente: al estar disponible en FP8, permite evaluar el rendimiento de Qwen3.5-9B en tareas de control en juegos con menor coste de VRAM.
- Prototipado de asistentes de juego: integración en herramientas que sugieren acciones al jugador o automatizan tareas repetitivas en entornos controlados.
- Estudio de cuantización FP8 en tareas de agente: comparar el rendimiento del checkpoint FP8 frente al modelo original en precisión de acciones y coherencia de planificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 9,4 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 16-24 GB para contexto moderado.
- GPU recomendadas: NVIDIA A100, H100, L40S para producción; RTX 4090 (24 GB) puede alojar el modelo en FP8 con contexto limitado.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 4080 (16 GB) con cuantización adicional o contexto reducido; en GPUs de 12 GB requeriría cuantizaciones más agresivas no incluidas en este repo.
- Opciones de despliegue: transformers (nativo), vLLM (soporte de compressed-tensors FP8), TGI, y potencialmente llama.cpp si se convierte a GGUF (no incluido).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GameScaling-9B-S3-FP8 | 9,4B | no disponible | Apache 2.0 | Hugging Face (CBA-Research) | FP8, agente de juego |
| GameScaling-9B-S3 (original) | 9,4B | no disponible | Apache 2.0 | Hugging Face (THUSI-Lab) | Pesos sin cuantizar |
| Qwen3.5-9B (base) | ~9B | no disponible | Apache 2.0 | Hugging Face (Qwen) | Modelo generalista multimodal |
| GameScaling-2B-S3 | ~2B | no disponible | Apache 2.0 | Hugging Face (THUSI-Lab) | Versión menor de la misma familia |

## Limitaciones y advertencias

- El modelo está especializado en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Al ser un fine-tuning para agentes de juego, puede degradar capacidades generales de conversación o razonamiento respecto al Qwen3.5-9B original.
- Riesgo de alucinación en la planificación de acciones: puede generar comandos inválidos o incoherentes con el estado visual del juego.
- La cuantización FP8 puede introducir pérdida de precisión respecto al checkpoint original; no se han publicado evaluaciones comparativas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y CBA-Research no está afiliado a los autores originales.
- No se especifican sesgos conocidos ni limitaciones de contexto; se recomienda validar en el entorno de destino antes de producción.
- La model card original no detalla el dataset de entrenamiento, lo que dificulta evaluar sesgos o cobertura de dominios.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/CBA-Research/GameScaling-9B-S3-FP8
- Modelo original (THUSI-Lab): https://huggingface.co/THUSI-Lab/GameScaling-9B-S3
- Paper (arXiv): https://arxiv.org/abs/2610.28698
- Daily Paper: https://huggingface.co/papers/2610.28698
- GitHub: https://github.com/THUSI-Lab/GameScaling
- Project page: https://gamescaling.github.io
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
