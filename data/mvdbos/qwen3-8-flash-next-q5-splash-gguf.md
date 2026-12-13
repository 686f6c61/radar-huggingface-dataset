# mvdbos/Qwen3.8-Flash-Next-Q5-Splash-GGUF

## Resumen

Qwen3.8-Flash-Next-Q5-Splash-GGUF es una cuantización GGUF de precisión mixta del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario mvdbos. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de arquitectura MoE (mezcla de expertos) con aproximadamente 179.551 millones de parámetros totales, orientado a tareas de imagen-texto-a-texto, conversación y razonamiento. Esta versión concreta está optimizada para ejecutarse en Apple Silicon mediante el runtime Splash, aunque también es cargable en llama.cpp 1.1.1 o posterior.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantización poco habitual: en lugar de aplicar una receta uniforme, combina expertos enrutados en Q5_K/Q5_1 con atención, expertos compartidos y cabeza de salida en Q8_0, y mantiene la tabla n-gram por capa en BF16 sin pérdida. El resultado, según el autor, es un modelo que cabe en un Mac de 128 GB con contexto completo de 256K y que supera en calidad (menor divergencia KL) a las cuantizaciones dinámicas equivalentes de Unsloth, usando además unos 10 GiB menos de memoria.

El modelo se distribuye bajo licencia qwen-community-1.0 y su repo ocupa 248,5 GB. Está pensado para desarrolladores que quieran desplegar un modelo de gran tamaño en hardware de consumo de gama alta (Apple Silicon) sin renunciar a contexto largo ni a capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) transformer, con atención, GDN, expertos compartidos, indexador QSA y tabla n-gram por capa |
| Parametros totales | 179.551.050.368 (~179,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (según model card) |
| Tipos de cuantizacion | GGUF mixta: Q5_K/Q6_K (expertos gate/up), Q5_1/Q8_0 (expertos down), Q8_0 (atención, GDN, expertos compartidos, cabeza), F32 (indexador QSA, matrices de hiperconexión), F16 (hiperconexión up/down), BF16 (tabla n-gram, embeddings), Q4_K/MXFP4 (bloque MTP) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (repo con safetensors y gguf) |
| Tamano del repo | 248,5 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next (revisión de4b8e4d) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura de mezcla de expertos (MoE) con 179.551 millones de parámetros totales. La model card de esta cuantización menciona componentes específicos: expertos enrutados distribuidos en 48 capas, expertos compartidos, mecanismos de atención junto con GDN (probablemente una variante de atención lineal o gated delta network), un indexador QSA (Q/K projections en 12 capas), matrices de hiperconexión de inyección y up/down, y una tabla n-gram por capa (`per_layer_token_embd`, de 320M × 160) que se mantiene en BF16 sin cuantizar. También incluye un bloque MTP (multi-token prediction) en `blk.48`, que esta cuantización conserva pero que Splash no utiliza.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card proporcionada se centra en el proceso de cuantización. La innovación técnica destacable de esta versión es la estrategia de cuantización mixta: los expertos enrutados gate/up usan los mismos tipos que UD-Q5_K_XL de Unsloth, los down usan los de UD-Q4_K_XL, y la tabla n-gram se mantiene en BF16 (frente a IQ4_NL y Q8_0 de las cuantizaciones de Unsloth), lo que la hace sin pérdida. El autor verificó los tensores de expertos decodificándolos y comparándolos con los pesos BF16 oficiales (3 expertos por tensor, más uno por tensor tras la compilación).

## Capacidades

- Generación de texto conversacional multi-turno, según el tag "conversational".
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades de visión.
- Razonamiento y respuesta a partir de entradas multimodales.
- Soporte de contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la model card menciona textos de evaluación de tipo "agent code" y "agent", lo que sugiere uso en escenarios de agente.
- Modo de pensamiento (thinking mode): no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede gestionar conversaciones multi-turno que combinen texto e imágenes, aprovechando su pipeline image-text-to-text y su ventana de 256K tokens para mantener contexto extenso sin truncar.
- Análisis de documentos largos con imágenes: gracias al contexto de 256K, se puede introducir un informe extenso con figuras y hacer preguntas sobre su contenido, algo útil en entornos de investigación o auditoría documental.
- Desarrollo asistido por IA en Apple Silicon: al ejecutarse en Splash o llama.cpp sobre un Mac de 128 GB, permite disponer de un modelo de ~180B parámetros para generación de código y explicaciones técnicas sin depender de la nube.
- Procesamiento de imágenes en flujos de accesibilidad: describir imágenes, extraer texto de capturas o interpretar diagramas para usuarios con discapacidad visual, con la ventaja de que los datos no salen del dispositivo.
- Evaluación de calidad de cuantizaciones: este repo sirve como referencia para investigadores que comparan estrategias de cuantización mixta frente a las dinámicas de Unsloth, usando las métricas KL y top-1 publicadas.
- Prototipado de agentes con contexto largo: la mención de textos de tipo "agent code" en la evaluación sugiere su uso en pipelines donde el modelo debe razonar sobre código y estado de herramientas a lo largo de muchas interacciones.
- Despliegue en estaciones de trabajo con memoria unificada: al necesitar ~87 GiB de pesos residentes y transmitir la tabla n-gram desde SSD, encaja en Mac Studio o MacBook Pro de 128 GB para inferencia local de un modelo grande.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización (divergencia KL y acuerdo top-1) frente a los pesos BF16 de referencia, comparando con las cuantizaciones dinámicas de Unsloth. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica | UD-Q4_K_XL | Este modelo | UD-Q5_K_XL |
|---|---:|---:|---:|
| KL media vs BF16 (24 textos, 37.236 posiciones) | 0,0869 | 0,0638 | 0,0751 |
| KL media relativa a este modelo (IC 95%) | +36% (+11% a +62%) | — | +18% (+3% a +32%) |
| KL 99% / 99,9% | 1,48 / 5,50 | 0,89 / 5,31 | 1,16 / 4,94 |
| Acuerdo top-1 con BF16 | 92,50% | 93,69% | 93,62% |
| Top-1 relativo a este modelo (IC 95%) | −1,2 pt (−1,7 a −0,8) | — | −0,1 pt (−0,4 a +0,2) |
| Textos con menor KL que este modelo | 4 de 24 | — | 13 de 24 |

El autor indica que frente a UD-Q5_K_XL el resultado es cercano y mixto: este modelo tiene un 15% menos de KL media, pero UD-Q5_K_XL gana en 13 de 24 textos (incluidos los cuatro de prosa, SQL y Python), mientras que este modelo gana en 11 (Rust, código de agente, texto estructurado, código de 4K, el pasaje largo de Splash y seis de los diez de WikiText-2). Frente a UD-Q4_K_XL la mejora es clara: 27% menos de KL media, 1,2 puntos más de top-1 y menor KL en 20 de 24 textos.

## Requisitos de hardware

- VRAM/memoria estimada: unos 87 GiB de pesos residentes, con la tabla n-gram transmitida desde SSD. El autor indica que cabe en un Mac de 128 GB con contexto completo de 256K.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB (Mac Studio, MacBook Pro de gama alta). No se especifican GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: no en tarjetas convencionales de 24 GB; requiere memoria unificada de 128 GB o configuraciones multi-GPU con suficiente VRAM agregada.
- Opciones de despliegue: Splash (runtime principal, versión 1.7.3 mencionada) y llama.cpp 1.1.1 o posterior. No se mencionan vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El autor afirma que las cifras de velocidad provienen de Splash, pero no se incluyen valores concretos en el extracto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Calidad de cuantización (KL media) |
|---|---|---|---|---|---|
| Este modelo (Q5-Splash) | ~179,6 B | 256K | GGUF mixta | qwen-community-1.0 | 0,0638 |
| Unsloth UD-Q5_K_XL | no disponible | no disponible | GGUF dinámica | no disponible | 0,0751 |
| Unsloth UD-Q4_K_XL | no disponible | no disponible | GGUF dinámica | no disponible | 0,0869 |

La comparativa se limita a las cuantizaciones del mismo modelo base, ya que no se han proporcionado datos de modelos alternativos de otros desarrolladores. Las tres variantes comparten el mismo modelo base Qwen3.8-Flash-Next; la diferencia está en la receta de cuantización y en el tamaño resultante. Este modelo ocupa unos 10 GiB menos que UD-Q5_K_XL según el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un modelo base de gran escala, es probable que herede sesgos de sus datos de entrenamiento, pero no se documentan.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en contextos largos.
- Limitaciones de contexto o idioma: el contexto máximo es de 256K, pero los idiomas soportados no están documentados. La model card no detalla el comportamiento multilingüe.
- Restricciones de licencia: la licencia qwen-community-1.0 puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE del repo antes de desplegar en producción.
- Caveat de producción: el modelo está optimizado para Splash en Apple Silicon; aunque es cargable en llama.cpp, el rendimiento y la calidad pueden variar según el runtime. La tabla n-gram se transmite desde SSD, lo que introduce dependencia del almacenamiento y puede afectar la latencia.
- El bloque MTP (`blk.48`) se conserva pero no lo usa Splash; otros runtimes podrían comportarse de forma distinta.
- Existe una variante "uncensored" del mismo autor, lo que sugiere que esta versión mantiene los filtros del modelo base; no se detallan sus políticas de seguridad.
- La model card advierte de que las cifras de KL de Unsloth no son comparables con las de este repo porque se midieron con herramientas y textos distintos.

## Enlaces

- Repo Hugging Face: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-Splash-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime Splash: https://github.com/incoai/splash
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Donante de la cuantización: https://huggingface.co/Vardaan97/Qwen3.8-Flash-Next-Splash-GGUF
- Logits de referencia BF16 (jyohukuchan): https://huggingface.co/datasets/jyohukuchan/qwen38-flash-next-bf16-logits
- Logits de referencia (nitinpanj): https://huggingface.co/nitinpanj/Qwen3.8-Flash-Next-reference-logits
- Variante uncensored: https://huggingface.co/mvdbos/Qwen3.8-Flash-Next-Q5-Uncensored-GGUF
