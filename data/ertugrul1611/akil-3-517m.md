# Ertugrul1611/AKIL-3-517M

## Resumen

AKIL 3 es un modelo de lenguaje de 517 millones de parámetros entrenado desde cero por Ertuğrul Akkuş (AKIL AI), no un ajuste fino de otro modelo. Emplea la arquitectura Qwen3.5 (qwen3_5_text) con un vocabulario propio de 64.000 tokens y una ventana de contexto de 4096 tokens. Su rasgo diferencial es el soporte nativo de tool calling con el formato de plantilla de chat de Qwen3, además de un enfoque multilingüe de nueve idiomas con el turco como idioma central.

El modelo está pensado como un asistente pequeño y ligero que delega en herramientas externas la aritmética, las fechas y la consulta de hechos, en lugar de intentar memorizar conocimiento. Esta decisión de diseño es coherente con su tamaño: el autor reconoce explícitamente que el conocimiento memorizado es limitado y que el modelo tiende a inventar respuestas cuando carece de herramientas o de pasajes de contexto.

Todo el entrenamiento se realizó en GPUs de consumo NVIDIA GeForce RTX 5070 con 12 GB de VRAM, lo que lo convierte en un ejemplo interesante de modelo entrenado con recursos limitados y publicado con pesos y fuentes de datos abiertos bajo licencia Apache 2.0, uso comercial incluido. Es relevante para quienes buscan un modelo pequeño, desplegable en hardware modesto y con integración de herramientas lista para usar en llama.cpp, Ollama y clientes compatibles con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, variante qwen3_5_text) |
| Parametros totales | 517.240.544 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existe repositorio GGUF con carpeta kopru/) |
| Idiomas soportados | Turco, ingles, aleman, espanol, frances, ruso, chino, japones, hebreo |
| Licencia | Apache 2.0 (uso comercial incluido) |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 en su variante de texto, con pesos inicializados aleatoriamente y un vocabulario propio de 64.000 tokens construido desde cero. Requiere transformers 5.x para cargarse. El contexto máximo es de 4096 tokens, una ventana reducida que obliga a truncar conversaciones largas.

El entrenamiento combinó un corpus amplio de datos web y educativos (FineWeb2-HQ, fineweb-2, fineweb-edu, finepdfs-edu, finewiki, finemath), datos conversacionales y de alineación (aya_dataset, oasst2, Nemotron-Post-Training-Dataset-v2, smoltalk2, WildChat-4.8M), datos de razonamiento y matemáticas (Mixture-of-Thoughts, OpenMathReasoning, ai2_arc, commonsense_qa, gsm8k-tr) y corpus académicos y de dominio público (doab, arxiv, peS2o, libretexts, pressbooks, oercommons, project_gutenberg). El modelo incorpora un modo de razonamiento opcional mediante etiquetas think, desactivable con `enable_thinking=False` en la plantilla. La plantilla de chat adopta el formato de Qwen3 (`<tools>`, `<tool_call>`, `<tool_response>`), lo que facilita la integración con llama.cpp, Ollama y clientes compatibles con OpenAI sin configuración adicional.

## Capacidades

- Tool calling nativo con formato Qwen3: llama a las herramientas `hesap` (aritmética y porcentajes), `birim` (conversión de unidades), `tarih_saat` (fecha y hora actual), `tarih_farki` (días entre fechas), `saat_hesap` (aritmética de horas) y `olgu_bak` (consulta de tabla de hechos). El modelo no ejecuta las herramientas; lo hace la aplicación.
- Conversación corta y respuesta a preguntas en nueve idiomas, respondiendo en el idioma de la pregunta.
- Matemáticas simples y problemas de palabras cortos (90,1 % sin herramientas en el conjunto aritmético propio del autor).
- Respuestas basadas en pasajes: redacta respuestas a partir de fuentes proporcionadas e intenta indicar cuándo la respuesta no está presente.
- Modo de razonamiento opcional mediante etiquetas think.
- Búsqueda web experimental a través de un puente (`kopru/` en el repositorio GGUF) que responde a la llamada `arsiv_ara`, usando la clave Tavily del usuario, con eliminación de datos personales y filtrado de sitios para adultos.
- Soporte de agentes multi-turno con tool calling (97,2 % en la evaluación propia multi-turno).

## Casos de uso

- Asistente de atención al cliente en turco o en cualquiera de los nueve idiomas: gestiona conversaciones cortas y responde en el idioma del usuario, aunque debe truncarse el historial a 4096 tokens.
- Calculadora conversacional: el modelo delega en `hesap` los cálculos aritméticos y porcentajes, lo que resulta útil en asistentes financieros o de compras donde la precisión numérica importa.
- Conversión de unidades en entornos técnicos o educativos: mediante `birim`, puede transformar magnitudes en respuestas de chat.
- Gestión de fechas y agendas: `tarih_saat`, `tarih_farki` y `saat_hesap` permiten responder preguntas sobre fechas actuales, diferencias entre días y aritmética horaria.
- Respuestas basadas en documentación (RAG ligero): insertando pasajes en el mensaje de sistema, el modelo redacta respuestas a partir de fuentes, adecuado para bases de conocimiento pequeñas donde se controla la calidad del contexto.
- Despliegue en hardware de consumo: con 517 M de parámetros cabe en GPUs modestas y en CPU mediante GGUF, lo que lo hace apto para prototipos locales, demos y entornos con recursos limitados.
- Asistente multilingüe de consulta de hechos con `olgu_bak`: para tablas de hechos acotadas donde se prefiere una consulta estructurada a la generación libre.

## Benchmarks y rendimiento

Resultados de la evaluación propia del autor (report card del modelo):

| Benchmark | Resultado |
|---|---|
| Tool calling, un turno | 96,7 % |
| Tool calling, multi-turno | 97,2 % |
| Conocimiento central (tr), sin herramientas | 86,6 % |
| Conocimiento central (en), sin herramientas | 89,7 % |
| Conocimiento central (tr), con `olgu_bak` | 87,9 % (11,9 % incorrectas) |
| Conocimiento central (en), con `olgu_bak` | 90,7 % (9,0 % incorrectas) |
| Aritmética propia, sin herramientas | 90,1 % |
| GSM8K-tr, sin herramientas (chat) | 8,4 % |
| GSM8K-tr, con herramienta calculadora | 2,1 % |
| GSM8K-tr, few-shot | 4,6 % |
| MMLU | 25,6 % |
| Global-MMLU (media 9 idiomas) | 25,6 % |
| TurkishMMLU | 20,4 % (azar: 20 % con cinco opciones) |

## Requisitos de hardware

- VRAM estimada: en fp16 los 517 M de parámetros ocupan aproximadamente 1 GB; en cuantizaciones de 8 bits o 4 bits, bastante menos (el repositorio completo pesa 1,0 GB en safetensors).
- GPU recomendadas: cualquier GPU de consumo moderna basta; el propio autor entrenó el modelo en RTX 5070 de 12 GB. Una RTX 4090, RTX 3090 o incluso GPUs con 4-8 GB son suficientes para inferencia.
- Cabe holgadamente en GPU de consumo e incluso en CPU mediante GGUF.
- Opciones de despliegue: transformers 5.x (requerido por la arquitectura Qwen3.5), llama.cpp, Ollama y clientes compatibles con OpenAI (el tool calling se reconoce sin configuración extra).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| AKIL 3 517M | 517 M | 4096 | Apache 2.0 | Entrenado desde cero, tool calling nativo, 9 idiomas, enfoque turco |
| Qwen2.5-0.5B | 494 M | 32 768 | Apache 2.0 | Contexto mucho mayor, sin enfoque específico en turco, tool calling disponible |
| SmolLM2-360M | 362 M | 8192 | Apache 2.0 | Modelo pequeño de Hugging Face, contexto mayor, sin tool calling nativo destacado |
| Gemma 2 2B | 2,6 B | 8192 | Gemma license | Mayor tamaño y conocimiento, licencia no Apache |

La comparativa se basa en características públicas de modelos de la misma categoría; no se dispone de resultados de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento memorizado limitado: puede inventar respuestas en preguntas de conocimiento sin herramientas; conviene proporcionar `olgu_bak` o pasajes en el mensaje de sistema y verificar las respuestas.
- Según un juez independiente, inventa una respuesta en más de la mitad de los casos en que la respuesta falta en los pasajes, y a menudo es incompleto cuando la respuesta sí está presente.
- No conoce información actual, noticias, meteorología ni precios.
- Contexto de solo 4096 tokens: las conversaciones largas deben truncarse.
- Las tasas de error aumentan en conversaciones multi-turno y en respuestas largas.
- Rendimiento a nivel de azar en benchmarks de conocimiento tipo quiz (MMLU 25,6 %, TurkishMMLU 20,4 %).
- Matemáticas débiles: GSM8K-tr 4,6 % few-shot y 8,4 % sin herramientas; la herramienta calculadora reduce la puntuación a 2,1 %.
- No fue entrenado para escribir código y a menudo rechaza peticiones de programación.
- Inconsistente sobre su identidad: acierta en torno al 59 % en preguntas abiertas como "¿Quién eres?" y responde erróneamente "sí" el 60 % de las veces en preguntas de sí/no cuando la respuesta correcta es "no".
- La búsqueda web es experimental y el modelo indica que no encuentra la respuesta con más frecuencia que con pasajes de Wikipedia, incluso cuando la información está en los resultados.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte de que no debe usarse en solitario para tareas donde la precisión sea crítica.

## Enlaces

- Hugging Face: https://huggingface.co/Ertugrul1611/AKIL-3-517M
- Tarjeta en turco: https://huggingface.co/Ertugrul1611/AKIL-3-517M/blob/main/README_tr.md
- Repositorio GGUF con carpeta `kopru/`: no disponible la URL exacta en la información proporcionada (referenciado en la model card como "GGUF repository")
