# KaranDevda/samjho-1.5b-gguf

## Resumen

Samjho 1.5B es un ajuste fino mediante LoRA de Qwen2.5-1.5B-Instruct, desarrollado por KaranDevda y orientado a una tarea muy concreta: la clasificación de intenciones (intent classification) y la extracción de slots en conversaciones de call center en hinglish, hindi e inglés. El modelo parte de la base instructiva de Qwen2.5 con 1.543.714.304 parámetros y se distribuye fusionado y cuantizado en formato GGUF Q4_K_M, lo que lo hace manejable en hardware modesto.

La relevancia del modelo reside en su especialización: en lugar de competir como modelo generalista, se posiciona como un componente de pipeline para sistemas de atención telefónica automatizada que necesitan identificar la intención del usuario (de un conjunto fijo de 12 intenciones) y extraer los slots asociados, devolviendo JSON válido en el 99,3% de los casos según el autor. Sobre un conjunto de test bloqueado de 278 ejemplos reporta un macro-F1 de intención de 0,876, un F1 de slots de 0,739 y un recall de handoff (derivación a humano) del 95,7%.

El modelo se publica con licencia Apache 2.0 y un tamaño de repositorio de 1,0 GB. Es un artefacto pequeño, de un solo dominio y con datos de entrenamiento mayoritariamente generados por IA, lo que conviene tener en cuenta antes de llevarlo a producción fuera del ámbito para el que fue diseñado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el autor menciona tambien una variante MLX 4-bit fusionada |
| Idiomas soportados | Hinglish, hindi e ingles (segun tags y descripcion) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M); variante MLX 4-bit mencionada |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El adaptador LoRA se ha fusionado con los pesos base y el resultado se ha cuantizado a Q4_K_M en formato GGUF. El autor menciona además una variante fusionada en MLX de 4 bits, cuyos resultados de evaluación son prácticamente idénticos a los del GGUF (macro-F1 de intención 0,877 frente a 0,876).

La tarea de entrenamiento es la clasificación de intenciones y la extracción de slots en el dominio de llamadas telefónicas, con un conjunto cerrado de 12 intenciones. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; sí advierte de que los datos son en su mayoría generados por IA y de que el modelo cubre un único dominio. La evaluación se realizó sobre un conjunto de test bloqueado de 278 ejemplos.

## Capacidades

- Clasificación de intenciones en un conjunto fijo de 12 categorías dentro del dominio de call center.
- Extracción de slots (entidades asociadas a la intención) a partir del turno del usuario.
- Generación de salida estructurada en JSON, con una tasa de JSON válido del 99,3% según el autor.
- Detección de casos que requieren derivación a un agente humano (handoff), con un recall reportado del 95,7%.
- Comprensión multilingüe limitada a hinglish, hindi e inglés.
- Conversación multi-turno heredada del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de tool calling y function calling: no confirmado en la model card; disponible potencialmente por herencia del base, pero no verificado tras el ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Enrutamiento de llamadas en un call center: el modelo clasifica la intención del usuario entre las 12 categorías fijas y permite dirigir la llamada al departamento adecuado sin intervención humana.
- Extracción de datos de la conversación: a partir del turno del cliente, el modelo devuelve un JSON con los slots relevantes (por ejemplo, número de pedido o motivo de la reclamación), que se puede volcar directamente a un CRM.
- Detección de derivación a humano: con un recall de handoff del 95,7%, el modelo sirve como filtro para escalar a un agente las conversaciones que no puede resolver el sistema automático.
- Asistencia a agentes en tiempo real: el modelo puede sugerir la intención detectada y los datos extraídos al agente humano durante la llamada, reduciendo el tiempo de gestión.
- Preprocesado en pipelines de analítica de voz: transcritas las llamadas, el modelo etiqueta intención y slots para alimentar dashboards de calidad y volumen por tipo de consulta.
- Prototipado rápido en entornos con recursos limitados: al ser un GGUF Q4_K_M de 1,0 GB, se puede desplegar en una estación de trabajo o en un contenedor pequeño para validar el flujo antes de invertir en infraestructura mayor.
- Filtrado y clasificación por lotes de transcripciones históricas: el modelo procesa grandes volúmenes de texto de llamadas para etiquetar intenciones de forma masiva.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test bloqueado de 278 ejemplos:

| Metrica | GGUF Q4_K_M | MLX 4-bit fusionado |
|---|---|---|
| Macro-F1 de intencion | 0,876 | 0,877 |
| F1 de slots | 0,739 | no disponible |
| JSON valido | 99,3% | no disponible |
| Recall de handoff | 95,7% | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-1,5 GB para el GGUF Q4_K_M (tamaño del repositorio de 1,0 GB), más el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM; también funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. La variante MLX 4-bit está pensada para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samjho 1.5B (GGUF) | 1,54 B | no disponible | Intent + slots en hinglish/hindi/ingles | Apache 2.0 | Hugging Face (GGUF) |
| Qwen2.5-1.5B-Instruct | 1,54 B | no disponible | Modelo generalista instructivo | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,49 B | no disponible | Modelo generalista instructivo | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en clasificación de intenciones para hinglish no está disponible en la información proporcionada. Frente al modelo base, Samjho 1.5B ofrece una salida estructurada y una especialización en el dominio de call center, a costa de perder generalidad.

## Limitaciones y advertencias

- Modelo pequeño (1,54 B parámetros) y con datos de entrenamiento mayoritariamente generados por IA, lo que puede limitar la robustez ante distribuciones reales de lenguaje.
- Cobertura restringida a 12 intenciones fijas y a un único dominio (call center); fuera de ese ámbito el rendimiento no está evaluado.
- El F1 de slots de 0,739 es moderado: la extracción de entidades puede requerir validación adicional en producción.
- Riesgo de alucinación en la generación de JSON y slots, aunque el autor reporta un 99,3% de JSON válido.
- Idiomas limitados a hinglish, hindi e inglés; no se garantiza el comportamiento en otras lenguas.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta una auditoría de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribución y las condiciones del modelo base Qwen2.5.
- La model card no especifica la longitud de contexto efectiva tras el ajuste; no asumir la del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaranDevda/samjho-1.5b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
