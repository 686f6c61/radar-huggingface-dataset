# kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF

## Resumen

Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF es una reedición cuantizada en GGUF del modelo xtools-at/Qwen3.8-27B-CodeForge-3xMerge, un merge ponderado de tres fine-tunes de Qwen/Qwen3.8-27B (Coder390 EfficientThink de nerkyor, Fable Distill de TeichAI y Qwopus Coder Flash de Jackrong) orientado a generación de código, razonamiento y conversación multimodal. La publica el usuario kingjones777 y está diseñada específicamente para ejecutarse en el motor Super Roc (versión 0.28.1 o superior) sobre hardware AMD con arquitectura Strix Halo (Ryzen AI Max+ 395, gfx1151).

El valor diferencial de esta ficha es la cuantización ROCmFP4/ROCmFP5, un formato de 4 a 5 bits por peso optimizado para GPUs AMD, junto con la integración de un drafter DFlash2 de z-lab para decodificación especulativa y soporte de visión mediante un fichero mmproj separado. El modelo tiene 27.320.697.856 parámetros en precisión completa y el repositorio ocupa 67,4 GB en total; las variantes publicadas ocupan entre 15,3 GB (LEAN) y 18,4 GB (COHERENT).

Es relevante ahora porque el autor publica mediciones concretas de rendimiento sobre Strix Halo: hasta 751 tok/s de procesamiento de prompt y hasta 76,0 tok/s de generación con la variante LEAN, manteniendo un 94,5 % de coincidencia en el siguiente token respecto al modelo original en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B con merge ponderado de tres fine-tunes (no disponible el detalle interno exacto) |
| Parametros totales | 27.320.697.856 en precision completa |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de arranque con `--context 131072`) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits por peso), ROCmFP5 (variantes FAST y COHERENT), Q6_K (6,56 bpp para cabeza de salida e embeddings), Q8_0 (8,5 bpp para cabeza de draft y capas recurrentes), FP32 para normas y escalas; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con ficheros `.recipe.json` asociados y un mmproj BF16 separado) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B-CodeForge-3xMerge, un merge ponderado construido por xtools-at a partir de tres fine-tunes del Qwen3.8-27B oficial: Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2 de nerkyor, Qwen3.8-27B-Fable-Distill de TeichAI y Qwopus3.8-27B-Coder-Flash de Jackrong. Los tres son fine-tunes de Qwen/Qwen3.8-27B. El repositorio de kingjones777 no aporta entrenamiento propio: su trabajo consiste en cuantizar a menor precisión para Strix Halo y en el motor de ejecución (Super Roc).

La cuantización ROCmFP4 utilizada en los ficheros LEAN es un formato de 4 bits para GPUs AMD que almacena 4,25 bits por peso con una escala cada 32 pesos. Según la model card, los ficheros se estructuran asi: capas feed-forward, atención, capas recurrentes y cabeza de draft en ROCmFP4 (13,12 GB), cabeza de salida y embedding de entrada en Q6_K (2,09 GB), cabeza de draft y capas recurrentes en Q8_0 (81 MB) y capas recurrentes, normas y escalas en FP32 (11 MB). Se incluye decodificación especulativa mediante el drafter DFlash2 de z-lab (fichero Q4_K_M separado), y un mmproj BF16 (0,93 GB) que habilita las capacidades de image-text-to-text. No se aportan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno con plantillas de chat.
- Generación y razonamiento sobre código, incluida la capacidad de integrarse en tareas de programación (el autor mide "code" y "prose" por separado con velocidad mayor en código).
- Comprensión de imágenes combinada con texto (pipeline `image-text-to-text`) gracias al fichero mmproj BF16.
- Razonamiento: la model card menciona pruebas con "thinking off", por lo que existe un modo de razonamiento que puede activarse o desactivarse.
- Servidor compatible con la API de chat mediante `superroc serve`, con endpoints compatibles (`endpoints_compatible` en los tags).
- Decodificación especulativa compatible con DFlash2 para acelerar la generación.
- Ajuste de contexto configurable a través de `--context`.

## Casos de uso

- Autocompletado y asistencia de código en ide local sobre Strix Halo: la variante FAST (17,4 GB) o LEAN (15,3 GB) caben en memorias unificadas de 128 GB y generan a 55-76 tok/s en código, lo que hace viable la integración directa en un entorno de desarrollo sin depender de la nube.
- Chat de programación con contexto largo: el servidor admite conversaciones de hasta 131.072 tokens, lo que permite pegar repositorios enteros o documentación técnica de decenas de miles de tokens y mantener coherencia dentro de ese contexto.
- Análisis de documentos técnicos largos: con prompts de 32K tokens y velocidades de procesamiento superiores a 500 tok/s, se pueden analizar manuales, contratos o papers en un único turno sin fragmentación manual.
- Asistencia multimodal ligera: con el mmproj BF16 se puede pasar una captura de pantalla de un error o diagrama de arquitectura y pedir explicaciones o sugerencias de código.
- Servidor local con API OpenAI-compatible: `superroc serve` expone un endpoint HTTP que puede ser consumido por aplicaciones de terceros, agentes o scripts, lo que permite montar un backend de inferencia en una máquina con Ryzen AI Max+ 395.
- Evaluación de modelos cuantizados para AMD: la presencia de tres variantes de fidelidad (94,5 %, 96,1 %, 97,0 % de coincidencia con el original en siguiente token) permite hacer benchmarking comparativo de calidad frente al modelo en precisión completa.

## Benchmarks y rendimiento

| Variante | Tamano | Prompt processing (hasta) | Generación (hasta) | Coincidencia siguiente palabra |
|---|---:|---:|---:|---:|
| LEAN (ROCmFP4) | 15,3 GB | 751 tok/s | 76,0 tok/s | 94,5 % |
| FAST (ROCmFP5) | 17,4 GB | 601 tok/s | 67,0 tok/s | 96,1 % |
| COHERENT (ROCmFP5) | 18,4 GB | 576 tok/s | 59,0 tok/s | 97,0 % |

**Ejecución completa sobre cuatro textos** (prompt/generación en tok/s):

| Variante | prosa 4K | código 4K | prosa 32K | código 32K |
|---|---:|---:|---:|---:|
| LEAN | 751 / 25,7 | 732 / 55,0 | 653 / 20,3 | 620 / 43,1 |
| FAST | 601 / 22,1 | 591 / 39,4 | 538 / 19,8 | 516 / 37,2 |
| COHERENT | 576 / 20,0 | 567 / 46,6 | 519 / 19,6 | 499 / 37,4 |

Las mediciones se realizaron con prompts públicos de 3.200 a 46.000 tokens (Strix Benchmarks), razón de pensamiento desactivada, temperatura 0, una petición a la vez, caché vacía y 128 tokens generados, sobre un Ryzen AI Max+ 395 (gfx1151) con 128 GB de RAM y perfil "performance" (~140 W bajo carga). La coincidencia de "siguiente palabra" se midió sobre 10.341 posiciones de prosa en inglés, código y chats.

Para la versión anterior (release 0.20.0 de Super Roc): prompt processing 578,7 tok/s, generación 26,55 tok/s, código 32,0 tok/s. Perplejidad en un documento técnico en inglés de 11K tokens con contexto 4096: 5,21, frente a 5,14 del Q4_K_M estándar del mismo modelo.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM / memoria unificada**: los ficheros GGUF ocupan 15,3 GB (LEAN), 17,4 GB (FAST) y 18,4 GB (COHERENT). El autor explica que la longitud de contexto solicitada (`--context`) determina la memoria adicional necesaria; sin ella, el servidor toma el mayor contexto que quepa.
- **Hardware principal**: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada. Las velocidades medidas se tomaron con perfil de rendimiento a ~140 W. El autor indica que con menor límite de potencia el chip rinde menos.
- **Otras GPUs AMD**: la model card menciona un build en vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103). El resto de la información sobre ese build no está incluida en el fragmento disponible.
- **GPU NVIDIA**: no disponible; los ficheros usan ROCmFP4/ROCmFP5 específicos para AMD.
- **Despliegue**: motor Super Roc 0.28.1 o superior (con `superroc serve`), con ficheros `.recipe.json`; decodificación especulativa opcional con el drafter DFlash2 Q4_K_M de z-lab; soporte de visión mediante mmproj BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia / throughput**: ver tabla de benchmarks; el código es más rápido que la prosa (p. ej. LEAN: 55,0 tok/s en código vs. 25,7 tok/s en prosa a 4K de contexto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF | 27,3 B | 131.072 (configurable) | Hasta 751 tok/s prompt y 76,0 tok/s gen (Strix Halo) | Apache-2.0 | GGUF en Hugging Face; requiere Super Roc |
| xtools-at/Qwen3.8-27B-CodeForge-3xMerge | 27,3 B (aprox., mismo modelo base) | no disponible | Precisión completa; usado como referencia de calidad | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B | no disponible | 131.072 (según ejemplo del README) | No disponible | no disponible | Hugging Face |

No se dispone de datos de comparación con otros modelos GGUF de código de tamaño similar (por ejemplo, de la familia DeepSeek-Coder o CodeLlama) en la información proporcionada.

## Limitaciones y advertencias

- Las velocidades publicadas se midieron exclusivamente en un Ryzen AI Max+ 395; no hay garantía de rendimiento equivalente en otras GPUs o en configuraciones con menos potencia.
- Las variantes con cuantización más agresiva (LEAN, 94,5 % de coincidencia) pierden fidelidad respecto al original en precisión completa; para tareas donde la exactitud del token es crítica puede ser preferible COHERENT.
- Los formatos ROCmFP4 y ROCmFP5 no son estables ni ampliamente soportados: la propia card advierte que Hugging Face no conoce esos tipos de tensor y puede etiquetar mal el repositorio.
- El motor Super Roc 0.28.1 o superior es un requisito; los ficheros no están validados para otros motores de inferencia.
- Existe una advertencia explícita en la model card sobre el uso de temperaturas por encima de 0, dependiendo de la configuración; las mediciones de calidad (coincidencia de siguiente palabra) se hicieron con temperatura 0.
- Los datos de idiomas soportados no están disponibles; las mediciones de calidad se hicieron solo con prosa en inglés y código.
- Riesgo de alucinación no evaluado en la información disponible.
- Licencia Apache-2.0 permitida para uso comercial, pero el modelo base y los fine-tunes de origen tienen sus propias licencias que deben revisarse por separado.
- La model card no documenta sesgos conocidos ni limitaciones de contexto más allá del máximo configurado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF
- Modelo base (merge): https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge
- Base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Fine-tune Coder390 EfficientThink (nerkyor): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Fine-tune Fable Distill (TeichAI): https://huggingface.co/TeichAI/Qwen3.8-27B-Fable-Distill
- Fine-tune Qwopus Coder Flash (Jackrong): https://huggingface.co/Jackrong/Qwopus3.8-27B-Coder-Flash
- Drafter DFlash2 de z-lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Motor Super Roc (release 0.28.1): https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Strix Benchmarks (prompts de referencia): https://github.com/JohannesBertens/strix-benchmarks
- Ficheros MTP/ROCmFP4 de soporte: https://huggingface.co/kingjones777/Qwen3.8-27B-ROCmFP4-STRIX-MTP-GGUF
