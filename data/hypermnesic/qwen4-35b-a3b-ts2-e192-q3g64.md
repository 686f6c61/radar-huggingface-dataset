# hypermnesic/Qwen4-35B-A3B-TS2-E192-Q3G64

## Resumen

Qwen4-35B-A3B-TS2-E192-Q3G64 es un artefacto experimental derivado de Qwen/Qwen4-35B-A3B que aplica dos transformaciones conjuntas: compactación de expertos enrutados (de 256 a 192 por capa, un 25 % menos) y cuantización asimétrica de grupo a 3 bits con group_size = 64. El resultado pasa de los 113,65 GB del BF16 original a 23,54 GB, lo que equivale a una reducción de 4,83x y permite plantear inferencia local de un MoE multimodal de gran tamaño en hardware de consumo.

Lo desarrolla el usuario hypermnesic bajo licencia Apache 2.0 y se distribuye con pesos safetensors y código compatible con transformers. Su interés práctico no es el rendimiento interactivo (el sondeo de referencia ronda los 2 tok/s de prefill y 0,05 tok/s de decode en una RTX 5080), sino validar el ahorro de almacenamiento, la exactitud de reconstrucción de los pesos y la viabilidad de colocar los expertos en GPU y las tablas N-gram PLE en RAM de CPU.

Es, por tanto, un prototipo de investigación orientado a demostrar una ruta de compactación y cuantización sobre la arquitectura qwen4_moe, no un modelo listo para producción: falta medir calidad (NLL/KL frente al original) y falta un kernel nativo fusionado (CUDA/Triton o llama.cpp) que haga viable la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas de atención lineal y tablas N-gram PLE; torre de visión en el modelo base |
| Parametros totales | 20.600.914.899 (según metadatos del Hub); el modelo base es de 35B totales con 3B activos |
| Parametros activos | 3B (heredados de Qwen/Qwen4-35B-A3B); expertos enrutados reducidos de 256 a 192 por capa |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización asimétrica de grupo a 3 bits (Q3G64), group_size = 64, escala y zero-point en bfloat16; packing de 8 valores en 3 bytes |
| Idiomas soportados | fr, en |
| Licencia | Apache 2.0 (pesos modificados sobre Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (transformers), repo de 23,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de tipo qwen4_moe con 30 capas de atención lineal, expertos compartidos y expertos enrutados, además de tablas N-gram PLE y una torre de visión procedente del modelo base. Sobre esa base no hay entrenamiento adicional documentado: el proceso es una derivación mecánica de pesos en dos pasos.

Primero, compactación de expertos TS2-E192: se eliminan los expertos enrutados de menor relevancia según un ranking por norma de pesos (gate_norm * gate_up_norm * down_norm), reduciendo de 256 a 192 expertos por capa y conservando moe_intermediate_size = 512 (2 x 256) y los expertos compartidos intactos, lo que deja el modelo en 97,13 GB en BF16. Segundo, cuantización Q3G64: empaquetado asimétrico de 3 bits con escala y zero-point por grupo en bfloat16 y group_size = 64, con verificación de ida y vuelta exacta (ROUNDTRIP_MAX_ERR = 0) y un RMSE medio de reconstrucción de expertos de 0,005483.

El desglose de almacenamiento del repo es: 10,83 GB de expertos enrutados y compartidos, 2,04 GB de embeddings y LM head, 0,80 GB de atención y normas, 8,97 GB de tablas N-gram PLE y 0,89 GB de torre de visión. En el sondeo en modo solo texto, expertos, embeddings y atención se colocan en GPU, las tablas PLE en RAM de CPU y la torre de visión no se carga. No se documenta uso de RLHF o DPO en este artefacto.

## Capacidades

- Generación de texto en modo texto (pipeline text-generation).
- Razonamiento y código heredados de Qwen/Qwen4-35B-A3B, aunque sin métricas de calidad medidas en esta versión.
- Capacidad multimodal image-text-to-text declarada en los tags del Hub, con torre de visión de 0,89 GB incluida en el repo.
- Soporte multilingüe limitado a837 francés e inglés según los metadatos de idioma.
- Ejecución con MoE disperso: solo una fracción de expertos (192 por capa tras compactar) se activa por token.
- Inferencia local con fallback en PyTorch puro; no requiere flash-linear-attention ni causal-conv1d, aunque sin ellos el rendimiento es muy bajo.
- Compatibilidad con endpoints (endpoints_compatible) y con la librería transformers.

Nota: el README no documenta soporte de tool calling, function calling, modo agente ni thinking mode para esta versión; no hay datos disponibles al respecto.

## Casos de uso

- Investigación sobre cuantización extrema: usar el artefacto como banco de pruebas para comparar la reconstrucción Q3G64 frente a otras cuantizaciones (4 bits, 2 bits) midiendo RMSE de expertos y posteriormente NLL/KL.
- Experimentos de poda de expertos MoE: evaluar la curva calidad/tamaño al pasar de 256 a 192 expertos por capa con ranking por norma de pesos, como referencia metodológica para otros MoE.
- Prototipado de despliegue híbrido GPU/CPU: replicar la colocación del sondeo (expertos, embeddings y atención en GPU; tablas PLE de 8,97 GB en RAM de CPU) para estudiar estrategias de offload de estado y tablas.
- Desarrollo de kernels fusionados: usar el repo como caso de prueba para implementar kernels CUDA/Triton o soporte en llama.cpp que sustituyan el bucle Python de expertos y las 30 capas de atención lineal.
- Validación de formatos de pesos compactos: comprobar la exactitud del empaquetado de 3 bits (8 valores en 3 bytes) y del esquema de escala/zero-point por grupo en pipelines propios de conversión de safetensors.
- Evaluación académica de MoE multilingües fr/en en hardware de consumo: medir latencia, consumo de VRAM y calidad con un modelo de menos de 24 GB frente a alternativas densas de tamaño similar.
- Demostración de inferencia multimodal en local: cargar la torre de visión (0,89 GB) sólo cuando el caso de uso lo requiera, manteniendo el modo texto como configuración por defecto de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que las métricas de calidad (NLL/KL frente a Qwen/Qwen4-35B-A3B sin podar) aún no se han medido.

Sí hay un sondeo de rendimiento de referencia en RTX 5080 (16 GB de VRAM), con transformers 5.27.1, prompt de 256 tokens, 16 tokens generados, do_sample=False, ple_embedding en CPU, fallback en PyTorch puro y bucle de expertos sin fusionar:

| Métrica | Valor |
|---|---:|
| Prefill (tok/s) | 2,01 |
| Decode (tok/s) | 0,05 |
| VRAM pico (GiB) | 17,29 |

El propio autor advierte que este sondeo valida la huella de almacenamiento y la exactitud de reconstrucción, no la velocidad de inferencia interactiva: los 17,29 GiB superan ligeramente los 16 GB físicos de VRAM y el fallback en PyTorch domina el tiempo de ejecución en las 30 capas de atención lineal.

## Requisitos de hardware

- VRAM estimada para inferencia: el sondeo de referencia en modo texto consume 17,29 GiB de pico; con los grupos de tensores en GPU (expertos 10,83 GB + embeddings/LM head 2,04 GB + atención 0,80 GB) más buffers de activación, el mínimo realista es de 16-18 GB, y las tablas PLE (8,97 GB) van a RAM de CPU.
- GPU recomendadas: RTX 5080 (16 GB) o superiores para pruebas; RTX 4090/5090, A100 y H100 para margen de VRAM y para ejecutar kernels fusionados aún no disponibles.
- ¿Cabe en consumer GPU?: sí en GPUs de 24 GB (RTX 3090/4090) si se mantienen expertos, embeddings y atención en GPU y las tablas PLE en RAM; en 16 GB va muy justo, con spillover verificado (17,29 GiB de pico).
- Opciones de despliegue: transformers con safetensors (único soportado de forma documentada); llama.cpp, vLLM, Ollama y TGI no están soportados ni verificados según la información disponible, y el autor señala llama.cpp como vía deseable mediante un kernel nativo.
- Latencia y throughput estimados: prefill 2,01 tok/s y decode 0,05 tok/s en el sondeo mencionado; no son cifras utilizables en producción sin kernels fusionados.
- Requisito adicional: flash-linear-attention y causal-conv1d no se usaron en el sondeo; su incorporación se plantea como vía de mejora del rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-TS2-E192-Q3G64 | 20,6B en disco (35B/3B activos en base) | No disponible | Apache 2.0 | Hugging Face (hypermnesic) | 23,54 GB, 3 bits grupo 64, fr/en, experimental |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face (Qwen) | 113,65 GB en BF16; referencia de calidad aún no medida para el derivado |
| Alternativas de 3 bits de MoE de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No hay datos en la información disponible |

La comparación cuantitativa con alternativas de destino similar no está disponible en la información proporcionada; el único punto de contraste documentado es el propio modelo base en BF16, con la salvedad de que las métricas de degradación de calidad no se han publicado.

## Limitaciones y advertencias

- Artefacto experimental: etiquetado como experimental, compact y local-first, sin métricas de calidad frente al modelo base (NLL/KL pendientes).
- Rendimiento inutilizable para uso interactivo: 0,05 tok/s en decode y 2,01 tok/s de prefill con el fallback en PyTorch; requiere un kernel nativo fusionado para ser práctico.
- Consumo de VRAM por encima de 16 GB en el sondeo de referencia (17,29 GiB de pico), con la torre de visión descargada; añadir visión exige 0,89 GB adicionales.
- Tablas N-gram PLE de 8,97 GB obligan a usar RAM de CPU, lo que introduce dependencia de la memoria del sistema y de la arquitectura de offload.
- Riesgo de alucinación: no evaluado en este artefacto; no hay datos de seguridad ni de filtrado de contenido.
- Idiomas limitados a francés e inglés según los metadatos; no hay evaluación en castellano ni en otros idiomas.
- Licencia Apache 2.0 sobre pesos modificados, lo que permite uso comercial, pero al ser un artefacto sin evaluación de calidad no se recomienda en producción sin validación previa.
- Longitud de contexto no disponible en la información proporcionada; no se puede asumir la del modelo base sin verificarla.
- Sin comunidad: 0 descargas y 0 likes en el Hub en la fecha de creación, lo que implica ausencia de soporte y de casos validados.

## Enlaces

- Hugging Face: https://huggingface.co/hypermnesic/Qwen4-35B-A3B-TS2-E192-Q3G64
- Sitio del autor: https://hypermnesic.ai
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
