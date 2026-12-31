# ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF es el repositorio de cuantizaciones GGUF publicado por ggufvault a partir del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, una variante de 4B parámetros derivada de la línea Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B. El paquete ofrece archivos estáticos en K-quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp para su uso directo en Ollama, LM Studio, Jan, Open WebUI y llama.cpp.

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, con una plantilla de chat ChatML preparada para modo razonamiento y soporte de llamadas a herramientas mediante etiquetas tool_call. Está pensado para ejecución local en hardware de consumo, con una ventana de contexto y capacidades multilingües en inglés, chino, coreano, japonés, español y ruso.

Su relevancia actual radica en que combina un tamaño compacto (4.326.350.848 parámetros según los metadatos del Hub, cifra que la model card redondea a 4,54B) con cuantizaciones listas para desplegar en portátiles y GPUs domésticas, además de una calibración específica que incorpora chat multi-turno, tool calling, matemáticas con cadena de pensamiento y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer decoder-only, según nombre de clase en la model card) |
| Parametros totales | 4.326.350.848 (metadatos del Hub); 4,54B según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estáticos); variantes iMatrix iQuants en repositorio aparte |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 14,6 GB en total); plantilla Jinja2 embebida en tokenizer.chat_template |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Qwen3_5ForConditionalGeneration y la describe como una destilación/SFT con soporte de MTP (multi-token prediction) y modo razonamiento, según las etiquetas declaradas (qwen3_5, reasoning, distillation, deepseek, sft, mtp, math). No se detallan el número de tokens de entrenamiento ni la composición del dataset original del modelo base. La plantilla de chat embebida (9.058 caracteres) incluye macros de renderizado de contenido con marcadores <|vision_start|>, <|image_pad|> y <|vision_end|>, así como <|video_pad|>, lo que indica que la familia base contempla entradas multimodales aunque el pipeline declarado del repositorio sea text-generation.

El trabajo específico de este repositorio es la cuantización estática en K-quants realizada con llama.cpp sobre un corpus de calibración denominado bartowski_v6 Hybrid (chat + tool + code + CoT). Ese corpus combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parámetros de paso --chunks 40 y --chunk 512 (unos 20.480 tokens de calibración). Las variantes con matrices ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) se publican en un repositorio separado.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML y tokens de parada <|im_start|> e <|im_end|>.
- Modo razonamiento ("thinking-ready"), con etiquetas think contempladas por la plantilla del modelo base.
- Soporte de llamadas a herramientas y funciones mediante el formato <tool_call> con nombre y argumentos JSON.
- Razonamiento matemático con cadena de pensamiento, reforzado por la inclusión de gsm8k en la calibración.
- Generación de código, con python_code_instructions_18k_alpaca en el corpus de calibración.
- Multilingüismo declarado en seis idiomas: inglés, chino, coreano, japonés, español y ruso.
- Compatibilidad con endpoints y con los runtimes de inferencia habituales: llama.cpp, Ollama, LM Studio y Jan.
- Descripción de la plantilla con soporte para contenido estructurado (imagen, vídeo y texto) heredado de la familia Qwen3.5, aunque el pipeline publicado es de generación de texto.

## Casos de uso

- Asistente local en portátil con GPU de gama media: con Q4_K_M el modelo ocupa del orden de 2,5-3 GB de archivo y puede ejecutarse en Ollama sin conexión, manteniendo conversaciones multi-turno en ChatML.
- Atención al cliente en el borde: la ventana de contexto no está documentada, pero el formato ChatML y los tokens de parada permiten integraciones directas con servidores de chat; conviene validar el contexto máximo antes de producción.
- Agente con herramientas en pipelines internos: el formato <tool_call> con argumentos JSON permite conectar el modelo a APIs locales o funciones Python mediante llama.cpp o LM Studio como servidor compatible con el esquema OpenAI.
- Tutoría de matemáticas paso a paso: la combinación de modo razonamiento y calibración con gsm8k lo hace adecuado para explicaciones con cadena de pensamiento en entornos educativos.
- Asistencia de programación en IDE: con Q5_K_M o Q6_K se obtiene mayor fidelidad para autocompletado y explicación de código Python, con latencia baja en una RTX 3060/4060.
- Generación multilingüe para equipos hispanohablantes o coreanos/japoneses: el modelo declara es, ko y ja, por lo que sirve para resúmenes y traducciones asistidas sin depender de servicios en la nube.
- Prototipado de investigación sobre destilación y razonamiento: al ser una variante destilada de 4B con MTP, permite experimentar con decodificación especulativa y comparar cuantizaciones K-quants frente a iQuants.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus y los parámetros de calibración de las cuantizaciones (bartowski_v6 Hybrid, 40 chunks de 512 tokens, unos 20.480 tokens), sin métricas de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-5,5 GB en Q8_0, 4-4,5 GB en Q6_K, 3,5-4 GB en Q5_K_M y 2,5-3 GB en Q4_K_M, sumando margen para la KV cache (variable según contexto).
- GPU recomendadas: A100/H100 solo si se requieren lotes grandes o throughput alto; para uso individual bastan RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o Apple Silicon con 8-16 GB de memoria unificada.
- Cabe en GPU de consumo: sí, incluso en tarjetas de 6-8 GB con Q4_K_M y contextos moderados; en Q8_0 se recomienda al menos 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints OpenAI; las cuantizaciones iMatrix se ofrecen en repositorio aparte.
- Latencia y throughput estimados: no disponibles (la model card no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF | 4,33B (metadatos) / 4,54B (card) | no disponible | no disponible | apache-2.0 | GGUF en este repo; iQuants en repo separado |
| xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic (upstream) | no disponible en la informacion | no disponible | no disponible | apache-2.0 (heredada) | pesos originales en HF |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B (linaje) | 4B segun nombre | no disponible | no disponible | no disponible | pesos en HF |

No se dispone de datos de rendimiento comparativos entre estas variantes; la única diferencia cuantificable documentada es el formato (GGUF K-quants frente a pesos originales) y el repositorio adicional de cuantizaciones iMatrix.

## Limitaciones y advertencias

- La variante se autodenomina "uncensored" y "heretic": es previsible que se hayan reducido o eliminado las salvaguardas de contenido del modelo base, por lo que la moderación de salida debe implementarse en la aplicación.
- No se documentan sesgos concretos, pero los modelos destilados de 4B heredan sesgos de sus datasets; la composición exacta del dataset no está disponible.
- Riesgo de alucinación propio de un modelo de 4B, agravado por el modo razonamiento si no se verifica la salida.
- La longitud de contexto no se especifica en la información disponible; no conviene asumir ventanas largas sin comprobarlas empíricamente.
- La licencia apache-2.0 permite uso comercial, pero el estado "uncensored" puede implicar obligaciones adicionales de cumplimiento normativo según la jurisdicción.
- La calibración de las cuantizaciones se hizo con uns ~20.480 tokens, lo que puede penalizar dominios alejados de chat, código, matemáticas y tool calling.
- La plantilla embebida contiene marcadores de visión y vídeo (p. ej., <|vision_start|>), pero el pipeline declarado es text-generation: no hay garantía de soporte multimodal en esta variante GGUF.
- La discrepancia entre el recuento de parámetros del Hub (4.326.350.848) y el de la model card (4,54B) debería resolverse antes de dimensionar hardware con precisión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Linaje upstream: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
