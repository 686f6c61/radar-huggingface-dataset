# Databeeg/Beegy-Bilge-9B-Instruct-BF16

## Resumen
Beegy-Bilge-9B-Instruct-BF16 es un ajuste de instrucciones (SFT) de 9B parámetros desarrollado por Databeeg sobre el modelo base BILGEM-AI/Bilge-9B-base, un modelo turco publicado por TÜBİTAK BİLGEM. Está orientado a generación de texto en turco e inglés, con especial atención a chat, seguimiento de instrucciones, tool calling, function calling, salida estructurada y flujos de agentes. Es relevante para la comunidad hispanohablante interesada en modelos no ingleses y para desarrolladores que necesitan un modelo de tamaño medio con buenas prestaciones en turco yendo más allá de los modelos genéricos multilingües. El repo contiene pesos en safetensors en BF16 (18,1 GB) y la librería de referencia es transformers, con compatibilidad con text-generation-inference y endpoints. La model card reporta una mejora sustancial sobre el modelo base: macro promedio del 71,91 % frente al 59,29 % del base en ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag `qwen3`; detalles finos no disponibles) |
| Parametros totales | 9B (nombre del modelo; recuento exacto no disponible) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el repo; otras cuantizaciones (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | Turco (`tr`) e ingles (`en`) |
| Licencia | `bilge-community-1.0` (licencia personalizada "other") |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento
La información disponible indica que el modelo se basa en la familia Qwen3 (tag `qwen3`) con 9B parámetros totales, afinado por Databeeg a partir de BILGEM-AI/Bilge-9B-base. El ajuste se ha realizado mediante SFT con adaptadores QLoRA (tags `qlora`, `sft`) y posterior conversión a BF16. La model card menciona el uso de datos sintéticos (`synthetic-data`) y etiquetas orientadas a salida JSON y flujos de agentes. No se detalla la composición exacta del dataset de instrucciones, el número de tokens de entrenamiento, ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.) más allá del propio pipeline de ajuste.

## Capacidades
- Generación de texto y conversación multi-turno en turco e inglés.
- Seguimiento de instrucciones orientado a chat (`instruct`, `chat`).
- Tool calling y function calling.
- Producción de salida estructurada tipo JSON (`structured-output`, `json`).
- Soporte para flujos de agentes y razonamiento multi-paso (`agent`).
- Razonamiento matemático elemental y de opción múltiple (evaluado en GSM8K-TR, ARC-Challenge-TR).
- Comprensión lectora y cultura general (evaluado en HellaSwag-TR, PIQA-TR, XCOPA).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso
- Atención al cliente en turco: el modelo puede sostener conversaciones multi-turno con instrucciones conversacionales, ya que está afinado sobre datos de chat y responde con formato consistente. La longitud exacta de contexto no está declarada, por lo que conviene validar el máximo soportado antes de producción.
- Asistentes con salida JSON: gracias al énfasis en `structured-output` y `json`, encaja en backend de agentes que necesitan respuestas parseables para orquestar APIs internas.
- Integración con herramientas y function calling: puede utilizarse como planificador en pipelines que invocan APIs mediante tool calling, muy relevante para sistemas de automatización en turco.
- Chatbots bilingües turco-inglés para e-commerce: cubre atención y clasificación de consultas en ambos idiomas con un único modelo.
- Educación y refuerzo académico en turco: los resultados en ARC-Challenge-TR (72,87 %) y GSM8K-TR (67,10 %) lo hacen adecuado para tutores básicos de ciencias y matemáticas con respuestas guiadas.
- Procesamiento documental en turco: extracción y estructuración de información desde texto libre hacia JSON para ERPs y back-offices.
- Sistemas de razonamiento de opción múltiple: útil en generación de exámenes o clasificación de preguntas en turco, con prompts cortos y temperatura 0.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (instruct BF16 evaluado con temperatura 0, sin ejemplos, cada pregunta como mensaje de usuario independiente; respuestas que no cumplan el formato se cuentan como incorrectas):

| Test | Preguntas | Beegy-Bilge-9B-Instruct | Bilge-9B-base |
|---|---|---|---|
| ARC-Challenge-TR | 1.172 | 72,87 % | 54,35 % |
| GSM8K-TR | 1.319 | 67,10 % | 51,48 % |
| HellaSwag-TR | 1.554 | 72,27 % | 58,40 % |
| PIQA-TR | 1.838 | 75,41 % | 72,91 % |
| Macro promedio | 5.883 | 71,91 % | 59,29 % |

Notas del autor: los puntajes del modelo base provienen de la model card de BILGEM-AI/Bilge-9B-base y pueden haberse medido con metodologías distintas. La model card también incluye resultados adicionales en XCOPA, pero el listado completo no está disponible en la información proporcionada. No se han publicado resultados comparativos frente a otros modelos de terceros.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 18–20 GB para pesos y overhead, lo que excluye GPUs consumer de 16 GB en BF16 puro.
- Cuantización a 8 bits (int8) o 4 bits (no oficialmente publicada en el repo): permitiría ejecución en GPUs de 12–16 GB como RTX 4080/4090, aunque no se ofrecen cuantizaciones en la información disponible.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para BF16 en producción; RTX 4090 (24 GB) es viable para BF16 con gestión cuidadosa de la ventana de contexto.
- Despliegue: transformers y text-generation-inference son oficialmente compatibles (tags `text-generation-inference`, `endpoints_compatible`). Opciones como vLLM, llama.cpp y Ollama no están indicadas explícitamente en la información proporcionada; dado el formato safetensors + transformers, vLLM suele ser compatible pero no está confirmado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Beegy-Bilge-9B-Instruct-BF16 | 9B | no disponible | bilge-community-1.0 | Hugging Face (Databeeg) |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | no disponible en la informacion proporcionada | Hugging Face (BILGEM-AI) |
| Modelos 9B genericos (Qwen3-8B, Llama 3.1 8B) | 8B aprox. | no disponible | distintas | Hugging Face |

La comparativa rigurosa frente a otros modelos de la misma categoría no está disponible en la información proporcionada. El referente más directo es el modelo base Bilge-9B-base, con el que se reporta una mejora de +12,6 puntos porcentuales en el promedio macro.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados explícitamente por el autor; el modelo se ha afinado con datos sintéticos, por lo que pueden aparecer sesgos derivados de los generadores usados.
- Riesgo de alucinación: inherente a modelos de 9B en SFT; conviene validar salidas estructuradas antes de uso productivo.
- Limitaciones de idioma: el ajuste y los benchmarks se orientan a turco e inglés; el rendimiento en castellano u otros idiomas no está medido ni garantizado.
- Longitud de contexto: no declarada en la información disponible; en caso de cargas largas conviene experimentar antes de fijar el valor en producción.
- Licencia: `bilge-community-1.0` es una licencia personalizada (`other`); conviene revisar el fichero LICENSE antes de uso comercial, dado que las condiciones específicas no están resumidas en la información proporcionada.
- Modelo recién publicado (25/12/2026) con 171 descargas y 1 like en el momento del registro: conviene evaluarlo en tareas propias antes de sustituir modelos en producción.
- Etiquetas think y modo de razonamiento: no se documentan en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Databeeg/Beegy-Bilge-9B-Instruct-BF16
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Benchmarks del base: https://huggingface.co/BILGEM-AI/Bilge-9B-base#benchmark-results
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
- Dataset HellaSwag-TR: https://huggingface.co/datasets/BILGEM-AI/HellaSwag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset XCOPA (referenciado en la model card): https://huggingface.co/datasets/cambridgeltl/xcopa
