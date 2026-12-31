# koolara/google_gemma-4-26B-A4B-it-Hybrid-Global5-GGUF

## Resumen

`koolara/google_gemma-4-26B-A4B-it-Hybrid-Global5-GGUF` es una cuantizacion hibrida en formato GGUF del modelo multimodal `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por el usuario independiente koolara. Aplica el metodo Hybrid-Global5 ideado por Sunny (repositorio `Sunny6938/boulesis-gemma4-moe-hybrid`) para combinar, sin re-cuantizar, dos GGUF del mismo modelo base: un `Q6_K` de bartowski como fuente de alta precision y un `IQ4_XS` del mismo autor como fuente de baja precision.

El resultado es un archivo de 14,92 GiB (16.023.076.480 bytes) que mantiene en 6 y 8 bits la atencion, el embedding ligado, la FFN compartida, los routers, las normas y los expertos enrutados de las 5 capas globales (blk.5, 11, 17, 23 y 29), y solo baja a 4 bits los expertos enrutados de las 25 capas de ventana deslizante. El modelo base es un Mixture-of-Experts con 25.233.142.046 parametros totales y 4B activos (de ahi el sufijo A4B), con soporte nativo de hasta 256K de contexto, aunque esta cuantizacion se ha probado a 64K con KV en f16.

Su relevancia practica es la eficiencia: frente a los 21,29 GiB del `Q6_K` completo y los 13,23 GiB del `IQ4_XS` puro, ofrece 14,92 GiB con calidad preservada en las capas criticas, lo que permite cargarlo junto con una cache `--moe-cache-mib` en GPU de portatil de 8 GB VRAM. El autor reporta unos 59-60 tok/s de decodificacion en generaciones de 512 tokens a 64K de contexto sobre una RTX 3070 Laptop de 8 GB. Es una publicacion no oficial, creada el 28 de diciembre de 2026, con 845 descargas y 2 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion hibrida: 25 capas de ventana deslizante y 5 capas globales de atencion completa; modelo base Gemma 4 26B-A4B-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | A4B (aproximadamente 4 mil millones activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 256K nativo en el modelo base; 64K probado en esta cuantizacion con KV en f16 |
| Tipos de cuantizacion | Mezcla Q6_K / Q8_0 / IQ4_XS / IQ4_NL / F32: 658 tensores; Q6_K 82, Q8_0 134, F32 392; expertos enrutados de capas deslizantes en IQ4_XS (25) e IQ4_NL (25) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF v3, alineacion 32, 658 tensores, un unico archivo de 14,92 GiB (16.023.076.480 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 26B-A4B-it de Google DeepMind: un transformer MoE con 30 bloques de atencion, de los cuales 25 son capas de ventana deslizante (ventana de 1.024 tokens) y 5 son capas globales de atencion completa con `V=K` ligado. Incluye embedding de salida ligado (`token_embd`), FFN compartida, routers por capa, normas y escalas F32. En la cuantizacion hibrida, las 5 capas globales conservan sus expertos enrutados en alta precision (`ffn_gate_up_exps` en Q6_K y `ffn_down_exps` en Q8_0), mientras que los expertos enrutados de las 25 capas deslizantes se toman del archivo `IQ4_XS` (con `ffn_down_exps` en IQ4_NL). Los pesos de atencion estan mezclados Q8_0 (99 tensores) y Q6_K (16); la FFN compartida, Q6_K (60) y Q8_0 (30).

No hay reentrenamiento ni re-cuantizacion: cada bloque de tensor se copia literalmente de los dos GGUFs fuente de bartowski, con verificacion de SHA-256 en los primeros y ultimos 64 KiB de cada cabeza y cola de tensor durante la compilacion. El proceso no recalcula escalas ni aplica una segunda pasada de cuantizacion, de modo que la degradacion de calidad respecto al `Q6_K` original se limita a los expertos enrutados de las capas de ventana deslizante. Los metadatos (tokenizador, plantilla de chat) se copian literalmente del `Q6_K` fuente. La model card no proporciona datos sobre el corpus de entrenamiento del modelo base, volumen de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo instruct (sufijo `-it`), con soporte de modo razonamiento segun los tags de la model card (`reasoning`).
- Capacidades multimodales de entrada: pipeline `image-text-to-text`; procesa texto, imagen y video siempre que se adjunte el proyector `mmproj` Q8_0 original de Gemma 4 26B-A4B en CPU (`--mmproj ... --no-mmproj-offload`).
- Razonamiento de multiples pasos y uso en agentes, heredado del modelo base Gemma 4 instruct.
- Atencion de largo alcance gracias a las 5 capas globales de atencion completa que cubren mas alla de la ventana deslizante de 1.024 tokens; contexto probado de 64K con KV f16.
- Ejecucion en `llama.cpp` y entornos compatibles con GGUF, con cache de expertos configurable (`--moe-cache-mib`).
- Cache KV en f16 recomendada (`--cache-type-k f16 --cache-type-v f16`); el autor advierte que cuantizar el KV a q8_0 elimina la mayor parte de la ganancia de calidad del nivel 6-bit.
- Multilingue: el modelo base Gemma 4 suele ser multilingue, pero los idiomas no estan declarados en esta ficha ni en la model card, por lo que no se puede confirmar.

## Casos de uso

- Asistente conversacional multimodal en una laptop: con 14,92 GiB y KV f16, el modelo cabe en una GPU de 8 GB VRAM usando `--moe-cache-mib` para cachear expertos, lo que permite un asistente local que acepta texto e imagen sin depender de la nube. El autor reporta 59-60 tok/s a 64K, suficiente para interaccion en tiempo real.
- Analisis de documentos largos: con 64K de contexto probado (256K nativo en el base), se pueden procesar contratos, informes o articulos extensos manteniendo atencion global con alta precision, algo que el metodo Hybrid-Global5 preserva al no cuantizar las 5 capas globales.
- Procesamiento de imagen y video con `mmproj` Q8_0: al cargar el proyector multimodal en CPU y el modelo en GPU, se pueden construir pipelines de descripcion de imagenes, resumen de video o extraccion de informacion visual en entornos con recursos limitados.
- Desarrollo y pruebas en estaciones de trabajo economicas: al ser un GGUF de llama.cpp, se integra directamente en herramientas como Ollama o servidores JSON del propio llama.cpp, util para prototipar agentes y tareas de tool calling sin GPU de centro de datos.
- Razonamiento de multiples pasos en local: el tag `reasoning` y el modelo base `-it` permiten ejecutar cadenas de razonamiento y planeacion de agentes en maquinas con RTX 3070/4060 de 8 GB, con la latencia medida de 59-60 tok/s a 64K.
- Evaluacion de cuantizaciones híbridas en investigacion: al ser una publicacion reproducible y verificable por hash (SHA-256 documentado), sirve como referencia para comparar calidad y velocidad de esquemas de mezcla Q6/Q8/IQ4 frente a `Q6_K` completo e `IQ4_XS` puro.
- Servidores de bajo coste en edge o portatiles: la combinacion de licencia Apache-2.0 y tamano contenido (16 GB de repositorio) facilita el despliegue en entornos sin banco de GPUs, siempre que el uso comercial respete las restricciones de la licencia Gemma 4 enlazada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Si se han reportado metricas de rendimiento operativo: 59-60 tokens por segundo de decodificacion en generaciones de 512 tokens a 64K de contexto sobre una RTX 3070 Laptop de 8 GB VRAM. La model card tambien documenta el resultado de la compilacion hibrida: 14,92 GiB (16.023.076.480 bytes), 658 tensores, frente a 21,29 GiB del `Q6_K` fuente y 13,23 GiB del `IQ4_XS` fuente.

## Requisitos de hardware

- VRAM estimada: 14,92 GiB de pesos; en GPU de 8 GB encajan los pesos que queden tras el `--moe-cache-mib` mas la cache de expertos, ya que el autor confirma que el modelo "plus a useful `--moe-cache-mib` cache" cabe en 8 GB VRAM con offload de expertos a RAM. No se especifica el reparto exacto por capas.
- GPU recomendadas: RTX 3070 Laptop de 8 GB (medicion del autor); cualquier GPU con 16-24 GB (RTX 4090, RTX 3090, A100, H100) puede cargar los pesos completos sin offload. En consumer GPU es viable a partir de 8 GB VRAM con cache de expertos.
- Cache KV: se recomienda f16 a 64K (`--cache-type-k f16 --cache-type-v f16`); el autor desaconseja q8_0 a 64K porque elimina la mayor parte de la ganancia de calidad. No se da consumo exacto de VRAM por el KV.
- Despliegue: `llama.cpp` (formato GGUF v3, alineacion 32); compatible con servidores tipo llama.cpp/Ollama; no se mencionan soporte de vLLM ni TGI, que no consumen GGUF de forma nativa.
- Modo multimodal: el `mmproj` Q8_0 se ejecuta en CPU con `--no-mmproj-offload`; no esta incluido en este repositorio y debe obtenerse del proyecto Gemma 4 26B-A4B.
- Latencia y throughput: ~59-60 tok/s en decodificacion de 512 tokens a 64K de contexto sobre RTX 3070 Laptop 8 GB segun el autor; latencia de prefill no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koolara/google_gemma-4-26B-A4B-it-Hybrid-Global5-GGUF | 25.233.142.046 totales, ~4B activos | 64K probado (256K nativo en base) | 59-60 tok/s decodificacion (RTX 3070 Laptop 8 GB) | Apache-2.0 (con licencia Gemma 4 enlazada) | GGUF 14,92 GiB en Hugging Face; 845 descargas |
| bartowski/google_gemma-4-26B-A4B-it-GGUF (Q6_K) | 25.233.142.046 | 64K+ | No disponible | Apache-2.0 | 21,29 GiB; fuente de alta precision |
| bartowski/google_gemma-4-26B-A4B-it-GGUF (IQ4_XS) | 25.233.142.046 | 64K+ | No disponible | Apache-2.0 | 13,23 GiB; fuente de baja precision |
| Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF | 25.233.142.046 | No disponible | No disponible | No disponible en la informacion | Referencia hibrida de Sunny sobre el metodo Hybrid-Global5 |

Los tres primeros comparten los mismos pesos base y licencia, por lo que la diferencia esta en la mezcla de precision y el consumo de memoria: Hybrid-Global5 queda entre el `Q6_K` (mayor calidad y 21,29 GiB) y el `IQ4_XS` puro (13,23 GiB y menor calidad) con un tamano intermedio de 14,92 GiB.

## Limitaciones y advertencias

- Es una cuantizacion no oficial, creada por un usuario independiente (koolara) sobre el metodo Hybrid-Global5 de Sunny. No cuenta con aval de Google DeepMind ni de Sunny; los desarrolladores deben asumir el riesgo de model cards de terceros.
- La licencia declarada es Apache-2.0 con enlace a la licencia de Gemma 4 de Google. Conviene revisar las restricciones de la licencia Gemma 4 antes de uso comercial en produccion, ya que la ficha enlaza a `ai.google.dev/gemma/docs/gemma_4_license`.
- El `mmproj` necesario para las capacidades de vision y video no esta incluido en el repositorio; sin el, el modelo solo sirve como pipeline de texto.
- La cuantizacion a 4 bits de los expertos enrutados de las 25 capas deslizantes puede afectar tareas que dependan de conocimiento almacenado en esos expertos; los autores no han publicado benchmarks de calidad comparativos, solo metricas de velocidad.
- El autor advierte que el KV cache cuantizado a q8_0 destruye la ganancia de calidad del 6-bit; en 64K con f16 KV aumenta el consumo de memoria respecto a esquemas cuantizados y puede ser limitante en GPU de 8 GB.
- La ventana nativa de 256K no se ha probado en esta cuantizacion; los resultados de contexto solo estan verificados a 64K.
- Los idiomas soportados no estan declarados en la model card; no se puede garantizar cobertura multilingue especifica.
- No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta mezcla; cualquier comparacion con otras cuantizaciones se basa en el modelo base, no en mediciones de esta publicacion.
- Riesgo de alucinacion inherente al modelo base y a la generacion de texto de modelos MoE de este tipo; no hay datos de mitigacion especificos para esta cuantizacion.

## Enlaces

- Repositorio principal: https://huggingface.co/koolara/google_gemma-4-26B-A4B-it-Hybrid-Global5-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fuente `Q6_K` de bartowski: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF/blob/main/google_gemma-4-26B-A4B-it-Q6_K.gguf
- Fuente `IQ4_XS` de bartowski: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF/blob/main/google_gemma-4-26B-A4B-it-IQ4_XS.gguf
- Repositorio del metodo Hybrid-Global5 (Sunny): https://github.com/Sunny6938/boulesis-gemma4-moe-hybrid
- Perfil de Sunny en Hugging Face: https://huggingface.co/Sunny6938
- Hybrids de referencia de Sunny: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF
- Familia Gemma 4 (Google DeepMind): https://deepmind.google/models/gemma/
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Cuantizaciones GGUF de bartowski: https://huggingface.co/bartowski/google_gemma-4-26B-A4B-it-GGUF
- Articulo original del metodo Hybrid-Global5: https://huggingface.co/Sunny6938/Boulesis-v2.1-26B-A4B-Hybrid-GGUF (referenciado en la model card como fuente de la tecnica; no se cita paper independiente)
- Documentacion de llama.cpp (consumidor de GGUF y de la opcion `--moe-cache-mib`): no disponible en la informacion proporcionada; consultar la documentacion oficial del proyecto.
