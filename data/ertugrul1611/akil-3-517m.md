# Ertugrul1611/AKIL-3-517M

## Resumen

AKIL 3 es un modelo de lenguaje de 517 millones de parámetros entrenado desde cero por Ertuğrul Akkuş (AKIL AI) con un enfoque principal en turco y cobertura de nueve idiomas. A diferencia de la mayoría de modelos pequeños disponibles, no es un fine-tune de un modelo existente: los pesos se inicializaron aleatoriamente y se entrenaron con un vocabulario propio de 64k tokens sobre la arquitectura Qwen3.5. Su rasgo más distintivo es el soporte nativo de tool calling mediante el formato de plantilla de chat de Qwen3, reconocido directamente por llama.cpp, Ollama y clientes compatibles con la API de OpenAI.

El modelo está diseñado como asistente conversacional de propósito general para contextos donde el conocimiento memorizado importa menos que la capacidad de delegar en herramientas externas: aritmética, conversión de unidades, fechas y consulta de una tabla de hechos. Con 4096 tokens de contexto, está pensado para interacciones cortas y pipelines ligeros, no para razonamiento de largo alcance ni para generación de código, capacidad que el autor declara explícitamente fuera del alcance del entrenamiento.

Es relevante ahora por dos motivos: demuestra que es posible entrenar un modelo multilingüe funcional con tool calling en hardware de consumo (RTX 5070 de 12 GB), y publica pesos y fuentes de datos bajo licencia Apache 2.0, lo que facilita su uso comercial y su estudio como caso de entrenamiento desde cero en un rango de tamaño poco explorado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen3.5 (tipo `qwen3_5_text`) |
| Parametros totales | 517.240.544 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (el autor menciona carpeta `kopru/`); cuantizaciones concretas no disponibles |
| Idiomas soportados | Turco, ingles, aleman, espanol, frances, ruso, chino, japones, hebreo |
| Licencia | Apache 2.0 (uso comercial permitido) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3.5, con 517 millones de parámetros y un vocabulario propio de 64.000 tokens construido desde cero. No emplea mezcla de expertos ni mecanismos de atención lineal: es una arquitectura convencional, lo que explica su huella de memoria moderada y su compatibilidad con el ecosistema transformers estándar (requiere transformers 5.x por la arquitectura Qwen3.5). El entrenamiento se realizó íntegramente en GPUs NVIDIA GeForce RTX 5070 de 12 GB, un dato relevante porque sitúa el coste de entrenamiento en el rango de hardware de consumo.

El corpus de entrenamiento combina fuentes web de alta calidad y educativas (FineWeb2-HQ, fineweb-2, fineweb-edu, finepdfs-edu, finewiki, finemath), datos matemáticos y de razonamiento (OpenMathReasoning, Mixture-of-Thoughts, ai2_arc, commonsense_qa, gsm8k-tr), conversacionales y de instrucciones (aya_dataset, oasst2, Nemotron-Post-Training-Dataset-v2, smoltalk2, WildChat-4.8M) y corpus de libros y material académico del proyecto common-pile (Project Gutenberg, arXiv, peS2o, LibreTexts, DOAB, entre otros). La model card no especifica el número total de tokens vistos ni el desglose proporcional por fuente. El ajuste conversacional y de tool calling se apoya en los datasets de post-entrenamiento citados; no se detalla si hubo RLHF, DPO u otra técnica de alineación preferencial.

## Capacidades

- Generación de texto y respuesta a preguntas cortas en nueve idiomas, con instrucción explícita de responder en el idioma de la pregunta.
- Tool calling nativo con el formato de plantilla de Qwen3 (`<tools>`, `<tool_call>`, `<tool_response>`), reconocido por llama.cpp, Ollama y clientes compatibles con OpenAI sin configuración adicional.
- Herramientas vistas en entrenamiento, con nombres en turco: `hesap` (aritmética y porcentajes), `birim` (conversión de unidades), `tarih_saat` (fecha y hora actuales), `tarih_farki` (días entre fechas), `saat_hesap` (aritmética de horas) y `olgu_bak` (consulta de tabla de hechos).
- Modo de razonamiento opcional mediante etiquetas think, desactivable con `enable_thinking=False` en la plantilla.
- Respuesta basada en pasajes proporcionados (lectura comprensiva extractiva), con intento de declarar cuándo la respuesta no está en el texto.
- Búsqueda web experimental a través de un puente externo: el modelo emite una llamada `arsiv_ara` que resuelve la carpeta `kopru/` del repositorio GGUF, usando la clave Tavily del propio usuario.
- Aritmética simple y problemas de enunciado cortos (90,1 % en el conjunto aritmético propio sin herramientas).
- No soporta generación de código: el autor indica que el modelo tiende a rechazar peticiones de programación.

## Casos de uso

- Asistente de atención al cliente en turco para consultas breves: el modelo mantiene conversaciones multi-turno dentro de sus 4096 tokens de contexto y puede delegar cálculos de facturas o plazos en las herramientas `hesap` y `tarih_farki`, evitando que el modelo tenga que memorizar aritmética.
- Enrutador de intenciones con function calling: al emitir llamadas estructuradas en formato Qwen3, puede integrarse como primera capa de un agente que decide qué herramienta invocar (conversión de unidades, consulta de fecha, búsqueda de hechos) antes de derivar a un modelo mayor.
- Extracción y respuesta sobre documentos cortos: dado un pasaje en el mensaje de sistema, el modelo redacta respuestas extractivas; útil para resúmenes de fichas técnicas o FAQ donde el texto fuente cabe en contexto y se valida la salida con un juez automático.
- Prototipado y docencia en entrenamiento desde cero: al publicar pesos, vocabulario y fuentes de datos con Apache 2.0, sirve como caso de estudio reproducible para experimentos de alineación y tool calling en GPUs de 12 GB.
- Asistente multilingüe ligero en dispositivos con recursos limitados: con 517 M de parámetros y cuantización GGUF, puede desplegarse en portátiles o entornos edge para tareas de conversión de unidades, fechas y cálculo rápido en nueve idiomas.
- Preprocesamiento en pipelines de datos: puede normalizar fechas, convertir magnitudes y responder preguntas de una tabla de hechos controlada (`olgu_bak`) antes de pasar el resultado a un sistema posterior, con la ventaja de que las herramientas las ejecuta la aplicación, no el modelo.
- Búsqueda web asistida en prototipos: mediante el puente `kopru/` y una clave Tavily, el modelo puede formular consultas y sintetizar resultados, siempre con validación humana por su tendencia a declarar que no encuentra información.

## Benchmarks y rendimiento

Resultados publicados en la model card (informe propio del autor, no verificación independiente):

| Benchmark | Resultado | Notas |
|---|---|---|
| Tool calling, un turno | 96,7 % | Conjunto propio |
| Tool calling, multi-turno | 97,2 % | Conjunto propio |
| Conocimiento básico, turco | 86,6 % sin herramientas / 87,9 % con `olgu_bak` | 11,9 % de respuestas incorrectas aun con herramienta |
| Conocimiento básico, inglés | 89,7 % sin herramientas / 90,7 % con `olgu_bak` | 9,0 % de respuestas incorrectas aun con herramienta |
| Aritmética propia | 90,1 % sin herramientas | Conjunto aritmético del autor |
| GSM8K-tr | 8,4 % sin herramientas; 2,1 % con calculadora; 4,6 % few-shot | Muy por debajo de modelos comparables |
| MMLU | 25,6 % | Nivel de azar |
| Global-MMLU (media 9 idiomas) | 25,6 % | Nivel de azar |
| TurkishMMLU | 20,4 % | Nivel de azar (5 opciones) |
| Identidad, preguntas abiertas | ~59 % correctas | Conjunto propio |
| Identidad, preguntas sí/no | 60 % de falsos positivos | Conjunto propio |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contexto completo de 4096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6 GB de pesos; en 4 bits, alrededor de 0,35 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 5070 y superiores funcionan sin problemas. Para despliegue en servidor, A100 o H100 no son necesarias y aportan poco por el tamaño del modelo.
- Cabe holgadamente en GPU de consumo, incluidos portátiles con gráfica dedicada y placas integradas con memoria unificada.
- Opciones de despliegue: transformers 5.x (requerido por la arquitectura Qwen3.5), llama.cpp, Ollama y clientes compatibles con OpenAI; el repositorio GGUF incluye la carpeta `kopru/` para el puente de herramientas.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de decodificación de decenas de tokens por segundo en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Notas |
|---|---|---|---|---|---|
| AKIL-3-517M | 517 M | 4096 | Sí, formato Qwen3 | Apache 2.0 | Entrenado desde cero, foco en turco, 9 idiomas |
| Qwen2.5-0.5B | 494 M | 32 768 | Sí | Apache 2.0 | Contexto 8 veces mayor y conocimiento general muy superior; no está especializado en turco |
| SmolLM2-360M | 362 M | 8192 | Parcial | Apache 2.0 | Más pequeño y con mejor conocimiento general; tool calling menos estructurado |
| Gemma 3 270M | 270 M | 32 768 | No nativo | Gemma license | Multilingüe amplio, sin tool calling nativo; licencia con restricciones de uso |

La comparación con Qwen2.5-0.5B es la más directa por tamaño y licencia: AKIL 3 ofrece un vocabulario y un ajuste específicos para turco y un formato de tool calling más explícito, pero queda muy por detrás en contexto (4096 frente a 32 768) y en conocimiento general (MMLU al nivel del azar frente a resultados sustancialmente superiores del modelo de Qwen). Los datos de benchmarks de los modelos comparables no se incluyen aquí porque no forman parte de la información proporcionada.

## Limitaciones y advertencias

- Conocimiento memorizado muy limitado: MMLU, Global-MMLU y TurkishMMLU están al nivel del azar (20-25 %), por lo que no debe usarse como fuente de hechos sin herramientas o pasajes de apoyo.
- Alucinación documentada: según un juez independiente citado por el autor, inventa una respuesta en más de la mitad de los casos en que la respuesta no está en los pasajes proporcionados, y a menudo es incompleto cuando sí está.
- Contexto de solo 4096 tokens: las conversaciones largas deben truncarse y el modelo pierde coherencia en diálogos multi-turno extensos.
- Matemáticas débiles: GSM8K-tr en el 8,4 % sin herramientas y el 2,1 % con calculadora; la herramienta empeora el resultado en ese benchmark.
- No escribe código y suele rechazar peticiones de programación; la mayoría de sus rechazos en preguntas ordinarias corresponden a solicitudes de código.
- Identidad inconsistente: acierta alrededor del 59 % en preguntas abiertas sobre sí mismo y da falsos positivos en el 60 % de las preguntas de sí/no.
- No conoce información actual: noticias, clima o precios quedan fuera de su alcance; la búsqueda web es experimental y depende de una clave Tavily del usuario.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte explícitamente de que no debe usarse en solitario en aplicaciones donde la exactitud sea crítica.
- Los benchmarks son un informe propio del autor y no han sido verificados de forma independiente; las cifras de tool calling y conocimiento básico proceden de conjuntos internos.
- El modelo no ejecuta las herramientas: la aplicación debe interpretar las llamadas y devolver los resultados, lo que traslada la responsabilidad de validación al integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ertugrul1611/AKIL-3-517M
- Model card en turco: https://huggingface.co/Ertugrul1611/AKIL-3-517M/blob/main/README_tr.md
- Repositorio GGUF con puente de herramientas (carpeta `kopru/`): referenciado en la model card, URL exacta no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
