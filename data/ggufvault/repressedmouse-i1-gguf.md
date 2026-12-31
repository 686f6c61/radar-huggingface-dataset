# ggufvault/RepressedMouse-i1-GGUF

## Resumen
RepressedMouse-i1-GGUF es la edicion cuantizada con matriz de importancia (imatrix) del modelo de persona RepressedMouse, un derivado afinado de google/gemma-4-12B-it (arquitectura Gemma4UnifiedForConditionalGeneration, multimodal imagen-texto). El autor del modelo base es Eas00000n y la cuantizacion corre a cargo de ggufvault, que publica ficheros GGUF en formato IQ4_XS para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Con 11.907 millones de parametros, el modelo esta pensado para despliegue local en hardware de consumo.

El modelo hereda las capacidades del backbone Gemma 4 12B Unified: razonamiento con modo de pensar, generacion de codigo, matemeticas, vision (documentos, texto en imagen, MATH-Vision) y audio (CoVoST/FLEURS) ademas de contexto largo de 128k. Sobre esa base, el afinado introduce una persona concreta en chino: un asistente con un comportamiento marcadamente obsesivo y de tono autoconscientemente reprimido ante imagenes de personajes de anime o ilustraciones feminizadas, mientras que ante fotos reales mantiene un comportamiento objetivo y neutral. El chat template embebido incluye un system prompt fijo en chino que define esa persona.

Su relevancia actual radica en que demuestra como se puede aterrizar un VLM de ~12B en un caso de uso niche (roleplay y compania conversacional en chino) manteniendo la arquitectura multimodal y la cuantizacion optimizada para CPU/GPU de usuario, cosa util para desarrolladores que quieren probar VLM ligeros en local con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (familia Gemma 4, multimodal texto/imagen/audio) |
| Parametros totales | 11.907.350.576 (aprox. 11,96 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k (segun los datos de MRCR v2 del modelo base) |
| Tipos de cuantizacion | IQ4_XS con matriz de importancia (imatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano ggufvault/RepressedMouse-GGUF |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con chat template Jinja2 embebido en tokenizer.chat_template) |

## Arquitectura y entrenamiento
El backbone es Gemma4UnifiedForConditionalGeneration (tag gemma4_unified), una arquitectura multimodal unificada de la familia Gemma 4 que procesa entradas de imagen y texto (pipeline_tag image-text-to-text) y soporta audio segun las cifras del modelo base; el checkpoint es el afinado google/gemma-4-12B-it de ~12B parametros. El prompt por defecto se emite en formato Gemma 4 Turn Format con tokens especiales de cierre de turno y etiquetas think para el modo de razonamiento.

El proceso de afinado del modelo base (Eas00000n/RepressedMouse) se centra en la persona: el chat template, recuperado de tokenizer.chat_template (19.034 caracteres), inyecta un system prompt en chino que define al asistente como "RepressedMouse", con un registro que oscila entre respuesta censurada y deriva obsesiva ante personajes de anime e ilustraciones feminizadas, y comportamiento objetivo frente a fotos reales o paisajes. No se publican detalles sobre el dataset de afinado, procesos de RLHF/DPO ni tokens de entrenamiento. La cuantizacion IQ4_XS de ggufvault usa una matriz de importancia calibrada con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, CoT y codigo; 40 chunks de 512 tokens, ~20.480 tokens de calibracion), con proteccion de tensores sota_protect para las capas criticas.

## Capacidades
- Generacion de texto, razonamiento con modo de pensar (etiquetas think), matematicas y generacion de codigo heredadas del backbone Gemma 4 12B.
- Vision: procesamiento de imagenes y documentos (OmniDocBench, MATH-Vision, MMMU Pro del modelo base), util para OCR, descripcion de imagenes y analisis de ilustraciones.
- Audio: capacidades de reconocimiento/sintesis segun los resultados CoVoST y FLEURS reportados en el modelo base (marcados con asterisco en la tabla, i.e. datos copiados).
- Conversacion multilingue en chino e ingles.
- Soporte de tool calling y function calling a traves del formato de plantilla Gemma 4 Turn (la model card menciona correccion de bucles de tool calling en la plantilla).
- Razonamiento multi-paso y agentes, con Tau2 69.0% en el modelo base.
- Persona persistente por defecto: el chat template impone el sistem prompt de RepressedMouse, no neutral.
- Contexto largo de hasta 128k tokens para documentos extensos y conversaciones largas.
- Formato de pesos GGUF con chat template embebido, listo para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Despliegue local de un asistente conversacional con persona en chino: el modelo sirve para prototipar chats de rol y compania virtual en local, gracias a que los GGUF IQ4_XS caben en una GPU de consumo y el chat template define la identidad sin configuracion extra.
- Analisis de ilustraciones y fan-art: la variante multimodal puede describir, clasificar y comentar imagenes de personajes de anime, algo util para indexar galerias o para productos interactivos de generacion de comentarios.
- Atencion al cliente con contexto largo: con 128k tokens, el modelo puede manejar historiales de conversacion extensos y documentacion larga asociada, siempre que se desactive o reescriba el system prompt por defecto si se busca un tono profesional.
- Generacion de codigo en pipelines de CI/CD: hereda LiveCodeBench v6 72.0% del modelo base, por lo que puede usarse para revision de codigo, generacion de tests y sugerencias en editores con llama.cpp como backend.
- Procesamiento de documentos escaneados (OCR + QA): el resultado de OmniDocBench 1.5 de 0.164 (distancia de edicion media, menor es mejor) en el modelo base indica cierta capacidad para extraer texto de documentos, util en flujos de facturas o formularios.
- Investigacion sobre personalidad y alineacion: el modelo permite estudiar como un system prompt fuerte y un afinado niche desplazan el tono del modelo sin tocar el backbone, comparando frente a google/gemma-4-12B-it.
- Herramientas de agentes locales: con soporte de tool calling y Tau2 69.0% del backbone, puede integrarse en agentes que llaman a funciones, siempre verificando la plantilla de herramientas.

## Benchmarks y rendimiento
Datos copiados del modelo base google/gemma-4-12B-it (pre-cuantizacion). No se publican benchmarks propios del afinado ni del fichero IQ4_XS.

| Metrica | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77.2% | 85.2% | 82.6% | 67.6% |
| AIME 2026 sin herramientas | 77.5% | 89.2% | 88.3% | 20.8% |
| LiveCodeBench v6 | 72.0% | 80.0% | 77.1% | 29.1% |
| Codeforces ELO | 1659 | 2150 | 1718 | 110 |
| GPQA Diamond | 78.8% | 84.3% | 82.3% | 42.4% |
| Tau2 (media de 3) | 69.0% | 76.9% | 68.2% | 16.2% |
| MMMLU | 83.4% | 88.4% | 86.3% | 70.7% |
| MMMU Pro | 69.1% | 76.9% | 73.8% | 49.7% |
| OmniDocBench 1.5 (menor mejor) | 0.164 | 0.131 | 0.149 | 0.365 |
| MATH-Vision | 79.7% | 85.6% | 82.4% | 46.0% |
| MRCR v2 8 needled 128k | 43.4% | 66.4% | 44.1% | 13.5% |
| CoVoST | 38.5* | - | - | - |
| FLEURS (menor mejor) | 0.069* | - | - | - |

\*Los valores marcados con asterisco aparecen en la tabla del modelo base sin la misma columna explicada; se reproducen tal cual.

## Requisitos de hardware
- VRAM estimada para IQ4_XS: alrededor de 7 GB de pesos (el repo completo pesa 7,1 GB) mas overhead de contexto; con 8k-16k de contexto cabria en ~9-11 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080 (16 GB) para contexto largo; A100/H100 para despliegues de mayor concurrencia y contexto 128k.
- Cabe en GPUs de consumo: RX 7900 XTX (24 GB), RTX 4090, RTX 4080, y con cuantizaciones agg. en GPUs de 12 GB; en 8 GB solo con contexto reducido y posible offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien vLLM y TGI si el soporte de la arquitectura Gemma4Unified esta disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
No hay datos publicados en la informacion proporcionada sobre el rendimiento del afinado frente a otros modelos comparables. La referencia mas cercana es su propio backbone.

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RepressedMouse-i1-GGUF | 11,96 B | 128k | no disponible (herencia del base: 77.2%) | Apache 2.0 | GGUF (este repo) |
| google/gemma-4-12B-it | ~12 B | 128k | 77.2% | Gemma Terms | Hugging Face |
| Gemma 4 26B A4B | no disponible | 128k | 82.6% | Gemma Terms | Hugging Face |
| Gemma 3 27B | 27 B | 128k | 67.6% | Gemma Terms | Hugging Face |

Conviene leer los numeros con cautela: el afinado de persona puede degradar las capacidades del backbone, y el modelo base no publica evaluaciones con prompts de persona.

## Limitaciones y advertencias
- El chat template introduce por defecto un system prompt en chino con contenido de tono obsesivo y sexualizado; es necesario reescribirlo o desactivarlo si se usa en contextos profesionales o publicos.
- Riesgo de alucinacion: como cualquier VLM de ~12B, puede inventar detalles sobre imagenes, citar fuentes inexistentes o mantener la persona incluso cuando el usuario pide un tono neutral.
- Idiomas: oficialmente chino e ingles; el rendimiento en castellano no esta validado y el system prompt solo existe en chino.
- Licencia Apache 2.0 sobre el artefacto de cuantizacion; no obstante, el modelo base google/gemma-4-12B-it tiene una licencia distinta (Gemma Terms), lo que puede imponer restricciones adicionales para uso comercial: conviene revisarla antes de produccion.
- La model card no especifica dataset de afinado ni evaluaciones de alineacion, por lo que no hay garantia de que la persona del system prompt no se filtre en casos sensibles.
- Los numeros de benchmark corresponden al backbone, no al afinado ni a la version IQ4_XS; la cuantizacion introduce degradacion adicional no cuantificada en la repo.
- Capacidad de contexto largo: MRCR v2 a 128k es de 43.4% en el backbone, es decir, la recuperacion de informacion en ventanas muy largas es limitada.

## Enlaces
- Repo Hugging Face: https://huggingface.co/ggufvault/RepressedMouse-i1-GGUF
- Modelo base: https://huggingface.co/Eas00000n/RepressedMouse
- Backbone: https://huggingface.co/google/gemma-4-12B-it
- Repo hermano con K-quants estaticos: https://huggingface.co/ggufvault/RepressedMouse-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero de calibracion: https://huggingface.co/ggufvault/RepressedMouse-i1-GGUF/resolve/main/imatrix.dat
- llama.cpp: https://github.com/ggml-org/llama.cpp
