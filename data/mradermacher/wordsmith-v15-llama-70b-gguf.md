# mradermacher/Wordsmith-V15-LLaMa-70B-GGUF

## Resumen

Wordsmith-V15-LLaMa-70B-GGUF es la versión cuantizada en formato GGUF del modelo TareksGraveyard/Wordsmith-V15-LLaMa-70B, un merge de modelos de 70.554.230.848 parámetros (unos 70,5 mil millones) construido con mergekit. El encargado de la cuantización es mradermacher, que publica static quants (sin imatrix) listos para inferencia local con llama.cpp y derivados.

El modelo está etiquetado como conversacional y de uso en inglés, y se distribuye en 11 variantes de cuantización desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que permite desplegarlo desde GPUs de 24-48 GB con cuantizaciones agresivas hasta configuraciones multi-GPU de 80 GB para las variantes de mayor calidad. El repositorio ocupa 481,3 GB en total y acumula 298 descargas.

Es relevante porque los modelos de 70B cuantizados a Q4_K_M (42,6 GB) ofrecen el equilibrio habitual entre calidad y requisitos de memoria para investigación y despliegue self-hosted. No obstante, la información pública disponible sobre el modelo base es muy escasa: no hay datos de arquitectura, contexto, licencia ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 70B (tipo no detallado; basado en LLaMA según el nombre del modelo) |
| Parametros totales | 70.554.230.848 (70,5B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas, sin imatrix) |

## Arquitectura y entrenamiento

El modelo es un merge generado con mergekit a partir de TareksGraveyard/Wordsmith-V15-LLaMa-70B, que a su vez es un modelo base derivado del ecosistema LLaMA con 70.554.230.848 parámetros. El nombre indica LLaMa-70B, pero la model card no especifica la arquitectura exacta (configuración de capas, dimensiones, mecanismo de atención ni uso de atención agrupada).

No hay información disponible sobre los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), la receta del merge (método: SLERP, TIES, DARE, etc.) ni innovaciones técnicas del modelo base. La cuantización de mradermacher es del tipo static (convert_type: hf, output_tensor_quantised: 1), sin pesos imatrix; los quants imatrix están en un repositorio separado (Wordsmith-V15-LLaMa-70B-i1-GGUF).

## Capacidades

- Generación de texto conversacional en inglés, según los tags "conversational" y el pipeline de chat implícito.
- Generación de texto autoregresiva estándar de un modelo transformer de 70B cuantizado.
- Compatible con endpoints para despliegue vía API (tag endpoints_compatible).
- No se documentan capacidades adicionales específicas (tool calling, function calling, razonamiento multi-paso, visión, audio, modo de razonamiento con etiquetas think) en la información disponible.
- Soporte multilingüe limitado al inglés declarado en los metadatos.

## Casos de uso

- Experimentación y prototipado local: cargar el modelo cuantizado Q4_K_M (42,6 GB) en una máquina con 2 GPUs de 24 GB o una GPU de 48 GB para probar respuestas conversacionales en inglés sin depender de APIs externas.
- Evaluación comparativa de merges: usar las diferentes cuantizaciones (Q3_K/ Q4_K / Q5_K / Q6_K / Q8_0) para medir el impacto de la cuantización en calidad de respuesta y perplejidad.
- Servicios internos de chat en inglés: desplegar llama.cpp con servidor de endpoints para un asistente conversacional interno de uso no crítico, dado el tamaño del modelo y la ausencia de datos de benchmarks.
- Investigación sobre técnicas de merge: al ser un artefacto de mergekit, puede servir para estudiar cómo afectan las recetas de merging al comportamiento conversacional de modelos de 70B.
- Pipeline de cuantización reproducible: usar los static quants y el repositorio imatrix como referencia para comparar métodos de cuantización GGUF en un modelo de 70B.
- Fine-tuning o evaluación offline: descargar la versión Q8_0 (75,1 GB) para tareas de extracción de conocimiento o evaluación de formato en inglés, lejos de los flujos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (con 8 bits de activación aproximados y margen de contexto): Q2_K ≈ 27-30 GB; Q3_K_M ≈ 35-38 GB; Q4_K_M ≈ 43-46 GB; Q5_K_M ≈ 51-55 GB; Q6_K ≈ 59-63 GB; Q8_0 ≈ 76-80 GB.
- GPU recomendadas: Q4_K_M en 2x RTX 3090/4090 (48 GB totales) o 1x A6000 48 GB; Q6_K/Q8_0 en 1x A100 80 GB o 2x A100 40 GB; Q3_K en 1x RTX 4090 de 24 GB no suele caber, pero puede ejecutarse parcialmente en offline loading con capas en CPU (llama.cpp).
- Consumer GPU: solo la Q2_K (26,5 GB) se acerca a una GPU de 24 GB con offload parcial a RAM; no cabe completa en una única GPU de consumo.
- Opciones de despliegue: llama.cpp, llama.cpp server (endpoints_compatible), Ollama (importando el GGUF), LM Studio; vLLM y TGI no consumen GGUF directamente y requerirían el modelo base en safetensors.
- Latencia y throughput: no disponibles; para un 70B en Q4_K_M sobre 2x 4090 se esperan configuraciones de decenas de tokens/s según el contexto y las capas offloaded, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Wordsmith-V15-LLaMa-70B-GGUF | 70,5B | No disponible | Sí (11 variantes) | No disponible | HF, 298 descargas |
| mradermacher/Wordsmith-V15-LLaMa-70B-i1-GGUF | 70,5B | No disponible | Sí (imatrix) | No disponible | HF |
| Meta Llama 3.1 70B Instruct | 70,5B | 128K | Sí (amplio ecosistema) | Llama 3.1 Community License | Amplia, muy documentada |
| TheBloke/Llama-2-70B-Chat-GGUF | 70B | 4K | Sí | Llama 2 Community License | Gran ecosistema de quants |

## Limitaciones y advertencias

- La licencia no está especificada en la model card: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base (TareksGraveyard/Wordsmith-V15-LLaMa-70B) y, si procede, la de LLaMA.
- Solo inglés declarado: puede degradar en otros idiomas, incluido el castellano.
- Sin benchmarks ni evaluación de calidad: el comportamiento real del merge es desconocido; riesgo de alucinación y de respuestas incoherentes no cuantificadas.
- Longitud de contexto no documentada: no se sabe si soporta contextos de 4K, 8K o más.
- Las cuantizaciones Q2_K y Q3_K tienen pérdida de calidad significativa; la model card marca Q3_K_M como "lower quality".
- Tamaño del repositorio (481,3 GB): descarga y almacenamiento costosos.
- El modelo es un merge experimental de un autor con pocas descargas (298) y 0 likes: no hay garantía de mantenimiento ni soporte.
- Sin datos de seguridad, sesgos ni evaluación de uso malicioso.

## Enlaces

- Repositorio HF del GGUF: https://huggingface.co/mradermacher/Wordsmith-V15-LLaMa-70B-GGUF
- Modelo base: https://huggingface.co/TareksGraveyard/Wordsmith-V15-LLaMa-70B
- Quants imatrix: https://huggingface.co/mradermacher/Wordsmith-V15-LLaMa-70B-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Wordsmith-V15-LLaMa-70B-GGUF
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Gráfico de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
