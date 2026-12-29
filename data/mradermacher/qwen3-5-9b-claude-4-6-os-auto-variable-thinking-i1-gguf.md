# mradermacher/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING-i1-GGUF

## Resumen

Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo afinado DavidAU/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING, que a su vez deriva de la familia Qwen3.5-9B de Alibaba. El modelo base es un transformer denso de 8.953.803.264 parametros (unos 9.000 millones) orientado a escritura creativa, generacion de tramas, continuacion de escenas, narrativa de ficcion y roleplaying, con soporte para todos los generos (ciencia ficcion, romance, etc.).

El rasgo distintivo del afinado es su modo de razonamiento variable ("Auto-Variable-THINKING"), que permite al modelo decidir cuando emitir etiquetas think y cuando responder de forma directa, algo relevante para controlar el coste de tokens en produccion. La cuantizacion i1 emplea ficheros imatrix para preservar calidad en rangos de 1 a 6 bits, cubriendo desde 2,5 GB hasta aproximadamente 8-9 GB por fichero, lo que hace viable su ejecucion en GPUs de consumo.

La relevancia actual reside en que ofrece un modelo de escritura con licencia Apache 2.0, disponible en formato GGUF listo para llama.cpp, Ollama y servidores compatibles con la API de OpenAI, con un catalogo de 25 cuantizaciones para ajustar el equilibrio entre calidad y VRAM. El repositorio acumula 107,7 GB y 2.626 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se detalla en la model card; familia Qwen3.5) |
| Parametros totales | 8.953.803.264 (aprox. 9.000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S y superiores hasta Q6_K (lista completa en la tabla de quants del repo); tambien versiones estaticas en el repo hermano sin sufijo i1 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base esta en bfloat16/safetensors |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no documenta la arquitectura interna del modelo base mas alla de identificarlo como Qwen3.5-9B afinado por DavidAU. Se trata, por el tamano de pesos y la nomenclatura, de un transformer denso de aproximadamente 9.000 millones de parametros, con pesos originales en bfloat16. El afinado se realizo sobre el modelo Qwen3.5-9B-Claude-4.6-OS, una variante orientada a escritura creativa y roleplaying, con etiquetas que mencionan "unsloth", "fine tune", "bfloat16" y "all use cases".

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el modo "Auto-Variable-THINKING": el modelo puede alternar entre respuestas con etiquetas think (razonamiento explicito) y respuestas directas, lo que permite reducir la longitud de salida en tareas de escritura donde el razonamiento extendido aporta poco. Las cuantizaciones i1 de mradermacher se generaron con ficheros imatrix, un metodo que calibra la importancia de cada tensor para minimizar la perdida de calidad en bits bajos.

## Capacidades

- Generacion de texto creativo en ingles y chino: ficcion, ciencia ficcion, romance y todos los generos.
- Generacion de tramas y subtramas, continuacion de escenas y escritura narrativa con prosa vivida ("vivid prosing").
- Roleplaying conversacional multi-turno.
- Razonamiento variable: emite o no etiquetas think segun la tarea ("Auto-Variable-THINKING").
- Conversacion general ("conversational", "all use cases").
- Compatible con endpoints (tag "endpoints_compatible") y con la libreria transformers.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni matematica avanzada en la informacion disponible.

## Casos de uso

- Generacion de novelas y relatos por capitulos: el modelo esta afinado para narrativa de ficcion y continuacion de escenas, por lo que puede mantener estilo y personajes a lo largo de textos largos en ingles o chino.
- Escritura de guiones y tramas para videojuegos o juegos de rol: la capacidad de generar tramas y subtramas permite producir arboles narrativos y misiones secundarias de forma iterativa.
- Roleplaying y personajes conversacionales: el tag "roleplaying" y el modo conversacional lo hacen adecuado para chatbots de personajes en aplicaciones de entretenimiento, con la ventaja de que el modo variable de razonamiento reduce el consumo de tokens en respuestas cortas.
- Asistente de escritura para autores: generacion de borradores, reescritura de pasajes y propuestas de continuacion de escenas, ejecutandose en local con llama.cpp u Ollama en una GPU de consumo.
- Prototipado rapido de productos de ficcion interactiva: al estar en GGUF y ser compatible con endpoints, puede desplegarse detras de una API compatible con OpenAI para pruebas de concepto sin coste de inferencia en la nube.
- Generacion de contenido multilingue ingles-chino: util para editoriales o plataformas que necesitan narrativa en ambos idiomas, aunque no hay datos de calidad comparativa entre idiomas.
- Fine-tuning posterior o experimentacion academica: la licencia Apache 2.0 y los pesos GGUF/imatrix permiten estudiar el efecto de la cuantizacion en tareas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones creativas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, mas overhead de contexto KV): IQ1_S ~2,5 GB; IQ2_M ~3,5 GB; IQ3_M ~4,5 GB; IQ4_XS ~5,2 GB; Q4_K_M ~5,5-6 GB; Q6_K ~8-9 GB. El fichero imatrix (0,1 GB) solo se usa para crear cuantizaciones propias.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) para cuantizaciones Q3/Q4; A100, H100 o L40S para Q6_K o el modelo base en bfloat16 (que requeriria aproximadamente 18 GB solo de pesos en fp16/bf16, mas KV cache).
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2/IQ3 en GPUs de 4-6 GB hasta Q4_K_M en GPUs de 8 GB; en CPU con llama.cpp es viable con cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (tag "endpoints_compatible"); el modelo base en transformers/vLLM requiere los pesos sin cuantizar del repo DavidAU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING-i1-GGUF (este) | ~9.000 M | No disponible | Escritura creativa, roleplaying, razonamiento variable | Apache 2.0 | GGUF i1 y estatico en Hugging Face |
| DavidAU/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING (base) | ~9.000 M | No disponible | Igual, en bfloat16 | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen3.5-9B original | ~9.000 M | No disponible | Modelo generalista | Apache 2.0 (segun familia Qwen) | Hugging Face |
| Otros GGUF de 9B para escritura creativa | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de benchmarks comparativos publicados en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar afinado sobre datos de ficcion, puede reproducir estereotipos narrativos de genero.
- Riesgo de alucinacion: elevado en tareas factuales, ya que el afinado prioriza prosa creativa y no se han publicado evaluaciones de veracidad.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; no hay datos de longitud de contexto, lo que impide asumir ventanas largas sin verificar el config del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el nombre del modelo hace referencia a Qwen y Claude; conviene revisar los terminos del modelo base DavidAU y de la familia Qwen antes de redistribuir.
- Cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K_S) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- El modo "Auto-Variable-THINKING" puede producir respuestas inconsistentes en cuanto a si incluye etiquetas think; en produccion conviene fijar el comportamiento por prompt.
- El repo pesa 107,7 GB por incluir 25 cuantizaciones; descargar solo el fichero necesario.
- No hay garantia de soporte de tool calling ni de integracion con agentes; no se documenta.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING-i1-GGUF
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING-GGUF
- Modelo base afinado: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen3.5-9B-Claude-4.6-OS-Auto-Variable-THINKING-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
