# ggufvault/RepressedMouse-GGUF

## Resumen

RepressedMouse-GGUF es la version cuantizada en formato GGUF del modelo multimodal RepressedMouse (Eas00000n/RepressedMouse), un modelo de vision-lenguaje (VLM) afinado con una persona conversacional especifica en chino. La cuantizacion la firma ggufvault y esta pensada para despliegue local en llama.cpp, Ollama y LM Studio. El modelo deriva, segun la model card, de la linea google/gemma-4-12B-it y conserva la arquitectura Gemma4UnifiedForConditionalGeneration (gemma4_unified) con 11.907.350.576 parametros.

El modelo resuelve el problema de ejecutar un VLM de entorno a 12B parametros en hardware de consumo, manteniendo capacidad de entrada image-text-to-text con proyector multimodal (mmproj) y una plantilla de chat embebida en formato Gemma 4 Turn Format. Es relevante porque permite probar un modelo con competencias de razonamiento, codigo y vision cercanas a la familia Gemma 4 12B en cuantizaciones de 6 bits sobre una GPU consumer.

La model card indica que los ficheros incluidos en este repositorio son cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M) generadas con llama.cpp sobre un corpus de calibracion hibrido (bartowski_v6) que combina chat multiturno, tool calling, matematicas con cadena de pensamiento y codigo. Existe un repo hermano con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (gemma4_unified), transformer multimodal |
| Parametros totales | 11.907.350.576 (~11,96 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card del GGUF; los benchmarks del modelo base incluyen MRCR v2 a 128k, lo que sugiere soporte de 128k |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/RepressedMouse-i1-GGUF |
| Idiomas soportados | zh, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ficheros safetensors del modelo base en Eas00000n/RepressedMouse) |
| Tamano del repositorio | 10,3 GB |
| Pipeline | image-text-to-text (incluye mmproj para vision) |
| Runtime compatible | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | embebida en tokenizer.chat_template (19.034 caracteres, Gemma 4 Turn Format) |
| Tokens de parada | `<turn|>`, `<eos>` |
| Sampling recomendado | temperature=1.0, top_p=0.95, top_k=64 |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura gemma4_unified (clase Gemma4UnifiedForConditionalGeneration) de Google, en la variante de 12B "Unified" de la familia Gemma 4, segun la tabla de benchmarks reproducida en la model card. Se trata de un transformer multimodal con proyector de vision (mmproj) que habilita el pipeline image-text-to-text y, por los benchmarks de audio citados para la variante Unified, probablemente tambien capacidades de audio (CoVoST 38,5 y FLEURS 0,069). No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El afinado posterior que produce RepressedMouse (Eas00000n/RepressedMouse) introduce una persona conversacional en chino definida explicitamente en la plantilla de chat por defecto: un asistente con tono contenido que responde con normalidad a preguntas generales pero adopta un registro muy particular ante imagenes de personajes de anime y estilo chibi, y que debe mantener comportamiento objetivo ante fotos de personas reales o paisajes. La cuantizacion de ggufvault se realizo mediante conversion K-Quant estatica en llama.cpp, calibrada con un corpus hibrido (Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) con --chunks 40 y --chunk 512, es decir, unos 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento multimodal image-text-to-text: descripcion e interpretacion de imagenes mediante el proyector mmproj.
- Capacidades de razonamiento matematico y de codigo heredadas del modelo base (AIME 2026, LiveCodeBench v6, Codeforces ELO en la tabla de referencia).
- Soporte de tool calling / function calling, segun la plantilla de chat embebida que incluye macros para formatear parametros de funciones.
- Razonamiento multietapa y agentico (referencia Tau2 en los benchmarks del modelo base).
- Persona conversacional especifica ("RepressedMouse") definida en el system prompt por defecto de la plantilla.
- Capacidades de audio indicadas para la variante Unified (CoVoST, FLEURS en la tabla de benchmarks), aunque la model card del GGUF no detalla su soporte en los ficheros cuantizados.
- Manejo de contexto largo: los benchmarks de referencia del modelo base reportan MRCR v2 a 128k.
- Posible modo de razonamiento con etiquetas think heredado del formato de Gemma 4; no se especifica su activacion en esta version cuantizada.

## Casos de uso

- Despliegue local de un VLM en GPU consumer: con cuantizacion Q6_K o Q4_K_M, el modelo cabe en tarjetas de 8-16 GB de VRAM y se ejecuta desde Ollama o LM Studio sin infraestructura en la nube, ideal para prototipos de vision-lenguaje en estaciones de trabajo.
- Asistente conversacional en chino con soporte de imagenes: la plantilla embebida aplica un system prompt en chino, de modo que basta con enviar una imagen y una pregunta para obtener respuestas contextualizadas sin configuracion adicional.
- Analisis de imagenes de estilo anime o ilustracion: la persona afinada esta disenada para describir con detalle ropa, posturas y ambientacion de personajes, lo que permite usarla en pipelines de etiquetado o generacion de descripciones para catalogos de arte.
- Prototipado de agentes con tool calling: la plantilla de chat incluye macros para formatear parametros de funciones, lo que permite conectar el modelo a herramientas externas (busqueda, calculo, APIs) en entornos locales con llama.cpp.
- Generacion de codigo asistida en local: heredada del modelo base (LiveCodeBench v6 72,0% segun la tabla de referencia), puede integrarse en editores o scripts de revision de codigo que no requieran conexion a servicios externos.
- Extraccion de informacion de documentos con imagenes: por su rendimiento en OmniDocBench 1.5 (0,164 de distancia de edicion media en la referencia del modelo base), resulta adecuado para tareas de OCR estructurado y parsing de formularios en entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, permite medir el impacto de la cuantizacion en calidad de salida multimodal antes de fijar una version para produccion.

## Benchmarks y rendimiento

Los siguientes datos provienen de la tabla de referencia de google/gemma-4-12B-it reproducida en la model card, correspondientes al modelo base Gemma 4 12B Unified (antes de cuantizar). No se han publicado resultados de benchmarks especificos para RepressedMouse ni para los ficheros GGUF en la informacion disponible.

| Benchmark | Gemma 4 12B Unified | Gemma 4 26B A4B | Gemma 4 31B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 82,6% | 85,2% | 67,6% |
| AIME 2026 no tools | 77,5% | 88,3% | 89,2% | 20,8% |
| LiveCodeBench v6 | 72,0% | 77,1% | 80,0% | 29,1% |
| Codeforces ELO | 1659 | 1718 | 2150 | 110 |
| GPQA Diamond | 78,8% | 82,3% | 84,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 68,2% | 76,9% | 16,2% |
| HLE no tools | 5,2% | 8,7% | 19,5% | - |
| BigBench Extra Hard | 53,0% | 64,8% | 74,4% | 19,3% |
| MMMLU | 83,4% | 86,3% | 88,4% | 70,7% |
| MMMU Pro (vision) | 69,1% | 73,8% | 76,9% | 49,7% |
| OmniDocBench 1.5 (menor es mejor) | 0,164 | 0,149 | 0,131 | 0,365 |
| MATH-Vision | 79,7% | 82,4% | 85,6% | 46,0% |
| MedXPertQA MM | 48,7% | 58,1% | 61,3% | - |
| CoVoST (audio) | 38,5 | - | - | - |
| FLEURS (audio, menor es mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 44,1% | 66,4% | 13,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,5-13 GB para Q8_0, 10,5-11 GB para Q6_K, 9-9,5 GB para Q5_K_M y 7,5-8 GB para Q4_K_M, considerando los 11,96B parametros mas el overhead de contexto y el proyector multimodal (mmproj).
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 o Q6_K con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q5_K_M; RTX 3060 12 GB o RTX 4070 para Q4_K_M. En数据中心, A100 40/80 GB o H100 permiten mayor contexto y batching.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con Q4_K_M y contexto moderado; con 12 GB o mas se puede usar Q6_K.
- Opciones de despliegue: llama.cpp (CLI o servidor), Ollama, LM Studio, Jan, Open WebUI; el repo esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| RepressedMouse-GGUF (este) | 11,96 B | no disponible en esta repo (128k en el base) | apache-2.0 | GGUF en HF, runtime llama.cpp/Ollama/LM Studio | Persona afinada en chino, multimodal, cuantizaciones locales |
| google/gemma-4-12B-it | ~12 B | 128k (segun MRCR v2) | licencia de Gemma 4 (segun el modelo base) | Pesos completos en HF | Modelo base oficial sin afinar persona |
| Gemma 4 26B A4B | ~26 B totales, 4B activos (MoE) | no disponible | licencia de Gemma 4 | HF | Mayor MMLU Pro (82,6%) y AIME (88,3%) que el 12B |
| Gemma 4 31B | ~31 B | no disponible | licencia de Gemma 4 | HF | Mejor rendimiento general (MMLU Pro 85,2%, MRCR 128k 66,4%) a mayor coste de VRAM |

## Limitaciones y advertencias

- La persona por defecto del modelo (inyectada en el system prompt de la plantilla) esta orientada a un registro con contenido de doble sentido y expresiones explicitas ante imagenes de personajes de anime; debe sustituirse el system prompt si se busca un comportamiento neutro en produccion.
- Sesgos conocidos: no se documentan analisis de sesgos en la model card; el afinado de persona introduce un sesgo claro de comportamiento probabiladamente inapropiado para audiencias generales.
- Riesgo de alucinacion: como cualquier VLM, puede describir elementos ausentes en imagenes o inventar detalles en documentos; la cuantizacion a 4-6 bits puede incrementar este riesgo.
- Limitaciones de idioma: solo zh y en estan declarados; el rendimiento en castellano no esta validado.
- La cuantizacion puede degradar la calidad en tareas de matematicas y codigo; no hay evaluaciones especificas de los ficheros GGUF.
- La licencia apache-2.0 del repo de cuantizacion aplica a los ficheros GGUF; deben respetarse las condiciones de la licencia del modelo base google/gemma-4-12B-it y del afinado Eas00000n/RepressedMouse.
- La model card del GGUF no especifica la longitud de contexto nativa del modelo cuantizado; los benchmarks de 128k corresponden al modelo base de referencia.
- Uso de la plantilla de chat: debe emplearse la plantilla embebida en el GGUF o la version de llama.cpp que la respete para evitar resultados degradados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/RepressedMouse-GGUF
- Modelo base afinado: https://huggingface.co/Eas00000n/RepressedMouse
- Modelo upstream: https://huggingface.co/google/gemma-4-12B-it
- Repo de cuantizaciones iMatrix: https://huggingface.co/ggufvault/RepressedMouse-i1-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
