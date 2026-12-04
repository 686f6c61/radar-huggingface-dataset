# Me-Daniel/Ling-3.0-tiny-GGUF

## Resumen

Ling-3.0-tiny-GGUF es una cuantización del modelo base inclusionAI/Ling-3.0-tiny, publicada por el usuario Me-Daniel bajo licencia MIT. El modelo base es un transformer de 7.893.392.800 parámetros (aproximadamente 7,9 mil millones) que combina 24 capas con dos mecanismos de atención distintos: 18 capas de Kimi Delta Attention (KDA) y 6 capas de MLA (Multi-head Latent Attention) con compuertas. La arquitectura incorpora expertos enrutados (MoE), lo que explica que el repositorio cuantizado ocupe solo 3,1 GB pese al tamaño total de parámetros.

El interés de esta ficha no reside en el modelo base, sino en el trabajo de cuantización: el autor afirma haber producido el mejor archivo GGUF de aproximadamente 3 GB para este modelo, medido mediante divergencia KL frente al original en BF16 sobre cuatro conjuntos de texto retenidos (chino, código, llamadas a herramientas y libros largos). Según la model card, el archivo queda entre un 21 % y un 46 % más cerca del original que IQ3_XXS de bloomer010 y entre un 21 % y un 51 % más cerca que Q2_K_L de bartowski, siendo además el más pequeño de los tres y sin pérdida medible en HellaSwag.

La relevancia práctica es directa para quien necesite ejecutar un modelo de casi 8 mil millones de parámetros en hardware de consumo: un archivo de 3,12 GB cabe en GPUs con 6-8 GB de VRAM y en Macs con memoria unificada, manteniendo una fidelidad al modelo original superior a la de cuantizaciones comparables del mismo tamaño. La model card no documenta la longitud de contexto del modelo base ni los idiomas soportados más allá de las pruebas en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 24 capas: 18 de Kimi Delta Attention (KDA) y 6 de MLA con compuertas; expertos enrutados (MoE) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con contexto de 4K) |
| Tipos de cuantizacion | IQ3_XXS con códigos de expertos refinados (archivo principal, 3,12 GB); se menciona Q4_K_M (~4,8 GB) como alternativa de mayor fidelidad |
| Idiomas soportados | no disponible (se evalúa en chino e inglés en los conjuntos de prueba) |
| Licencia | MIT |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Ling-3.0-tiny, desarrollado por inclusionAI, emplea una arquitectura híbrida de atención: 18 de sus 24 capas usan Kimi Delta Attention (KDA) y 6 usan MLA con compuertas. Incorpora expertos enrutados, lo que lo convierte en un modelo de mezcla de expertos (MoE); la model card indica que los expertos enrutados constituyen el 86 % de los pesos del archivo cuantizado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica documentada pertenece al proceso de cuantización, no al entrenamiento. El autor aplicó dos técnicas: primero, un mapa de sensibilidad medido experimentalmente que determina cuánto daño introduce cuantizar cada parte del modelo a bajos bits, concluyendo que los expertos enrutados toleran mejor la cuantización agresiva por GB ahorrado, mientras que la atención (MLA y KDA) y el experto compartido son mucho más sensibles; por ello mantiene los expertos en IQ3_XXS y destina el espacio ahorrado a la atención. Segundo, un refinador que re-elige los códigos de baja precisión de los pesos de los expertos para que sus salidas se mantengan más cerca del original, sin cambiar el tamaño ni los tipos de tensor; según la model card, este refinador por sí solo reduce la KL entre un 12 % y un 13 %.

## Capacidades

- Generación de texto conversacional: la model card etiqueta el modelo como "conversational" y recomienda parámetros de muestreo (temperatura 1.0, top-p 0.95, top-k 20).
- Llamadas a herramientas (tool calling): uno de los cuatro conjuntos de evaluación es específicamente de tool calls, lo que indica soporte de function calling en el modelo base.
- Generación de código: evaluado en un conjunto específico de código, con la KL más baja de todos los conjuntos (0.15).
- Procesamiento de contexto largo: evaluado en "libros largos" con contexto de 4K, con KL de 0.12.
- Capacidades multilingües: se evalúa en chino e inglés; no se documentan otros idiomas.
- Razonamiento multi-step y agentes: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local: con 3,12 GB y ~81-87 tokens/s en un M5 Pro con Metal, el modelo puede ejecutarse en un portátil para conversaciones multi-turno sin conexión, usando llama-server como backend compatible con la API de endpoints.
- Automatización de llamadas a herramientas en local: dado que el modelo conserva una KL de 0.46 en tool calls frente al original, es adecuado para prototipar agentes que invocan APIs mediante function calling en entornos sin GPU dedicada.
- Generación y asistencia de código en el editor: la KL de 0.15 en el conjunto de código indica que el archivo preserva bien el comportamiento del original en esta tarea, lo que lo hace utilizable para autocompletado y explicación de código en local.
- Procesamiento de documentos largos: con contexto de 4K y una KL de 0.12 en libros largos, sirve para resumir y extraer información de documentos de extensión moderada en pipelines por lotes.
- Despliegue en hardware de consumo: al caber en GPUs de 6-8 GB de VRAM, permite montar un servidor de inferencia en una RTX 3060 o similar para aplicaciones de bajo volumen.
- Evaluación y experimentación con cuantizaciones: el repositorio incluye el código y las mediciones del proceso, por lo que resulta útil como referencia para investigadores que estudien el impacto de la cuantización selectiva en arquitecturas MoE con atención híbrida.
- Chat multilingüe chino-inglés: los conjuntos de prueba en chino muestran una KL de 0.33, lo que respalda su uso en aplicaciones bilingües de atención al cliente.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización (divergencia KL frente al BF16, donde menor es mejor) y un resultado de HellaSwag. No se publican resultados de MMLU, HumanEval ni GSM8K.

| Metrica | Este archivo | bloomer010 IQ3_XXS | bartowski Q2_K_L |
|---|---|---|---|
| Tamano | 3,12 GB | 3,13 GB | 3,24 GB |
| KL en chino | 0,33 | 0,41 | 0,41 |
| KL en codigo | 0,15 | 0,25 | 0,22 |
| KL en tool calls | 0,46 | 0,58 | 0,61 |
| KL en libros largos (4K) | 0,12 | 0,23 | 0,25 |
| Acuerdo top-1 con BF16 | 75-89 % | 72-86 % | 72-87 % |
| HellaSwag (1.000 tareas) | 55,9 % | 55,1 % | 54,5 % |
| Velocidad (M5 Pro, Metal) | ~81-87 tok/s | ~81-87 tok/s | ~81-87 tok/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,2-3,5 GB para el archivo IQ3_XXS refinado de 3,12 GB, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; el autor probó con Metal en un Apple M5 Pro.
- Cabe en GPU de consumo: sí, en RTX 3060 (6 GB), RTX 4060 (8 GB), RTX 4070 y superiores; también en Macs con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; el repositorio incluye la etiqueta endpoints_compatible.
- Latencia y throughput: unos 81-87 tokens/s de generación en un M5 Pro con Metal, sin diferencias medibles entre el archivo refinado y los comparadores.
- Alternativa de mayor calidad: el autor recomienda Q4_K_M (~4,8 GB) si hay espacio, ya que permanece más cerca del original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (KL media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-GGUF (este) | 7,9 B (MoE) | no disponible | 0,12-0,46 segun conjunto | MIT | Hugging Face |
| bloomer010 IQ3_XXS | 7,9 B (MoE) | no disponible | 0,23-0,58 | MIT (derivada) | Hugging Face |
| bartowski Q2_K_L | 7,9 B (MoE) | no disponible | 0,22-0,61 | MIT (derivada) | Hugging Face |

No se dispone de información sobre otros modelos de la misma categoría (mismo tamaño o misma tarea) para una comparación más amplia.

## Limitaciones y advertencias

- La KL mide únicamente la proximidad del archivo cuantizado al original en BF16; no mide la calidad absoluta del modelo base.
- Las diferencias en HellaSwag de uno o dos puntos están dentro de la incertidumbre de la métrica, según admite el propio autor.
- Las pruebas se realizaron en un solo Mac con una sola versión de llama.cpp, por lo que la generalización a otras plataformas no está verificada.
- La comprobación de repetición se limitó a una primera prueba sin bucles; el autor anuncia verificaciones de generaciones más largas pendientes de publicar.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas más allá de los conjuntos de prueba en chino e inglés.
- La licencia MIT del modelo base cubre también este archivo, por lo que se permite uso comercial; conviene verificar igualmente las condiciones del modelo original en inclusionAI/Ling-3.0-tiny.
- El autor no documenta la longitud de contexto oficial ni el número de parámetros activos, datos relevantes para planificar el despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Ling-3.0-tiny-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio GitHub con código y mediciones: https://github.com/me-daniel/ling-3.0-tiny-quant
