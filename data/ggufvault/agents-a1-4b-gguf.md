# ggufvault/Agents-A1-4B-GGUF

## Resumen

Agents-A1-4B-GGUF es una compilación de cuantizaciones estáticas en formato GGUF del modelo multimodal InternScience/Agents-A1-4B, publicada por el usuario ggufvault. El modelo base es un VLM de ~4,54B parámetros con arquitectura Qwen3_5ForConditionalGeneration, orientado a flujos agénticos e investigación con capacidad de procesar imágenes y texto (pipeline image-text-to-text). Esta versión GGUF está pensada para ejecución local en runtimes de la familia llama.cpp: Ollama, LM Studio, Jan y Open WebUI.

El valor práctico de esta publicación es que permite desplegar un modelo vision-language con capacidad agéntica en hardware de consumo, algo poco habitual en el rango de 4-5B parámetros. Incluye plantilla de chat ChatML embebida en el GGUF (`tokenizer.chat_template`, 8.913 caracteres) con soporte de tool calling y etiquetas think, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

El repositorio tiene un tamaño de 10,1 GB y recopila cuantizaciones Q6_K, Q5_K_M y Q4_K_M junto con el fichero mmproj para el proyector de visión. La longitud de contexto, los idiomas soportados y los detalles de entrenamiento no están publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 4,54B (4.205.751.296 en metadatos del Hub); 4.54B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp) |
| Idiomas soportados | no disponible (la plantilla por defecto muestra instrucciones en ingles y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base InternScience/Agents-A1-4B) |

Datos adicionales: pipeline `image-text-to-text`, libreria `transformers`, plantilla de chat ChatML con etiquetas think, tokens de parada `<|im_end|>` y `<|im_start|>`, y fichero `mmproj` para el proyector multimodal. Tamano del repositorio: 10,1 GB. Creado el 2026-12-27.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen 3.5 con un componente de visión conectado por proyector (`mmproj` en el GGUF). El modelo base fue desarrollado por InternScience e identificado en la plantilla del sistema como "Intern-A1", un asistente de investigación profunda del InternAgent Team de Shanghai Artificial Intelligence Laboratory. La plantilla de chat soporta contenido multimodal: imágenes (`<|vision_start|><|image_pad|><|vision_end|>`) y vídeo (`<|vision_start|><|video_pad|><|vision_end|>`), ademas de texto plano, y exige que los mensajes de sistema no contengan imágenes ni vídeo.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La plantilla de chat con soporte de tool calling (`<tools>`, `<tool_call>`) y de etiquetas think indica que el modelo base fue ajustado para comportamiento agéntico y razonamiento con cadena de pensamiento, aunque los detalles de ese ajuste no constan. Las cuantizaciones de este repositorio se generaron con el conversor K-Quant de llama.cpp a partir de los pesos originales de InternScience/Agents-A1-4B.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato ChatML.
- Comprension de imagenes (image-text-to-text) mediante el proyector de visión incluido en el repo (`mmproj`).
- Soporte de entrada de vídeo en la plantilla de chat, aunque no se detalla la implementación en los GGUF.
- Tool calling y function calling con sintaxis `<tool_call>` y herramientas declaradas en `<tools>`.
- Flujos agénticos orientados a investigación: la plantilla del sistema distingue entre preguntas cotidianas (respuesta directa sin herramientas) y preguntas de investigación (uso de búsquedas y herramientas).
- Modo razonamiento con etiquetas think ("Thinking-Ready").
- Capacidad multilingüe parcial: la plantilla por defecto incluye instrucciones en inglés y chino, pero no se publica la lista oficial de idiomas.
- Codigo y matematicas: mencionados en la plantilla del sistema como tareas de conversacion directa; sin benchmarks que lo respalden.

## Casos de uso

- Investigacion automatizada asistida por herramientas: el modelo puede orquestar llamadas a APIs de búsqueda y navegación gracias al soporte nativo de tool calling en la plantilla ChatML, encajando en pipelines de agentes que recopilan y sintetizan fuentes.
- Analisis de documentos escaneados y capturas de pantalla: al ser un VLM de 4,5B parámetros, puede extraer texto e interpretar gráficos en local, útil en entornos con requisitos de privacidad donde no se permite enviar imagenes a la nube.
- Asistente de atención al cliente con imagen: usuarios que envían fotos de un producto o error, y el modelo responde con contexto visual, ejecutando la inferencia en Ollama o LM Studio en una estación de trabajo.
- Automatización de tareas de escritorio con agentes: el modo de razonamiento y el tool calling permiten construir agentes multi-paso que capturan pantalla, interpretan el estado de la interfaz y deciden la siguiente acción.
- Prototipado rapido de asistentes en hardware de consumo: la cuantización Q4_K_M y el tamaño de 4,54B permiten probar flujos agénticos en un portátil con 8-16 GB de VRAM antes de escalar a modelos mayores.
- Analisis visual en documentos de investigación: interpretar figuras, graficas y tablas en PDF convertidos a imagen dentro de un flujo de revisión bibliográfica automatizada.
- Chat conversacional local multilingüe: integrado en Open WebUI o Jan como asistente de escritorio, con la plantilla ChatML ya embebida que evita configuraciones manuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card se limita a enlazar las figuras del repositorio base InternScience/Agents-A1-4B (un enlace a informe técnico en SVG y enlaces a Hugging Face y GitHub) sin ofrecer cifras numericas de MMLU, HumanEval, GSM8K u otras evaluaciones.

## Requisitos de hardware

- VRAM estimada: orientativa según cuantización: Q8_0 ~5 GB, Q6_K ~4 GB, Q5_K_M ~3,2 GB, Q4_K_M ~2,7 GB para los pesos del LLM, mas el proyector de visión (`mmproj`) y el overhead de KV cache en llama.cpp; no se proporcionan cifras oficiales.
- GPU recomendadas: queda holgado en RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090; en GPUs de datacenter (A100, H100) funcionaría pero resulta sobredimensionada para 4,54B parámetros.
- Cabe en consumer GPU: si, incluso con Q4_K_M puede caber en GPUs de 6-8 GB si se reduce la longitud de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (mencionados en la model card); la librería declarada en el Hub es `transformers`, aunque el formato GGUF es especifico de llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se ha publicado una comparativa oficial en la información disponible. Cualquier comparación con otros VLM de ~4B (por ejemplo, variantes cuantizadas de modelos Qwen 2.5-VL 3B o MiniCPM-V) requeriría datos de benchmarks que no aparecen en el repositorio. El modelo solo es directamente comparable a su base squantizado InternScience/Agents-A1-4B en formato safetensors, del que procede.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ggufvault/Agents-A1-4B-GGUF | 4,54B | no disponible | apache-2.0 | GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) |
| InternScience/Agents-A1-4B | 4,54B | no disponible | apache-2.0 | safetensors |
| Otros VLM ~4B para ejecución local | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se conocen sesgos específicos del modelo por falta de documentación sobre los datos de entrenamiento.
- Riesgo de alucinación típico de modelos de 4,5B parámetros sin datos de evaluacion publicados; conviene verificar salidas en tareas factuales y de investigación.
- La lista de idiomas no está publicada; la plantilla sugiere inglés y chino como idiomas principales.
- La longitude de contexto no está documentada, lo que complica dimensionar la KV cache y la ventana de atención en producción.
- Licencia Apache 2.0: permite uso comercial sin restricciones relevantes, siempre que se respete la atribución y los avisos.
- La cuantización introduce degradacion frente al modelo en safetensors; Q4_K_M es la opción más agresiva del repo y puede afectar a tareas de visión y razonamiento.
- La plantilla de chat impide imágenes o vídeo en mensajes de sistema; los flujos agénticos deben diseñarse en consecuencia.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia comunitaria de calidad ni informes de fallos.
- La model card no detalla cómo se integran las entradas de vídeo en los GGUF, por lo que la capacidad de vídeo debe considerarse no verificada en esta edición.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Agents-A1-4B-GGUF
- Modelo base: https://huggingface.co/InternScience/Agents-A1-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe técnico del modelo base (referencia en la model card): https://huggingface.co/InternScience/Agents-A1-4B-resolve/main/figures/24px.svg
