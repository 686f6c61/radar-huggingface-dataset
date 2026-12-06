# Cianidos/Darwin-180B-RSI-R3-Sushi-4bpw-Sharp

## Resumen

Darwin-180B-RSI-R3-Sushi-4bpw-Sharp es un checkpoint cuantizado en formato Sushi (no GGUF ni ExLlamaV3 nativo) del modelo Darwin-180B-RSI-R3, desarrollado por el colectivo FINAL-Bench y empaquetado por Cianidos para su uso en Apple Silicon mediante la librería MLX. Se trata de una variante de pesos a 4 bits por peso (K4) que incorpora la plantilla de chat Qwen Sharp, un cambio exclusivamente de prompt-template que no altera los pesos ni el conocimiento del modelo base. El resultado es un pack de aproximadamente 100,48 GB (93,58 GiB) pensado para ejecutarse localmente en Macs de gama alta con memoria unificada.

El modelo subyacente es un transformer MoE con capacidades de razonamiento, visión-lenguaje y contexto largo, con 36.556.177.299 parámetros reales según los safetensors publicados pese a la denominación comercial "180B" del nombre del repositorio. Soporta etiquetas think, tool calling en formato XML y un vocabulario de esfuerzo de razonamiento (off, low, medium, xhigh). La ventana nativa es de 262.144 tokens, ampliable a 1.048.576 mediante escalado RoPE tipo YaRN con factor 4.

La relevancia actual del pack radica en que permite ejecutar un modelo de razonamiento multimodal de gran tamaño en hardware de consumo Apple (M5 Max con 128 GiB), algo que otros formatos de cuantización no cubren con la misma comodidad. La plantilla Sharp añade instrucciones de respuesta concisa, preserva el historial de razonamiento y ajusta las instrucciones de herramientas según el modo thinking activo o desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP (multi-token prediction), trunk denso y tabla n-gram; vision-language |
| Parametros totales | 36.556.177.299 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 nativa; hasta 1.048.576 con YaRN factor 4 |
| Tipos de cuantizacion | 4 bpw (K4) en formato Sushi; KV cache a 8 bits |
| Idiomas soportados | en, ko, zh, ja, multilingual |
| Licencia | Qwen Community License 1.0 (pesos); plantilla Sharp bajo Apache-2.0 |
| Formato de pesos | safetensors en pack Sushi (52 shards), librería MLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE) que incorpora un trunk denso, una cabeza de predicción multi-token (MTP) y una tabla n-gram auxiliar, además de un codificador visual para tareas image-text-to-text. El pack cuantizado conserva byte a byte los 52 shards de pesos, la tabla n-gram, el trunk denso, la cabeza MTP y el config.json respecto al pack K4 original. La cuantización a 4 bpw se realiza en formato Sushi, específico del ecosistema MLX y del runtime Sushi 1.7.3, con KV cache cuantizada a 8 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La plantilla Sharp, que sí se documenta, añade instrucciones de respuesta concisa tras el system prompt del usuario, preserva por defecto el historial de razonamiento, ajusta las instrucciones de herramientas según el modo thinking y añade guía tras errores detectados en llamadas a herramientas. El autor no reclama ninguna ventaja medida de inteligencia o velocidad frente a la plantilla Darwin original; la preferencia es de uso, no de comparación controlada.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables: off, low, medium y xhigh, seleccionables por API o en el navegador.
- Razonamiento multi-paso con preservación del historial de pensamiento y etiquetas think reconocidas en línea.
- Tool calling y function calling en formato XML por defecto, con instrucciones adaptadas al estado del modo thinking.
- Capacidades de visión-lenguaje: pipeline image-text-to-text, con marcadores de media compatibles con el pack original.
- Contexto largo de hasta 1M tokens mediante escalado YaRN, útil para documentos extensos y conversaciones prolongadas.
- Soporte multilingüe en inglés, coreano, chino, japonés y otros idiomas.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad con APIs OpenAI Chat Completions y Anthropic Messages a través del servidor Sushi.

## Casos de uso

- Asistente de razonamiento local en Mac: el modelo se ejecuta con el servidor Sushi y expone una API compatible con OpenAI en http://127.0.0.1:12345/v1, lo que permite integrarlo en herramientas existentes sin depender de la nube y con modos de esfuerzo ajustables según la tarea.
- Análisis de documentos largos: con 262.144 tokens nativos y hasta 1M con YaRN, puede procesar informes, contratos o bases de código completas en una sola pasada, manteniendo el contexto mediante prefix caching.
- Automatización de agentes con herramientas: el soporte de tool calling en XML y el ajuste de instrucciones tras errores de herramienta lo hacen adecuado para pipelines de agentes multi-paso que necesitan recuperarse de fallos sin reiniciar la conversación.
- Asistencia de código en local: la combinación de razonamiento con esfuerzo configurable y tool calling permite usarlo como backend de asistentes de programación que invocan linters, tests o comandos de shell, manteniendo los datos en la máquina.
- Procesamiento multimodal de imágenes y texto: al ser image-text-to-text, puede describir capturas, extraer información de diagramas o responder preguntas sobre imágenes en flujos de documentación técnica.
- Atención al cliente multilingüe: el soporte de inglés, coreano, chino y japonés, junto con la ventana de contexto larga, permite gestionar conversaciones multi-turno con historial extenso en mercados asiáticos.
- Investigación en interpretabilidad y evaluación: al ser un pack reproducible byte a byte respecto al K4 original, sirve para comparar el efecto de plantillas de chat sobre el comportamiento sin variaciones de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el pack ocupa 100,48 GB en disco y 68,46 GB de bytes de pesos indexados; el proceso en ejecución consume 66-68 GB con prefix caching de contexto largo activo.
- Hardware probado: Apple M5 Max con 128 GiB de memoria unificada, macOS 27.2, MLX 0.32.3 y Sushi 1.7.3.
- En Macs de 128 GiB es necesario elevar el límite de memoria cableada del GPU con sysctl iogpu.wired_limit_mb=124000 y los límites de wire de usuario correspondientes; estos ajustes se reinician al apagar.
- En Macs de 48-64 GiB no cabe este pack; el autor remite al hermano K2.5 (Darwin-180B-RSI-R3-Sushi-2.5bpw-Sharp), medido para caber en esa franja.
- Solo puede residir un pack Darwin a la vez: el servidor rechaza la carga de un segundo pack en lugar de hacer swapping.
- Despliegue mediante el runtime Sushi (instalable con brew install beamivalice/tap/sushi), con descarga vía hf download; no es compatible con GGUF, llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-180B-RSI-R3-Sushi-4bpw-Sharp (este) | 36.556.177.299 | 262.144 nativo; 1.048.576 con YaRN | Sushi (MLX) | Qwen Community 1.0 | Hugging Face, 84 descargas |
| Darwin-180B-RSI-R3-Sushi-4bpw | 36.556.177.299 | 262.144 nativo | Sushi (MLX) | Qwen Community 1.0 | Hugging Face; pesos idénticos, plantilla Darwin original |
| Darwin-180B-RSI-R3-Sushi-2.5bpw-Sharp | no disponible | 262.144 nativo | Sushi (MLX) | Qwen Community 1.0 | Hugging Face; medido para caber en Macs de 48-64 GiB |
| Darwin-180B-RSI-R3 (base) | 36.556.177.299 | 262.144 nativo | safetensors | Qwen Community 1.0 | Hugging Face; sin cuantizar |

## Limitaciones y advertencias

- El nombre del repositorio indica "180B" pero los safetensors declaran 36.556.177.299 parámetros; conviene verificar el dato real antes de dimensionar hardware.
- El cambio de plantilla de chat no altera los pesos, pero el autor advierte que el enrutamiento exacto de expertos no implica respuestas idénticas byte a byte tras cambiar el prompt-template.
- No se reclama ninguna ventaja medida de inteligencia o velocidad frente a la plantilla Darwin original; la preferencia por Sharp es de uso, no de comparación controlada.
- La validación de la plantilla se apoya en 194 comprobaciones de render Jinja realizadas sobre el pack K2.5 con Sushi 1.4.0; este pack corre Sushi 1.7.3 y no se repitió la matriz de render.
- Requiere hardware Apple Silicon de gama alta con al menos 128 GiB para este pack K4; en configuraciones menores hay que recurrir al pack K2.5.
- El formato Sushi no es portable a ecosistemas CUDA ni a runtimes estándar como vLLM, llama.cpp o TGI, lo que limita el despliegue en servidores convencionales.
- El contexto de 1M tokens depende de escalado YaRN y de ajustes de memoria del sistema que se pierden al reiniciar; en producción conviene automatizar su aplicación.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.
- La licencia de los pesos es Qwen Community License 1.0, con posibles restricciones para uso comercial; la plantilla Sharp es Apache-2.0 pero no cubre los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-4bpw-Sharp
- Pack K4 original: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-4bpw
- Pack K2.5 Sharp: https://huggingface.co/Cianidos/Darwin-180B-RSI-R3-Sushi-2.5bpw-Sharp
- Modelo base: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI-R3
- Plantilla Qwen Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Revisión fijada de la plantilla: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates/tree/6a78b888557f8c9987f51bca98d02d8f69682044
- Plantillas base de froggeric: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
- Paper citado (arXiv 2605.14386): https://arxiv.org/abs/2605.14386
- Paper citado (arXiv 2609.20269): https://arxiv.org/abs/2609.20269
