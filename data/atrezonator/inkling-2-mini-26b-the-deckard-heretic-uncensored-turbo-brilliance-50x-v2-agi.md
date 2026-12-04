# atrezonator/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es una distribución en formato GGUF del modelo Inkling 2 Mini de Thinking Machines Lab, un modelo de mezcla de expertos (MoE) de 26.070.385.152 parámetros totales con capacidad multimodal nativa (entrada de texto e imagen, salida de texto) y una longitud de contexto que el autor declara de hasta 1 millón de tokens. Sobre el modelo original, DavidAU aplicó un proceso de "abliteración" o "heretización" que elimina las capas de rechazo del modelo, y añadió su sistema propietario Turbo Brilliance V2 50X AGI, que introduce modos de razonamiento e instrucción predefinidos ("constructs") invocados mediante etiquetas en el prompt.

El repositorio de atrezonator no contiene los pesos en formato original, sino una conversión a GGUF pensada para llama.cpp: incluye el modelo principal en BF16 y una cuantización híbrida Q8_0_L (Q8_0 con tensores sensibles en BF16), un proyector multimodal `mmproj` para la entrada de imagen y un drafter DSpark en Q8_0 para decodificación especulativa. El tamaño total del repositorio es de 82,8 GB.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas conversiones GGUF de un MoE multimodal con soporte de decodificación especulativa y contexto muy largo; por otro, advierte de que se trata de un modelo sin censura, con licencia Apache 2.0 pero derivado de un modelo base con política de uso aceptable propia, lo que exige una evaluación de riesgos específica antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con "looping processing" (según model card); multimodal texto+imagen |
| Parámetros totales | 26.070.385.152 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1.000.000 de tokens (según model card); ejemplo de uso con 32.768 |
| Tipos de cuantización | BF16 (modelo principal), Q8_0_L (Q8_0 con tensores clave en BF16), Q8_0 (drafter), F16 y BF16 (mmproj) |
| Idiomas soportados | inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal, drafter y proyector multimodal) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos (MoE) de 26.070 millones de parámetros totales, desarrollado por Thinking Machines Lab. La model card menciona explícitamente "looping processing", un mecanismo de procesamiento iterativo o recurrente que, combinado con atención de contexto largo, permite alcanzar ventanas de hasta 1 millón de tokens. Es nativamente multimodal: acepta texto e imágenes como entrada y genera texto, con la visión implementada mediante un proyector separado (`mmproj`) en la conversión GGUF.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original dentro de la información proporcionada. La variante distribuida aquí ha sufrido dos transformaciones adicionales: una abliteración ("Heretic") que elimina el comportamiento de rechazo, y la inyección del sistema Turbo Brilliance V2 50X AGI de DavidAU, que no modifica los pesos de forma sustancial sino que opera a través de instrucciones de sistema y modos predefinidos. La conversión a GGUF incluye un drafter DSpark (derivado de `mtp.safetensors`) para decodificación especulativa, una innovación relevante para reducir la latencia en inferencia local.

## Capacidades

- Generación de texto generalista en inglés, ruso y chino, con soporte adicional para múltiples lenguajes de programación según la model card del modelo base.
- Razonamiento explícito con modos "thinking": el modelo activa por defecto un razonamiento de nivel "high" cuando no se usan los sistemas Turbo Brilliance.
- Modos de razonamiento e instrucción predefinidos: 27 modos de razonamiento, 27 modos de instrucción y 9 modos de razonamiento "Xhigh", invocables mediante etiquetas como `{REASON:agi-musk-curie}`.
- Constructs especializados: 15 AI Constructs, 5 Super AI Constructs y 21 AGI Constructs, entre ellos Brainstorm AI, Brainstorm Business, Universal Teacher, Agent y Coder.
- Capacidad multimodal de entrada: procesa imágenes junto con texto mediante el proyector `mmproj` (F16 o BF16).
- Escritura creativa y roleplay: la model card declara soporte para todos los géneros, ficción, relatos y roleplaying.
- Decodificación especulativa mediante el drafter DSpark, que acelera la generación en llama.cpp.
- No se documenta en la información disponible soporte explícito de tool calling o function calling nativo; el construct "Agent" sugiere flujos agénticos vía prompting, no una API estructurada verificada.

## Casos de uso

- Asistencia a desarrolladores con contexto largo: el modelo puede cargar repositorios completos o documentación extensa en una ventana de hasta 1 millón de tokens y responder preguntas transversales sobre el código, algo inviable en modelos con contexto de 32K o 128K.
- Generación de código en pipelines locales: al ejecutarse en llama.cpp con el drafter DSpark, permite autocompletado y generación de funciones en estaciones de trabajo sin GPU de datacenter, reduciendo la latencia mediante decodificación especulativa.
- Análisis de documentos con imágenes: gracias al `mmproj`, puede extraer información de capturas, diagramas o documentos escaneados combinándolos con texto, útil en tareas de auditoría documental.
- Escritura creativa y narrativa larga: los modos de escritura creativa y roleplay, junto con el contexto extendido, permiten mantener coherencia en novelas, guiones o campañas de rol de múltiples sesiones.
- Investigación sobre alineación y seguridad: al ser un modelo abliterado, sirve como objeto de estudio para medir cómo la eliminación de rechazos afecta a la tasa de contenido dañino, la calibración y la fidelidad factual.
- Prototipado de asistentes multilingües: con soporte de inglés, ruso y chino, permite construir demos de atención al cliente o traducción asistida en esos mercados sin depender de APIs externas.
- Experimentación con modos de razonamiento: los 27 modos de razonamiento y los constructs AGI permiten comparar estrategias de prompting estructurado sobre un mismo modelo base en tareas de planificación o análisis de negocio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo principal en BF16 ocupa aproximadamente 52 GB; la cuantización Q8_0_L, algo mayor que un Q8_0 estándar por los tensores en BF16, se sitúa en torno a 28-30 GB; el drafter Q8_0 añade unos pocos GB y el `mmproj` es marginal.
- GPU recomendadas: para BF16, una A100 80 GB o H100 80 GB; para Q8_0_L, una RTX 6000 Ada (48 GB), A6000 (48 GB) o dos RTX 4090 (24 GB cada una) con reparto de capas.
- GPU de consumo: Q8_0_L no cabe en una RTX 4090 de 24 GB en su totalidad; requeriría cuantizaciones menores no incluidas en este repositorio o descarga parcial a RAM/CPU. El drafter y el `mmproj` sí caben con holgura.
- Opciones de despliegue: llama.cpp (`llama-server`) es el backend documentado; requiere una versión reciente por el soporte de modelos con "looping" y del drafter DSpark. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El uso del drafter DSpark está pensado para mejorar el throughput en generación autoregresiva, pero no se aportan cifras.
- Ajustes de muestreo sugeridos por el autor: temperatura 1, repetition penalty 1 (desactivado), top-p 0,95, min-p 0,05, top-k 64.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-The-DECKARD (este) | 26,07 B (MoE) | hasta 1 M (según model card) | texto + imagen | Apache 2.0 | GGUF en HF |
| Inkling-2-Mini (original, Thinking Machines) | 26,07 B (MoE) | hasta 1 M (según model card) | texto + imagen | Apache 2.0 (con política de uso aceptable) | pesos originales en HF |
| Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI (DavidAU) | 26,07 B (MoE) | hasta 1 M (según model card) | texto + imagen | Apache 2.0 | safetensors y GGUF en HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento efectivo frente a alternativas de la misma categoría, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo abliterado ("uncensored"): no rechazará la mayoría de peticiones y puede generar contenido inexacto, ofensivo o inseguro; el autor lo advierte explícitamente en la model card.
- Riesgo de alucinación elevado: la eliminación de capas de rechazo y la modificación del comportamiento instructivo pueden degradar la fidelidad factual y la calibración.
- La licencia Apache 2.0 del repositorio no exime de cumplir la política de uso aceptable del modelo base de Thinking Machines Lab, que el autor enlaza en el disclaimer.
- Idiomas limitados a inglés, ruso y chino; no se documenta soporte de castellano, lo que puede degradar la calidad en ese idioma.
- El contexto de 1 millón de tokens es una declaración del autor; no se aportan mediciones de rendimiento ni de degradación de calidad a longitudes extremas.
- Compatibilidad frágil con llama.cpp: el soporte de modelos con "looping" y del drafter DSpark varía según la build, lo que puede romper el despliegue en versiones no recientes.
- No se documenta soporte verificado de tool calling estructurado ni de APIs de agentes; los constructs "Agent" funcionan por prompting.
- El repositorio mezcla pesos, drafter y proyector en un solo espacio de 82,8 GB; conviene descargar solo los archivos necesarios para evitar consumo de disco innecesario.
- Los tags del repositorio incluyen afirmaciones de marketing ("AGI", "50X", "Turbo Brilliance") sin respaldo en benchmarks públicos; deben tratarse como nombres comerciales, no como métricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/atrezonator/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo base de la variante Heretic/Turbo Brilliance: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo original de Thinking Machines Lab: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF de DavidAU con instrucciones de modos y constructs: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF
- Repositorio GGUF de referencia Turbo Brilliance 50x AGI (Qwen3.8-27B): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Playground de Thinking Machines: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable del modelo base: https://thinkingmachines.ai/model-acceptable-use-policy/
- Perfil del autor de la conversión GGUF: https://huggingface.co/atrezonator
