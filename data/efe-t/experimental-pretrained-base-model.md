# efe-T/experimental-Pretrained-base-model

## Resumen

HGpt es un modelo de lenguaje causal experimental entrenado únicamente sobre textos en inglés por el desarrollador independiente efe-T. Se publica bajo el identificador `efe-T/experimental-Pretrained-base-model` y se distribuye con licencia Apache 2.0. Su interés técnico reside en la arquitectura híbrida: combina atención de ventana deslizante (sliding-window attention) con una memoria basada en gated delta-rule, un mecanismo de estado recurrente lineal que busca reducir el coste de atención en contextos largos.

El repositorio ocupa 19,6 GB en safetensors, lo que sitúa el modelo, a grandes rasgos, en el rango de los modelos de decenas de miles de millones de parámetros en precisión completa, aunque el autor no declara el número exacto de parámetros ni la longitud de contexto en la model card. No es un modelo instruct ni ajustado por preferencias: es un modelo base preentrenado, pensado para experimentación e investigación sobre arquitecturas híbridas más que para uso directo en producción.

La relevancia actual del modelo es acotada pero clara: los tags `hybrid-architecture`, `sliding-window-attention`, `gated-delta-rule` y `long-context` lo alinean con la línea de investigación de modelos que sustituyen parte de la atención cuadrática por mecanismos de memoria lineal para abaratar la inferencia en secuencias largas. Al tener cero descargas y solo dos likes, debe tratarse como un artefacto de investigación sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: atención de ventana deslizante + memoria gated delta-rule |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible (el tag `long-context` sugiere contexto extendido, sin cifra publicada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` en PyTorch) |

## Arquitectura y entrenamiento

La model card describe una arquitectura híbrida que une atención de ventana deslizante con una memoria de tipo gated delta-rule. La atención de ventana deslizante limita el coste por token a una vecindad fija, mientras que el mecanismo gated delta-rule actúa como estado recurrente comprimido que transporta información entre ventanas, de forma análoga a las propuestas de atención lineal con compuertas. El modelo requiere `custom_code` y `trust_remote_code=True` para cargarse, lo que implica que la implementación de las capas híbridas no está en el núcleo de Transformers.

No se publican datos sobre el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de RLHF, DPO o ajuste instruct. El autor solo indica que se entrenó sobre textos en inglés. Tampoco se detalla la innovación de decodificación ni si se aplicó decodificación especulativa. Toda la información de entrenamiento más allá de "preentrenado en inglés" debe considerarse no disponible.

## Capacidades

- Generación de texto causal en inglés (modelo base, sin ajuste instruct).
- Procesamiento de contexto largo gracias al diseño híbrido de atención deslizante y memoria recurrente.
- Continuación de texto y modelado de lenguaje puro; no se documenta un modo de razonamiento explícito.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés según la model card.
- No se declaran capacidades de visión, audio ni thinking mode.

## Casos de uso

- Investigación sobre arquitecturas híbridas: sirve como base para reproducir y comparar el comportamiento de atención de ventana deslizante combinada con gated delta-rule frente a transformers densos en tareas de modelado de lenguaje.
- Experimentos de contexto largo: el diseño híbrido permite estudiar la degradación de perplejidad al aumentar la longitud de secuencia sin el coste cuadrático de la atención completa.
- Fine-tuning supervisado para tareas concretas en inglés: al ser un modelo base con licencia Apache 2.0, puede ajustarse para clasificación, extracción o generación de dominio específico.
- Evaluación de eficiencia de memoria: útil para medir el ahorro de VRAM y el throughput de un mecanismo recurrente frente a atención completa en GPUs de gama alta.
- Generación de texto de dominio general en inglés: continuación de documentos y borradores, siempre con revisión humana por tratarse de un modelo base sin alineación.
- Reproducción académica: punto de partida para ablaciones sobre el tamaño de ventana y el estado recurrente en un pipeline propio con `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con un repo de 19,6 GB en safetensors, la inferencia en precisión completa (fp16/bf16) requiere del orden de 20 GB solo para pesos, más overhead de activaciones y caché; en cuantización de 8 bits bajaría a unos 10-12 GB y en 4 bits a unos 6-8 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) podría alojar los pesos en bf16, pero el margen para contexto largo es ajustado.
- GPU de consumo: posible en RTX 4090 en bf16 con contexto moderado; en GPUs de 16 GB o menos sería necesario cuantizar, y no hay GGUF oficial.
- Despliegue: requiere `transformers` con `trust_remote_code=True` por el `custom_code`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura híbrida probablemente no esté soportada por esos motores sin portar el código.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HGpt (efe-T) | no disponible | no disponible (tag long-context) | Híbrida: sliding-window + gated delta-rule | Apache 2.0 | Hugging Face, requiere custom_code |
| Mamba-2 (referencia) | 130M-2.7B en variantes publicadas | hasta 8K-16K en variantes | SSM puro | Apache 2.0 | Hugging Face |
| Jamba (referencia) | 52B totales / 12B activos | 256K | Híbrida Transformer + Mamba (MoE) | Apache 2.0 | Hugging Face |
| Zamba (referencia) | 7B | 4K-16K | Híbrida Mamba + atención compartida | Apache 2.0 | Hugging Face |

La comparación es orientativa: HGpt no publica parámetros ni contexto, por lo que no puede contrastarse numéricamente con estas alternativas.

## Limitaciones y advertencias

- Modelo base sin ajuste instruct ni alineación: no sigue instrucciones de forma fiable y puede generar contenido inapropiado.
- Riesgo de alucinación alto por tratarse de un preentrenamiento puro sin RLHF.
- Solo inglés: no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos desconocidos: no se documenta la composición del corpus ni filtros de datos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el `custom_code` antes de usarlo en producción.
- Sin validación comunitaria (0 descargas, 2 likes) ni benchmarks publicados; no hay evidencia de rendimiento frente a modelos establecidos.
- Compatibilidad limitada con motores de inferencia estándar (vLLM, TGI, llama.cpp) por la arquitectura híbrida personalizada.
- Licencia Apache 2.0 permite uso comercial del código y pesos originales, pero el tokenizer y los datos de entrenamiento quedan sujetos a sus propias licencias, según advierte el autor.

## Enlaces

- Hugging Face: https://huggingface.co/efe-T/experimental-Pretrained-base-model
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
