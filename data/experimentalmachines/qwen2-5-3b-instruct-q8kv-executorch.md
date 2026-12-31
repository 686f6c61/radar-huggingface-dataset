# experimentalmachines/Qwen2.5-3B-Instruct-q8kv-ExecuTorch

## Resumen

Qwen2.5-3B-Instruct-q8kv-ExecuTorch es una exportación cuantizada del modelo Qwen2.5-3B-Instruct de Alibaba Qwen, preparada por experimentalmachines para ejecutarse en CPU mediante ExecuTorch con backend XNNPACK. El elemento diferencial es la caché KV almacenada en 8 bits en lugar de 32, lo que reduce la memoria necesaria durante la generación y acelera la escritura de respuestas en ventanas de contexto largas. Los pesos están cuantizados a 4 bits (esquema 8da4w con GPTQ), por lo que cada archivo ocupa alrededor de 2,05-2,12 GB.

El repositorio ofrece cinco variantes con ventanas de contexto fijas de 2k, 4k, 8k, 16k y 32k tokens, todas con el mismo juego de pesos. Está orientado a inferencia on-device en Android mediante las aplicaciones openweights y ExecuServe, y requiere ExecuTorch 1.5.1 o superior con los kernels cuantizados y la operación personalizada `llama::custom_quantized_sdpa`.

Su relevancia radica en que permite desplegar un modelo de 3B parámetros en dispositivos móviles con un consumo de memoria contenido, manteniendo una fidelidad razonable respecto al modelo original en fp32 según las métricas de KL divulgada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), exportado a ExecuTorch |
| Parámetros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 5 variantes: 2.048, 4.096, 8.192, 16.384 y 32.768 tokens |
| Tipos de cuantización | Pesos 4 bits (8da4w + GPTQ); caché KV en 8 bits (q8kv) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | qwen-research (derivada de Qwen2.5-3B-Instruct) |
| Formato de pesos | `.pte` (ExecuTorch) para XNNPACK |

## Arquitectura y entrenamiento

El modelo es una cuantización derivada de Qwen/Qwen2.5-3B-Instruct (revisión `aa8e72537993`), un transformer decoder-only de 3.000 millones de parámetros. No se ha reentrenado: los pesos 4 bits son idénticos a los de la release previa del autor con caché de 32 bits (experimentalmachines/Qwen2.5-3B-Instruct-ExecuTorch), y la única modificación es el almacenamiento de la caché KV en 8 bits. La anchura de la caché está fijada dentro de cada archivo `.pte`, de modo que la ventana de contexto efectiva queda determinada por el archivo elegido.

Los artefactos se construyeron con ExecuTorch 1.5.1 y requieren esa versión o superior, junto con las operaciones personalizadas del LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. El autor indica que cinco de sus archivos con caché de 8 bits, procedentes de cinco familias de modelos distintas, también se ejecutaron en ExecuTorch 1.6.0 y 1.7.0 sobre x86. No se detallan datos de entrenamiento, dataset, ni procesos de RLHF/DPO en la información proporcionada, más allá de lo que hereda del modelo base Qwen2.5-3B-Instruct.

## Capacidades

- Generación de texto en modo instrucción, heredada de Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones conversacionales.
- Generación de código y resolución de problemas matemáticos (capacidades del modelo base; no se aportan benchmarks específicos de esta exportación).
- Ejecución on-device en CPU mediante XNNPACK, sin necesidad de GPU.
- Ventanas de contexto seleccionables entre 2k y 32k tokens según el archivo `.pte` elegido.
- Caché KV en 8 bits que reduce el consumo de memoria y acelera la fase de decodificación en ventanas largas.
- Compatibilidad con las aplicaciones Android openweights y ExecuServe (nombre corto terminado en `-q8kv`).
- Soporte de tool calling y agentes: no se documenta de forma explícita en la información disponible; depende del modelo base.

## Casos de uso

- Asistentes conversacionales en Android sin conexión: el modelo cabe en un archivo de ~2 GB y se ejecuta en CPU con XNNPACK, lo que permite integrar un chatbot local en aplicaciones móviles sin depender de la nube.
- Resumen de documentos largos en dispositivos: las variantes de 8k, 16k y 32k tokens permiten procesar artículos, correos o informes extensos directamente en el terminal, manteniendo bajo el uso de memoria gracias a la caché KV en 8 bits.
- Autocompletado y redacción en teclados o editores móviles: la ventana de 2k tokens y el tamaño reducido facilitan la generación rápida de sugerencias contextuales mientras el usuario escribe.
- Clasificación y extracción de información estructurada en el dispositivo: el modelo puede etiquetar textos, extraer entidades o generar JSON a partir de entradas del usuario sin enviar datos a servidores externos.
- Prototipado de flujos agénticos en móvil: la ventana de 32k permite mantener el historial completo de una tarea multi-paso en memoria, útil para experimentar con agentes locales antes de portarlos a dispositivos de producción.
- Evaluación de cuantizaciones 4-bit y caché 8-bit por parte de investigadores: el repositorio publica métricas de fidelidad (KL, tasa de coincidencia con el original) que sirven para estudiar el impacto de la cuantización de la caché KV en modelos de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo proporciona métricas de fidelidad frente al modelo original en fp32, medidas en el archivo de 2k con ExecuTorch 1.5.1 en x86, sobre 141 prompts held-out (primer token) y 1337 tokens a lo largo de las respuestas del original:

| Métrica | Caché 8 bits | Caché 32 bits |
|---|---|---|
| Held-out: se conserva el primer token del original | 71,6% | 73,0% |
| Held-out: KL media | 0,772 | 0,981 |
| A lo largo de las respuestas: se conserva el token del original | 92,0% | 92,4% |
| A lo largo de las respuestas: KL media | 0,124 | 0,117 |

El autor advierte que estas medidas son de primer token y de distribución, no de precisión en tareas concretas. No se han cronometrado los archivos en un teléfono; en un estudio previo del autor sobre otros cuatro modelos, la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, con mayores ganancias en ventanas largas y menor uso de memoria.

## Requisitos de hardware

- VRAM/RAM estimada: cada archivo `.pte` ocupa entre 2,05 y 2,12 GB; el consumo en ejecución añade la caché KV en 8 bits y los buffers de activaciones, no cuantificados en la información disponible.
- GPU recomendadas: no aplica; el backend es XNNPACK sobre CPU.
- Compatibilidad con GPU de consumo: no aplica, el modelo está diseñado para CPU móvil y x86.
- Opciones de despliegue: runtime de ExecuTorch 1.5.1+ con kernels cuantizados y `llama::custom_quantized_sdpa`; aplicaciones Android openweights y ExecuServe. No se documenta soporte con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. Los archivos no se han cronometrado en teléfono; las cifras de aceleración de 1,2 a 3,4 veces proceden de un estudio del autor con otros cuatro modelos, no de estos archivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / backend | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-q8kv-ExecuTorch | 3B (4 bits) | 2k a 32k (fijo por archivo) | ExecuTorch `.pte` / XNNPACK CPU | qwen-research | KL 0,772 held-out frente a fp32; sin benchmarks de tarea |
| Qwen2.5-3B-Instruct-ExecuTorch (mismo autor) | 3B (4 bits) | Hasta 32k | ExecuTorch `.pte` / XNNPACK CPU | qwen-research | Mismos pesos; caché KV en 32 bits, más memoria y escritura más lenta |
| Qwen/Qwen2.5-3B-Instruct | 3B (fp32/bf16) | 32.768 tokens | safetensors (Hugging Face) | qwen-research | Modelo original de referencia |
| Alternativas on-device de ~3B (por ejemplo Gemma 2 2B o Llama 3.2 3B en formatos GGUF/Mediatek) | 2-3B | 8.192 tokens en la mayoría | GGUF, LiteRT, etc. | Licencias propias | No disponible en la información proporcionada |

## Limitaciones y advertencias

- El autor advierte de que las métricas de calidad son de primer token y de distribución (KL), no de precisión en tareas; no hay evaluación en benchmarks estándar.
- La ventana de contexto está fija dentro de cada archivo: no se puede ampliar en tiempo de ejecución sin cambiar de `.pte`.
- Los archivos no se han medido en teléfono; la latencia real en dispositivo está sin verificar.
- Requiere ExecuTorch 1.5.1 o superior con operaciones personalizadas; versiones antiguas o backends distintos pueden no cargarlos.
- La licencia es qwen-research, derivada del modelo base; conviene revisar las condiciones del repositorio Qwen/Qwen2.5-3B-Instruct antes de uso comercial.
- Los idiomas soportados no se detallan en la información proporcionada; las capacidades multilingües dependen del modelo base Qwen2.5-3B-Instruct.
- El modelo de 3B con cuantización a 4 bits y caché KV en 8 bits puede acumular errores de cuantización en ventanas largas; el autor solo ha comprobado la fidelidad de los archivos de 4k a 32k con la prueba de primer token, no con evaluaciones completas.
- Riesgo de alucinación inherente a modelos de 3B sin verificación externa; no se documenta mitigación específica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/Qwen2.5-3B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia upstream: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Release previa con caché de 32 bits: https://huggingface.co/experimentalmachines/Qwen2.5-3B-Instruct-ExecuTorch
- Estudio del autor sobre caché KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicación Android openweights: https://github.com/alpharomercoma/openweights
