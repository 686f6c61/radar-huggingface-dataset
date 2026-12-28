# K-Ai-Official/Kosei-6-E4B

## Resumen

Kosei 6 E4B es un ajuste fino (fine-tuning) del modelo Google Gemma 4 E4B en su variante instruction-tuned, desarrollado por K-Ai como sucesor de Kosei 5 E4B. Se trata de un modelo multimodal de tipo image-text-to-text orientado a generacion de texto y conversacion, con soporte para indonesio, ingles y japones. El autor lo distribuye bajo licencia Apache-2.0 y lo presenta como su regalo de Navidad 2026 para la comunidad.

El modelo se ha entrenado con QLoRA sobre una unica NVIDIA T4 y el adaptador se ha fusionado en los pesos base. Se ha afinado especificamente en matematicas, programacion, preguntas de opcion multiple y tool calling, con especial enfasis en reducir llamadas innecesarias a herramientas respecto a la version anterior. El repo ocupa 16.0 GB y las etiquetas indican compatibilidad con endpoints.

Su relevancia actual radica en ser un modelo pequeno, multilingue (indonesio, ingles, japones) y bajo licencia permisiva, que anade soporte de tool calling estructurado sobre una arquitectura base de Gemma 4. No se han publicado resultados de benchmarks formales comparables que permitan un analisis de rendimiento riguroso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (base google/gemma-4-E4B-it), transformer multimodal image-text-to-text |
| Parametros totales | Alrededor de 8B incluyendo embeddings (dato del autor) |
| Parametros activos | Alrededor de 4,5B (dato del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA; pesos en safetensors) |
| Idiomas soportados | Indonesio (id), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 E4B instruction-tuned y se ha afinado mediante QLoRA, fusionando despues el adaptador en los pesos base. La arquitectura subyacente es la de Gemma 4, de tipo transformer, con capacidades multimodales imagen-texto-texto y aproximadamente 4,5B de parametros efectivos (8B contando embeddings).

El entrenamiento se ha realizado sobre el conjunto K-Ai-Official/Kosei-6-SFT, revision 17173ce2bf. Los datos combinan fuentes publicas (arc, autowikiqa, aya, globalmmlu, gsm8k, math, mbpp, opencode) y datos sinteticos generados por K-Ai, incluyendo problemas matematicos program-generated, ejemplos de restraint donde se declara herramienta pero no se usa, y dialogos con dos llamadas a herramientas en un mismo turno. En total, se anaden 677 ejemplos de entrenamiento/validacion orientados a reducir llamadas innecesarias a herramientas y ampliar la variedad de tool calling. No se menciona el numero total de tokens de entrenamiento ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto y respuesta a preguntas en indonesio, ingles y japones
- Razonamiento matematico paso a paso (estilo GSM8K y MATH, ademas de problemas de enunciado en indonesio y japones)
- Generacion de codigo en Python
- Respuesta a preguntas de opcion multiple
- Tool calling en el formato nativo de Gemma 4 con las herramientas `web_search(query)`, `calculator(expression)` y `get_current_datetime(timezone)` (nombres IANA como `Asia/Jakarta`)
- Capacidad multimodal image-text-to-text heredada de la base Gemma 4
- Seguimiento de instrucciones con prompt de sistema que define el rol de Kosei y reglas de uso de herramientas

## Casos de uso

- Asistencia conversacional multilingue en indonesio, ingles y japones: el modelo puede mantener dialogos y responder preguntas generales en los tres idiomas, siendo adecuado para productos destinados a mercados del sudeste asiatico y Japon.
- Resolucion de problemas matematicos con calculadora: el modelo puede decidir cuando invocar `calculator(expression)` para aritmetica compleja o conversiones de unidades, moneda y porcentajes, reduciendo errores de calculo.
- Busqueda web aumentada (RAG ligero): integrado en un pipeline que ejecute `web_search(query)`, el modelo puede responder preguntas de actualidad, aunque con precision variable segun el idioma.
- Generacion de codigo y asistencia de programacion basica en Python: el entrenamiento incluye mbpp y opencode, por lo que es util para prototipado, explicaciones de codigo y correcciones sencillas.
- Automatizacion de calculo de fechas: mediante `get_current_datetime(timezone)` el modelo puede resolver aritmetica de fechas y zonas horarias para flujos de planificacion o recordatorios.
- Educacion y tutoria: el modelo puede responder preguntas de opcion multiple y explicar conceptos, lo que lo hace util para aplicaciones de estudio con feedback paso a paso.
- Prototipos de agentes con tool calling en entornos controlados: dada su licencia Apache-2.0 y su pequeno tamano, sirve para experimentar con agentes que encadenan dos llamadas a herramientas por turno, siempre que el backend y la validacion de argumentos los aporte el desarrollador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si reporta mediciones sobre conjuntos pequenos de prueba automatica:

| Metrica | Kosei 6 E4B | Kosei 5 E4B | Gemma 4 E4B original |
|---|---|---|---|
| Prompts "sin herramienta necesaria" (12) con llamada innecesaria | 0 | 3 | 0 |
| Precision de busqueda web en indonesio (20 preguntas, resultados mock) | 0.65 | 0.95 | No disponible |
| MMLU (conocimiento general) | Sin cambio claro dentro de los intervalos de confianza del 95% | Sin cambio claro | Referencia |

Los datos proceden de muestras pequenas, por lo que deben interpretarse con sus intervalos. Destaca la reduccion de llamadas innecesarias a herramientas, a costa de una menor frecuencia de busqueda y calculo en algunos idiomas.

## Requisitos de hardware

- El modelo tiene alrededor de 4,5B de parametros efectivos (8B con embeddings) y el repositorio ocupa 16.0 GB en safetensors.
- VRAM estimada: no disponible de forma oficial; en funcion del calculo habitual para un modelo de este tamano, la inferencia en precision completa requeriria aproximadamente 16-32 GB, y en cuantizacion de 4 bits alrededor de 6-8 GB. Se trata de estimaciones no confirmadas por el autor.
- GPU recomendadas: el autor solo indica que el ajuste fino se realizo en una NVIDIA T4 en QLoRA. No se especifican GPU recomendadas para inferencia.
- Compatibilidad con GPU de consumo: no confirmada; los modelos de este tamano suelen caber en tarjetas de 8-16 GB con cuantizacion, pero no hay datos del autor.
- Opciones de despliegue: la model card usa transformers (`AutoProcessor`, `AutoModelForMultimodalLM`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Kosei 6 E4B | ~4,5B efectivos (8B con embeddings) | No disponible | Mediciones pequenas, sin benchmarks estandar | Apache-2.0 |
| Kosei 5 E4B | ~4,5B efectivos | No disponible | Mas llamadas innecesarias a herramientas; mayor precision en busqueda ID (0.95) | Apache-2.0 |
| Gemma 4 E4B (base original) | ~4,5B efectivos | No disponible | 0 llamadas innecesarias en la prueba de 12 prompts | No disponible en la informacion |

Alternativas adicionales de la misma categoria no estan detalladas en la informacion proporcionada; no se dispone de datos suficientes para una comparativa mas amplia.

## Limitaciones y advertencias

- La model card se basa en muestras muy pequenas (12 prompts, 20 preguntas); las diferencias reportadas tienen intervalos de confianza amplios.
- El modelo puede llamar a herramientas de forma innecesaria o omitir la llamada cuando deberia usarla.
- Los datos de herramientas son sinteticos y limpios; las salidas reales de herramientas pueden ser mas ruidosas y provocar fallos.
- En uso con busqueda web, la precision en indonesio bajo de 0,95 a 0,65 frente a Kosei 5; si el uso intensivo de busqueda es critico, conviene evaluar ambos modelos.
- El autor advierte de validar siempre los argumentos de las herramientas antes de ejecutarlas y de no usar `eval` de Python para la expresion de la calculadora; recomienda un evaluador basado en AST.
- El soporte de idiomas documentado se limita a indonesio, ingles y japones; no se garantiza el rendimiento en otros idiomas.
- No se han publicado benchmarks estandar ni datos de sesgos, alucinacion o seguridad.
- La longitud de contexto y los requisitos exactos de VRAM no estan documentados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it condiciona las obligaciones aplicables a derivados; conviene revisar la licencia de la base.

## Enlaces

- Hugging Face: https://huggingface.co/K-Ai-Official/Kosei-6-E4B
- Dataset de entrenamiento: https://huggingface.co/datasets/K-Ai-Official/Kosei-6-SFT
- Modelo base: la model card indica google/gemma-4-E4B-it como base; no se proporciona URL directa en la informacion disponible.
