# Akoparna24/cloudnest-ticket-classifier-qwen3.5-0.8b-lora

## Resumen

CloudNest ticket classifier es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Akoparna24, que clasifica tickets de soporte al cliente en tres categorías: billing, technical y general. Se construyó como paso de enrutamiento dentro de un sistema multiagente de atención al cliente, con el objetivo de sustituir una llamada a una API de LLM comercial por un modelo propio, pequeño y desplegable en hardware local.

El adaptador tiene r = 16, alpha = 32 y dropout = 0.05, aplicado sobre todas las capas lineales del modelo base. Se entrenó con 2.191 tickets sintéticos y 244 de validación, generados con openai/gpt-oss-120b y openai/gpt-oss-20b, cubriendo 12 estilos de escritura (incluyendo errores tipográficos, Hinglish, mensajes muy cortos y mensajes enfadados). El entrenamiento completo se realizó en una única NVIDIA T4 en unos 20 minutos.

La relevancia del modelo radica en su relación coste-rendimiento: con solo 0,8 mil millones de parámetros y un adaptador de 0,1 GB, iguala la precisión de Claude Haiku 4.5 (96,4% frente a 95,6%) en un conjunto de test fijo de 250 tickets, y mejora notablemente en tickets difíciles (94,0% frente a 88,1%). La latencia medida es de 157 ms en GPU T4, frente a 717 ms vía API. Está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen3.5-0.8B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con max_length 256) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea float32; el adaptador es safetensors) |
| Idiomas soportados | en, hi (inglés e hindi/Hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. La configuración LoRA utiliza r = 16, alpha = 32, dropout = 0.05 y se aplica a todas las capas lineales. La pérdida se calcula únicamente sobre los tokens de respuesta (la etiqueta), no sobre el prompt. El entrenamiento se realizó durante 2 épocas con learning rate 2e-4 (cosine, 5% warmup), batch efectivo de 16, precisión fp16 y longitud máxima de 256 tokens, en una NVIDIA T4 durante aproximadamente 20 minutos. La pérdida final de validación fue de 0,016 y seguía descendiendo al finalizar.

Los datos de entrenamiento (2.191 tickets) y validación (244) se generaron sintéticamente con openai/gpt-oss-120b y openai/gpt-oss-20b a través de Groq, en llamadas de 20 tickets por etiqueta y 12 estilos de escritura distintos. El pipeline de limpieza incluyó normalización de caracteres, eliminación de duplicados exactos y casi duplicados (embeddings MiniLM, coseno > 0,92) y eliminación de fugas contra el conjunto de test (coseno > 0,85; 65 tickets eliminados). Una muestra aleatoria de 100 etiquetas fue revisada manualmente: 0 claramente erróneas y 4 límite. El modelo aprendió reglas de desempate como "pagado pero plan no desbloqueado → billing" o "dos problemas en un mensaje → el que bloquea el uso del producto, si no el primero mencionado".

## Capacidades

- Clasificación de tickets de soporte en tres categorías: billing, technical y general.
- Puntuación de confianza por etiqueta mediante log-probabilidades de los tokens de cada etiqueta, permitiendo umbrales de confianza y fallback.
- Manejo de mensajes con errores tipográficos, Hinglish, mensajes muy cortos y mensajes enfadados, gracias a los 12 estilos de escritura del entrenamiento.
- Aplicación de reglas de desempate aprendidas para tickets con múltiples problemas o ambigüedad entre categorías.
- Soporte de plantilla de chat con `enable_thinking=False` (etiquetas think desactivadas en el prompt de inferencia).
- Capacidades multilingües limitadas a inglés e hindi/Hinglish.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio de forma nativa; su función es exclusivamente clasificatoria.

## Casos de uso

- Enrutamiento automático de tickets en un sistema multiagente de atención al cliente: el modelo clasifica cada ticket entrante en billing, technical o general y lo deriva al agente especializado correspondiente, sustituyendo una llamada a API comercial con latencia de 157 ms en T4 frente a 717 ms vía API.
- Clasificación en producción con hardware propio: al ocupar 0,1 GB y ejecutarse en una T4, puede desplegarse en entornos con requisitos de privacidad o sin acceso a APIs externas, manteniendo una precisión del 96,4% en el conjunto de test.
- Filtro de primera línea con fallback por confianza: dado que el modelo y Claude Haiku 4.5 cometen errores casi completamente distintos (1 error compartido de 9), pueden combinarse en un esquema de fallback basado en umbral de confianza para los tickets de mayor riesgo.
- Detección de tickets difíciles (typos, Hinglish, multi-issue): el modelo mejora un 5,9% en precisión sobre tickets difíciles frente a la alternativa comercial, lo que lo hace adecuado para bandejas de entrada ruidosas o multilingües.
- Preclasificación por lotes en pipelines de datos: al ser un modelo pequeño y rápido, puede procesar grandes volúmenes de tickets para etiquetado previo, análisis de tendencias o enrutamiento masivo sin coste por token.
- Sustitución de llamadas a API en prototipos y sistemas de bajo presupuesto: el adaptador permite integrar clasificación de tickets en un sistema existente con un coste de inferencia marginal y sin dependencia de proveedores externos.

## Benchmarks y rendimiento

Resultados sobre un conjunto de test fijo de 250 tickets, con las mismas métricas para ambos modelos:

| Metrica | Claude Haiku 4.5 (prompt) | Este modelo |
|---|---|---|
| Accuracy | 95,6% | 96,4% |
| Macro-F1 | 0,956 | 0,964 |
| Tickets faciles (183) | 98,4% | 97,3% |
| Tickets dificiles (67) | 88,1% | 94,0% |
| Tickets reescritos, casuales/enfadados (74) | 94,6% | 94,6% |
| Latencia mediana | 717 ms (API) | 157 ms (GPU T4) |

Notas del autor: la diferencia global es de 2 tickets sobre 250, por lo que la conclusión justa es que ambos modelos empatan; la mejora en tickets difíciles es el resultado más claro; ambos modelos cometen errores casi completamente distintos (1 error compartido de 9); la latencia se midió en GPU y la latencia en CPU no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 0,1 GB y el modelo base tiene 0,8B parámetros. En float32 (como en el ejemplo de uso) el modelo base requiere aproximadamente 3,2 GB; en fp16 aproximadamente 1,6 GB (estimación a partir del tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: el autor validó el entrenamiento en una NVIDIA T4; la latencia de 157 ms se midió en GPU T4. No se especifican otras GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM según precisión, aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: el ejemplo de uso emplea transformers + peft; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: latencia mediana de 157 ms en GPU T4; latencia en CPU no medida; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (test 250) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CloudNest ticket classifier (este) | 0,8B + LoRA r=16 | No disponible (max 256 en entrenamiento) | 96,4% | Apache 2.0 | Hugging Face |
| Claude Haiku 4.5 (prompt) | No disponible | No disponible | 95,6% | Propietaria | API comercial |
| Alternativas open source de clasificación de tickets | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada por el autor es frente a Claude Haiku 4.5 mediante prompt. No se proporcionan comparaciones con otros modelos open source de clasificación.

## Limitaciones y advertencias

- Sin datos reales de clientes: los tickets de entrenamiento son generados por modelo y el conjunto de test se escribió para el proyecto, por lo que la precisión en mensajes reales puede ser inferior.
- Errores con alta confianza: 4 de los 9 errores del test tenían confianza superior a 0,96, por lo que un umbral de confianza no capturará todos los fallos.
- Puntos débiles conocidos: las quejas formuladas como preguntas ("How long will the servers be down?") a veces se etiquetan como general, y algunas preguntas sobre la empresa ("Do you have an affiliate program?") a veces se etiquetan erróneamente (la model card se corta en este punto).
- Idiomas limitados a inglés e hindi/Hinglish; no se documenta soporte para castellano ni otros idiomas.
- Ámbito restringido a tres etiquetas de una empresa ficticia (CloudNest); no es un clasificador genérico de tickets.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere el prompt exacto de entrenamiento y `enable_thinking=False`; desviarse del formato puede degradar la clasificación.
- Latencia en CPU no medida; el despliegue en entornos sin GPU no está validado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akoparna24/cloudnest-ticket-classifier-qwen3.5-0.8b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio del sistema multiagente: https://github.com/Akoparna24/multi-agent-customer-support
