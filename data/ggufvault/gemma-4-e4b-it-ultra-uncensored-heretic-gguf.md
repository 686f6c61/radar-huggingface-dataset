# ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF

## Resumen

`gemma-4-E4B-it-ultra-uncensored-heretic-GGUF` es la versión cuantizada en formato GGUF del modelo `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, un derivado «abolicionista» (abliterated/decensored) del modelo multimodal `google/gemma-4-E4B-it`. Lo publica el usuario `ggufvault`, que actúa como cuantizador, y ofrece los ficheros `Q6_K`, `Q5_K_M` y `Q4_K_M` generados con llama.cpp para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve un caso de uso muy concreto: disponer de un modelo Gemma 4 de tamaño pequeño (E4B, con en torno a 7,5–8 mil millones de parámetros) que rechace muchas menos peticiones que el original —según la model card del modelo base, 3 rechazos de cada 100 frente a 99 de cada 100 en el original— manteniendo una divergencia KL de 0,0076 respecto al modelo de partida. Conserva la arquitectura multimodal (`Gemma4ForConditionalGeneration`) con capacidad de visión y audio, y sigue la plantilla de conversación Gemma 4 Turn Format.

Es relevante ahora porque permite desplegar en hardware de consumo un modelo multimodal con una política de rechazo muy reducida, cuantizado en K-Quants estáticos con un corpus de calibración orientado a chat, tool calling, razonamiento matemático y código. La licencia declarada es Apache 2.0, aunque procede de un modelo Google Gemma, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Gemma4ForConditionalGeneration` (heredada de google/gemma-4-E4B-it) |
| Parametros totales | 7.518.069.290 según metadatos del Hub; la model card del cuantizador indica 8.00B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card del cuantizador no la declara; cita una métrica de contexto largo de 128k para la familia Gemma 4) |
| Tipos de cuantizacion | GGUF estáticos Q8_0, Q6_K, Q5_K_M, Q4_K_M; existe un repositorio separado con iQuants (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, ...) |
| Idiomas soportados | no disponible (la model card no lista idiomas; los tags del Hub no incluyen lista de idiomas) |
| Licencia | apache-2.0 (declarada en el Hub y en la model card) |
| Formato de pesos | GGUF (safetensors/no disponible en este repositorio); incluye ficheros `mmproj` para visión |
| Pipeline | image-text-to-text |
| Librería | transformers (tag), ejecución práctica con llama.cpp / Ollama / LM Studio |
| Tamaño del repositorio | 20,4 GB |
| Fecha de creación / actualización | 2026-12-20 / 2026-12-29 |
| Plantilla de chat | Gemma 4 Turn Format (Jinja2 embebida en `tokenizer.chat_template`, lista para `--jinja`) |
| Tokens EOS | `<turn|>`, `<eos>` |
| Valores de muestreo por defecto | temperature=1.0, top_p=0.95, top_k=64 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo Google Gemma 4 E4B en su variante instruct y multimodal: un decodificador tipo transformer con torre de visión y soporte de audio, empaquetado en GGUF con fichero `mmproj` para la parte visual. El cuantizador no modifica la arquitectura; aplica cuantización K-Quant estática con llama.cpp sobre el checkpoint de `llmfan46`. Los parámetros de pesos del Hub suman 7.518.069.290, mientras la model card del cuantizador redondea a 8.00B; esta discrepancia no queda aclarada en la información disponible.

El modelo base de `llmfan46` es un derivado «uncensored/heretic» obtenido mediante técnicas de abliteración (el tag `ara` sugiere un pipeline de abliteración automatizada). La model card del cuantizador no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el proceso; solo reporta, copiadas del modelo base, las métricas de divergencia KL (0,0076) y de rechazos (3/100 frente a 99/100). La calibración de las cuantizaciones utiliza el corpus `bartowski_v6`, descrito como mezcla estratificada de chat multi-turno, llamada a funciones/herramientas, razonamiento matemático (gsm8k) y código Python (OpenHermes-2.5, python_code_instructions_18k_alpaca).

## Capacidades

- Generación de texto y razonamiento conversacional en formato instruct multi-turno (Gemma 4 Turn Format).
- Procesamiento de imagen: pipeline `image-text-to-text` con ficheros `mmproj`; la family card referencia métricas de MMMU Pro, MathVision, OmniDocBench y MedXPertQA MM.
- Capacidad de audio declarada en los tags de la familia Gemma 4 (métricas CoVoST y FLEURS citadas para E4B/E2B).
- Razonamiento matemático (AIME 2026, GSM8K en calibración) y razonamiento de código (LiveCodeBench, Codeforces ELO referidos a la familia).
- Soporte de tool calling / function calling indicado en la calibración y en la plantilla Jinja con formato de parámetros.
- Uso como agente con razonamiento multi-paso (métrica Tau2 promedio citada para la familia).
- Capacidad de contexto largo: la familia Gemma 4 reporta resultados en MRCR v2 a 128k (25,4 % para E4B).
- Política de rechazo reducida: 3 rechazos de cada 100 según el modelo base, frente a 99/100 del original.

## Casos de uso

- Asistentes conversacionales locales sin filtrado corporativo: el modelo base reduce los rechazos a 3 de cada 100, por lo que es adecuado para entornos de investigación o creación de contenido donde el original bloquea peticiones legítimas.
- Atención al cliente con imágenes: al soportar image-text-to-text, puede recibir capturas o fotos de producto y responder en el mismo hilo conversacional, con plantilla de chat propia de Gemma 4.
- Integración en pipelines de agentes con tool calling: la plantilla Jinja embebida genera calles de función estructuradas, compatible con runtimes llama.cpp con `--jinja`.
- Análisis de documentos escaneados y formularios: la familia reporta 0,181 de distancia de edición en OmniDocBench 1.5 para E4B, lo que permite extracción de texto y estructura en local.
- Generación de código asistida en CPU/GPU de consumo: la calibración incluye código Python y CoT matemático; con Q4_K_M el tamaño de fichero es manejable para entornos de desarrollo individuales.
- Prototipado de investigación sobre alineación y abliteración: permite comparar el comportamiento del original Gemma 4 E4B y del derivado con KL de 0,0076, útil para estudios de falsos rechazos.
- Despliegue offline en Ollama o LM Studio para educación o análisis técnico, sin enviar datos a la nube, incluido audio en los casos en que el runtime exponga mmproj y la parte de audio del transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta versión GGUF en concreto. La model card del cuantizador copia las métricas pre-cuantización del modelo base `llmfan46` (KL y rechazos) y los resultados de la familia Gemma 4:

| Metrica | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (sin think) |
|---|---|---|---|---|---|
| MMLU Pro | 85,2 % | 82,6 % | 69,4 % | 60,0 % | 67,6 % |
| AIME 2026 sin herramientas | 89,2 % | 88,3 % | 42,5 % | 37,5 % | 20,8 % |
| LiveCodeBench v6 | 80,0 % | 77,1 % | 52,0 % | 44,0 % | 29,1 % |
| Codeforces ELO | 2150 | 1718 | 940 | 633 | 110 |
| GPQA Diamond | 84,3 % | 82,3 % | 58,6 % | 43,4 % | 42,4 % |
| Tau2 (media de 3) | 76,9 % | 68,2 % | 42,2 % | 24,5 % | 16,2 % |
| HLE sin herramientas | 19,5 % | 8,7 % | - | - | - |
| HLE con búsqueda | 26,5 % | 17,2 % | - | - | - |
| BigBench Extra Hard | 74,4 % | 64,8 % | 33,1 % | 21,9 % | 19,3 % |
| MMMLU | 88,4 % | 86,3 % | 76,6 % | 67,4 % | 70,7 % |
| MMMU Pro (visión) | 76,9 % | 73,8 % | 52,6 % | 44,2 % | 49,7 % |
| OmniDocBench 1.5 (distancia de edición, menor mejor) | 0,131 | 0,149 | 0,181 | 0,290 | 0,365 |
| MATH-Vision | 85,6 % | 82,4 % | 59,5 % | 52,4 % | 46,0 % |
| MedXPertQA MM | 61,3 % | 58,1 % | 28,7 % | 23,5 % | - |
| CoVoST (audio) | - | - | 35,54 | 33,47 | - |
| FLEURS (menor mejor) | - | - | 0,08 | 0,09 | - |
| MRCR v2 8 agujas 128k (media) | 66,4 % | 44,1 % | 25,4 % | 19,1 % | 13,5 % |

| Metrica del derivado | Este modelo | Modelo original |
|---|---|---|
| Divergencia KL | 0,0076 | 0 (por definición) |
| Rechazos | 3 de cada 100 | 99 de cada 100 |

## Requisitos de hardware

- VRAM estimada para inferencia: para ~7,5–8 mil millones de parámetros, Q4_K_M ronda los 4,5–5 GB de pesos más el `mmproj` y el contexto KV; Q5_K_M en torno a 5,5–6 GB; Q6_K aproximadamente 6,5–7 GB. Cifras orientativas, no publicadas en la model card.
- GPU recomendadas: RTX 4090 (24 GB) permite Q6_K con contexto largo y espacio holgado; RTX 3090 (24 GB) y RTX 4080 (16 GB) soportan Q6_K o Q5_K_M con contexto moderado; GPUs de 8–12 GB (RTX 4060, RTX 3060) permiten Q4_K_M con contexto corto.
- Cabe en GPU de consumo: sí, en todas las GPU con 8 GB o más para Q4_K_M, e incluso en CPU+RAM para inferencia a baja velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, con la plantilla `--jinja`; también transformers para la versión sin cuantizar del modelo base. El repositorio GGUF incluye ficheros `mmproj` para visión.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Cuantizaciones alternativas: existe un repositorio hermano con iQuants (`IQ4_NL`, `IQ4_XS`, `IQ3_M`, etc.) para tamaños menores si la memoria es ajustada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF` | 7,52B (metadatos) / 8B (card) | no disponible (medido a 128k en familia) | apache-2.0 | GGUF, 2.253 descargas | Abliterado, multimodal, 3/100 rechazos |
| `google/gemma-4-E4B-it` | E4B (~8B) | 128k reportado en benchmarks | Gemma Terms of Use | Transformers, safetensors | Original alineado, 99/100 rechazos |
| Gemma 4 E2B | E2B (menor) | 128k reportado | Gemma Terms of Use | Transformers | MMLU Pro 60,0 vs 69,4; menor rendimiento |
| Gemma 3 27B (sin think) | 27B | no disponible | Gemma Terms of Use | Transformers | MMLU Pro 67,6, inferior a E4B en tareas agente (Tau2 16,2 vs 42,2) |

## Limitaciones y advertencias

- La abliteración reduce el filtrado de seguridad; el derivado puede generar contenido que el modelo original bloquea y su uso en producción debe acompañarse de controles externos de contenido.
- Riesgo de alucinación presente como en cualquier modelo de ~8B; la model card no reporta métricas específicas de fidelidad factual.
- La divergencia KL contra el original es de 0,0076, lo que implica cambios en la distribución de salida, aunque pequeños; no se han publicado evaluaciones independientes de calidad tras la abliteración.
- La licencia declarada es Apache 2.0, pero el modelo proviene de Google Gemma y la model card no detalla la cadena de licencias; verificar los términos aplicables antes de un uso comercial.
- Longitud de contexto no declarada explícitamente en esta ficha; la métrica MRCR a 128k es de la familia y podría no reflejar el comportamiento práctico de las cuantizaciones Q4_K_M/Q5_K_M.
- Idiomas no listados en el Hub ni en la model card; no se garantiza cobertura multilingüe más allá de la del original.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida de precisión adicional no cuantificada en la model card.
- El journal de benchmarks de la model card es de la familia Gemma 4, no de esta versión GGUF; los resultados reales tras cuantización pueden ser algo inferiores.
- El repositorio declara `license: apache-2.0` sin incluir el texto original de Gemma Terms; conviene consultar la ficha de Google.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- Modelo upstream: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de iQuants: https://huggingface.co/ggufvault/gemma-4-E4B-it-ultra-uncensored-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
