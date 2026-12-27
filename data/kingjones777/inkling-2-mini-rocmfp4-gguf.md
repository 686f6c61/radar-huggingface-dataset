# kingjones777/Inkling-2-Mini-ROCmFP4-GGUF

## Resumen
Inkling-2-Mini-ROCmFP4-GGUF es una cuantización comunitaria de Inkling-2-Mini, un modelo multimodal de tipo mixture-of-experts con arquitectura "looped" (repetición de bloques) desarrollado por Thinking Machines. El repositorio lo publica el usuario kingjones777 y está orientado específicamente a GPUs AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151) mediante el motor Super Roc, que implementa el tipo de tensor propietario ROCmFP4.

El modelo cuenta con 26,07 mil millones de parámetros totales (según metadatos del Hub; la model card cita 26,4B) y aproximadamente 3,4B parámetros activos por token. Acepta entradas de imagen y texto (pipeline image-text-to-text) y soporta una ventana de contexto de hasta 1.048.576 tokens, lo que lo convierte en una opción interesante para cargas de trabajo con contexto muy largo en hardware de consumo de gama alta con memoria unificada.

Su relevancia radica en dos factores: por un lado, es una de las pocas cuantizaciones de 4 bits (4,68 bits por peso de media) diseñadas nativamente para GPU AMD con ROCm, no para CUDA; por otro, demuestra que un MoE de esta escala puede ejecutarse en un único SoC de consumo con 128 GiB de memoria unificada, alcanzando decenas de tokens por segundo con decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped mixture-of-experts (MoE) con soporte de visión |
| Parametros totales | 26.070.385.152 (26,07B) según el Hub; 26,4B según la model card |
| Parametros activos | ~3,4B |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | ROCmFP4 A4H8X (4,68 bits/peso de media); expertos y atención en ROCmFP4 (4,25-4,5 bits/peso), embeddings y cabeza de salida en Q8_0, routers/controladores/norms en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-Q4_0-ROCmFP4-A4H8X.gguf`, 15,26 GB) |

## Arquitectura y entrenamiento
El modelo base es `thinkingmachines/Inkling-2-Mini`, un mixture-of-experts con arquitectura "looped" (el modelo reutiliza bloques o controladores de bucle en varias iteraciones) y capacidad multimodal image-text-to-text. El número de expertos activos por token sitúa los parámetros activos en torno a 3,4B, lo que explica que la generación sea viable en un único chip con memoria unificada pese a los ~26B totales.

Los detalles sobre datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) y sobre innovaciones técnicas del modelo base no están disponibles en la información proporcionada. La cuantización ROCmFP4 es un formato propio del motor Super Roc: 4,25 bits por peso con una escala cada 32 pesos, o 4,5 bits por peso con dos escalas cada 32 pesos. La model card indica que Hugging Face todavía no reconoce estos tipos de tensor, por lo que la etiqueta de precisión del Hub puede diferir de la del archivo.

## Capacidades
- Generación de texto conversacional multi-turno con contexto de hasta 1M de tokens.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Modo de razonamiento configurable mediante etiquetas think y parámetro `reasoning_strength` (por ejemplo, `"none"`).
- Tool calling y function calling (la model card reporta 6 de 8 llamadas a herramientas correctas en pruebas del autor).
- Capacidades de código: benchmark interno del autor con seis prompts de programación a ~68,7 tok/s de generación.
- Soporte de decodificación especulativa mediante drafters DFlash2 y DSpark, compatible en muestreo con temperatura > 0 a partir de Super Roc 0.26.0.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Atención al cliente con contexto largo: la ventana de hasta 1M de tokens permite arrastrar historiales completos de conversaciones o documentación de producto sin truncar, y el modo `reasoning_strength` permite desactivar razonamiento explícito para respuestas rápidas.
- Asistentes sobre documentos extensos en hardware de consumo: con un SoC Strix Halo de 128 GiB se puede servir el modelo a 4 bits y procesar prompts de 15K-22K tokens a ~2.400 tok/s (Super Roc 0.26.6 con drafter DSpark).
- Análisis de imágenes con texto asociado: el pipeline image-text-to-text permite describir, resumir o responder preguntas sobre capturas, diagramas o documentos escaneados.
- Generación de código asistida en estaciones de trabajo AMD: los ~68,7 tok/s de generación en prompts de código y el soporte de tool calling lo hacen utilizable como copiloto local con integración en scripts y pipelines.
- Prototipado de agentes multi-paso en local: el soporte de function calling permite orquestar herramientas (búsqueda, cálculo, APIs) sin depender de infraestructura en la nube.
- Investigación en cuantización y motores de inferencia AMD: el repositorio sirve como referencia para evaluar ROCmFP4, decodificación especulativa (DFlash2/DSpark) y rendimiento en gfx1151.
- Despliegue de chat conversacional con endpoints compatibles: el tag `endpoints_compatible` indica que puede exponerse mediante API estilo servidor de chat.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta mediciones de velocidad del autor:

| Configuración | Prompt processing | Generación |
|---|---|---|
| Super Roc 0.26.6 + DSpark (prompts de 15,9K-22,4K tokens) | 2.427 tok/s | 69,9 tok/s |
| Super Roc 0.25.0 (prompt 1.615 tokens) | 1.651,2 tok/s | 55,3 tok/s |
| Super Roc 0.26.0 (prompt 1.615 tokens) | 1.879,5 tok/s | 55,5 tok/s |
| Super Roc 0.25.0 (prompt 14.255 tokens) | 1.992,2 tok/s | 44,1 tok/s |
| Super Roc 0.26.0 (prompt 14.255 tokens) | 1.985,6 tok/s | 45,8 tok/s |
| Super Roc 0.25.0 (prompt 28.640 tokens) | 1.908,2 tok/s | 39,3 tok/s |
| Super Roc 0.26.0 (prompt 28.640 tokens) | 1.908,4 tok/s | 42,4 tok/s |
| Seis prompts de código (media) | - | 68,7 tok/s |
| Temperatura 1.0 con drafter DFlash2 (120 respuestas cortas) | - | 58,8 tok/s (frente a 46,7 sin drafter) |

Hardware de medida: Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con 128 GB de memoria unificada, ROCm 7.2.4/7.13/10.2 según la medición, caché de prompt en frío y 256 tokens generados.

## Requisitos de hardware
- VRAM/memoria unificada: el archivo GGUF ocupa 15,26 GB; con el proyector multimodal (`mmproj-F16.gguf`) y el drafter (`dflash2-inco-Q8_0.gguf`) se necesita margen adicional. En Strix Halo se dispone de 128 GiB de memoria unificada.
- GPU objetivo principal: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), chip para el que Super Roc está optimizado.
- Otras AMD compatibles (preview): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build "AMD Preview 1". No hay velocidades publicadas para estas GPUs.
- GPU con menos memoria que el modelo: Super Roc permite mantener algunas capas en memoria del sistema, con velocidad reducida.
- Consumer GPU: no hay datos de ejecución en GPUs NVIDIA; este archivo GGUF concreta no carga en otros motores (llama.cpp, vLLM, Ollama, TGI) porque ROCmFP4 es un tipo de tensor propio de Super Roc.
- Opciones de despliegue: únicamente Super Roc (versión 0.22.7 o posterior; 0.26.x recomendada) mediante `superroc serve llm`. Paquetes precompilados en la página de releases del proyecto.
- Latencia y throughput: ver tabla de benchmarks (hasta 2.427 tok/s de prompt processing y 69,9 tok/s de generación en Strix Halo).

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la misma categoría (MoE multimodal de ~26B con cuantización nativa ROCmFP4 para Strix Halo) en la información proporcionada. La alternativa más directa es el propio modelo base en otras cuantizaciones (por ejemplo, formatos GGUF estándar que sí cargan en llama.cpp), pero no hay cifras publicadas aquí para comparar.

| Aspecto | Inkling-2-Mini ROCmFP4 (este) | Inkling-2-Mini original | Alternativas GGUF estándar |
|---|---|---|---|
| Parámetros | 26,07B (~3,4B activos) | 26,4B (~3,4B activos) | No disponible |
| Contexto | 1.048.576 tokens | No disponible en esta ficha | No disponible |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible |
| Formato | GGUF con tensor ROCmFP4 | Pesos originales | GGUF |
| Motor | Solo Super Roc | No disponible | llama.cpp/Ollama y similares |
| Rendimiento | Hasta 69,9 tok/s en Strix Halo | No disponible | No disponible |

## Limitaciones y advertencias
- ROCmFP4 es un tipo de tensor propietario: el archivo no se carga en llama.cpp, Ollama, vLLM, TGI ni otros motores estándar; requiere Super Roc 0.22.7 o posterior.
- Las versiones de Super Roc anteriores a 0.22.6 podían computar mal parte de un prompt cuando otro programa usaba la GPU simultáneamente.
- Los idiomas soportados no están documentados en la información disponible, por lo que no se puede garantizar cobertura multilingüe concreta.
- El riesgo de alucinación no está cuantificado en la información disponible; como en cualquier LLM conversacional, conviene validar salidas en producción.
- Los benchmarks son de velocidad, no de calidad: no hay resultados de MMLU, HumanEval u otros que permitan comparar capacidad con modelos equivalentes.
- Las tasas de acierto de tool calling reportadas son bajas (6 de 8 casos): el uso en agentes críticos requiere validación y posible reintento.
- En otras GPUs AMD distintos de gfx1151 el soporte es de tipo "preview" y sin velocidades publicadas.
- El modelo base no está documentado aquí en cuanto a datos de entrenamiento ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y del motor Super Roc de forma independiente.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor Super Roc (GitHub): https://github.com/kingjones30/superroc
- Releases de Super Roc: https://github.com/kingjones30/superroc/releases
- AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad GPU: https://github.com/kingjones30/superroc/issues/4
- Vídeo de velocidad: https://huggingface.co/kingjones777/Inkling-2-Mini-ROCmFP4-GGUF/resolve/main/media/inkling-2-mini.mp4
