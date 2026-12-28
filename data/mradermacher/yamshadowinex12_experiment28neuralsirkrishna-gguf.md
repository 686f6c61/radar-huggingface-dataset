# mradermacher/YamshadowInex12_Experiment28Neuralsirkrishna-GGUF

## Resumen

YamshadowInex12_Experiment28Neuralsirkrishna-GGUF es la version cuantizada en formato GGUF del modelo MaziyarPanahi/YamshadowInex12_Experiment28Neuralsirkrishna, un merge de modelos de aproximadamente 7.240 millones de parametros. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos populares para su uso con llama.cpp y herramientas derivadas como Ollama o LM Studio.

El modelo esta orientado a la generacion de texto en ingles y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en proyectos propietarios. Al tratarse de un merge experimental (el nombre incluye "Experiment28"), no dispone de documentacion detallada sobre datos de entrenamiento ni de evaluaciones publicadas de rendimiento.

Su relevancia practica radica en que ofrece una version cuantizada lista para ejecutar en hardware de consumo, con rangos de cuantizacion desde 2.8 GB (Q2_K) hasta 14.6 GB (f16), lo que permite desplegar un modelo de 7B en GPUs con 4-8 GB de VRAM o incluso en CPU mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; modelo base es un merge) |
| Parametros totales | 7.241.732.096 (aproximadamente 7,24 B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. Los metadatos indican que se trata de un merge (etiqueta "merge") de modelos, con 7.241.732.096 parametros, lo que sugiere una arquitectura transformer densa de tipo Llama o Mistral (7B), aunque no se confirma en la documentacion disponible.

Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El autor de la cuantizacion (mradermacher) solo documenta el proceso de conversion de safetensors a GGUF y las variantes cuantizadas disponibles, sin aportar informacion sobre el entrenamiento original.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento y respuesta a preguntas generales (capacidad esperable por el tipo de modelo, sin evaluacion publicada).
- Generacion de codigo y matematicas: no disponible (sin datos que lo confirmen).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de texto en local para prototipos: el modelo puede ejecutarse en una GPU de consumo con cuantizaciones Q4_K_M (4.5 GB), adecuado para pruebas de concepto sin coste de API.
- Asistente de escritura en ingles: con una ventana de contexto no documentada pero tipica de modelos 7B, puede utilizarse para redaccion y reescritura de textos en ingles en aplicaciones de escritorio.
- Chatbot de bajo coste en entornos sin conexion: al distribuirse en GGUF, puede desplegarse en portatiles o equipos sin GPU mediante llama.cpp u Ollama, util para entornos aislados.
- Clasificacion y etiquetado de texto en pipelines internos: el modelo puede emplearse para tareas de generacion corta y categorizacion en ingles dentro de flujos de datos.
- Evaluacion comparativa de merges: al ser un experimento (Experiment28), sirve para que investigadores comparen el efecto de distintas mezclas de pesos sobre la calidad de generacion.
- Fine-tuning posterior sobre datos propios: al estar bajo Apache 2.0 y en formato safetensors (modelo base), puede ajustarse con LoRA o QLoRA para dominios especificos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): entre 2.8 GB (Q2_K) y 14.6 GB (f16); las cuantizaciones recomendadas Q4_K_M (4.5 GB) y Q5_K_M (5.2 GB) requieren aproximadamente 5-6 GB de VRAM incluyendo el contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en GPUs con 6 GB o mas usando Q4_K_S o Q4_K_M; con Q3_K_M (3.6 GB) cabe en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en safetensors), vLLM (para el modelo base).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| YamshadowInex12_Experiment28Neuralsirkrishna-GGUF | 7,24 B | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Mistral-7B-Instruct (referencia) | 7,24 B | 32k | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3-8B (referencia) | 8,03 B | 8k | Llama 3 Community | safetensors, GGUF | Hugging Face |
| Qwen2-7B (referencia) | 7,62 B | 128k | Apache 2.0 | safetensors, GGUF | Hugging Face |

Nota: la comparativa se basa en modelos de tamano similar; no se dispone de datos de rendimiento comparativo para este merge experimental.

## Limitaciones y advertencias

- Modelo experimental (merge "Experiment28") sin evaluaciones publicadas: no hay garantia de calidad ni de comportamiento consistente.
- Riesgo de alucinacion: sin datos de alineacion documentados, el riesgo puede ser elevado.
- Limitacion de idioma: solo ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Contexto no documentado: impide planificar aplicaciones que requieran ventanas largas.
- No hay cuantizaciones ponderadas/imatrix disponibles (el autor indica que no estan planificadas salvo peticion).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card original de MaziyarPanahi.
- Al ser un merge, la trazabilidad de los datos de entrenamiento y los sesgos heredados es opaca.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YamshadowInex12_Experiment28Neuralsirkrishna-GGUF
- Modelo base: https://huggingface.co/MaziyarPanahi/YamshadowInex12_Experiment28Neuralsirkrishna
- Pagina de descargas del autor: https://hf.tst.eu/model#YamshadowInex12_Experiment28Neuralsirkrishna-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Graph comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones del autor: https://huggingface.co/mradermacher/model_requests
