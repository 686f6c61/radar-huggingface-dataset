# elrashid/Qwen2.5-1.5B-Instruct-HQQ-2bit

## Resumen

`elrashid/Qwen2.5-1.5B-Instruct-HQQ-2bit` es una cuantizacion de 2 bits del modelo instructivo Qwen2.5-1.5B-Instruct de Alibaba Cloud, generada por el usuario elrashid mediante la herramienta HQQ (Half-Quadratic Quantization) en su version 0.2.8.post1. El modelo base es un transformer decoder-only de 1.500 millones de parametros con 32.768 tokens de contexto, publicado originalmente bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en el objetivo de la cuantizacion: reducir el peso en disco y en memoria de un modelo de 1,5B a aproximadamente 0,9 GB, lo que permite su despliegue en hardware muy limitado. HQQ es una tecnica de cuantizacion post-entrenamiento que no requiere calibracion con datos y que opera en memoria en cada carga, reconstruyendo los pesos cuantizados a partir del modelo fuente con la misma configuracion (group size 64, aritmetica en bfloat16).

No obstante, conviene subrayar que esta publicacion es un artefacto de cuantizacion, no un modelo nuevo: no aporta mejoras de capacidad respecto al original, y su calidad depende de la robustez de Qwen2.5-1.5B-Instruct frente a una cuantizacion agresiva de 2 bits. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye model card detallada ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado con HQQ |
| Parametros totales | 1.500 millones (modelo base); pesos almacenados a 2 bits |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | HQQ de 2 bits, group size 64, aritmetica en bfloat16 |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 cubre principalmente ingles y chino, con soporte multilingue limitado |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (repo de 0,9 GB; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con atencion por causalidad estandar, RoPE para posiciones y normalizacion RMSNorm. El modelo original fue preentrenado por Alibaba sobre un corpus multilingue de billones de tokens (el dato exacto no se incluye en la informacion disponible) y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO) para alinearse con el formato conversacional.

La capa de cuantizacion aplicada aqui es HQQ (Half-Quadratic Quantization), un metodo post-entrenamiento sin calibracion que aproxima los pesos con una optimizacion de minimos cuadraticos. La model card indica explicitamente que la cuantizacion se realiza en memoria en cada carga a partir del modelo fuente, con group size 64 y aritmetica bfloat16, y que los archivos publicados son una copia guardada de esos pesos cuantizados. No se documenta ninguna innovacion adicional en decodificacion, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general dentro de las limitaciones de un modelo de 1,5B.
- Generacion de codigo y matematicas simples, con calidad notablemente inferior a modelos de mayor tamano.
- Soporte de conversaciones multi-turno con contexto de hasta 32.768 tokens (segun el modelo base).
- Capacidad multilingue limitada, principalmente ingles y chino; el rendimiento en castellano no esta documentado.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido en esta cuantizacion.
- Sin capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Prototipado rapido en portatiles sin GPU dedicada: el peso de 0,9 GB permite cargar el modelo en CPU o en GPUs integradas para validar flujos conversacionales antes de migrar a un modelo mayor.
- Despliegue en dispositivos de borde con memoria limitada: util para asistentes locales de bajo consumo donde no se requiere alta precision y se prioriza el footprint reducido.
- Generacion de texto offline en aplicaciones de escritorio: el modelo puede empaquetarse en herramientas de escritura o resumen que funcionen sin conexion.
- Clasificacion y etiquetado de texto ligero: con prompts adecuados, sirve para tareas de extraccion de entidades o categorizacion en pipelines de bajo coste.
- Educacion y demos interactivas: adecuado para entornos docentes donde se quiere mostrar el efecto de la cuantizacion agresiva sobre la calidad de un modelo instructivo.
- Filtrado o preprocesado en pipelines de datos: puede usarse como primer paso para descartar o reorganizar contenido antes de pasarlo a un modelo mayor.
- No se recomienda para produccion con requisitos de precision alta, atencion al cliente critica ni generacion de codigo en entornos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni comparaciones con el modelo original sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en 2 bits con overhead de activaciones y cache KV; el repo ocupa 0,9 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de consumo e incluso en iGPU con memoria compartida.
- Opciones de despliegue: al ser un artefacto HQQ, requiere cargarlo con la libreria `hqq` y `transformers`; no se garantiza compatibilidad directa con llama.cpp, Ollama o vLLM sin conversion adicional.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la implementacion HQQ utilizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Qwen2.5-1.5B-Instruct-HQQ-2bit | 1,5B | 32.768 | HQQ 2 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (original) | 1,5B | 32.768 | bfloat16 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct en GGUF (Q4_K_M) | 1,5B | 32.768 | GGUF 4 bits | Apache 2.0 | Hugging Face (varios autores) |
| Llama-3.2-1B-Instruct | 1,2B | 131.072 | bfloat16 | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a caracteristicas estructurales: no hay datos de rendimiento publicados para esta cuantizacion concreta, por lo que no es posible afirmar si el HQQ de 2 bits preserva mejor o peor la calidad que un GGUF de 4 bits.

## Limitaciones y advertencias

- La cuantizacion a 2 bits es agresiva y puede degradar de forma notable la coherencia, el razonamiento y la fidelidad de las respuestas respecto al modelo original.
- No hay evaluacion publicada que cuantifique la perdida de calidad; el usuario debe validarla en su caso de uso concreto.
- El modelo base de 1,5B ya presenta limitaciones inherentes de capacidad: alucinaciones frecuentes, matematicas debiles y codigo propenso a errores.
- La model card no documenta sesgos conocidos ni composicion del dataset de entrenamiento; se heredan los sesgos del modelo Qwen2.5 original.
- El rendimiento en castellano no esta documentado y probablemente sea limitado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad del artefacto cuantizado.
- El formato de pesos no se especifica; la carga requiere la libreria `hqq` y una version concreta de `transformers` (5.20.2 segun la model card), lo que puede generar problemas de compatibilidad.
- El repo tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/Qwen2.5-1.5B-Instruct-HQQ-2bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de HQQ: https://github.com/mobiusml/hqq
- Paper de HQQ: https://arxiv.org/abs/2309.15531
