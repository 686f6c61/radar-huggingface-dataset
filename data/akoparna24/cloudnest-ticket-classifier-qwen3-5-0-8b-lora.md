# Akoparna24/cloudnest-ticket-classifier-qwen3.5-0.8b-lora

## Resumen

CloudNest ticket classifier es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Akoparna24, que clasifica tickets de soporte al cliente en tres categorías: billing, technical y general. Forma parte de un sistema multiagente de atención al cliente y su propósito es sustituir una llamada a una API de LLM por un modelo local, sin coste por petición y con los datos permaneciendo en la infraestructura propia.

El adaptador se entrenó con 2.191 tickets sintéticos y alcanza un 96,4% de accuracy y un 94,0% en tickets difíciles sobre un conjunto de test fijo de 250 tickets, situándose a menos de un punto de Claude Haiku 4.5 con prompt optimizado (97,6%). Su ventaja principal no es la precisión, sino la latencia (157 ms en GPU T4) y la ausencia de coste por API.

Se distribuye como adaptador PEFT en formato safetensors con licencia Apache 2.0, soporta inglés e hindi (incluyendo Hinglish) y está pensado para ejecutarse en hardware propio, incluso en una GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (r=16, alpha=32, dropout=0.05, todas las capas lineales) |
| Parametros totales | No disponible (modelo base 0.8B; tamaño del adaptador no especificado, repo de 0.1 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (longitud máxima de entrenamiento: 256 tokens) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea float32) |
| Idiomas soportados | Inglés (en) e hindi (hi), incluyendo Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El ajuste se realizó mediante supervisión fina con LoRA (r=16, alpha=32, dropout=0.05, aplicado a todas las capas lineales), calculando la pérdida únicamente sobre los tokens de la respuesta. El entrenamiento duró 2 épocas con learning rate 2e-4 (cosine, 5% warmup), batch efectivo de 16, precisión fp16 y longitud máxima de 256 tokens, completándose en unos 20 minutos en una NVIDIA T4.

Los datos de entrenamiento consisten en 2.191 tickets de entrenamiento y 244 de validación, generados sintéticamente con openai/gpt-oss-120b y openai/gpt-oss-20b sobre Groq, con 20 tickets por llamada y 12 estilos de escritura (incluyendo erratas, Hinglish, mensajes muy cortos y enfadados). El pipeline de limpieza incluyó normalización de caracteres, eliminación de duplicados exactos y casi duplicados (embeddings MiniLM, coseno > 0,92) y eliminación de fugas contra el conjunto de test (coseno > 0,85; 65 tickets eliminados). Una muestra aleatoria de 100 etiquetas fue revisada manualmente: 0 claramente erróneas y 4 borderline. La pérdida final de validación fue 0,016.

## Capacidades

- Clasificación de tickets de soporte al cliente en tres etiquetas: billing, technical y general.
- Devuelve una puntuación de confianza por etiqueta mediante scoring de log-probabilidades de los tokens de cada etiqueta.
- Aprendizaje de reglas de desempate específicas del dominio (por ejemplo: pago realizado pero plan no desbloqueado → billing; dos problemas en un mensaje → el que bloquea el uso del producto, o el primero mencionado; cambio de contraseña voluntario → general, problema con contraseña → technical).
- Manejo de estilos de escritura variados: erratas, mensajes muy cortos, tono enfadado y Hinglish.
- Soporte de inglés e hindi.
- No es un modelo de generación libre: está especializado en una única tarea de clasificación con un formato de prompt fijo.

## Casos de uso

- Enrutamiento automático de tickets en mesas de ayuda: el modelo clasifica cada ticket entrante en billing, technical o general en una sola pasada y con 157 ms de latencia en GPU T4, permitiendo asignar colas o agentes sin intervención humana y sin coste por petición.
- Sistema multiagente de atención al cliente: actúa como primer paso de un pipeline donde, tras la clasificación, se invoca un agente especializado por categoría; al ejecutarse localmente, los datos del cliente no salen de la infraestructura.
- Filtrado y priorización en bandejas de entrada de soporte: con 96,4% de accuracy y 94,0% en tickets difíciles, puede preclasificar grandes volúmenes de tickets antes de que un humano los revise, reduciendo el tiempo de triaje.
- Clasificación con umbral de confianza y fallback: como el modelo y Claude Haiku 4.5 cometen errores casi completamente distintos (1 compartido de 9), la puntuación de confianza devuelta permite derivar a un modelo mayor o a un humano los casos dudosos.
- Atención al cliente en mercados con Hinglish: el entrenamiento con 12 estilos de escritura, incluyendo Hinglish, permite clasificar mensajes mixtos inglés-hindi habituales en soporte para usuarios de India.
- Clasificación en entornos con requisitos de privacidad o sin conectividad: al ser un adaptador de 0,1 GB sobre un modelo de 0,8B, puede desplegarse en hardware propio o en el borde sin dependencia de API externas.
- Prototipado y evaluación de sistemas de soporte: el repositorio asociado (multi-agent-customer-support) sirve como referencia para construir y evaluar pipelines de enrutamiento con datos sintéticos.

## Benchmarks y rendimiento

Conjunto de test fijo de 250 tickets, mismas métricas para todos los modelos. "Prompt v2" añade las reglas de desempate de la empresa al prompt de Claude (solo como reglas, sin ejemplos, para evitar filtrar respuestas del test).

| Métrica | Claude Haiku 4.5, prompt v1 | Claude Haiku 4.5, prompt v2 | Este modelo |
|---|---|---|---|
| Accuracy | 95,6% | 97,6% | 96,4% |
| Macro-F1 | 0,956 | 0,976 | 0,964 |
| Tickets fáciles (183) | 98,4% | 98,9% | 97,3% |
| Tickets difíciles (67) | 88,1% | 94,0% | 94,0% |
| Tickets reescritos, casuales/enfadados (74) | 94,6% | 97,3% | 94,6% |
| Latencia mediana | 717 ms (API) | 642 ms (API) | 157 ms (GPU T4) |
| Coste por 1.000 tickets | 0,15 USD | 0,32 USD | Sin coste de API |

Notas del autor: diferencias de 2 o 3 tickets sobre 250 son pequeñas, por lo que los tres resultados son cercanos en accuracy global; aprender las reglas de enrutamiento es lo que más importa (tanto el fine-tuning como incluir las reglas en el prompt elevan la accuracy en tickets difíciles de 88,1% a 94,0%); la latencia se midió en GPU y la latencia en CPU no se ha medido todavía.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el ejemplo de uso carga el modelo base en float32 (aproximadamente 3,2 GB para 0,8B parámetros) más el adaptador. Con cuantización a fp16 o int8 el requisito sería menor, pero no hay datos publicados.
- GPU recomendadas: el autor midió latencia en una NVIDIA T4 (157 ms mediana). No se especifican otras GPU.
- GPU consumer: por el tamaño del modelo base (0,8B) y el adaptador (0,1 GB), cabe previsiblemente en GPU consumer con 4-8 GB de VRAM, aunque no hay mediciones publicadas.
- Opciones de despliegue: el ejemplo oficial usa transformers + peft (PeftModel sobre AutoModelForCausalLM). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 157 ms mediana por ticket en T4 GPU; latencia en CPU no medida; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Accuracy (test 250) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CloudNest ticket classifier (Qwen3.5-0.8B + LoRA) | Adaptador LoRA de clasificación | Base 0,8B | No disponible (entrenado a 256) | 96,4% (94,0% difíciles) | Apache 2.0 | Hugging Face (32 descargas) |
| Claude Haiku 4.5 (prompt v1) | LLM API general | No disponible | No disponible | 95,6% (88,1% difíciles) | Propietaria | API de Anthropic |
| Claude Haiku 4.5 (prompt v2) | LLM API general | No disponible | No disponible | 97,6% (94,0% difíciles) | Propietaria | API de Anthropic |

No se dispone de comparativas con otros clasificadores de tickets open source en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de clasificación de tickets de CloudNest (empresa ficticia) en tres etiquetas; no es un modelo de propósito general.
- Los datos de entrenamiento y test son sintéticos o escritos para el proyecto; no son mensajes reales de clientes, por lo que el rendimiento en tráfico real puede diferir.
- Requiere usar exactamente el formato de prompt con el que se entrenó el adaptador; otros formatos pueden degradar la precisión.
- La latencia en CPU no se ha medido, lo que limita las estimaciones de despliegue sin GPU.
- La pérdida de validación seguía descendiendo al final del entrenamiento (0,016), lo que sugiere que el modelo podría no estar completamente convergido.
- El autor advierte que las diferencias de 2-3 tickets sobre 250 son pequeñas y que la ventaja principal es la ejecución local y el coste cero, no una mayor precisión.
- Soporte limitado a inglés e hindi; otros idiomas no están cubiertos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinación no aplica en la misma medida que en generación libre, pero la clasificación puede ser errónea en tickets ambiguos o con múltiples problemas.

## Enlaces

- Hugging Face: https://huggingface.co/Akoparna24/cloudnest-ticket-classifier-qwen3.5-0.8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del sistema multiagente: https://github.com/Akoparna24/multi-agent-customer-support
