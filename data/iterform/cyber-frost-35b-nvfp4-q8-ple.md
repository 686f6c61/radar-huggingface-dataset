# ITERFORM/Cyber-Frost-35B-NVFP4-Q8-PLE

## Resumen

Cyber-Frost-35B-NVFP4-Q8-PLE es una cuantización publicada por ITERFORM del modelo base Blackfrost-AI/Cyber-Frost-35B, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token (A3B). La ficha del autor lo describe como un modelo de 40,86 GiB en formato GGUF que puede ejecutarse en una GPU de 16 GB mediante paginación de expertos en el motor de inferencia Limbo, desarrollado también por ITERFORM.

La particularidad técnica de esta variante es la combinación de expertos cuantizados en NVFP4, capas densas en Q8 y una tabla de embeddings por capa de 21,76 GB (PLE, per-layer embeddings), lo que permite mantener el modelo completo en disco y cargar dinámicamente solo las porciones necesarias. El modelo base está orientado a generación de texto conversacional y, según la model card, admite un proyector multimodal opcional (mmproj en BF16) para capacidades de visión.

Su relevancia radica en que demuestra una vía práctica para servir modelos MoE de gran tamaño en hardware de consumo, con soporte de contexto largo (hasta 256k tokens en dos slots según el autor), decodificación especulativa mediante un modelo draft y un servidor compatible con la API de OpenAI. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 35B nominales con ~3B activos (A3B) |
| Parametros totales | 56.376.752.000 (según metadatos del Hub); 35B nominales según la model card |
| Parametros activos | ~3B (A3B, según la model card) |
| Longitud de contexto | Hasta 256k tokens (2 slots) según la model card; instancia diaria configurada a 142.000 |
| Tipos de cuantizacion | NVFP4 en expertos, Q8 en capas densas, BF16 en el proyector multimodal opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (40,86 GiB); repo de 44,8 GB en total |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parámetros activos por token sobre un total nominal de 35.000 millones. La variante publicada por ITERFORM aplica una cuantización híbrida: los expertos se almacenan en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) mientras que las capas densas se mantienen en Q8, y se añade una tabla de embeddings por capa (PLE) de 21,76 GB. Esta combinación reduce el peso total a 40,86 GiB y permite la paginación de expertos desde disco hacia VRAM, de modo que el modelo puede servirse en una GPU de 16 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La model card menciona que el modelo base de este archivo es un fine-tune sobre un modelo de la familia Qwen4-35B-A3B (referenciado como "Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS, un cuantizado RCO del base pre-fine-tune del cerebro de este archivo"), pero no se detallan los datos de entrenamiento del fine-tune. Como innovaciones destacables, la model card cita la decodificación especulativa con un modelo draft BF16 (Blackfrost-AI/Cyber-Frost-35B-DFlash2) y el soporte de checkpoints de estado recurrente y adopción de prefijos en el motor Limbo.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento de múltiples pasos y uso de herramientas de archivo en entornos de agente (la model card describe un benchmark propio, "Inception", con un agente headless que navega capas de un sueño usando herramientas de fichero reales).
- Capacidades multimodales opcionales mediante el proyector `mmproj-Cyber-Frost-35B-BF16.gguf` (visión).
- Soporte de contexto largo: hasta 256k tokens en dos slots según la model card.
- Servidor compatible con la API de OpenAI en el puerto `:8080` a través del motor Limbo.
- Decodificación especulativa con modelo draft BF16.
- Capacidades multilingües: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Agentes autónomos con acceso a ficheros: el modelo puede ejecutar tareas de varios pasos en un sandbox (como el benchmark Inception del autor) siguiendo notas firmadas, recordando valores entre capas y rechazando inyecciones de prompt, gracias a su ventana de contexto de hasta 256k tokens y al soporte de tool calling del servidor Limbo.
- Asistente conversacional de contexto largo: con 142.000 tokens configurados en la instancia diaria del autor, el modelo puede mantener conversaciones extensas con historial completo sin truncar, adecuado para atención al cliente o asistencia técnica con documentación adjunta.
- Inferencia en hardware de consumo: al caber en una RTX 4060 Ti de 16 GB mediante paginación de expertos, es apto para prototipado y desarrollo local de aplicaciones de IA sin depender de GPUs de centro de datos.
- Procesamiento de documentos con visión: con el proyector multimodal BF16, puede extraer información de imágenes o documentos escaneados en flujos de automatización documental.
- Servicio de generación de texto autoalojado: el servidor compatible con OpenAI permite sustituir APIs comerciales en entornos con requisitos de privacidad, siempre que el hardware cumpla los requisitos del motor Limbo (Linux, CUDA 12+, GPU sm_61 o superior).
- Evaluación de cuantizaciones y motores de inferencia: la ficha incluye metodología de benchmark (KV cache en q8 frente a f16, concurrencia x1/x2/x4/x8, contexto de 256k), lo que lo convierte en un caso de estudio para comparar precisión y rendimiento de cuantizaciones NVFP4/Q8.
- Decodificación especulativa en producción: el uso del modelo draft dflash2 en BF16 permite acelerar la generación en la instancia diaria del autor, útil en aplicaciones interactivas con requisitos de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye plantillas vacías para tablas de resultados (Inception, concurrencia x1/x2/x4/x8, contexto de 256k) con marcadores de posición sin rellenar, y no proporciona cifras numéricas verificables de MMLU, HumanEval, GSM8K ni de los benchmarks propios del autor.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 40,86 GiB en disco; con paginación de expertos el autor lo ejecuta en una GPU de 16 GB (RTX 4060 Ti) manteniendo residentes 16.380 MiB según la plantilla de la model card.
- GPU recomendadas: NVIDIA con arquitectura sm_61 o superior y CUDA Toolkit 12+; el autor cita una RTX 4060 Ti de 16 GB como hardware de referencia. No se especifican requisitos para A100, H100 u otras GPUs de centro de datos.
- Cabe en GPU de consumo: sí, en RTX 4060 Ti de 16 GB según el autor, mediante paginación de expertos desde disco.
- Opciones de despliegue: motor Limbo (C++20/CUDA, servidor compatible con OpenAI en `:8080`), con soporte de `-hf` para descarga desde Hugging Face y `--spec dflash` para decodificación especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card contiene plantillas con marcadores de posición sin valores numéricos. El autor indica que las cifras en vivo se obtienen de `/metrics` en tráfico real, no de un banco controlado, pero no las publica en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cyber-Frost-35B-NVFP4-Q8-PLE | 35B nominales (~3B activos, MoE) | Hasta 256k (2 slots) | Apache 2.0 | GGUF en Hugging Face (ITERFORM) |
| Blackfrost-AI/Cyber-Frost-35B (base) | 35B nominales (~3B activos, MoE) | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS | 35B nominales (~3B activos, MoE) | no disponible | no disponible | Referenciado en la model card como cuantizado RCO del base pre-fine-tune |
| Blackfrost-AI/Cyber-Frost-35B-DFlash2 | Modelo draft para decodificación especulativa | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan sesgos ni evaluaciones de seguridad en la información proporcionada.
- Riesgo de alucinación: no se documenta; el benchmark Inception del autor evalúa la capacidad de mantener la "conexión con la realidad" en tareas de agente, pero no se publican resultados numéricos.
- Limitaciones de contexto o idioma: el contexto máximo declarado es de 256k tokens en dos slots; los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Blackfrost-AI/Cyber-Frost-35B y el modelo draft DFlash2 no tienen licencia declarada en la información disponible, lo que debe verificarse antes de uso comercial.
- Caveats para producción: el autor advierte que todas las cifras son de una sola máquina y una sola GPU, con ejecuciones greedy; el benchmark Inception es una prueba de humo de 3 semillas y no un ranking. El banco se ejecuta sin decodificación especulativa, mientras que la instancia diaria usa dflash2. Con 8 agentes concurrentes en 8 slots (el texto de la model card se corta en ese punto), el comportamiento de concurrencia no está documentado en la información disponible.
- Dependencia de un motor propietario: la ejecución práctica requiere el motor Limbo (C++20/CUDA, Linux, CUDA 12+, GPU sm_61 o superior), lo que limita la portabilidad frente a formatos GGUF estándar ejecutables en llama.cpp u Ollama.
- Discrepancia en el recuento de parámetros: los metadatos del Hub indican 56.376.752.000 parámetros de pesos completos, mientras que la model card habla de 35B nominales; conviene verificar esta diferencia antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/ITERFORM/Cyber-Frost-35B-NVFP4-Q8-PLE
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo draft para decodificación especulativa: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Motor Limbo (repositorio): https://github.com/ITERFORM/Limbo
- Benchmark Inception (referenciado en la model card): mazemaker.online (no se proporciona URL completa en la información disponible)
