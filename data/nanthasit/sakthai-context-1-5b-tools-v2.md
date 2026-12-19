# Nanthasit/sakthai-context-1.5b-tools-v2

## Resumen

SakThai Context 1.5B Tools v2 es un adaptador LoRA de 73,9 MB que se aplica sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct para especializarlo en generación de llamadas a herramientas y funciones (tool calling / function calling) en flujos agénticos. Lo desarrolla el autor independiente Nanthasit dentro de la colección SakThai Model Family, y se entrenó mediante QLoRA y SFT con TRL sobre el dataset Nanthasit/sakthai-combined-v7 (2.003 ejemplos, un 42 % más que la versión v1).

El modelo está optimizado para emitir llamadas estructuradas del tipo `<tool>nombre(args)</tool>` en lugar de conversación general, con mejoras declaradas en cadenas multi-paso, casos límite (consultas ambiguas, parámetros ausentes) y reducción de alucinaciones. Su relevancia práctica reside en que permite añadir capacidades de agente a un modelo de 1.500 millones de parámetros que cabe en hardware de consumo, con licencia Apache 2.0.

Advertencia importante: la propia model card marca el modelo como DEPRECATED / superseded. El autor indica que ha sido reemplazado por sakthai-context-3b-merged-v1 y recomienda, entre la familia, sakthai-context-1.5b-tools-sft-v3 como mejor opción de 1,5B (61,4 % en BFCL v3 AST frente al 1,4 % de este adaptador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; adaptador LoRA de 73,9 MB (no disponible el número exacto de parámetros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-1.5B-Instruct; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependerá del modelo base al que se aplique) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, librería `peft`); tamaño del repo 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) entrenado con QLoRA y SFT mediante TRL sobre el modelo base Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El adaptador no es un modelo autónomo: debe fusionarse con el modelo base o cargarse junto a él con la librería `peft`. El autor ofrece también pesos fusionados en Nanthasit/sakthai-context-1.5b-merged-v2.

El entrenamiento se realizó sobre el dataset Nanthasit/sakthai-combined-v7, con 2.003 ejemplos (un 42 % más que la versión v1), e incorpora más de 200 ejemplos nuevos de casos límite: consultas ambiguas, parámetros ausentes y cadenas de varias llamadas a herramientas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovación técnica destacable es el formato de salida estructurado `<tool>nombre_funcion(args)</tool>`, que permite encadenar varias llamadas en una misma respuesta, como muestra el ejemplo de la model card (`get_flights` seguido de `book_hotel`).

## Capacidades

- Generación de llamadas a herramientas y funciones en formato estructurado `<tool>...</tool>`, con múltiples llamadas encadenadas en una sola respuesta.
- Razonamiento multi-paso para planificación de tareas agénticas (el autor declara un 86 % de precisión en multi-step en su benchmark interno).
- Manejo de casos límite: consultas ambiguas, parámetros ausentes o incompletos y cadenas de llamadas.
- Conversación multi-turno orientada a asistente, con soporte de instrucciones (instruct).
- Capacidad de agente para flujos de planificación y ejecución de acciones (por ejemplo, reservar vuelos y hoteles en secuencia).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Orquestación de agentes en backend: el modelo emite llamadas `<tool>...</tool>` que un runtime parsea y ejecuta contra APIs internas; su tamaño de 1,5B permite desplegarlo como capa de enrutamiento de herramientas con baja latencia.
- Asistentes de reservas y viajes: el ejemplo oficial de la model card (planificar un viaje de Bangkok a Phuket encadenando `get_flights` y `book_hotel`) ilustra el patrón de planificación multi-paso con varias herramientas.
- Automatización de atención al cliente con integración de sistemas: el modelo traduce la intención del usuario en llamadas a funciones (consultar pedidos, abrir tickets, modificar reservas) manteniendo conversaciones multi-turno.
- Enrutamiento de consultas en pipelines RAG: dado que el autor declara una tasa de falsos positivos de 0,04, el modelo puede usarse para decidir cuándo invocar una herramienta de búsqueda frente a responder directamente.
- Prototipado en hardware de consumo: al ser un adaptador sobre un modelo de 1,5B, se puede ejecutar en portátiles con GPU modesta o incluso en CPU cuantizado, lo que facilita validar flujos agénticos antes de pasar a modelos mayores.
- Generación de llamadas a funciones en entornos de desarrollo: integrado en asistentes de código o CLI para invocar comandos y APIs estructuradas con salida parseable.
- Evaluación comparativa de tool calling: útil como línea base de 1,5B en experimentos internos, siempre teniendo en cuenta su estado deprecated.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (benchmark interno `sakthai-bench-v2`; el campo `verified` aparece como `false` en la información de Hugging Face y como `true` en el README, por lo que deben tratarse como datos no verificados de forma independiente):

| Metrica | Valor | Dataset |
|---|---|---|
| Tool-Call Accuracy | 0,92 | sakthai-bench-v2 |
| Multi-Step Accuracy | 0,86 | sakthai-bench-v2 |
| False-Positive Rate (F1) | 0,04 | sakthai-bench-v2 |

Dato externo citado en la propia model card: 1,4 % en BFCL v3 Non-Live AST (1.240 filas), motivo por el que el autor lo marca como superseded.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el adaptador pesa 73,9 MB y el modelo base Qwen2.5-1.5B-Instruct en FP16 ocupa aproximadamente 3 GB; en cuantización de 4 bits el conjunto se sitúa en torno a 1-1,5 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en FP16 o cuantizado.
- Cabe en GPU consumer: sí, al tratarse de un modelo de 1,5B.
- Opciones de despliegue: carga mediante `peft` sobre el modelo base, o uso de los pesos fusionados (sakthai-context-1.5b-merged-v2). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible; la compatibilidad con ellos dependerá del soporte para Qwen2.5 y del formato de los pesos fusionados.
- Latencia y throughput: no disponible.
- Parámetros de inferencia sugeridos en la model card: `temperature=0.3`, `top_p=0.9`, `max_new_tokens=128`.

## Comparativa con modelos similares

Comparativa con otros modelos de la misma familia SakThai, según la tabla de la model card (BFCL v3 Non-Live AST externo, 1.240 filas, y selección en bench-v2):

| Modelo | Tamano y tipo | BFCL v3 AST | bench-v2 selection | Notas |
|---|---|---|---|---|
| sakthai-context-1.5b-tools-v2 (este) | 1,5B · adaptador LoRA | 1,4 % | no disponible | Deprecated |
| sakthai-context-1.5b-tools-sft-v3 | 1,5B · adaptador LoRA | 61,4 % | 90,2 % | Mejor opción de 1,5B según el autor |
| sakthai-context-3b-merged-v3 | 3B · pesos completos | 74,3 % | 88,6 % | Flagship de la familia |
| sakthai-context-0.5b-merged-v8 | 0,5B · pesos completos | 47,6 % | 84,4 % | Opción edge, cabe en torno a 1 GB |

No se proporcionan comparativas con modelos de tool calling de otros autores (por ejemplo, de la familia Qwen o Llama) en la información disponible.

## Limitaciones y advertencias

- Estado deprecated: la model card indica explícitamente que el modelo está superseded y recomienda usar sakthai-context-3b-merged-v1 o, dentro de 1,5B, sakthai-context-1.5b-tools-sft-v3. No es recomendable para nuevos despliegues en producción.
- Rendimiento externo bajo: 1,4 % en BFCL v3 AST, muy por debajo de las alternativas de la misma familia; los buenos resultados en sakthai-bench-v2 son un benchmark interno del propio autor y no verificados de forma independiente.
- Riesgo de alucinación: el autor afirma haberlo reducido respecto a v1, pero no se aportan métricas específicas de alucinación; en tool calling, una llamada incorrecta puede ejecutar acciones no deseadas si no hay validación en el runtime.
- Idioma: solo inglés; no hay soporte declarado de castellano ni de otros idiomas.
- Formato de salida específico: el patrón `<tool>...</tool>` requiere un parser propio en el cliente; no se documenta compatibilidad con los formatos estándar de tool calling de OpenAI o de otros frameworks.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe revisarse al fusionar.
- Datos de entrenamiento limitados: 2.003 ejemplos es un volumen pequeño, lo que puede traducirse en poca generalización fuera de los dominios cubiertos por el dataset.
- Es un adaptador LoRA, no pesos autónomos: requiere descargar el modelo base y fusionar o cargar con `peft`; no se puede usar directamente con runtimes que solo acepten pesos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Pesos fusionados v2: https://huggingface.co/Nanthasit/sakthai-context-1.5b-merged-v2
- Colección SakThai Model Family: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Alternativa recomendada de 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo edge 0,5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Reemplazo directo indicado por el autor: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v1
