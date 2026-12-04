# mradermacher/Lyric-135M-GGUF

## Resumen

Lyric-135M es un modelo de lenguaje de 134.515.008 parámetros (~135 M) desarrollado originalmente por epode-ai y distribuido en formato GGUF por mradermacher. Se trata de un modelo pequeño, entrenado mediante preentrenamiento continuo (continual-pretraining) y ajuste fino supervisado (SFT), orientado a tareas de generación de texto en inglés. Su reducido tamaño lo sitúa en la categoría de modelos que pueden ejecutarse en una única GPU, incluso en hardware de consumo, lo que lo hace atractivo para prototipado rápido, despliegues en el borde y experimentación con técnicas de curación de datos.

La relevancia de esta ficha radica en la disponibilidad de cuantizaciones GGUF listas para usar (desde Q2_K hasta f16), lo que permite ejecutar el modelo con llama.cpp, Ollama o motores compatibles sin necesidad de infraestructura dedicada. El repositorio de mradermacher actúa como distribuidor de cuantizaciones estáticas del modelo base, no como autor del entrenamiento.

No se dispone de información publicada sobre arquitectura interna detallada, composición del dataset de entrenamiento ni resultados de benchmarks en la información proporcionada. La model card se limita a listar las cuantizaciones disponibles y a remitir al modelo base para más detalles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; detalles internos no publicados) |
| Parámetros totales | 134.515.008 (~135 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_XS, Q2_K |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo en la documentación disponible. Los tags del repositorio indican que se trata de un modelo basado en transformers, con un proceso de entrenamiento que combina preentrenamiento continuo (continual-pretraining) y ajuste fino supervisado (SFT). El tamaño de 135 M parámetros sugiere una arquitectura compacta tipo transformer decoder-only, aunque no se confirman número de capas, dimensión oculta ni cabezas de atención.

El modelo fue entrenado en una única GPU (tag `single-gpu`, referencia a `l20`, probablemente una GPU NVIDIA L20) y los tags incluyen `data-curation`, lo que indica que la curación de datos fue un componente relevante del pipeline. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés: modelo base ajustado con SFT, orientado a continuación y generación de texto general.
- Razonamiento básico y respuesta a instrucciones: derivado del ajuste SFT, aunque sin datos publicados sobre su calidad.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Soporte de tool calling / function calling: no documentado; improbable en un modelo de este tamaño sin entrenamiento específico.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no disponible.
- Visión o audio: no soportado.

## Casos de uso

- Prototipado rápido de pipelines de NLP: por su tamaño de 135 M y sus cuantizaciones de ~0,2 GB, permite iterar sobre prompts y flujos de generación en una laptop sin GPU dedicada, antes de escalar a modelos mayores.
- Despliegue en el borde (edge computing): cabe en dispositivos con poca memoria (Raspberry Pi, móviles de gama alta, routers con NPU) usando cuantizaciones Q4_K_S o Q2_K, adecuado para tareas de autocompletado o generación de texto breve offline.
- Generación de texto en lote de bajo coste: al ejecutarse en CPU con llama.cpp, puede procesar grandes volúmenes de texto para tareas de aumentación de datos o generación de borradores sin coste de GPU.
- Filtrado y clasificación de texto: fine-tuning ligero sobre el modelo base para tareas de etiquetado, moderación o enrutamiento de consultas, aprovechando su licencia Apache 2.0 y su reducido coste de ajuste.
- Educación y experimentación: modelo didáctico para estudiar el efecto de la cuantización (comparando Q2_K, Q4_K_M y Q8_0) y el comportamiento de modelos pequeños en tareas de generación.
- Base para investigación en curación de datos: dado que el modelo base se entrenó con técnicas de data-curation, sirve como punto de partida para reproducir o comparar pipelines de preentrenamiento continuo a pequeña escala.
- Generación de texto embebida en aplicaciones de escritorio: integrable vía Ollama o llama.cpp en herramientas locales (editores, asistentes de terminal) donde la latencia y el consumo de memoria son críticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,2 GB (Q2_K, Q3_K_S, IQ4_XS) y ~0,4 GB (f16) según los tamaños de archivo publicados. En la práctica, el uso de memoria es ligeramente superior por el contexto y el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo es viable en GTX 1050, RTX 3050, RTX 4090, A100 o H100, aunque en estas últimas el modelo estará infrautilizado.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo modernas e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, motores compatibles con GGUF; el modelo base en safetensors puede cargarse con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, se espera throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lyric-135M (este) | ~135 M | no disponible | Apache 2.0 | GGUF, safetensors | Entrenado con continual-pretraining y SFT; solo inglés |
| SmolLM-135M (HuggingFaceTB) | 135 M | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Modelo pequeño de referencia con benchmarks publicados |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto; multilingüe |
| TinyLlama-1.1B | ~1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF | Modelo pequeño ampliamente utilizado con benchmarks públicos |

La comparación con SmolLM-135M es la más directa por tamaño, pero no se dispone de datos de rendimiento de Lyric-135M para establecer una comparación cuantitativa. Qwen2.5-0.5B y TinyLlama-1.1B ofrecen mayor capacidad y contexto documentado a cambio de un mayor consumo de recursos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo pequeño entrenado con datos no especificados, es probable que reproduzca sesgos presentes en su corpus.
- Riesgo de alucinación: alto, inherente a modelos de 135 M con SFT; no se recomienda su uso en tareas que requieran precisión factual sin verificación.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está publicada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene verificar la licencia del modelo base (epode-ai/Lyric-135M) por si hubiera condiciones adicionales.
- Caveats para producción: la model card del distribuidor no documenta el proceso de cuantización más allá de los tipos estándar; las cuantizaciones IQ (como IQ4_XS) pueden degradar la calidad de forma distinta a las K-quants. No hay garantías de soporte ni mantenimiento por parte de mradermacher, que actúa como cuantizador voluntario.
- Ausencia de benchmarks: sin métricas publicadas, la idoneidad del modelo para una tarea concreta debe validarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lyric-135M-GGUF
- Modelo base: https://huggingface.co/epode-ai/Lyric-135M
- Página de descargas del cuantizador: https://hf.tst.eu/model#Lyric-135M-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
