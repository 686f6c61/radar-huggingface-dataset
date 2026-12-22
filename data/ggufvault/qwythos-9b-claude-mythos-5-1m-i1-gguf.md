# ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF

## Resumen

Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF es un paquete de cuantizaciones GGUF del modelo Qwythos-9B-Claude-Mythos-5-1M, publicado por el usuario ggufvault. El modelo original lo desarrolla Empero AI y deriva de la familia Qwen3.5-9B, según la ascendencia declarada en la model card. Se trata, por tanto, de un fine-tune completo (SFT) sobre una base Qwen3.5 de 9B orientado a razonamiento, uso de herramientas y contexto largo de hasta 1M de tokens.

La ficha que nos ocupa no contiene los pesos originales, sino versiones cuantizadas con cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp y calibradas con un corpus híbrido (chat, tool calling, código y cadena de pensamiento). El objetivo es permitir el despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI con un tamaño de repositorio de 12,3 GB.

Es relevante ahora porque combina tres demandas actuales de la comunidad de IA abierta: modelos de ~9B con ventana de contexto muy larga, soporte de function calling con plantilla ChatML, y cuantizaciones compactas que caben en GPUs de consumo. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3_5ForConditionalGeneration (según la model card) |
| Parametros totales | 9,41B (8.953.803.264 según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens (según nombre y etiquetas del modelo) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (edición i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en el repositorio hermano |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base usa formato transformers |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.5, bajo la clase `Qwen3_5ForConditionalGeneration` según la model card. No se detalla en la información disponible si emplea mecanismos de atención lineal, decodificación especulativa u otras innovaciones internas. El modelo base fue sometido a un fine-tune completo supervisado (SFT) según las etiquetas del repositorio, con un enfoque declarado en razonamiento, contexto largo y uso de herramientas.

Las cuantizaciones de este repositorio se generaron con llama.cpp aplicando el perfil `sota_protect` (protección de tensores de salida y embeddings con Q8_0) y calibración iMatrix sobre el corpus `bartowski_v6`, que mezcla `calibration_datav5.txt` de Bartowski, OpenHermes-2.5, GSM8K y Python Code Instructions 18k. Los parámetros de calibración indicados son `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibración. No se dispone de información sobre el número total de tokens de entrenamiento del modelo original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready) y etiquetas think listas para modo razonamiento.
- Razonamiento multi-paso y cadena de pensamiento (etiqueta `reasoning`).
- Soporte de function calling y tool use mediante bloques `<tool_call>` en la plantilla.
- Capacidad de agentes con múltiples llamadas a herramientas, según la plantilla Jinja2 incluida.
- Ventana de contexto muy larga (hasta 1M tokens según la model card).
- Generación de código y matemáticas (evidenciado por el corpus de calibración, que incluye GSM8K y código Python).
- Capacidades de visión y vídeo potenciales: la plantilla Jinja2 incluye marcadores `<|vision_start|>`, `<|image_pad|>` y `<|video_pad|>`, aunque no se confirma que el modelo entrenado soporte visión de forma efectiva.
- Modo "uncensored" declarado en las etiquetas, lo que implica menor filtrado de contenido sensible.
- Multilingüe limitado: solo inglés declarado en la model card.

## Casos de uso

- Asistente de programación local: el modelo puede integrarse en editores o CLI mediante llama.cpp u Ollama y aprovechar su ventana de contexto larga para razonar sobre repositorios completos y generar parches con tool calling.
- Agentes automatizados con herramientas: gracias a la plantilla ChatML con `<tool_call>` y soporte de function calling, es adecuado para pipelines que consultan APIs, bases de datos o sistemas de ficheros en varios pasos.
- Análisis de documentos extensos: con hasta 1M tokens de contexto, permite resumir, extraer información o responder preguntas sobre libros, contratos o informes sin troceado agresivo.
- Atención al cliente con historial largo: conversaciones multi-turno con memoria extensa y capacidad de invocar herramientas de consulta de pedidos o CRM.
- Generación de código en producción: puede integrarse en pipelines de CI/CD para revisión automática, generación de tests o explicación de diffs, con la ventaja de ejecutarse en hardware modesto gracias a las cuantizaciones IQ4.
- Investigación sobre razonamiento: el modo thinking y las etiquetas de cadena de pensamiento permiten estudiar trayectorias de razonamiento en tareas matemáticas y lógicas.
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones IQ4_XS e IQ4_NL permiten ejecutar el modelo en CPU con llama.cpp o en GPUs de consumo con LM Studio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantización no incluye mediciones de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con IQ4_XS o IQ4_NL (tamaño del repo 12,3 GB repartido entre varias cuantizaciones; cada archivo IQ4 ronda los 5-6 GB), más overhead de contexto KV. Con contexto de 1M tokens el consumo de KV cache crece de forma significativa y puede requerir decenas de GB adicionales según la implementación.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para contexto moderado; A100 40/80 GB o H100 para contextos muy largos y despliegues concurrentes.
- Cabe en GPU de consumo: sí, en GPUs con 8-12 GB o más usando IQ4_XS/IQ4_NL con contexto moderado (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. La model card menciona compatibilidad con `--jinja` para la plantilla de chat.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF | 9,41B | Hasta 1M | Apache 2.0 | GGUF (este repo) | Cuantización IQ4 con iMatrix |
| Qwythos-9B-Claude-Mythos-5-1M-GGUF (repositorio hermano) | 9,41B | Hasta 1M | Apache 2.0 | GGUF | Cuantizaciones K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| empero-ai/Qwythos-9B-Claude-Mythos-5-1M | 9,41B | Hasta 1M | Apache 2.0 | Pesos originales (transformers) | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | 9B | No disponible en la información | No disponible en la información | Pesos originales | Modelo ascendente declarado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible, pero al ser un fine-tune sobre Qwen3.5 hereda los sesgos del modelo base.
- Riesgo de alucinación: no cuantificado; los modelos de razonamiento con modo thinking pueden generar cadenas de pensamiento plausibles pero incorrectas.
- Limitaciones de idioma: solo inglés declarado; el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B, que no se detalla aquí.
- La etiqueta "uncensored" implica menor filtrado de contenido sensible, lo que puede ser inadecuado para aplicaciones orientadas al público sin capas adicionales de moderación.
- El contexto de 1M tokens es el declarado por el autor; el rendimiento efectivo en contextos extremos no está verificado con benchmarks en esta información.
- Las cuantizaciones IQ4 introducen pérdida de precisión respecto a los pesos originales; para tareas sensibles puede ser preferible Q5_K_M o Q6_K del repositorio hermano.
- La plantilla soporta marcadores de visión y vídeo, pero no se confirma que el modelo tenga capacidades multimodales efectivas; conviene validarlo antes de usarlo en escenarios con imágenes.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-i1-GGUF
- Repositorio de cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/Qwythos-9B-Claude-Mythos-5-1M-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Modelo ascendente Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
