# ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF es la version cuantizada en formato GGUF del modelo multimodal inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1, publicada por el usuario ggufvault. El modelo base es el resultado de fusionar 16 modelos de dominio derivados de Qwen/Qwen3.5-0.8B mediante la metodologia de model merging Uni-Merge/ModuleFit, orientada a unir capacidades generales de lenguaje e imagen con especializaciones verticales (medicina, OCR, interfaces graficas, matematicas, codigo).

Este repositorio no aporta pesos nuevos: redistribuye el modelo en cuantizaciones estaticas K-quant (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y acompanadas de un proyector multimodal mmproj, de modo que el modelo pueda ejecutarse localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La arquitectura declarada es Qwen3_5ForConditionalGeneration con 873 M de parametros (el Hub reporta 772.845.888 parametros de pesos completos), licencia Apache 2.0 y soporte declarado de ingles, chino, frances y tailandes.

Su relevancia practica es que acerca a hardware de consumo un modelo imagen-texto de menos de mil millones de parametros con instrucciones en formato ChatML, plantilla Jinja compatible con tool calling y cifras de mejora sustancial atribuidas a la fusion de dominios (por ejemplo, MMLU de 3,86 a 52,84 y GSM8K de 0,00 a 48,98 segun la model card del autor). El repositorio registra 644 descargas y ningun "like" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision) |
| Parametros totales | 873 M segun la model card; 772.845.888 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona una categoria de evaluacion "16K Thinking", pero no especifica la ventana de contexto oficial) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iMatrix/iQuant en repositorio separado |
| Idiomas soportados | en, zh, fr, th, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para la parte de vision) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, es decir, un transformer multimodal con torre de vision y proyector (mmproj en la distribucion GGUF) acoplado a un modelo de lenguaje causal de aproximadamente 0,8-0,9 mil millones de parametros. No es un modelo original entrenado desde cero: es una fusion (merge) de 16 modelos de dominio derivados de Qwen/Qwen3.5-0.8B mediante Uni-Merge y ModuleFit, tecnica que combina modulos de modelos especializados sobre una base comun. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset original ni si hubo etapas de RLHF o DPO.

La cuantizacion, por su parte, si detalla su proceso: es una cuantizacion estatica con llama.cpp que utiliza un corpus de calibracion multimodal denominado `vlm_multimodal`, compuesto por sondas de OCR, GUI y analisis de graficos, junto con Bartowski v5 y teknium/OpenHermes-2.5. El objetivo declarado es preservar el rendimiento en prompts de diseno de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. La plantilla de chat es ChatML de Qwen (compatible con modo de razonamiento mediante etiquetas think, con 7.755 caracteres de plantilla Jinja embebida y lista para `--jinja`).

## Capacidades

- Generacion de texto conversacional en formato ChatML con tokens de parada `<|im_end|>` y `<|im_start|>`.
- Comprension imagen-texto: entrada de imagenes y videos mediante proyector mmproj, con generacion de descripciones y respuestas basadas en imagenes.
- Capacidad de razonamiento en modo "thinking" (etiquetas think) heredada de la plantilla de Qwen, con evaluacion especifica en tareas de 16K thinking.
- Razonamiento matematico: la model card reporta MATH-500 de 30,60 tras la fusion.
- Generacion de codigo: LiveCodeBench de 6,29, cifra baja pero superior a la base (0,00).
- Conocimiento general y academico: MMLU 52,84, ARC-Challenge 66,30, C-Eval 46,73.
- Razonamiento en tareas multiturno y de seguimiento de instrucciones: BBH 38,37 e IFEval 57,30.
- Soporte de tool calling / function calling mediante bloque `<tool_call>` con argumentos JSON, documentado en la model card.
- Capacidades verticales de dominio: MedQA (41,95), MedMCQA (40,20), AfriMMLU (29,60), ThaiOCRBench (28,90), Chinese-EcomQA (69,36).
- Capacidades de interfaz grafica y grounding espacial: ScreenSpot-Pro (18,72) y EmbSpatial (65,50).
- Multilinguismo declarado en ingles, chino, frances y tailandes.

## Casos de uso

- Atencion al cliente multimodal con soporte de imagenes: el modelo puede recibir capturas o fotos de producto junto con texto y responder en un unico turno conversacional; su tamano de 873 M permite atender multiples peticiones por GPU de consumo en entornos de bajo coste.
- OCR y extraccion de datos de documentos: la calibracion especifica en sondas VLM/OCR y la evaluacion ThaiOCRBench indican que la cuantizacion se ha optimizado para transcripcion y lectura de diseno; usarlo como preprocesador de facturas o formularios antes de una regla determinista de validacion.
- Automatizacion de interfaces graficas (GUI agents): el rendimiento en ScreenSpot-Pro y EmbSpatial permite usar el modelo para grounding de coordenadas, generacion de clics y descripcion de pantallas en pipelines de agentes de escritorio.
- Analisis de graficos y paneles de negocio: la calibracion incluye chart analysis; el modelo puede describir tendencias y valores aproximados de graficos pasados como imagen, integrado en herramientas de reporting.
- Asistente de triaje sanitario de bajo riesgo: los valores de MedQA y MedMCQA lo hacen adecuado para preguntas frecuentes medicas y orientacion general, siempre como primera linea con derivacion a profesional.
- Asistente conversacional local multilingue: soporte de en, zh, fr y th en un unico archivo GGUF de 2,1 GB de repositorio total, util para prototipos en entornos sin acceso a API externa.
- Generacion asistida de codigo de bajo nivel en IDE: mediante llama.cpp y la plantilla con tool calling, puede invocarse para autocompletar fragmentos o explicar codigo, siendo consciente de que LiveCodeBench es muy bajo (6,29) y no es adecuado para tareas complejas.
- Razonamiento matematico en cadenas de estudio: con modo thinking, puede resolver problemas de aritmetica y algebra de nivel escolar (MATH-500 de 30,60), aunque con precision limitada frente a modelos mas grandes.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base antes de la cuantizacion (figuras de referencia copiadas de inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1). No se publican resultados de las versiones GGUF individuales.

| Benchmark | Base (Qwen3.5-0.8B) | UniMerge | Delta |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 66,30 | +22,87 |
| MMBench-EN | 62,70 | 80,20 | +17,50 |
| MMMU | 22,33 | 37,78 | +15,45 |
| BBH | 31,26 | 38,37 | +7,11 |
| IFEval | 52,50 | 57,30 | +4,80 |
| C-Eval | 42,35 | 46,73 | +4,38 |
| MMStar | 50,20 | 51,93 | +1,73 |
| Promedio Common-8 (7 benchmarks) | 43,54 | 54,09 | +10,55 |
| GSM8K | 0,00 | 48,98 | +48,98 |
| MMLU | 3,86 | 52,84 | +48,98 |
| AfriMMLU | 24,40 | 29,60 | +5,20 |
| MedQA | 38,65 | 41,95 | +3,30 |
| MedMCQA | 38,30 | 40,20 | +1,90 |
| Jev-Decisions | 35,00 | 37,20 | +2,20 |
| ScreenSpot-Pro | 17,58 | 18,72 | +1,14 |
| EmbSpatial | 57,90 | 65,50 | +7,60 |
| ThaiOCRBench | 24,03 | 28,90 | +4,87 |
| Chinese-EcomQA | 67,05 | 69,36 | +2,31 |
| MATH-500 | 0,00 | 30,60 | +30,60 |
| LiveCodeBench | 0,00 | 6,29 | +6,29 |
| GPQA-Diamond | 0,00 | 4,04 | +4,04 |
| Promedio Specialist (13 benchmarks) | 23,60 | 36,48 | +12,88 |

Nota: el delta de MMLU aparece como +48,98 en la model card, probablemente una errata respecto a la diferencia real (48,98). No se publican cifras comparativas frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en funcion de la cuantizacion, asumiendo pesos de ~873 M y ventana de contexto moderada: Q6_K en torno a 0,7-0,8 GB de pesos; Q5_K_M en torno a 0,65-0,75 GB; Q4_K_M en torno a 0,55-0,65 GB. A ello hay que sumar el proyector mmproj (unos cientos de MB) y la cache KV, que depende del contexto efectivo.
- Cabe holgadamente en GPU de consumo: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, GTX 1660 Super, incluso iGPUs recientes con memoria compartida). Con Q4_K_M es viable en equipos con 4 GB y, en CPU pura con llama.cpp, en 6-8 GB de RAM del sistema.
- GPU recomendadas para produccion en lote: A10, L4, L40S o RTX 4090; incluso H100 no aporta ventajas sobre L4 para este tamano porque el modelo queda dominado por latencia de memoria y no por capacidad de computo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todos mencionados expresamente en la model card). vLLM y TGI no se mencionan como soportados oficialmente en la informacion disponible.
- Latencia y throughput estimados: no disponible. No se publican mediciones de tokens por segundo ni de tiempo por imagen en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Este modelo (Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF) | 873 M | no disponible | Multimodal fusionado de 16 dominios, GGUF estatico | apache-2.0 | Hugging Face, Ollama, llama.cpp, LM Studio |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible | LLM base multimodal de Qwen | no disponible en esta ficha | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 873 M | no disponible | Version original (pesos completos) sin cuantizar | apache-2.0 | Hugging Face |
| ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF | 873 M | no disponible | Variantes iMatrix/iQuant (IQ4_NL, IQ4_XS, IQ3_M, ...) | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos equivalentes en la misma categoria (VLM de ~1 B con soporte de imagen) en la informacion consultada.

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo base pre-cuantizacion; la cuantizacion K-quant introduce degradacion adicional no medida y puede afectar especialmente a tareas de precision como OCR y grounding.
- LiveCodeBench 6,29 y GPQA-Diamond 4,04 indican un rendimiento muy bajo en generacion de codigo y razonamiento cientifico de nivel avanzado; no debe usarse como sustituto de modelos de mayor tamano para estas tareas.
- Riesgo de alucinacion alto por el tamano reducido (0,8 B) y por los datos de entrenamiento preexistentes; en contextos regulados (sanitario, financiero) requiere validacion humana.
- La model card no documenta la ventana de contexto real; los prompts largos pueden truncarse sin aviso.
- Idiomas oficiales declarados: en, zh, fr y th. El espanol no esta soportado explicitamente; el resultado en castellano puede ser irregular.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base hereda las condiciones de Qwen/Qwen3.5-0.8B; verificar siempre los terminos de la cadena completa antes de desplegar.
- No se ha publicado informacion sobre sesgos especificos; por tratarse de una fusion de 16 modelos puede amplificar sesgos de los modelos de dominio originales.
- La puntuacion de "likes" es cero y el repositorio es reciente (creado el 2026-12-27); la comunidad todavia no lo ha validado y el mantenimiento futuro no esta garantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante iMatrix/iQuant: https://huggingface.co/ggufvault/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1-i1-GGUF
- Autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
