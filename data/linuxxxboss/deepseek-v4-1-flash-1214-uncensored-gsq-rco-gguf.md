# Linuxxxboss/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF en formato de siete shards de DeepSeek-V4.1-Flash-1214, un modelo de generación de texto de la familia DeepSeek V4.1 en su variante Flash. El repositorio lo publica el usuario Linuxxxboss, pero la cuantización, la fusión del adaptador y la documentación proceden de AtomicChat (marca y repositorio asociados a AtomicBot-ai). Se trata de una build "uncensored" obtenida mediante abliteración de la dirección de rechazo (refusal-direction abliteration) y fusión de un adaptador de rango uno sobre los pesos GSQ-RCO originales.

El interés práctico es doble: por un lado, permite ejecutar localmente un modelo de la familia V4.1 Flash en llama.cpp o en Atomic Engine con cuantizaciones agresivas (de IQ1_M a Q2_K-Fast); por otro, documenta un procedimiento de fusión reproducible (82 de 122 pares de tensores, escala 2,0, FP32, 40 bloques) que elimina parcialmente los comportamientos de rechazo sin reentrenar los expertos enrutados. El tamaño del repositorio (902,1 GB) y los shards individuales (entre 222,88 GB y 303,70 GB) indican un modelo de escala muy grande, no apto para GPU de consumo.

La información pública disponible es escasa: la model card describe el proceso de cuantización y fusión, pero no incluye especificaciones del modelo base (parámetros, contexto, idiomas) ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida por la presencia de tensores `ffn_down_shexp` y "routed expert tensors" en la model card; detalles completos no disponibles |
| Parámetros totales | no disponible (el recuento de parámetros del repo está sin verificar y no debe usarse para inferir tamaño) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantización | IQ1_M, IQ2_XXS (con tabla Engram Q4_NL), IQ2_XXS-Engram-Q3_K, IQ2_XS (con tabla Engram Q4_NL), IQ2_XS-Engram-Q2_K, Q2_K-Fast |
| Idiomas soportados | no disponible (la prueba de generación menciona un prompt inicial en ruso respondido en inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base DeepSeek-V4.1-Flash-1214. Los metadatos del repositorio y el procedimiento de fusión permiten inferir una arquitectura transformer con mezcla de expertos: se mencionan 40 bloques, 40 tensores `attn_output_b`, 40 tensores `ffn_down_shexp` y "40 routed expert tensors", además de dos proyecciones `engram_kv`. El término "Engram table" en la tabla de builds sugiere un componente de memoria o tabla de embeddings adicional cuantizado de forma independiente.

El entrenamiento del modelo base no está documentado en la información disponible (ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO). Lo que sí se documenta es el post-procesado: AtomicChat fusionó un adaptador de rango uno (`DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre los pesos GSQ-RCO base con escala 2,0, aplicando 82 de los 122 pares de tensores del adaptador en los 40 bloques (40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`). La fusión se realizó en aritmética FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 son idénticos al modelo base y los shards 4 a 7 contienen las ediciones. Se incluyen checksums SHA-256 y un `merge.json` con revisiones de origen y checksums de tensores.

## Capacidades

- Generación de texto en formato conversacional (pipeline `text-generation`, etiqueta `atomic-chat`).
- Razonamiento y conocimiento general: la única prueba documentada verifica que el modelo identifica correctamente París.
- Capacidad multimodal: la model card menciona un "optional vision projector" y ejecución "with text and images", aunque no se detallan las capacidades de visión.
- Decodificación especulativa: se menciona un "DSpark draft model" opcional, no incluido en los tamaños de los shards.
- Comportamiento "uncensored": la abliteración de la dirección de rechazo reduce los rechazos del modelo base; no es una capacidad adicional sino una modificación del comportamiento.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la única evidencia es una prueba con prompt en ruso que el modelo respondió en inglés.

## Casos de uso

- Ejecución local de un modelo de la familia DeepSeek V4.1 Flash en hardware de gama alta: con los builds IQ1_M (231,47 GB) o IQ2_XXS-Engram-Q3_K (222,88 GB) se puede servir el modelo en llama.cpp o Atomic Engine en estaciones con varias GPU o con offload a CPU, como demuestra la prueba con una A100 80 GB y offload.
- Investigación sobre abliteración y direcciones de rechazo: el repositorio documenta de forma reproducible qué tensores se modifican (82 de 122 pares, 40 bloques) y con qué escala, lo que permite estudiar el efecto de la edición sobre el comportamiento del modelo.
- Evaluación de cuantizaciones extremas (IQ1_M, IQ2_XXS, IQ2_XS): los seis builds con distintos esquemas de cuantización y tablas Engram permiten comparar degradación de calidad frente a tamaño de archivo en un modelo de gran escala.
- Integración en pipelines de generación de texto con llama-server: el ejemplo oficial (`llama-server -m ... -ngl 99 --jinja -c 8192`) permite exponer el modelo como servidor compatible con la API de chat para aplicaciones internas.
- Experimentación con decodificación especulativa: el DSpark draft model opcional permite probar aceleración por draft model en entornos donde la latencia de un modelo de este tamaño es crítica.
- Uso multimodal experimental: con el vision projector opcional se pueden probar flujos de texto e imagen, aunque la model card no documenta el rendimiento en esta modalidad.
- Despliegue vía API gestionada: la model card enlaza a una API "uncensored" de AIMLAPI como alternativa al despliegue local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única comprobación de generación documentada es cualitativa: sobre el build IQ2_XXS, con Atomic Engine atomic-v0.1.66-r7 (Linux CUDA 13, Maya DS4 1.2.16) en una A100 80 GB con offload a CPU, el modelo identificó París correctamente, pero respondió en inglés a un prompt inicial en ruso y se repitió. Los otros cinco builds no tienen prueba de generación en esta revisión.

## Requisitos de hardware

- VRAM estimada: no es posible calcularla a partir de parámetros (no disponibles). Como referencia, los shards pesan entre 222,88 GB (IQ2_XXS-Engram-Q3_K) y 303,70 GB (Q2_K-Fast), por lo que la inferencia completa requiere del orden de 220-300 GB de memoria entre VRAM y RAM.
- GPU recomendadas: la única configuración documentada es una A100 80 GB con offload a CPU y librerías de compatibilidad CUDA 13. Para evitar offload harían falta configuraciones multi-GPU de 80 GB (por ejemplo, 3-4 A100/H100 80 GB) o GPUs de memoria mayor.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el tamaño mínimo de shard (222,88 GB) supera con creces los 24 GB de una RTX 4090 o los 32 GB de una RTX 5090.
- Opciones de despliegue: llama.cpp (`llama-server`, con `--jinja` y `-ngl 99` en el ejemplo) y Atomic Engine (Maya DS4 1.2.16 en la prueba). Maya DS4 en esa versión solo soporta tablas Engram IQ4_NL; para los dos builds compactos con tablas Q2_K o Q3_K hay que usar llama.cpp. vLLM, TGI y Ollama no están documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | sin benchmarks; prueba cualitativa en IQ2_XXS | MIT | GGUF en 6 builds, 7 shards cada uno |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | MIT (según base) | GGUF, versión sin abliterar y de menor descarga |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | MIT (según base) | GGUF, versión anterior de la build uncensored |

## Limitaciones y advertencias

- Sin benchmarks ni especificaciones del modelo base: no hay datos públicos de parámetros, contexto, idiomas ni calidad, lo que impide evaluar su idoneidad para producción.
- Calidad de generación dudosa en cuantizaciones extremas: la única prueba documentada (IQ2_XXS) mostró respuesta en inglés a un prompt en ruso y repeticiones; las cuantizaciones IQ1_M e IQ2_XXS son especialmente agresivas.
- La abliteración no elimina todos los rechazos ni garantiza un comportamiento seguro: modifica 82 de 122 pares de tensores del adaptador; el resto del comportamiento del modelo base permanece y puede aparecer contenido dañino o sesgado sin filtros.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el usuario asume la responsabilidad sobre el contenido generado por una build sin censura.
- No cargar el LoRA standalone sobre estos pesos: la model card advierte explícitamente de que el adaptador ya está fusionado y volver a cargarlo altera también los expertos enrutados.
- Compatibilidad de herramientas limitada: Maya DS4 1.2.16 solo soporta tablas Engram IQ4_NL; los builds con tablas Q2_K o Q3_K requieren llama.cpp.
- Tamaño prohibitivo: 222-304 GB por build, inviable en GPU de consumo y con requisitos de memoria muy altos incluso en servidores.
- Idiomas no documentados: la única evidencia sugiere comportamiento inconsistente en ruso.
- Repositorio sin descargas ni likes en el momento de la consulta y con recuento de parámetros sin verificar: la trazabilidad y el mantenimiento de esta copia concreta (Linuxxxboss) no están garantizados frente al repositorio original de AtomicChat.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Linuxxxboss/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Repositorio de referencia de AtomicChat (pesos GSQ-RCO base): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine (releases): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API uncensored de AIMLAPI: https://aimlapi.com/uncensored-ai-api
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
