# AndrPixel/SmolLM2-1.7B-Instruct-GGUF-mirror

## Resumen

SmolLM2-1.7B-Instruct es un modelo de lenguaje de 1.711.376.384 parámetros desarrollado por Hugging Face (equipo HuggingFaceTB). Forma parte de la familia SmolLM2, diseñada para ofrecer capacidades de instrucción y razonamiento en un tamaño compacto que pueda ejecutarse en hardware de consumo. El modelo base es un transformer decoder-only denso entrenado desde cero, con una ventana de contexto de 8.192 tokens, y la variante Instruct ha sido afinada para seguir instrucciones y mantener conversaciones multi-turno.

La ficha que nos ocupa, `AndrPixel/SmolLM2-1.7B-Instruct-GGUF-mirror`, no es una publicación oficial del desarrollador, sino un espejo no oficial (mirror) del fichero cuantizado `smollm2-1.7b-instruct-q4_k_m.gguf` publicado originalmente en `HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF` en la revisión `2d4a76a30b4af41ecd395c35725ac11688d4cfe4`. El autor del espejo declara que la copia es byte a byte idéntica al original, con SHA-256 `decd2598bc2c8ed08c19adc3c8fdd461ee19ed5708679d1c54ef54a5a30d4f33`, y que se publica para probar una aplicación de servidor de IA local.

Por tanto, esta ficha describe el modelo subyacente SmolLM2-1.7B-Instruct en su cuantización Q4_K_M, no una variante nueva. Es relevante ahora porque los modelos de ~1,7B parámetros con licencia Apache 2.0 y formato GGUF son candidatos habituales para despliegue local en CPU, portátiles y GPUs de gama media, donde el coste por token y la huella de memoria son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia SmolLM2) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (modelo base SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | GGUF; el fichero de este repo es Q4_K_M |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base se entrena principalmente en ingles, con datos multilingues limitados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero `smollm2-1.7b-instruct-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

SmolLM2-1.7B-Instruct es un transformer decoder-only denso de 1,7B parámetros. La familia SmolLM2 se entrena con un corpus de billones de tokens (el informe técnico de SmolLM2 reporta del orden de 11 billones de tokens para el modelo de 1,7B, con una mezcla que incluye datos web, código, matemáticas y contenido multilingüe, además de una etapa de fine-tuning con datos de instrucciones). La variante Instruct aplica un proceso de alineación supervisada (SFT) seguido de optimización de preferencias (DPO) para mejorar la utilidad conversacional y el seguimiento de instrucciones.

El fichero de este repositorio es una cuantización Q4_K_M generada con llama.cpp, que reduce el peso a aproximadamente 1,1 GB manteniendo la arquitectura y los pesos en formato de bloques de 4 bits con escalas por grupo. La model card del espejo no aporta detalles adicionales sobre entrenamiento; toda la información técnica proviene del modelo base original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés (idioma principal de entrenamiento).
- Seguimiento de instrucciones y formato de chat con plantilla de conversación (ChatML).
- Razonamiento básico y resolución de problemas de complejidad moderada.
- Generación de código y explicación de fragmentos de código.
- Aritmética y problemas matemáticos de nivel escolar y preuniversitario.
- Capacidad de resumen y reescritura de texto.
- Soporte de tool calling limitado (el modelo base no está específicamente entrenado para function calling robusto; se recomienda validación externa).
- No dispone de visión, audio ni modo de razonamiento extendido explícito.

## Casos de uso

- Asistente local en portátil: el fichero Q4_K_M ocupa ~1,1 GB y puede ejecutarse con llama.cpp u Ollama en una CPU moderna con 8 GB de RAM, ofreciendo respuestas conversacionales sin conexión.
- Chatbot de atención al cliente de bajo coste: con 8.192 tokens de contexto puede gestionar conversaciones multi-turno y mantener el historial de una sesión típica de soporte.
- Generación de código en entornos con recursos limitados: útil para autocompletar fragmentos, explicar funciones o generar tests unitarios simples, integrándolo en editores mediante servidores compatibles con la API de OpenAI (por ejemplo, llama.cpp server o Ollama).
- Prototipado rápido de agentes: su tamaño permite iterar en local con bucles de razonamiento de varios pasos, aunque la fiabilidad del tool calling debe validarse con un orquestador externo.
- Procesamiento de documentos en lote: resumen y extracción de información de correos, tickets o artículos en pipelines por lotes en CPU, donde el throughput importa más que la latencia interactiva.
- Educación y demostraciones: modelo adecuado para talleres y entornos docentes donde se enseña inferencia local, cuantización GGUF y despliegue con llama.cpp sin necesidad de GPU.
- Filtrado y clasificación de texto: tareas de etiquetado zero-shot o few-shot con prompts cortos, aprovechando el bajo coste de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este espejo. El informe técnico de SmolLM2 sí publica métricas para el modelo base, pero no se incluyen en la información proporcionada, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero Q4_K_M pesa ~1,1 GB; la inferencia requiere aproximadamente 1,5-2 GB de memoria total contando el contexto KV cache para 8.192 tokens.
- Cabe en cualquier GPU de consumo con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.) y en CPU con 8 GB de RAM.
- GPU recomendadas para mayor throughput: RTX 4090, A10, L4, A100 para servir múltiples peticiones concurrentes.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI. vLLM y TGI no soportan GGUF de forma nativa; para esos motores habría que usar los pesos safetensors originales.
- Latencia y throughput: no disponibles en la información proporcionada; en CPU de gama media se esperan decenas de tokens por segundo, y en GPU de consumo cientos, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-1.7B-Instruct (este espejo, Q4_K_M) | 1,7B | 8.192 | Apache 2.0 | GGUF | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Gemma-2-2B-IT | 2,6B | 8.192 | Gemma Terms of Use | safetensors, GGUF | Hugging Face |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un espejo no oficial: no debe citarse como publicación del desarrollador; la fuente autoritativa es `HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF`.
- Modelo pequeño (1,7B): mayor tasa de alucinación y menor fiabilidad en razonamiento complejo que modelos de 7B o superiores.
- El idioma principal de entrenamiento es el inglés; el rendimiento en castellano es limitado y debe evaluarse antes de usarlo en producción en español.
- Ventana de contexto de 8.192 tokens: insuficiente para documentos largos o conversaciones muy extensas sin técnicas de recuperación (RAG).
- Tool calling no garantizado: el modelo no está específicamente entrenado para function calling; requiere validación y posible reformateo de salidas.
- Licencia Apache 2.0 permite uso comercial, pero el espejo no añade garantías; el usuario debe verificar la licencia en el repositorio original.
- La cuantización Q4_K_M introduce una pérdida de precisión respecto a los pesos originales en fp16/bf16; para tareas sensibles conviene usar cuantizaciones mayores (Q6_K, Q8_0) o los safetensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AndrPixel/SmolLM2-1.7B-Instruct-GGUF-mirror
- Repositorio original GGUF: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct-GGUF
- Modelo original (safetensors): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Informe técnico de SmolLM2: https://arxiv.org/abs/2502.02737
- Blog de SmolLM2: https://huggingface.co/blog/smollm
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
