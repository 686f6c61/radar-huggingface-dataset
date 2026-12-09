# mradermacher/Deviant-EXPERIMENTAL-V2-70B-GGUF

## Resumen

Deviant-EXPERIMENTAL-V2-70B-GGUF es la versión cuantizada en formato GGUF del modelo merge Deviant-EXPERIMENTAL-V2-70B, publicado por el usuario TareksGraveyard y convertido a GGUF por mradermacher, un conocido creador de cuantizaciones estáticas para la comunidad. El modelo original es un merge de modelos de 70B construido con mergekit, orientado a uso conversacional en inglés y con un carácter marcadamente experimental, como indica su propio nombre.

Con 70.553.706.560 parámetros totales (unos 70,6B), el modelo se sitúa en la categoría de modelos densos de gran tamaño, lo que implica requisitos de hardware significativos incluso en cuantizaciones agresivas. Esta versión GGUF es relevante porque permite ejecutar el modelo en GPUs de consumo mediante cuantizaciones de 2 a 8 bits, algo imposible con los pesos originales en safetensors, y porque ofrece variantes IQ (imatrix) en un repositorio hermano con calidad superior por tamaño.

La ficha se centra en la cuantización GGUF; los detalles de arquitectura, entrenamiento y benchmarks del modelo base no están documentados en la información disponible, ya que la model card del repositorio se limita a describir el proceso de cuantización y los ficheros ofrecidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de un merge con mergekit; detalles no disponibles) |
| Parametros totales | 70.553.706.560 (aprox. 70,6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; variantes imatrix en el repo i1-GGUF |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el repo base |
| Tamano del repositorio | 481,3 GB |
| Libreria | transformers |
| Modelo base | TareksGraveyard/Deviant-EXPERIMENTAL-V2-70B |
| Fecha de creacion | 2025-03-23 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base. La presencia de la etiqueta mergekit y la descripción del repositorio indican que Deviant-EXPERIMENTAL-V2-70B es un modelo fusionado (model merge) a partir de otros modelos, una técnica habitual para combinar capacidades de distintos checkpoints sin entrenamiento adicional. El número de parámetros (70,6B) sugiere una arquitectura transformer densa de gran tamaño, probablemente basada en la familia Llama 2 o Llama 3 de 70B, aunque esto no se confirma en la información disponible.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste fino supervisado. Al tratarse de un merge experimental, es probable que no haya un proceso de entrenamiento propio más allá de la fusión de pesos, pero este extremo no está confirmado. La cuantización GGUF realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf), e incluye una variante con imatrix para mejorar la calidad de las cuantizaciones de baja precisión.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento general y respuesta a instrucciones, heredado de los modelos fusionados (sin detalles verificables).
- Capacidades de código y matemáticas: no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Modo thinking, visión o audio: no disponible.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue como servicio.

## Casos de uso

- Experimentación con merges de modelos: investigadores que quieran evaluar el comportamiento de un merge de 70B pueden descargar la cuantización Q4_K_M (42,6 GB) y probarlo en una sola GPU de 48 GB o en dos de 24 GB, sin necesidad de los 140 GB de los pesos originales en fp16.
- Despliegue conversacional autoalojado: con la cuantización Q4_K_S o Q4_K_M, el modelo puede servirse mediante llama.cpp u Ollama en un servidor con 48 GB de VRAM para chatbots internos en inglés, aprovechando la etiqueta endpoints_compatible.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que permite medir la degradación de perplejidad entre niveles y elegir el punto óptimo calidad/tamaño para un caso concreto.
- Investigación sobre calidad de cuantizaciones IQ: la variante i1-GGUF con imatrix permite comparar cuantizaciones IQ4_XS frente a Q4_K_S en tareas de razonamiento, un caso de estudio habitual en la comunidad de inferencia local.
- Pruebas de concepto en estaciones de trabajo con una RTX 4090 (24 GB): la cuantización Q2_K (26,5 GB) o Q3_K_S (31,0 GB) con offloading parcial a RAM permite ejecutar el modelo a velocidades reducidas para validar prompts y flujos antes de escalar a hardware mayor.
- Fine-tuning o destilación sobre el modelo base: el repositorio original en safetensors (TareksGraveyard/Deviant-EXPERIMENTAL-V2-70B) puede servir como punto de partida para ajuste fino, mientras que la versión GGUF se usa para inferencia y validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización): Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB. Hay que añadir VRAM para el contexto KV cache.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K y Q8_0 sin offloading; A100 40 GB o dos RTX 4090 (48 GB combinados) para Q4_K_M; RTX A6000 48 GB para Q4_K_M y Q5_K_S.
- GPU de consumo: una RTX 4090 (24 GB) no puede alojar ninguna cuantización completa; es necesario offloading parcial a RAM del sistema, lo que reduce drásticamente el throughput. Una RTX 3090/4090 con 64 GB de RAM DDR5 permite ejecutar Q4_K_M con offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI a través de herramientas de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia orientativa de la categoría, un 70B en Q4_K_M sobre una A100 80 GB suele moverse en decenas de tokens por segundo, pero no se confirma para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Deviant-EXPERIMENTAL-V2-70B-GGUF | 70,6B | no disponible | no disponible | GGUF | Merge experimental, solo inglés |
| Llama 3.1 70B Instruct (GGUF) | 70,6B | 128K | Llama 3.1 Community | GGUF | Modelo oficial con benchmarks publicados y amplio ecosistema |
| Qwen 2.5 72B Instruct (GGUF) | 72,7B | 128K | Apache 2.0 | GGUF | Multilingüe, benchmarks públicos, licencia permisiva |
| Mistral Large / Mixtral 8x22B (referencia MoE) | 141B (39B activos) | 64K | Mistral Research/Commercial | GGUF | Alternativa MoE con mayor eficiencia por token |

La comparación directa con estos modelos es limitada porque no hay benchmarks publicados para Deviant-EXPERIMENTAL-V2-70B ni información sobre su licencia, lo que impide evaluar su competitividad técnica y su viabilidad comercial frente a alternativas con documentación completa.

## Limitaciones y advertencias

- Modelo marcado como experimental: no hay garantías de calidad, estabilidad ni coherencia en las respuestas; el nombre del repositorio lo indica explícitamente.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor del modelo base antes de usarlo en producción.
- Solo inglés: no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- Sin benchmarks publicados: no hay evidencia objetiva de su rendimiento en MMLU, HumanEval, GSM8K ni otras tareas estándar.
- Riesgo de alucinación: al ser un merge sin documentación de entrenamiento, no se conocen las tasas de alucinación ni los sesgos heredados de los modelos fusionados.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S): degradación notable de calidad; para uso serio se recomienda Q4_K_M o superior, lo que eleva los requisitos de VRAM a más de 40 GB.
- Repositorio de gran tamaño (481,3 GB): la descarga de todas las variantes es costosa; conviene descargar solo el fichero GGUF necesario.
- Sin soporte comunitario: 56 descargas y 0 likes en el momento de la consulta, lo que implica poca validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Deviant-EXPERIMENTAL-V2-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Deviant-EXPERIMENTAL-V2-70B
- Variantes imatrix (i1-GGUF): https://huggingface.co/mradermacher/Deviant-EXPERIMENTAL-V2-70B-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Deviant-EXPERIMENTAL-V2-70B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Guía sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
