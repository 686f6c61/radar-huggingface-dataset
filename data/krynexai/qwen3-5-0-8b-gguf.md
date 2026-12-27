# KrynexAI/Qwen3.5-0.8B-GGUF

## Resumen

`KrynexAI/Qwen3.5-0.8B-GGUF` es la conversion a formato GGUF del modelo `Qwen/Qwen3.5-0.8B`, publicada por KrynexLabs (KrynexAI). El modelo original lo desarrolla Qwen e integra una arquitectura hibrida de Gated DeltaNet y Gated Attention junto con un encoder de vision dentro de una unica base vision-lenguaje. Con 752.393.024 parametros de pesos completos (etiquetado comercialmente como 0,8B), ofrece una ventana de contexto nativa de 262.144 tokens y soporte de tool calling.

Su relevancia practica esta en el despliegue local: al publicarse en 11 cuantizaciones GGUF (desde F16 hasta Q2_K), permite ejecutar un modelo multimodal con contexto muy largo en hardware de consumo o en entornos edge. El repo no aporta entrenamiento ni diseno propios: empaqueta pesos ya cuantizados del modelo base, que hereda la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con encoder de vision; capas Gated DeltaNet y Gated Attention alternadas |
| Parametros totales | 752.393.024 (etiquetado 0,8B) |
| Parametros activos | no disponible (la model card original menciona MoE disperso como caracteristica de la familia Qwen3.5, sin desglose para este tamano) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_0, Q4_K_M (recomendada), Q4_K_S, Q4_1, Q4_0, Q3_K_L, Q2_K |
| Idiomas soportados | Ingles (`en` en la metadata del repo); la model card original de la familia declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (12 archivos; tamano del repo 7,0 GB) |

## Arquitectura y entrenamiento

El backbone es un transformer causal de 24 capas con layout de 6 bloques compuestos por tres repeticiones de (Gated DeltaNet a FFN) seguidas de una de (Gated Attention a FFN). La Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 8 cabezas para Q y 2 para KV, con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. El FFN tiene dimension intermedia 3584, la dimension oculta es 1024 y el vocabulario de embedding es 248.320 (con padding), ligado a la salida del LM. El autor indica entrenamiento con MTP de multiples pasos.

La model card original describe preentrenamiento con fusion temprana de tokens multimodales y postentrenamiento. Se menciona escalado de RL en entornos con millones de agentes y distribuciones de tareas progresivamente complejas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso concreto de RLHF o DPO. Para este tamano de 0,8B se indica que el modelo opera por defecto en modo sin razonamiento explicito (no-thinking).

## Capacidades

- Generacion de texto conversacional con ventana de 262.144 tokens.
- Razonamiento y codigo: la model card de la familia situa a Qwen3.5 por delante de Qwen3 y Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual, sin cifras concretas disponibles para este repo.
- Entrada de imagen y video mediante el encoder de vision (segun la model card original y las etiquetas del repo).
- Tool calling / function calling.
- Uso en agentes y razonamiento multi-paso, con soporte de RL orientado a scaffolds de agentes.
- Capacidades multilingues: 201 idiomas y dialectos declarados en la model card de la familia; la metadata de este repo restringe el registro a ingles.
- Ajuste de parametros de muestreo recomendado por el autor: temperatura 1,0 y top-p 1,0 para texto; temperatura 0,7 y top-p 0,8 para vision.

## Casos de uso

- Prototipado local en portatil o equipo sin GPU dedicada: con Q4_K_M, el modelo ocupa del orden de 400-500 MB de pesos y puede ejecutarse en CPU con llama.cpp, permitiendo probar flujos de generacion antes de escalar a modelos mayores.
- Fine-tuning especifico de tarea: el modelo base de 752 millones de parametros permite adaptaciones LoRA sobre dominio con coste de computo bajo; el repo GGUF es la referencia principal, mientras que los pesos Transformers del base permiten el entrenamiento.
- Asistente con contexto largo para analisis de documentos: la ventana de 262.144 tokens permite indexar o cargar manuales tecnicos extensos sin fragmentacion agresiva, con la salvedad de la memoria necesaria para atender ese contexto.
- Procesamiento de imagen y video en el borde: el encoder de vision permite clasificar, describir o etiquetar material visual en el dispositivo, sin enviar contenido a la nube.
- Automatizacion de agentes sencillas: el soporte de tool calling permite que el modelo invoque funciones deterministicas (consultas a bases de datos, calculos) dentro de un orquestador, en modo sin razonamiento explicito para reducir latencia.
- Desarrollo y CI con generacion de codigo asistida: integrable via llama-server o comandos CLI para generar fragmentos de codigo o comentarios en pipelines de revision, siempre que las pruebas de calidad se ejecuten con un modelo de mayor tamano cuando la precision sea critica.
- Demostraciones y tests de regresion de infraestructura: la disponibilidad de 11 cuantizaciones permite medir degradacion de calidad y rendimiento entre F16 y Q2_K sobre un mismo modelo, util para elegir configuracion de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repo. La model card original de Qwen3.5-0.8B incluye una seccion de benchmarks de lenguaje, pero las cifras no estan presentes en los datos proporcionados; no se replican ni estiman.

## Requisitos de hardware

- Mediante cuantizacion GGUF con llama.cpp, el modelo se ejecuta en CPU, GPU o en modo mixto (`-ngl 99` para descargar todas las capas a GPU).
- VRAM estimada: no se indican cifras oficiales por archivo. Como referencia orientativa, con 752 millones de parametros los pesos cuantizados en 4 bits ocupan del orden de 0,4-0,5 GB y en F16 unos 1,5 GB; a esto hay que sumar la memoria del contexto, que crece linealmente con `-c`.
- Cabida en GPU de consumo: por tamano, es esperable que quepa en tarjetas con 4-8 GB de memoria en cuantizaciones de 4-8 bits, aunque el autor no confirma modelos concretos.
- Opciones de despliegue: llama.cpp (CLI `llama-cli` y servidor `llama-server`), y por compatibilidad declarada de tags, text-generation-inference; el modelo base admite Transformers, vLLM, SGLang y KTransformers.
- Requisito critico: la arquitectura Gated DeltaNet necesita una version reciente de llama.cpp, ya que compilaciones antiguas no soportan esos operadores.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 752.393.024 | 262.144 | Si | Apache 2.0 | Pesos originales en Transformers, vLLM, SGLang, KTransformers |
| KrynexAI/Qwen3.5-0.8B-GGUF | 752.393.024 | 262.144 | Si (encoder de vision) | Apache 2.0 | Mismo modelo en GGUF con 11 cuantizaciones |
| Qwen3-VL (modelos de la generacion previa) | no disponible | no disponible | Si | no disponible | La model card afirma que Qwen3.5 supera a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y vision |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Escala pequena: el propio autor recomienda este tamano para prototipado, fine-tuning especifico de tarea e investigacion, no como sustituto de modelos grandes en tareas de alta precision.
- Modo sin razonamiento explicito por defecto: para tareas que requieran cadenas de razonamiento largas puede ser insuficiente.
- El contexto declarado es de 262.144 tokens, pero la memoria de atencion crece con la ventana; el autor aconseja ajustar `-c` segun VRAM o RAM, por lo que el contexto real util depende del hardware.
- Dependencia de versiones recientes de llama.cpp: compilaciones sin soporte de Gated DeltaNet fallaran al cargar el modelo.
- Registro de idioma en ingles: aunque la familia declara 201 idiomas, la metadata de este repo lista solo `en`, y el rendimiento en otros idiomas no esta verificado en la informacion disponible.
- Riesgo de alucinacion: es un riesgo general de los modelos causales de este tamano y no se documenta en el repo ninguna evaluacion de fiabilidad; en produccion conviene validacion externa y, si procede, recuperacion de contexto.
- Sesgos: no se aportan estudios de sesgo en la informacion disponible; aplican las limitaciones habituales del dataset de entrenamiento no descrito.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, con atribucion y conservacion del aviso de licencia.
- El repo no es obra del desarrollador original: es una conversion de terceros (KrynexLabs/KrynexAI), por lo que la trazabilidad de calidad de las cuantizaciones depende de ese autor, no de Qwen.

## Enlaces

- [KrynexAI/Qwen3.5-0.8B-GGUF en Hugging Face](https://huggingface.co/KrynexAI/Qwen3.5-0.8B-GGUF)
- [Qwen/Qwen3.5-0.8B (modelo base)](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE)
- [Blog de Qwen3.5](https://qwen.ai/blog?id=qwen3.5)
- [Qwen Chat](https://chat.qwen.ai)
