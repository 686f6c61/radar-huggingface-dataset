# kemet-ai/atum-1-3b-a6

## Resumen

Atum 1 (Semi AI) es un modelo de asistente conversacional de 3.085.938.688 parámetros desarrollado por Kemet AI, obtenido mediante fine-tuning con LoRA de Qwen 2.5 3B Instruct sobre 714 ejemplos curados y posteriormente fusionado. El modelo está orientado a respuestas cortas y directas, con reconocimiento explícito de lo que no puede verificar, y cubre inglés y árabe saudí cotidiano.

Su relevancia radica en su carácter de ajuste verticalizado y reproducible: el repositorio incluye `dataset.jsonl` y `train.py`, lo que permite replicar el entrenamiento. La arquitectura base es Qwen 2 (transformer causal decoder-only) con pesos en formato safetensors, y el repositorio ocupa 6,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen 2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y arabe saudí cotidiano (segun model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen 2.5 3B Instruct, un transformer causal decoder-only de aproximadamente 3.086 millones de parámetros. El ajuste se realizó con LoRA sobre un conjunto de 714 ejemplos curados y los adaptadores se fusionaron en los pesos finales, de modo que el repositorio contiene un modelo completo listo para inferencia y no un adaptador separado.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que `dataset.jsonl` y `train.py` están incluidos en el repositorio para reproducir la ejecución, lo que constituye el principal elemento de trazabilidad del proceso de entrenamiento.

## Capacidades

- Generación de texto conversacional con preferencia por respuestas breves y directas.
- Reconocimiento explícito de límites: el modelo declara cuando no puede verificar una afirmación.
- Soporte multilingüe limitado a inglés y árabe saudí cotidiano.
- Orientado a asistencia en el contexto de la aplicación Semi AI.
- No se dispone de información sobre tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Asistente conversacional en aplicación móvil: el modelo está diseñado específicamente para la app Semi AI, con respuestas cortas que reducen el consumo de tokens y mejoran la latencia percibida en interfaces de chat.
- Atención al usuario en árabe saudí: cubre conversaciones cotidianas en dialecto saudí, útil para soporte de primer nivel dirigido a usuarios de la región.
- Respuestas con incertidumbre declarada: en dominios donde el modelo no tiene información verificable, su comportamiento entrenado de admitir lo que no puede comprobar reduce el riesgo de afirmaciones erróneas presentadas con seguridad.
- Prototipado rápido de asistentes: al ser un modelo de 3B con pesos safetensors, puede desplegarse en hardware modesto para validar flujos conversacionales antes de escalar a modelos mayores.
- Reproducción de experimentos de fine-tuning: el repositorio incluye `dataset.jsonl` y `train.py`, lo que permite reentrenar o adaptar el ajuste LoRA a otros dominios con un coste computacional bajo.
- Evaluación de ajustes LoRA de bajo presupuesto: con 714 ejemplos, sirve como referencia para medir qué mejoras de comportamiento se obtienen con conjuntos de datos pequeños y curados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): en torno a 6-7 GB para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2-2,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en FP16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: al ser un modelo Qwen 2 con pesos safetensors, es compatible con vLLM, llama.cpp (previa conversión a GGUF), Ollama y TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atum 1 (Semi AI) | 3,086B | No disponible | No disponible | Hugging Face (kemet-ai/atum-1-3b-a6) |
| Qwen 2.5 3B Instruct | ~3,1B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 (segun documentacion publica de Qwen) | Hugging Face |
| Llama 3.2 3B Instruct | ~3,2B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a los datos públicos de los modelos base; no hay información sobre el rendimiento de Atum 1 frente a ellos.

## Limitaciones y advertencias

- El ajuste se realizó sobre solo 714 ejemplos, por lo que la especialización es estrecha y puede degradar capacidades generales del modelo base fuera del dominio entrenado.
- No se especifica la licencia del modelo, lo que impide determinar si el uso comercial está permitido; debe consultarse con el autor antes de desplegarlo en producción.
- La información sobre longitud de contexto no está disponible; conviene asumir la del modelo base Qwen 2.5 3B y verificarla antes de uso en conversaciones largas.
- El soporte de idiomas se limita a inglés y árabe saudí cotidiano según la model card; el rendimiento en otros idiomas o en árabe estándar moderno no está documentado.
- No hay benchmarks publicados, por lo que no es posible evaluar de forma objetiva su calidad frente a alternativas.
- El modelo está entrenado para admitir lo que no puede verificar, pero sigue siendo susceptible de alucinación en dominios fuera de su conjunto de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/kemet-ai/atum-1-3b-a6
- Repositorio del modelo base Qwen 2.5 3B Instruct: no disponible en la información proporcionada.
