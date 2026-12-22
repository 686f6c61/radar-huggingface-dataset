# ggufvault/VGR-Searcher-9B-GGUF

## Resumen

VGR-Searcher-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal meituan-longcat/VGR-Searcher-9B, publicada por el usuario ggufvault. Se trata de un modelo de 9,41 mil millones de parametros (8,95B segun los metadatos del Hub) orientado a tareas de image-text-to-text, es decir, entrada conjunta de imagen y texto con generacion de texto, con capacidades de busqueda y razonamiento conversacional. La arquitectura subyacente es Qwen3_5ForConditionalGeneration, lo que lo situa en la familia Qwen 3.5 con soporte de vision.

El modelo base procede de Meituan LongCat y su linaje incluye una version SFT (VGR-Searcher-9B-SFT), lo que indica un ajuste supervisado orientado a tareas de busqueda y recuperacion de informacion. Esta variante GGUF facilita el despliegue local en entornos sin GPU de gran capacidad mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones estaticas K-Quants (Q6_K, Q5_K_M, Q4_K_M) y una variante separada de iQuants ponderados.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de casi 10B en hardware de consumo, con plantilla de chat ChatML compatible con modo thinking y soporte de tool calling, lo que lo hace apto para pipelines de agentes con vision en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con vision) |
| Parametros totales | 9,41B (8.953.803.264 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text) y genera texto. La plantilla Jinja2 incluida en el GGUF contempla tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`) y de video (`<|video_pad|>`), lo que confirma soporte de entrada visual tanto de imagen como de video. La plantilla de chat es ChatML con modo thinking habilitado, con tokens de parada `<|im_end|>` y `<|im_start|>`.

El modelo base proviene de Meituan LongCat y pasa por una etapa SFT (VGR-Searcher-9B-SFT) antes de la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant, calibrada con el corpus bartowski_v6 Hybrid (mezcla de chat multiturno, tool calling, chain-of-thought matematico y codigo, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto conversacional multiturno con plantilla ChatML.
- Comprension de imagen y video como entrada (image-text-to-text), con tokens de vision dedicados.
- Modo thinking (razonamiento extendido) segun la plantilla "Thinking-Ready".
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con argumentos JSON.
- Capacidades de busqueda y recuperacion de informacion (por el nombre VGR-Searcher y el linaje SFT).
- Razonamiento matematico y generacion de codigo, segun la composicion del corpus de calibracion.
- Compatibilidad con endpoints y runtimes locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local con vision: desplegar el modelo en Ollama o LM Studio para responder preguntas sobre imagenes (capturas, documentos escaneados, fotos) sin enviar datos a la nube, aprovechando la cuantizacion Q4_K_M para caber en GPU de consumo.
- Agente de busqueda aumentada: usar el soporte de tool calling para que el modelo invoque funciones de busqueda web o de bases de datos internas y sintetice respuestas con citas, integrándolo en un pipeline de agentes multi-paso.
- Atencion al cliente con soporte visual: gestionar conversaciones multiturno donde el usuario adjunta imagenes de productos o errores, con la plantilla ChatML y el modo thinking para respuestas razonadas.
- Analisis de documentos y formularios: extraer informacion de imagenes de facturas, tickets o formularios mediante el pipeline image-text-to-text y generar resumenes estructurados.
- Generacion y revision de codigo asistida: aprovechar el entrenamiento en instrucciones de codigo (python_code_instructions) para autocompletar, explicar o revisar fragmentos en un IDE con backend local.
- Prototipado de investigacion en vision-lenguaje: evaluar capacidades multimodales de la familia Qwen 3.5 en entornos con recursos limitados, comparando cuantizaciones Q6_K frente a Q4_K_M en tareas de VQA.
- Moderacion de contenido visual: clasificar y describir imagenes o videos en pipelines de moderacion, con la ventaja de ejecucion local y licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (9,41B parametros): aproximadamente 10-11 GB en Q6_K, 8-9 GB en Q5_K_M y 6-7 GB en Q4_K_M, mas el proyector mmproj para vision (unos cientos de MB adicionales).
- GPU recomendadas: A100, H100 o L40S para mayor throughput; RTX 4090 (24 GB) para Q6_K con contexto amplio; RTX 4080/4070 Ti (16 GB) para Q5_K_M; RTX 3060/4060 (12 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB con Q4_K_M y contexto moderado; en 16-24 GB con cuantizaciones superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VGR-Searcher-9B-GGUF | 9,41B | no disponible | si (imagen y video) | apache-2.0 | GGUF en HF |
| Qwen2.5-VL-7B | 7B | no disponible | si | apache-2.0 | HF, GGUF comunitario |
| Llama 3.2 Vision 11B | 11B | no disponible | si | licencia Llama | HF, GGUF comunitario |
| InternVL 2.5 8B | 8B | no disponible | si | MIT/apache segun variante | HF, GGUF comunitario |

La comparativa se basa en categoria (modelos multimodales de 7-11B); los datos de contexto y rendimiento de los alternativos no se han verificado en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base ni de la cuantizacion.
- Riesgo de alucinacion inherente a modelos de 9B; el modo thinking puede mitigarlo parcialmente pero no lo elimina.
- Longitud de contexto no documentada en la informacion disponible, lo que dificulta planificar cargas de contexto largo.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- La cuantizacion Q4_K_M puede degradar tareas de vision y razonamiento matematico frente al modelo en precision completa.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base y de los datos de calibracion.
- El repositorio tiene pocas descargas (521) y cero likes, lo que sugiere una validacion comunitaria limitada.
- El modelo es una cuantizacion de terceros (ggufvault), no oficial de Meituan LongCat; la calidad depende del proceso de conversion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/VGR-Searcher-9B-GGUF
- Modelo base: https://huggingface.co/meituan-longcat/VGR-Searcher-9B
- Version SFT del linaje: https://huggingface.co/meituan-longcat/VGR-Searcher-9B-SFT
- Variante iQuants: https://huggingface.co/ggufvault/VGR-Searcher-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
