# IDINN/ohmysecured

## Resumen

ohmysecured es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B, desarrollado por el usuario IDINN y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) construido sobre la arquitectura transformer decoder-only de la familia Qwen2. El punto de partida declarado es la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit`), y el entrenamiento se realizó con la librería Unsloth junto con TRL de Hugging Face, lo que según el autor permitió un entrenamiento el doble de rápido.

La relevancia de este modelo es limitada y muy específica: se trata de un experimento de ajuste fino de un modelo pequeño, orientado a conversación y declarado únicamente para inglés. No se documentan en la model card ni el dataset de entrenamiento, ni el objetivo concreto del ajuste, ni resultados de evaluación. El nombre "ohmysecured" sugiere un posible enfoque en seguridad, pero no hay información pública que lo confirme.

Por su tamaño (1,5B), el modelo es adecuado para despliegues con recursos limitados, incluyendo GPU de consumo, y para tareas de generación de texto conversacional donde no se requiera un razonamiento complejo ni un contexto muy extenso. No obstante, al carecer de benchmarks publicados y de documentación detallada, debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | El modelo base de partida estaba cuantizado en 4 bits (bnb-4bit); los pesos publicados son safetensors. No se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2, un transformer decoder-only con atención de múltiples cabezas, normalización RMSNorm y activación SwiGLU, en su variante de 1,5 mil millones de parámetros. El ajuste fino se realizó partiendo de la versión de Unsloth cuantizada en 4 bits (`unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit`), utilizando la propia librería Unsloth combinada con TRL de Hugging Face. La model card indica que el entrenamiento fue "2x más rápido" gracias a Unsloth, pero no especifica el número de tokens de entrenamiento, la composición del dataset, la técnica de ajuste (LoRA, QLoRA, full fine-tuning) ni si se aplicaron etapas de RLHF o DPO.

No se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el entrenamiento. Tampoco se indica si el modelo conserva las capacidades del Qwen2.5 original o si el ajuste las ha modificado, ni se detalla el proceso de alineación. La información disponible es insuficiente para evaluar la calidad o el propósito real del ajuste.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento básico y respuesta a instrucciones, en la medida en que el ajuste fino no las haya degradado (no verificado).
- Capacidad de código y matemáticas limitada por el tamaño del modelo base; no se documenta un refuerzo específico en estas áreas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen2.5 es multilingüe; el ajuste podría haber reducido esta capacidad.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: el modelo, con 1,5B parámetros, puede ejecutarse en una GPU de consumo y servir como base para probar pipelines de diálogo antes de escalar a modelos mayores.
- Experimentación académica con ajuste fino: sirve como ejemplo de flujo Unsloth + TRL para investigadores que quieran reproducir el proceso de fine-tuning de un modelo pequeño.
- Generación de texto en entornos con recursos limitados: adecuado para despliegues en dispositivos con poca VRAM donde un modelo de 7B o superior no cabría.
- Filtrado o clasificación de texto simple en inglés: puede emplearse para tareas de etiquetado o resumen de fragmentos cortos, siempre que se valide su calidad.
- Chatbots de dominio acotado: si el ajuste se orientó a un dominio específico (no documentado), podría usarse en ese nicho concreto, previa evaluación.
- Base para experimentos de seguridad: dado el nombre del modelo, podría emplearse como punto de partida para estudiar comportamientos de rechazo o filtrado, aunque no hay evidencia documentada de ello.
- Educación y demos: útil para talleres o demostraciones de fine-tuning con Unsloth en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 (1,5B parámetros × 2 bytes), y en torno a 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo (GTX 1650 en adelante con cuantización, RTX 3060 o superior en fp16).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), llama.cpp y Ollama mediante conversión a GGUF, y vLLM para serving de mayor throughput.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| IDINN/ohmysecured | ~1,5B | No disponible | Apache 2.0 | Hugging Face | Ajuste fino sin benchmarks publicados |
| Qwen2.5-1.5B (Alibaba) | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo base, con benchmarks publicados y soporte multilingüe |
| Llama 3.2 1B (Meta) | ~1,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face | Modelo base de tamaño similar, con evaluación publicada |
| SmolLM2-1.7B (Hugging Face) | ~1,7B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña con benchmarks publicados |

La comparación directa con el modelo base Qwen2.5-1.5B es la más relevante: ohmysecured no documenta mejoras medibles sobre él, por lo que en ausencia de evaluación debería preferirse el modelo original para producción.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia de que el ajuste fino mejore al modelo base; podría incluso degradarlo.
- Documentación mínima: se desconoce el dataset, la técnica de ajuste, el número de tokens y el propósito del modelo.
- Riesgo de alucinación: inherente a los modelos de 1,5B, especialmente en tareas de razonamiento o conocimiento factual.
- Sesgos: no documentados; el modelo base Qwen2.5 presenta sesgos conocidos que el ajuste no corrige necesariamente.
- Limitación de idioma: declarado solo para inglés; el uso en castellano no está soportado oficialmente.
- Contexto: no se confirma la ventana de contexto efectiva tras el ajuste; podría ser inferior a la del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo.
- Nombre del modelo ("ohmysecured"): sugiere un posible enfoque en seguridad no verificado; no debe asumirse que filtra contenido dañino.
- Fecha de creación futura (2026-11-30): inconsistencia en los metadatos que conviene tener en cuenta al evaluar la procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IDINN/ohmysecured
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Librería TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo Qwen2.5-1.5B original: https://huggingface.co/Qwen/Qwen2.5-1.5B
