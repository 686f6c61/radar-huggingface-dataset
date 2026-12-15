# Kc654321/llama-3-70B-instruct-uncensored

## Resumen
`Kc654321/llama-3-70B-instruct-uncensored` es un ajuste fino (fine-tune) del modelo instructivo Llama 3 70B de Meta, derivado específicamente del checkpoint cuantizado en 4 bits de Unsloth (`unsloth/llama-3-70b-Instruct-bnb-4bit`). El autor lo publica bajo el identificador de usuario Kc654321 (firmado como "Dogge" en la model card) y lo etiqueta como "uncensored", es decir, orientado a reducir los rechazos del modelo base ante peticiones sensibles.

El modelo conserva la arquitectura y el tamaño completos de Llama 3 70B (70.553.706.496 parámetros según los metadatos del Hub), por lo que hereda la ventana de contexto y las capacidades multilingües del original, aunque la model card declara únicamente inglés (`en`). El ajuste se realizó con SFT mediante Unsloth y la librería TRL de Hugging Face, un pipeline que permite entrenar más rápido y con menor huella de memoria.

Su relevancia es limitada: se trata de un modelo con 0 descargas y 0 likes, publicado con una model card mínima (prácticamente sin documentación técnica, sin datos de entrenamiento ni benchmarks). Resulta útil como ejemplo de fine-tune comunitario de Llama 3 70B, pero su escasa trazabilidad y ausencia de evaluación lo hacen poco recomendable para producción sin validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3 (heredada del modelo base; no detallada en la model card) |
| Parámetros totales | 70.553.706.496 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3 70B soporta 8.192 tokens) |
| Tipos de cuantización | El checkpoint base estaba en 4 bits (bnb-4bit); el repo publica safetensors en precisión completa (141,1 GB) |
| Idiomas soportados | Inglés (`en` según la model card) |
| Licencia | Apache 2.0 (declarada en el Hub) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo es un fine-tune de Llama 3 70B Instruct, un transformer decoder-only denso de 70.553.706.496 parámetros. No se documentan cambios arquitectónicos: el autor no indica modificaciones de atención, ni de capas, ni de tokenizador. El punto de partida declarado es `unsloth/llama-3-70b-Instruct-bnb-4bit`, un checkpoint cuantizado en 4 bits publicado por Unsloth, lo que sugiere que el ajuste se realizó sobre esa versión para reducir el coste de memoria del entrenamiento.

El entrenamiento consistió en SFT (supervised fine-tuning) usando Unsloth y TRL, según la model card. No se especifica el número de tokens de entrenamiento, la composición del dataset, la existencia de etapas de RLHF o DPO, ni hiperparámetros. Tampoco se describe cómo se aplicó el supuesto "uncensoring": no hay detalle sobre el dataset de rechazo ni sobre la metodología de alineación. La única innovación mencionada es el uso de Unsloth para acelerar el entrenamiento (el autor afirma "2x faster"), lo cual es una propiedad de la herramienta, no del modelo.

## Capacidades
- Generación de texto conversacional en inglés, heredada de Llama 3 70B Instruct.
- Razonamiento y resolución de problemas de complejidad media-alta, en línea con el modelo base.
- Generación de código y matemáticas (capacidades del modelo base, no verificadas en este fine-tune).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Llama 3 (no documentado explícitamente en la model card).
- Tool calling / function calling: no documentado en la model card; el modelo base Llama 3 70B Instruct sí lo soporta.
- Comportamiento "uncensored": el autor indica que el ajuste busca reducir rechazos, pero no hay evaluación que lo respalde.
- Capacidades multilingües: la model card declara solo inglés; el modelo base es multilingüe, pero el fine-tune no documenta si lo preserva.

## Casos de uso
- Experimentación con fine-tunes comunitarios: útil para investigadores que quieran estudiar cómo el SFT con Unsloth modifica el comportamiento de rechazo de Llama 3 70B, comparando respuestas frente al modelo base.
- Evaluación de seguridad y red-teaming: el modelo puede emplearse como sujeto de pruebas en pipelines de evaluación de jailbreaks y robustez de alineación, dado su supuesto carácter "uncensored".
- Generación de texto en inglés en entornos controlados: para prototipos internos donde se necesite un modelo de 70B con respuestas menos restrictivas y no haya requisitos de auditoría.
- Investigación sobre alineación y datasets de SFT: como referencia para reproducir o contrastar metodologías de fine-tuning con TRL y Unsloth sobre checkpoints cuantizados.
- Base para nuevos fine-tunes: al publicarse en safetensors con licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores en dominios específicos.
- Despliegue con TGI o transformers: el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con infraestructura estándar de Hugging Face, útil para pruebas de integración.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (BF16/FP16): aproximadamente 140-150 GB, lo que exige múltiples GPU.
- VRAM estimada con cuantización de 8 bits: en torno a 70-80 GB.
- VRAM estimada con cuantización de 4 bits: en torno a 40-45 GB (el checkpoint base de Unsloth ya estaba en bnb-4bit).
- GPU recomendadas: para precisión completa, 2x A100 80GB o 2x H100 80GB; para 4 bits, una A100 80GB o una RTX 6000 Ada (48 GB) puede ser suficiente.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 16 GB en 4 bits sin offloading a CPU; con offloading parcial es posible pero con latencia alta.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (con cuantización), llama.cpp (requiere conversión a GGUF, no incluida en el repo). El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kc654321/llama-3-70B-instruct-uncensored | 70,55 B | No disponible (base: 8.192) | Apache 2.0 | Hub, 0 descargas | Fine-tune comunitario sin documentación ni benchmarks |
| meta-llama/Meta-Llama-3-70B-Instruct | 70,55 B | 8.192 | Llama 3 Community License | Hub oficial, ampliamente usado | Modelo base oficial, con evaluación publicada |
| unsloth/llama-3-70b-Instruct-bnb-4bit | 70,55 B | 8.192 | Apache 2.0 (según Hub) | Hub, usado como base | Checkpoint cuantizado en 4 bits del que deriva este fine-tune |
| NousResearch/Llama-3-70B-Instruct (fine-tunes comunitarios) | 70,55 B | 8.192 | Variable | Hub | Alternativas comunitarias con mayor documentación y tracción |

## Limitaciones y advertencias
- Ausencia total de documentación técnica: no hay datos de entrenamiento, hiperparámetros, dataset ni metodología de "uncensoring".
- Riesgo elevado de alucinación y de respuestas inseguras: el ajuste busca reducir rechazos, lo que puede aumentar la probabilidad de contenido dañino, sesgado o factualmente incorrecto.
- Sin benchmarks: no hay evidencia de que el fine-tune preserve las capacidades del modelo base (razonamiento, código, matemáticas).
- Idiomas: la model card declara solo inglés; el rendimiento en castellano no está garantizado.
- Licencia: aunque el Hub declara Apache 2.0, el modelo deriva de Llama 3 de Meta, cuya licencia original (Llama 3 Community License) impone restricciones adicionales; conviene verificar la compatibilidad antes de uso comercial.
- Trazabilidad mínima: 0 descargas y 0 likes, publicación sin revisión comunitaria; el autor ("Dogge" / Kc654321) no tiene historial verificable en la información disponible.
- Tamaño del repo (141,1 GB) y pesos en precisión completa: el despliegue requiere infraestructura de múltiples GPU o cuantización adicional.
- No se documenta soporte de tool calling ni de agentes en este fine-tune concreto.

## Enlaces
- Hugging Face: https://huggingface.co/Kc654321/llama-3-70B-instruct-uncensored
- Modelo base en el Hub: https://huggingface.co/unsloth/llama-3-70b-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
