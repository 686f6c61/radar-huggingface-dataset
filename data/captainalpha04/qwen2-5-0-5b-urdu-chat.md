# CaptainAlpha04/qwen2.5-0.5b-urdu-chat

## Resumen
Qwen2.5-0.5B Urdu-English (CPT + SFT) es un modelo de generacion de texto de 494 millones de parametros desarrollado por CaptainAlpha04 a partir de Qwen/Qwen2.5-0.5B. Adapta un modelo base de Qwen2.5 al urdu y al ingles mediante un proceso en dos fases: preentrenamiento continuo (CPT) con 150 millones de tokens de urdu limpio y un amortiguador de repeticion en ingles, seguido de ajuste supervisado (SFT) con plantilla ChatML sobre una mezcla bilinguee de instrucciones. El problema que aborda es la baja calidad del urdu en modelos pequenos: Qwen2.5-0.5B-Instruct obtiene una perplejidad de 13,22 en urdu y una puntuacion global de 4,20/10 en evaluacion con LLM como juez, mientras que este modelo alcanza 4,19 de perplejidad y 7,34/10.

Es relevante porque demuestra que es posible mejorar sustancialmente el rendimiento en un idioma de bajos recursos con un presupuesto de computo muy reducido: el entrenamiento completo se realizo en una unica GPU RTX 5070 Laptop de 8 GB, con 8,15 horas para el CPT y unas 6 horas para el SFT. Ademas, el autor publica cuantizaciones GGUF (Q8_0 de 531 MB) para despliegue en dispositivos moviles, lo que facilita la inferencia local en Android via PocketPal AI o ChatterUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con plantilla ChatML |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 disponible; no se detallan otras cuantizaciones |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen2.5-0.5B, un transformer decoder-only con 494 millones de parametros. El entrenamiento se estructura en dos etapas. En la primera, el preentrenamiento continuo (CPT) se aplica con actualizacion completa de parametros sobre 150 millones de tokens, combinando urdu limpio y deduplicado (crawls de noticias, Makhzan, Wikisource, Wikipedia y FineWeb-2 filtrado por calidad) con un amortiguador de repeticion en ingles (FineWeb-Edu) para mitigar el olvido catastrofico. Las ablaciones muestran que la proporcion de urdu en el CPT afecta al equilibrio entre idiomas: con un 90 % de urdu se obtiene una perplejidad de 4,90 en urdu y 15,95 en ingles; con un 100 % la perplejidad en urdu baja a 4,81 pero la de ingles se degrada hasta 19,46.

La segunda etapa es un ajuste supervisado (SFT) con plantilla ChatML sobre una mezcla de instrucciones bilinguee que incluye Urdu-Instruct, Aya, Alpaca traducido, XL-Sum Urdu, FineTranslations y SmolTalk. El modelo debe usarse igual que Qwen2.5-0.5B-Instruct y responde en el idioma de la peticion. El autor reporta la ablacion de SFT sin CPT: esta variante obtiene mejor Belebele en urdu (37,2 frente a 33,8), mejor MMLU en ingles (45,4 frente a 40,6) y mejor GSM8K (40,4 frente a 29,6), pero peor chrF++ en traduccion en→ur (35,3 frente a 37,7), lo que sugiere que el CPT aporta principalmente calidad de generacion en urdu.

## Capacidades
- Generacion de texto conversacional en urdu e ingles con plantilla ChatML y respuesta en el idioma de la peticion.
- Traduccion bidireccional ingles↔urdu: chrF++ de 37,7 en en→ur y 50,0 en ur→en.
- Resumen en urdu (XL-Sum): chrF++ de 28,6.
- Responder preguntas y tareas de comprension en urdu (UrduMMLU 32,4; Belebele ur 33,8).
- Razonamiento matematico basico (GSM8K 29,6), inferior a Qwen2.5-0.5B-Instruct (46,4).
- Consistencia linguistica en evaluacion con juez: 96,9 sobre 100 en el conjunto de jueces.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Etiquetas think: no mencionadas en la model card.

## Casos de uso
- Atencion al cliente en urdu e ingles en dispositivos moviles: el modelo responde en el idioma de la peticion y, con cuantizacion Q8_0 (531 MB), cabe en telefonos con 4 GB de RAM usando PocketPal AI o ChatterUI, lo que permite despliegue local sin conexion.
- Traduccion en→ur y ur→en en entornos con recursos limitados: con chrF++ de 37,7 y 50,0 respectivamente, supera ampliamente a Qwen2.5-0.5B-Instruct (9,5 y 26,5), siendo util para traduccion asistida en articulos breves.
- Resumen de noticias y documentos en urdu: el modelo supera el chrF++ de Qwen2.5-0.5B-Instruct en XL-Sum urdu (28,6 frente a 27,2) y puede ejecutarse en CPU con llama.cpp.
- Clasificacion y respuesta a preguntas en urdu: UrduMMLU de 32,4 frente a 27,2 de Qwen2.5-0.5B-Instruct, util para asistentes de consulta en movil.
- Chat embebido en aplicaciones Android offline: el GGUF Q8_0 incluye la plantilla de chat embebida y consume unos 0,8 GB de RAM; el autor recomienda Q8_0 sobre 4 bits porque la cuantizacion de 4 bits degrada notablemente el urdu en modelos de 0,5B.
- Experimentacion educativa con preentrenamiento continuo multilingue: el autor publica la ablacion de proporcion de urdu (0 %, 50 %, 75 %, 90 %, 100 %) y las metricas de computo, siendo un caso reproducible para investigacion sobre adaptacion de idiomas de bajos recursos en GPUs de 8 GB.
- Generacion de texto en ingles como caso secundario: aunque el MMLU en ingles baja de 46,5 a 40,6, el modelo conserva capacidad competitiva y el SFT sin CPT muestra que se puede priorizar el ingles si el CPT se reduce.

## Benchmarks y rendimiento

### Perplejidad y precision en seleccion multiple

| Modelo | PPL ur ↓ | PPL en ↓ | Belebele ur | Belebele en | UrduMMLU | MMLU en |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 12,49 | 14,14 | 30,1 | 56,6 | 31,2 | 45,6 |
| Qwen2.5-0.5B-Instruct | 13,22 | 14,86 | 30,5 | 58,4 | 27,2 | 46,5 |
| CPT solo | 3,86 | 16,53 | 33,3 | 45,4 | 32,2 | 39,6 |
| CPT → SFT (este modelo) | 4,19 | 20,13 | 33,8 | 48,4 | 32,4 | 40,6 |
| SFT solo (sin CPT) | 5,82 | 18,22 | 37,2 | 56,1 | 33,5 | 45,4 |
| Qwen2.5-1.5B-Instruct | – | – | 45,5 | 81,9 | 27,8 | 60,7 |
| Qwen2.5-3B-Instruct | – | – | 58,4 | 90,5 | 39,7 | 66,4 |

### Tareas generativas (plantilla de chat, greedy)

| Modelo | chrF++ en→ur | chrF++ ur→en | chrF++ XL-Sum ur | GSM8K | Consistencia linguistica |
|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 4,3 | 19,8 | 16,5 | 27,2 | 76,6 |
| Qwen2.5-0.5B-Instruct | 9,5 | 26,5 | 27,2 | 46,4 | 98,4 |
| CPT → SFT (este modelo) | 37,7 | 50,0 | 28,6 | 29,6 | 96,9 |
| SFT solo (sin CPT) | 35,3 | 47,1 | 26,2 | 40,4 | 96,9 |
| Qwen2.5-1.5B-Instruct | 11,3 | 37,9 | 27,8 | 74,8 | 93,8 |
| Qwen2.5-3B-Instruct | 21,6 | 46,7 | 28,9 | 86,8 | 100,0 |

### LLM como juez (qwen_qwen3-8b, escala 1-10, 64 prompts)

| Modelo | Global | Utilidad | Fluidez | Idioma | QA | Resumen | Traduccion | Prompts urdu | Prompts ingles |
|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 2,58 | 2,31 | 4,02 | 6,11 | 3,03 | 3,19 | 1,06 | 1,06 | 4,09 |
| Qwen2.5-0.5B-Instruct | 4,20 | 3,91 | 5,73 | 7,58 | 4,94 | 5,62 | 1,31 | 1,38 | 7,03 |
| CPT → SFT (este modelo) | 7,34 | 6,47 | 8,36 | 9,44 | 7,88 | 7,31 | 6,31 | 6,75 | 7,94 |
| SFT solo (sin CPT) | 7,06 | 6,19 | 8,28 | 9,45 | 7,72 | 6,94 | 5,88 | 5,75 | 8,38 |
| Qwen2.5-1.5B-Instruct | 5,58 | 5,19 | 6,70 | 8,62 | 5,69 | 7,56 | 3,38 | 2,50 | 8,66 |
| Qwen2.5-3B-Instruct | 6,67 | 6,14 | 7,31 | 8,80 | 6,84 | 7,94 | 5,06 | 4,09 | 9,25 |

### Ablacion de proporcion de urdu en CPT (20M tokens)

| Proporcion urdu | PPL ur ↓ | PPL en ↓ | Belebele ur | Belebele en | UrduMMLU | MMLU en |
|---|---|---|---|---|---|---|
| 0 % (base, sin CPT) | 12,49 | 14,14 | 30,1 | 56,6 | 31,2 | 45,6 |
| 50 % | 5,34 | 15,07 | 33,0 | 54,8 | 31,2 | 45,5 |
| 75 % | 5,03 | 15,43 | 32,3 | 54,6 | 30,3 | 45,7 |
| 90 % | 4,90 | 15,95 | 34,6 | 54,8 | 31,3 | 44,8 |
| 100 % | 4,81 | 19,46 | 36,1 | 55,0 | 32,6 | 44,8 |

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,86 GB en bf16/fp16 para los 494 millones de parametros; unos 0,8 GB de RAM en movil con Q8_0 (531 MB de fichero).
- GPU recomendadas: no requiere GPU dedicada para inferencia; el autor reporta mediciones en CPU de portatil con llama.cpp. Para entrenamiento completo se uso una RTX 5070 Laptop de 8 GB, con 5,1 GiB de pico en el CPT y 6,8 GiB en el SFT sobre el CPT.
- Cabe sin problema en GPUs de consumo (RTX 4060, RTX 4090), telefonos con 4 GB o mas y CPUs de portatil.
- Opciones de despliegue: llama.cpp (incluye `llama-cli -m qwen2.5-0.5b-urdu-chat-Q8_0.gguf -cnv`), PocketPal AI y ChatterUI en Android. No se confirma soporte de vLLM, Ollama o TGI en la informacion proporcionada.
- Rendimiento medido con `llama-bench` en CPU de portatil (prompt de 128 tokens y 128 tokens generados): 290 tok/s de prompt y 55 tok/s de generacion con 2 hilos; 499 y 84 con 4 hilos; 572 y 99 con 8 hilos.
- Latencia y throughput en GPU: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UrduMMLU | MMLU en | chrF++ en→ur | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (CPT → SFT) | 0,5B | No disponible | 32,4 | 40,6 | 37,7 | Apache 2.0 |
| Qwen2.5-0.5B-Instruct | 0,5B | No disponible | 27,2 | 46,5 | 9,5 | Apache 2.0 |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible | 27,8 | 60,7 | 11,3 | Apache 2.0 |
| Qwen2.5-3B-Instruct | 3B | No disponible | 39,7 | 66,4 | 21,6 | Apache 2.0 |

El modelo supera a Qwen2.5-0.5B-Instruct en todas las metricas de urdu (perplejidad 4,19 frente a 13,22; UrduMMLU 32,4 frente a 27,2; traduccion en→ur 37,7 frente a 9,5), pero queda por debajo en ingles (MMLU 40,6 frente a 46,5; Belebele en 48,4 frente a 58,4) y en GSM8K (29,6 frente a 46,4). Frente a Qwen2.5-3B-Instruct, el modelo es competitivo en traduccion y en la evaluacion con juez (7,34 frente a 6,67), pese a ser seis veces mas pequeno, pero pierde en ingles y en GSM8K.

## Limitaciones y advertencias
- Degradacion del ingles: el CPT con un 100 % de urdu sube la perplejidad en ingles a 19,46; en el modelo final sube a 20,13 y el MMLU en ingles baja de 46,5 a 40,6 respecto a Qwen2.5-0.5B-Instruct.
- Razonamiento matematico debil: GSM8K de 29,6 frente a 46,4 de Qwen2.5-0.5B-Instruct; no apto para tareas aritmeticas o de logica compleja.
- Cuantizacion: el autor advierte que en modelos de 0,5B la cuantizacion a 4 bits degrada notablemente el urdu; recomienda Q8_0.
- Riesgo de alucinacion: no se han publicado evaluaciones de tasas de alucinacion; como modelo de 0,5B en idioma de bajos recursos, cabe esperar riesgo considerable en hechos y datos.
- Sesgos: no se proporciona analisis de sesgos; los datos de entrenamiento incluyen crawls de noticias y Wikipedia, con los sesgos inherentes a esas fuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; debe conservarse el aviso de licencia y el modelo base Qwen/Qwen2.5-0.5B tambien es Apache 2.0.
- Documentacion incompleta: no se especifica la longitud de contexto, el esquema completo de cuantizaciones ni el soporte de tool calling o agentes.
- Adopcion baja: 268 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente de los resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/CaptainAlpha04/qwen2.5-0.5b-urdu-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Referencia equivalente de chat: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Aplicacion movil PocketPal AI: no disponible en los datos proporcionados
- Paper o blog del autor: no disponible en los datos proporcionados
- Repositorio de llama.cpp: no disponible en los datos proporcionados
