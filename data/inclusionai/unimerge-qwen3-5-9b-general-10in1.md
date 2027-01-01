# inclusionAI/UniMerge-Qwen3.5-9B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-9B-General-10in1 es un modelo multimodal de 9.000 millones de parametros publicado por inclusionAI, el equipo de investigacion de Ant Group. Se obtiene fusionando diez especialistas de codigo abierto (cinco LLM y cinco MLLM) entrenados todos sobre el mismo checkpoint base, Qwen/Qwen3.5-9B, mediante la metodologia CADS-Flow desarrollada por el propio equipo. El resultado es un unico modelo en bfloat16 que hereda capacidades de razonamiento, matematicas, generacion de codigo, OCR, grounding de GUI, razonamiento espacial y salida estructurada, sin reentrenamiento adicional ni coste extra de inferencia frente al base.

La relevancia practica esta en las ganancias obtenidas sobre el modelo base sin aumentar el coste de despliegue: MATH-500 pasa de 51,20 a 87,40 (+36,20), GSM8K de 69,75 a 96,06 (+26,31), LiveCodeBench de 26,86 a 48,57 (+21,71) y MMLU de 67,23 a 86,53 (+19,30). La fusion se aplica sobre los pesos, de modo que la arquitectura, el numero de parametros y la latencia del checkpoint fusionado son identicos a los de Qwen3.5-9B.

El modelo se distribuye con pesos en safetensors (bfloat16) y builds GGUF oficiales con cuantizacion imatrix (Q8_0 y Q4_K_M, mas mmproj-F16 para la parte visual), lo que permite ejecutarlo tanto en vLLM o TGI como en llama.cpp, Ollama y LM Studio. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de Qwen3.5-9B |
| Parametros totales | 9B (segun denominacion del modelo; recuento de parametros sin verificar en la informacion disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card (la evaluacion de LiveCodeBench se realiza a 16K; los benchmarks de razonamiento se agrupan bajo "16K Thinking") |
| Tipos de cuantizacion | BF16 (pesos raiz), GGUF Q8_0, GGUF Q4_K_M con imatrix; proyector visual mmproj-F16.gguf |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) y GGUF (carpeta `gguf/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-9B, un transformer multimodal de 9B parametros que acepta entradas de imagen y texto. No es un modelo MoE ni presenta parametros activos condicionales. Sobre esta base, inclusionAI aplica CADS-Flow, una tecnica de fusion de modelos que combina los pesos de diez especialistas derivados del mismo checkpoint: cinco LLM generales (Ornith-1.5-9B, Qwen3.8-9B-Distill, Qwen3.5-9B-GRPO-ifeval-v0-think-step200, Qwythos-9B-v2 y OmniCoder-9B) y cinco MLLM generales (Sico-GUI-9B, clairic-flash, UI-Mate-9B, VISTA-9B y ZoomGain-9B). Cada especialista aporta un dominio concreto: codigo, matematicas, seguimiento de instrucciones, razonamiento general, grounding de interfaz grafica, OCR, salida estructurada, razonamiento espacial y decision sobre pantallas.

La fusion se realiza a nivel de pesos en precision bfloat16 y no requiere reentrenamiento posterior ni introduce capas o modulos adicionales, por lo que el modelo final mantiene exactamente la misma estructura que el base. La model card no detalla el volumen de tokens empleado en los entrenamientos originales de cada especialista, la composicion de sus datasets ni si intervinieron tecnicas como RLHF o DPO (el nombre de uno de los especialistas, GRPO-ifeval-v0-think-step200, sugiere el uso de GRPO para el ajuste de seguimiento de instrucciones, pero no se documenta el regimen de entrenamiento en detalle). El articulo asociado es arXiv:2612.38977.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con mejoras notables en GSM8K, MMLU, GPQA-Diamond y BBH.
- Matematicas competitivas: MATH-500 sube de 51,20 a 87,40 sobre el modelo base.
- Generacion y evaluacion de codigo, con mejoras apreciables en LiveCodeBench (26,86 a 48,57).
- Seguimiento de instrucciones (IFEval 84,47 frente a 82,62) y salida estructurada, aportada por el especialista clairic-flash.
- Comprension de imagenes y documentos (image-text-to-text): MMMU 59,56, MMBench-EN 90,70, MMStar 70,80.
- OCR de documentos, con especialistas como UI-Mate-9B y Sico-GUI-9B (olmOCR-Bench 52,40 frente a 49,62).
- Grounding de interfaces graficas y uso como agente de GUI (ScreenSpot-Pro 45,67 frente a 41,75).
- Razonamiento espacial y vision de alta resolucion (vstar 83,77, HR-Bench-4K 79,50, ZoomBench 52,49).
- Modo de razonamiento extendido, inferido del bloque "16K Thinking" de la evaluacion y de las etiquetas think del especialista GRPO.
- Soporte multilingue limitado a ingles y chino (C-Eval 78,01).
- No se documenta soporte especifico de tool calling o function calling en la informacion disponible.
- No se documenta soporte de audio ni de video en la informacion disponible.

## Casos de uso

- Agentes de automatizacion de interfaz grafica: el modelo incorpora el conocimiento de Sico-GUI-9B y UI-Mate-9B, y evalua ScreenSpot-Pro a 45,67, de modo que puede recibir capturas de pantalla y predecir acciones sobre elementos de la UI en flujos multi-paso.
- Extraccion de datos de documentos escaneados: con olmOCR-Bench en 52,40 y un proyector visual en F16, puede transcribir facturas, formularios o informes y devolver la informacion como JSON gracias al soporte de salida estructurada de clairic-flash.
- Razonamiento matematico asistido en herramientas educativas o de analisis: la mejora de +36,20 en MATH-500 y +26,31 en GSM8K permite resolver problemas de varios pasos y explicar el procedimiento en un unico modelo de 9B.
- Copilotos de programacion en local: LiveCodeBench en 48,57 y HumanEval+ dentro de las evaluaciones del especialista OmniCoder-9B hacen viable integrarlo en editores o pipelines de revision de codigo en entornos sin conexion a APIs externas.
- Atencion al cliente multilingue (ingles y chino): el modelo combina seguimiento de instrucciones (IFEval 84,47) con capacidades de vision para responder consultas que incluyan capturas de pantalla.
- Analisis de imagenes de alta resolucion en inspeccion o teledeteccion: HR-Bench-4K a 79,50 y ZoomBench a 52,49 permiten trabajar con recortes y detalles finos en un modelo de 9B desplegable en una GPU unica.
- Evaluacion de calidad y moderacion multimodal: la fusion de especialistas de decision (Jev-Decisions 61,00) lo hace adecuado para clasificar contenido que combina imagen y texto con salida estructurada.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a Qwen3.5-9B como base:

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| General | MMStar | 67,53 | 70,80 | +3,27 |
| General | IFEval | 82,62 | 84,47 | +1,85 |
| General | MMMU | 57,78 | 59,56 | +1,78 |
| General | MMBench-EN | 89,90 | 90,70 | +0,80 |
| General | BBH | 52,44 | 53,19 | +0,75 |
| General | C-Eval | 77,27 | 78,01 | +0,74 |
| General | ARC-Challenge | 94,20 | 94,28 | +0,08 |
| General | Media Common-8 (7 benchmarks) | 74,53 | 75,86 | +1,32 |
| LLM general | GSM8K | 69,75 | 96,06 | +26,31 |
| LLM general | MMLU | 67,23 | 86,53 | +19,30 |
| MLLM general | HR-Bench-4K | 72,62 | 79,50 | +6,88 |
| MLLM general | Jev-Decisions | 55,40 | 61,00 | +5,60 |
| MLLM general | ScreenSpot-Pro | 41,75 | 45,67 | +3,92 |
| MLLM general | ZoomBench | 48,70 | 52,49 | +3,79 |
| MLLM general | olmOCR-Bench | 49,62 | 52,40 | +2,78 |
| MLLM general | vstar | 81,68 | 83,77 | +2,09 |
| Razonamiento 16K | MATH-500 | 51,20 | 87,40 | +36,20 |
| Razonamiento 16K | LiveCodeBench | 26,86 | 48,57 | +21,71 |
| Razonamiento 16K | GPQA-Diamond | 60,10 | 73,23 | +13,13 |
| Especialistas | Media de 11 benchmarks | 56,81 | 69,69 | +12,88 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con modelos externos al base, ni HumanEval+ con puntuacion numerica (se cita como benchmark de evaluacion de los especialistas, sin cifra).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB de pesos mas el proyector visual y las caches KV; con una ventana de contexto moderada, se situa en el entorno de 20-24 GB en GPU.
- GGUF Q8_0: en torno a 9-10 GB de pesos; viable en GPU de 12-16 GB.
- GGUF Q4_K_M: en torno a 5,5-6 GB de pesos; cabe en GPU de consumo de 8 GB y en configuraciones CPU con RAM suficiente (hay que sumar el mmproj-F16 para tareas de vision).
- GPU recomendadas: H100 o A100 (40/80 GB) para BF16 con contexto largo y concurrencia; A10G, L40S y RTX 4090 (24 GB) para BF16 en inferencia individual o Q8_0 con batching.
- GPU de consumo: RTX 4090 (BF16 o Q8_0), RTX 3090 (Q8_0), RTX 4060 Ti 16 GB (Q4_K_M) y tarjetas de 8 GB con Q4_K_M para texto (la vision requiere cargar el proyector F16).
- Opciones de despliegue: transformers, vLLM y TGI para safetensors en servidor; llama.cpp, Ollama y LM Studio con los GGUF oficiales; endpoints compatibles indicados en las etiquetas del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al no anadir parametros ni capas frente al base, el coste por token deberia ser equivalente al de Qwen3.5-9B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultados clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible (evaluado a 16K) | MATH-500 87,40; GSM8K 96,06; MMLU 86,53; ScreenSpot-Pro 45,67 | Apache 2.0 | Hugging Face, GGUF oficial |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | MATH-500 51,20; GSM8K 69,75; MMLU 67,23; ScreenSpot-Pro 41,75 | no disponible en la informacion | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | no disponible | Apache 2.0 (misma coleccion) | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | no disponible | no disponible | Apache 2.0 (misma coleccion) | Hugging Face |

La model card no incluye comparaciones cuantitativas con modelos de terceros; las alternativas listadas pertenecen a la misma familia o coleccion del autor.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior al del base en conjuntos especificos de espanol.
- Sesgos: la model card no documenta analisis de sesgos. Al tratarse de una fusion de pesos de diez modelos ajustados, cada especialista puede arrastrar sesgos propios no auditados.
- Alucinacion: no se ha publicado ninguna evaluacion de fidelidad o tasa de alucinacion; los modos de razonamiento extendido incrementan el riesgo de justificaciones plausibles pero incorrectas.
- Efectos de la fusion: no se documenta el compromiso por dominio de cada especialista tras la fusion; las medias agregadas pueden ocultar degradaciones en tareas especificas.
- Restricciones de licencia: el modelo se publica con Apache 2.0, pero las licencias de los diez modelos base fusionados no se detallan en la informacion disponible; conviene verificar cada uno antes de un uso comercial regulado.
- Produccion: el recuento de parametros figura sin verificar; el tamano del repositorio (36,6 GB) incluye todas las variantes GGUF y no debe interpretarse como el tamano de un unico checkpoint.
- Contexto: la longitud de contexto soportada no aparece en la model card; el material solo confirma evaluacion a 16K, por lo que no debe asumirse una ventana mayor sin verificacion.
- Vision: la inferencia multimodal exige cargar el proyector mmproj-F16 junto con los pesos, lo que anade VRAM y complejidad en despliegues cuantizados.
- Tool calling: no hay declaracion explicita de soporte de function calling; cualquier integracion en agentes debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1
- Pesos GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-General-10in1/tree/main/gguf
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Especialistas: https://huggingface.co/ornith-ai/Ornith-1.5-9B, https://huggingface.co/empero-ai/Qwen3.8-9B-Distill, https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200, https://huggingface.co/empero-ai/Qwythos-9B-v2, https://huggingface.co/Tesslate/OmniCoder-9B, https://huggingface.co/microsoft/Sico-GUI-9B, https://huggingface.co/Cloudflare/clairic-flash, https://huggingface.co/tencent/UI-Mate-9B, https://huggingface.co/inclusionAI/VISTA-9B, https://huggingface.co/inclusionAI/ZoomGain-9B
- Contacto indicado en la model card: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
