# mradermacher/INEX16-7b-GGUF

## Resumen

INEX16-7b-GGUF es la colección de cuantizaciones estáticas en formato GGUF del modelo MSL7/INEX16-7b, un merge de modelos de 7.241.732.096 parámetros (aproximadamente 7,24 mil millones) construido mediante la técnica lazymergekit. El trabajo de cuantización lo firma mradermacher, un publicador habitual de versiones GGUF de modelos de terceros, y se distribuye bajo licencia Apache 2.0. El modelo base es un merge que combina MSL7/INEX12-7b con liminerity/i, según los tags declarados en la model card.

La relevancia de esta ficha es práctica: el repositorio original contiene pesos en formato transformers (safetensors), mientras que esta versión ofrece once variantes GGUF que van desde Q2_K (2,8 GB) hasta f16 (14,6 GB), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o interfaces equivalentes. El repositorio completo ocupa 63,9 GB y acumula 100 descargas en el momento de la consulta.

Conviene subrayar que la información publicada es escasa: no hay datos de pipeline, no se documenta la longitud de contexto, no se especifican los datos de entrenamiento ni se han publicado resultados de benchmarks. Esta ficha refleja fielmente esa limitación y marca como "no disponible" todo aquello que la model card no declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada del modelo base, merge con lazymergekit); detalles no disponibles |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base MSL7/INEX16-7b es un merge construido con mergekit y la variante lazymergekit, según los tags del repositorio. Los merges de este tipo combinan los pesos de dos o más modelos preentrenados o afinados sin un entrenamiento adicional desde cero; en este caso los tags apuntan a MSL7/INEX12-7b y liminerity/i como componentes. No se documenta la configuración exacta del merge (método, pesos por capa, densidad), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo etapas de RLHF o DPO.

La model card de esta cuantización no aporta detalles arquitectónicos más allá de la librería transformers y del formato GGUF. No se indica si se aplicaron técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Tampoco se especifica la ventana de contexto nativa, un dato que resulta crítico para planificar despliegues y que aquí queda como no disponible.

## Capacidades

- Generación de texto en inglés: el modelo declara únicamente el idioma en, por lo que no hay garantía de calidad en castellano u otros idiomas.
- Razonamiento y conversación multi-turno: capacidades heredadas del modelo base, sin documentación específica en esta cuantización.
- Generación de código: no confirmada explícitamente en la información disponible.
- Matemáticas: no confirmada explícitamente en la información disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multimodales (visión, audio): no disponibles; el repositorio no incluye componentes de ese tipo.
- Modo thinking: no documentado.

## Casos de uso

- Experimentación local con modelos de 7B: las cuantizaciones Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB) permiten probar el modelo en un portátil con GPU de 8 GB o en CPU con llama.cpp, sin necesidad de infraestructura en la nube.
- Evaluación comparativa de merges: útil para investigadores que quieran medir empíricamente el comportamiento de un merge de la familia INEX frente a sus componentes originales, usando las distintas cuantizaciones como variable controlada.
- Prototipado de asistentes en inglés: al ser un modelo solo en inglés, encaja en flujos de atención al cliente o generación de borradores en ese idioma, siempre que se validen las respuestas antes de producción.
- Despliegue en entornos con memoria limitada: la variante Q2_K (2,8 GB) o Q3_K_S (3,3 GB) permite ejecutar el modelo en dispositivos de gama baja, a costa de una pérdida de calidad que el autor advierte en Q3_K_M ("lower quality").
- Fine-tuning ligero sobre GGUF: mediante herramientas compatibles con LoRA sobre llama.cpp, se puede adaptar el modelo a dominios concretos partiendo de la cuantización Q8_0 o f16 para preservar la mayor fidelidad posible.
- Benchmarking de infraestructura: sirve como carga de trabajo reproducible para medir throughput y latencia de servidores de inferencia (vLLM con soporte GGUF, llama.cpp server, Ollama) antes de comprometerse con modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más un margen para el contexto y el estado de la KV cache. Orientativamente: Q2_K ~3 GB, Q4_K_M ~5 GB, Q6_K ~6,5 GB, Q8_0 ~8,5 GB, f16 ~15 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4 a Q8; RTX 4090 24 GB para f16 con contexto amplio; A100 o H100 solo si se busca throughput alto en serving concurrente.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más para Q4_K_M y Q5_K_M; las variantes Q2_K y Q3_K_S caben incluso en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints tipo Hugging Face. No se documenta soporte nativo en vLLM o TGI para esta cuantización concreta.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantización y la longitud de contexto, y el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/INEX16-7b-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF | Merge sin benchmarks publicados; solo ingles |
| Mistral-7B-Instruct (referencia) | 7,24 B | 32k (v0.2) | Apache 2.0 | safetensors, GGUF | Modelo ampliamente evaluado; contexto documentado |
| Llama 3.1 8B Instruct (referencia) | 8,03 B | 128k | Llama 3.1 Community | safetensors, GGUF | Buen soporte multilingue y de tool calling |
| Qwen2.5-7B-Instruct (referencia) | 7,62 B | 128k | Apache 2.0 | safetensors, GGUF | Multilingue y con benchmarks publicados |

La comparación es aproximada: los tres modelos de referencia cuentan con documentación técnica y evaluaciones públicas, mientras que INEX16-7b carece de ambas. La ventaja principal de esta ficha es la disponibilidad inmediata en GGUF con licencia permisiva; la desventaja es la ausencia total de datos verificables de rendimiento y contexto.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano no está garantizado ni evaluado.
- No hay benchmarks publicados, por lo que no se puede estimar su calidad frente a modelos de referencia.
- La longitud de contexto no está documentada; asumir ventanas largas sin verificación puede provocar truncamientos o degradación.
- Al ser un merge, puede heredar sesgos y comportamientos de sus componentes (MSL7/INEX12-7b y liminerity/i), sin que se haya publicado una evaluación de sesgos.
- Riesgo de alucinación no cuantificado; en producción conviene aplicar verificación y filtros de salida.
- El autor advierte que Q3_K_M es de "lower quality" y que f16 es "overkill"; elegir la cuantización adecuada es responsabilidad del usuario.
- No hay quants ponderados ni imatrix disponibles en el momento de la publicación, lo que limita la calidad potencial de las cuantizaciones pequeñas.
- El modelo base no documenta su proceso de entrenamiento ni la configuración del merge, lo que dificulta la reproducibilidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos componentes del merge antes de desplegar en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/INEX16-7b-GGUF
- Modelo base: https://huggingface.co/MSL7/INEX16-7b
- Componente del merge: https://huggingface.co/MSL7/INEX12-7b
- Componente del merge: https://huggingface.co/liminerity/i
- Página de descargas del autor: https://hf.tst.eu/model#INEX16-7b-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
