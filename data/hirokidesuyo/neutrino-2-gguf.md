# hirokidesuyo/Neutrino-2-GGUF

## Resumen

Neutrino-2-GGUF es una conversión no oficial a formato GGUF de los pesos del modelo Neutrino-2 de Fermion Research, que a su vez deriva de thinkingmachines/Inkling-2-Mini. La publica el usuario hirokidesuyo en Hugging Face y está orientada a inferencia local con kernels CUDA personalizados. El paquete incluye dos ficheros: el modelo empaquetado (5,23 GB) y una cabeza de decodificación especulativa o draft (233,4 MiB).

El modelo tiene 1.671.217.392 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos pequeños (aproximadamente 1,7 mil millones de parámetros) con capacidad de razonamiento. Su rasgo diferencial es el formato de compresión "packed": los expertos se almacenan a 1,34 bits por peso en formato Trellis y las capas de atención en Normal-Float de 3, 4 y 5 bits, lo que permite ejecutarlo en GPUs de consumo con 6 GB de VRAM.

Su relevancia radica en que demuestra que es posible llevar un modelo de razonamiento con ventana de contexto muy larga (se han probado pruebas needle de 58.071 tokens) a hardware modesto. No obstante, requiere un build parcheado de llama.cpp o el build PolyStrata del autor: no funciona en llama.cpp estándar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabeza de decodificacion especulativa opcional (derivado de Inkling-2-Mini); detalles internos no disponibles |
| Parametros totales | 1.671.217.392 |
| Parametros activos | No aplica (no es MoE; el formato packed comprime expertos, pero la arquitectura del modelo base no se detalla) |
| Longitud de contexto | Probado hasta 58.071 tokens (64K con Q4_0); contexto maximo declarado no disponible |
| Tipos de cuantizacion | Formato packed propietario: Trellis 1,34 bpw en expertos y Normal-Float 3/4/5 bits en atencion; Q4_0 y FP8 mencionados en pruebas |
| Idiomas soportados | Ingles y japones verificados en pruebas del autor; lista oficial no disponible |
| Licencia | Other (Fermion Community License 1.1) |
| Formato de pesos | GGUF (packed) y GGUF draft head |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, del que no se dispone de la arquitectura interna detallada en la información proporcionada. Neutrino-2 es la versión de Fermion Research, de la que solo se indica que es un modelo de razonamiento ("reasoning") y conversacional. El acceso a los pesos fuente fue a través de `neutrino-2-server.weights` (4.795.427.584 bytes) y `neutrino-2-draft-server.weights` (136.455.910 bytes), ambos verificados por SHA-256.

La innovación técnica de esta conversión es el formato packed: los expertos se comprimen a 1,34 bits por peso con codificación Trellis, mientras que las capas de atención usan Normal-Float de 3, 4 o 5 bits. Esta compresión se apoya en kernels CUDA personalizados (hirokidesuyo/neutrino2-cuda) que implementan las operaciones de descompresión en GPU. La cabeza draft (neutrino-2-draft.gguf, 233,4 MiB) implementa decodificación especulativa, aunque el autor señala que ralentiza el japonés y que las configuraciones por defecto la desactivan. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo original.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento: el modelo está etiquetado como "reasoning" y se mencionan pruebas de recuperación en contexto largo (needle tests).
- Matemáticas y código: la cabeza draft "ayuda en inglés, matemáticas y código", lo que indica que el modelo cubre esas tareas.
- Contexto largo: ha sido verificado con needles de 29.081 tokens (FP8) y 58.071 tokens (Q4_0) sin perder el dato objetivo.
- Decodificación especulativa opcional mediante cabeza draft separada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente, visión, audio o modo thinking explícito: no disponibles en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica compatibilidad con la infraestructura de Hugging Face, pero sin detalles adicionales.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con 5,3 GB de VRAM de pico en una RTX 3060 Laptop y velocidades de 53-56 tok/s en contexto de 8K, es un modelo viable para chatbots personales offline en inglés o japonés sin servidores externos.
- Procesamiento de documentos largos en local: la ventana probada de hasta 58.071 tokens permite resumir o hacer preguntas sobre informes extensos en equipos con 6 GB de VRAM, usando cuantización Q4_0.
- Prototipado de modelos de razonamiento para desarrolladores: sirve para experimentar con decodificación especulativa (cabeza draft separada) y medir el equilibrio entre precisión y throughput antes de invertir en modelos más grandes.
- Evaluación de kernels CUDA de cuantización personalizada: el repo hirokidesuyo/neutrino2-cuda y el build PolyStrata permiten estudiar el rendimiento del formato packed Trellis 1,34 bpw en hardware modesto.
- Uso educativo e investigación con licencia gratuita para individuos, investigadores y educadores: la Fermion Community License 1.1 permite uso no comercial sin coste, lo que lo hace adecuado para cursos y proyectos académicos.
- Benchmarking de ventanas largas en hardware de consumo: los resultados publicados (prefill 424-442 tok/s, decode 42,8 tok/s a 32K FP8) sirven como referencia medible para pruebas de escalado de contexto.
- Autocompletado o generación asistida en japonés: el modelo está verificado en texto japonés (59,4 tok/s), útil en herramientas de escritura en esa lengua aunque la cabeza draft debe desactivarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia, publicados por el autor en una RTX 3060 Laptop 6 GB con su build PolyStrata:

| Prueba | Contexto | Resultado |
|---|---|---|
| Decode (8K) | 8.192 tokens | 53–56 tok/s |
| Prefill (8K) | 8.192 tokens | 424–442 tok/s (hasta ~591 tok/s tras optimización Stage 2B) |
| Needle FP8 | 29.081 tokens | Acierto, decode 42,8 tok/s |
| Needle Q4_0 | 58.071 tokens | Acierto, decode 37,5 tok/s |
| Chat corto japonés | — | 59,4 tok/s |
| Chat corto inglés | — | 55,7 tok/s |
| Build llama.cpp del autor | 32K Q4_0 | 38,4 tok/s |
| Referencia Inkling-2-Mini Q2 | — | 48,67 tok/s en benchmark; ~40 tok/s reales |

Con 6 GB de VRAM, la temperatura de la GPU alcanza 85 °C en cargas sostenidas de 58.071 tokens.

## Requisitos de hardware

- VRAM estimada: pico de aproximadamente 5,3 GB con contexto de 32K según las pruebas del autor; el repo pesa 5,5 GB en total (modelo + draft).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM y soporte CUDA suficiente para el build personalizado; probado en RTX 3060 Laptop 6 GB.
- Cabe en GPUs de consumo: sí, en tarjetas con 6 GB o más (RTX 3060, RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, etc.); no requiere A100 ni H100.
- RAM: 16 GB en el sistema probado.
- Opciones de despliegue: únicamente build parcheado de llama.cpp (hirokidesuyo/neutrino2-cuda) o el build PolyStrata del autor (puerto 8198, binario `bin-neutrino2`). No funciona en llama.cpp estándar, Ollama ni LM Studio.
- Latencia y throughput estimados: decode 53–56 tok/s a 8K, 42,8 tok/s a 32K FP8, 37,5 tok/s a 64K Q4_0; prefill 424–442 tok/s (hasta ~591 tok/s con la optimización Stage 2B). El decode cae a medida que se llena el contexto; el prefill se mantiene rápido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el hardware probado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-2-GGUF | 1,67 B | Probado hasta 58.071 tokens | 53–56 tok/s a 8K; 37,5 tok/s a 64K Q4_0 | Fermion Community License 1.1 (gratis < US$1M ingresos/financiación) | GGUF no oficial en HF, requiere kernel CUDA custom |
| Inkling-2-Mini (Q2) | No disponible | No disponible | 48,67 tok/s en benchmark; ~40 tok/s reales | No disponible | Preset diario del autor en el mismo software |
| FermionResearch/Neutrino-2 (original) | No disponible | No disponible | No disponible | Fermion Community License 1.1 | Pesos fuente en HF |

No se dispone de información sobre modelos comparables de terceros (Llama, Qwen, Mistral u otros) en esta ficha, por lo que la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- Conocimiento factual deteriorado por la compresión: el autor documenta errores como responder 3.976 m a la altura del Monte Fuji.
- La cabeza de decodificación especulativa ralentiza el japonés; las configuraciones por defecto la desactivan. Aporta mejoras en inglés, matemáticas y código.
- No es compatible con llama.cpp estándar, Ollama ni LM Studio: exige kernels CUDA personalizados.
- Licencia Fermion Community License 1.1: gratuita solo para individuos (uso personal/non-comercial), investigadores, educadores y organizaciones con menos de US$1M de ingresos y financiación. Por encima de esos umbrales se necesita licencia comercial de Fermion.
- Prohibido entrenar o destilar otro modelo con las salidas del modelo.
- La redistribución solo se permite bajo la misma licencia, incluyendo atribución.
- Es una conversión no oficial, no afiliada a Fermion Research; su calidad depende de los pesos fuente y del kernel comunitario.
- Calor: 85 °C en la GPU bajo cargas sostenidas de 58.071 tokens.
- Idiomas oficiales no documentados; solo hay evidencia de inglés y japonés.
- Repo sin descargas y con un solo like en el momento de la ficha, lo que indica un proyecto muy reciente y poco validado por la comunidad.
- Riesgo de alucinación no medido con benchmarks independientes.

## Enlaces

- Repo GGUF: https://huggingface.co/hirokidesuyo/Neutrino-2-GGUF
- Pesos fuente originales: https://huggingface.co/FermionResearch/Neutrino-2
- Modelo base (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Converter (MIT): https://github.com/danslo/neutrino2-vulkan
- Kernels CUDA y build llama.cpp: https://github.com/hirokidesuyo/neutrino2-cuda
