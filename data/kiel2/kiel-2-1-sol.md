# kiel2/Kiel-2.1-Sol

## Resumen

Kiel-2.1-Sol es un modelo de lenguaje conversacional de tipo causal (transformer) desarrollado por KielTech, obtenido mediante ajuste fino supervisado (SFT) con LoRA sobre `meta-llama/Llama-3.2-3B-Instruct`. Su propósito es servir como el nivel de texto de la API de producción de KielTech, priorizando velocidad de ejecución y coherencia en diálogo multi-turno para despliegues serverless de bajo coste (por ejemplo, arquitecturas RunPod serverless).

El modelo hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct (3.000 millones de parámetros aproximados, según el modelo base), con una ventana de contexto de 128.000 tokens también heredada del modelo base. Está orientado exclusivamente a inglés y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

Su relevancia actual radica en que ofrece una alternativa ligera y de bajo coste computacional para tareas de conversación e instrucciones, con pesos disponibles en safetensors y GGUF, y compatibilidad con `transformers` y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3B (aproximado, segun el modelo base; no verificado en la ficha) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | 4-bit (BitsAndBytes, segun el ejemplo de la model card); pesos GGUF disponibles |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2.1-Sol es un transformer causal denso derivado de `meta-llama/Llama-3.2-3B-Instruct`. El ajuste se realizó mediante SFT (supervised fine-tuning) con LoRA, usando las librerías `trl` y `transformers`, según las etiquetas del repositorio. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases adicionales de RLHF o DPO.

No se documentan innovaciones técnicas propias más allá del ajuste fino: el modelo conserva la arquitectura estándar de Llama 3.2 (atención con RoPE, GQA y tokenizador de Llama 3), y la model card recomienda cargarlo en 4 bits con `BitsAndBytesConfig(load_in_4bit=True)` para reproducir el entorno de la API de producción.

## Capacidades

- Generación de texto y conversación multi-turno con seguimiento de instrucciones.
- Diálogo de asistente coherente orientado a la API de KielTech.
- Parsing de datos estructurados (mencionado en la model card como uso directo).
- Tareas de instruction-following en inglés.
- Compatibilidad con plantillas de chat de Llama (`apply_chat_template`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés gracias a su ventana de contexto heredada de 128.000 tokens, suficiente para mantener historial extenso de diálogo.
- Despliegue serverless de bajo coste: su tamaño de 3B permite ejecutarse en arquitecturas serverless (RunPod, según la model card) con cuantización 4-bit, reduciendo el coste por petición.
- Parsing de datos estructurados: la model card lo cita explícitamente como uso directo, útil para extraer campos de texto libre y devolver respuestas estructuradas en pipelines backend.
- Asistente conversacional embebido en productos: integrable vía FastAPI (backend de KielTech) o mediante `transformers` con plantilla de chat de Llama para respuestas de asistente.
- Prototipado rápido de aplicaciones de chat: al caber en GPU de consumo con cuantización 4-bit, sirve para iterar sobre prompts y flujos conversacionales antes de pasar a modelos mayores.
- Clasificación y reescritura de texto en inglés: tareas de instruction-following simples (resúmenes, reformulaciones, respuestas a preguntas) con latencia baja en entornos de producción ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16 para un modelo de 3B; alrededor de 2-3 GB con cuantización 4-bit (BitsAndBytes) o GGUF Q4.
- GPU recomendadas: RTX 3060/4060 (12 GB o 8 GB con cuantización), RTX 4090, A10G, L4, A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización 4-bit o GGUF.
- Opciones de despliegue: `transformers` (con BitsAndBytes), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp/Ollama mediante los pesos GGUF del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kiel-2.1-Sol | 3B (aprox.) | 128.000 tokens | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Llama 3.2 3B Instruct (modelo base) | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face |

Nota: los datos de Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct corresponden a conocimiento general de esos modelos y no a información verificada en esta búsqueda; el rendimiento comparativo de Kiel-2.1-Sol no está documentado con benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2; la model card no documenta evaluaciones de sesgo específicas.
- Riesgo de alucinación: la propia model card advierte de posibles alucinaciones y recomienda no usarlo en escenarios que exijan factualidad absoluta sin RAG.
- Sesgo temporal: existe un knowledge cutoff heredado del modelo base, no especificado en la ficha.
- Sensibilidad al prompt: la model card señala sensibilidad al fraseo del prompt.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Llama 3.2 conviene revisar también los términos de la licencia de Llama 3.2 Community License aplicables al modelo base.
- Uso fuera de alcance: la model card desaconseja automatización de alto riesgo sin supervisión humana y generación de contenido malicioso.
- El tamaño del repositorio (23,4 GB) es superior al esperado para un modelo de 3B, probablemente por incluir múltiples formatos de pesos (safetensors y GGUF); no se debe inferir el tamaño del modelo a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2.1-Sol
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
