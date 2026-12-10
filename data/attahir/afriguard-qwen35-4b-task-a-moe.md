# Attahir/afriguard-qwen35-4b-task-a-MOE

## Resumen

AfriGuard-AfriQwen-MOE-Task-A es un modelo de clasificación de seguridad binaria (safe/unsafe) para prompts de usuario y respuestas de asistentes en diez lenguas africanas. Lo desarrolla Attahir Bashir Ironbaba y se construye mediante fine-tuning con LoRA sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un transformer de aproximadamente 4.000 millones de parámetros con capacidades multilingües.

Su particularidad es la arquitectura Family-Script Mixture-of-Experts: en lugar de un único adaptador compartido, emplea tres adaptadores LoRA especializados organizados por familia lingüística y sistema de escritura (afroasiático-etíope, afroasiático-latino y nigerocongoleño-latino), con un mecanismo de enrutamiento que selecciona el experto adecuado según el idioma de entrada. Esto permite especialización lingüística manteniendo una base multilingüe común.

Es relevante porque aborda un hueco concreto: la moderación de contenido y la evaluación de seguridad en lenguas africanas de bajos recursos, donde los modelos de seguridad comerciales suelen rendir mal. El modelo cubre amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú, con licencia MIT y formato PEFT, lo que facilita su integración en pipelines de evaluación de sistemas conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts a nivel de adaptadores (3 adaptadores LoRA sobre backbone compartido) |
| Parámetros totales | Aproximadamente 4.000 millones (modelo base) más los adaptadores LoRA; no se especifica el número exacto de parámetros entrenables |
| Parámetros activos | No disponible (el enrutamiento selecciona un adaptador por idioma, no un subconjunto de parámetros del backbone) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia configurada) |
| Tipos de cuantización | No disponible (el repo contiene safetensors en precisión original; compatible con cuantización estándar vía PEFT/Transformers) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptadores PEFT) más tokenizer.json y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo parte del backbone McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un transformer decoder-only de unos 4.000 millones de parámetros orientado a lenguas africanas. Sobre él se entrenan tres adaptadores LoRA independientes, cada uno especializado en un grupo de lenguas según familia y escritura: afroasiático con escritura etíope (amárico, oromo), afroasiático con escritura latina (hausa) y nigerocongoleño con escritura latina (igbo, shona, suajili, twi, wolof, yoruba, zulú). Un fichero routing_config.json determina qué experto se activa para cada idioma de entrada.

El entrenamiento se realiza sobre el dataset israel/AfriGuard, empleando todas las filas del split de entrenamiento y evaluando sobre el split de desarrollo. La tarea es clasificación binaria de seguridad (dos clases) con una longitud máxima de secuencia de 256 tokens. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se detallan innovaciones como decodificación especulativa o atención lineal. La innovación principal es el propio esquema de enrutamiento por familia y escritura, que permite especialización sin duplicar el backbone.

## Capacidades

- Clasificación binaria de seguridad (safe/unsafe) de prompts de usuario y respuestas de asistente en diez lenguas africanas.
- Enrutamiento lingüístico automático hacia uno de los tres adaptadores expertos según el idioma detectado.
- Procesamiento multilingüe en amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú.
- Evaluación de contenido conversacional multi-turno (prompt más respuesta) dentro de la ventana de 256 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo está orientado a clasificación, no a generación agéntica).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Moderación de contenido en plataformas africanas: el modelo clasifica prompts y respuestas como seguros o inseguros en diez lenguas, permitiendo filtrar contenido dañino en comunidades donde los moderadores comerciales no cubren estos idiomas.
- Evaluación de sistemas conversacionales multilingües: se integra como clasificador de seguridad en pipelines de evaluación de chatbots desplegados en África subsahariana, etiquetando pares prompt-respuesta del split de test.
- Investigación en seguridad de IA para lenguas de bajos recursos: sirve como línea base reproducible (licencia MIT, PEFT) para estudiar clasificación de seguridad en amárico, wolof o zulú, donde escasean los recursos anotados.
- Detección de respuestas inseguras en asistentes de atención al cliente: se coloca como filtro posterior a la generación para bloquear respuestas que violen las directrices de seguridad antes de mostrarlas al usuario.
- Auditoría de datasets conversacionales: clasifica grandes volúmenes de pares prompt-respuesta para identificar contenido inseguro y priorizar la revisión humana en corpus multilingües africanos.
- Estudio de arquitecturas MoE con adaptadores: el esquema de tres expertos enrutados por familia y escritura es un caso práctico para investigar especialización lingüística frente a adaptadores compartidos en modelos de 4B.
- Filtrado previo en pipelines de anotación: reduce el volumen de ejemplos que llegan a revisores humanos, derivando solo los casos clasificados como inseguros o de baja confianza.

## Benchmarks y rendimiento

La información proporcionada incluye una sección de evaluación con un protocolo definido (120 ejemplos de desarrollo por idioma, 1.200 en total; métricas macro-F1 y weighted-F1), pero los resultados numéricos no aparecen en el extracto disponible. No se han publicado resultados de benchmarks en la información disponible.

| Métrica | Valor |
|---|---|
| Macro-F1 (desarrollo, 1.200 ejemplos) | No disponible |
| Weighted-F1 (desarrollo, 1.200 ejemplos) | No disponible |
| Resultados por idioma | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 4B parámetros requiere aproximadamente 8-9 GB en FP16; los adaptadores LoRA añaden una cantidad marginal. En cuantización de 4 bits, la VRAM baja a unos 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con mayor throughput; RTX 4090 o RTX 3090 para inferencia en FP16; RTX 3060 de 12 GB o superior en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 bits, y en 12 GB o más en FP16.
- Opciones de despliegue: Hugging Face Transformers con PEFT (carga del backbone más el adaptador correspondiente), vLLM o TGI para servir el backbone, llama.cpp u Ollama si se convierte a GGUF. El enrutamiento por idioma debe implementarse en la capa de aplicación leyendo routing_config.json.
- Latencia y throughput estimados: no disponible. La ventana de 256 tokens limita el coste por petición, lo que favorece el procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-AfriQwen-MOE-Task-A | ~4B más 3 adaptadores LoRA | 256 tokens | Clasificación de seguridad binaria en 10 lenguas africanas | MIT | Hugging Face (PEFT) |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | ~4B | No disponible | Generación instructiva multilingüe africana | No disponible en la información | Hugging Face |
| Clasificadores de seguridad multilingües genéricos | Variable | Variable | Clasificación de seguridad, cobertura limitada de lenguas africanas | Variable | Variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: los prompts o respuestas más largos se truncan, lo que puede degradar la clasificación en conversaciones extensas.
- El modelo está entrenado exclusivamente para clasificación de seguridad binaria; no es un asistente conversacional de propósito general.
- Riesgo de alucinación y de falsos negativos: la model card advierte que no garantiza la detección de toda expresión dañina o dependiente del contexto.
- No sustituye a revisores humanos en aplicaciones de alto riesgo (legal, médico, decisiones consecuentes).
- Cobertura limitada a diez lenguas africanas; el rendimiento fuera de ese conjunto no está validado.
- El enrutamiento depende de identificar correctamente el idioma de entrada; errores en esa detección pueden asignar un experto inadecuado.
- Sesgos conocidos: no se documentan en la información disponible, pero al entrenarse sobre un dataset concreto (israel/AfriGuard) hereda los sesgos de anotación de dicho corpus.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, cuya licencia no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente del rendimiento declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-a-MOE
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
