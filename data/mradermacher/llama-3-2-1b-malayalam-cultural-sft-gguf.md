# mradermacher/Llama-3.2-1B-Malayalam-Cultural-SFT-GGUF

## Resumen

Llama-3.2-1B-Malayalam-Cultural-SFT-GGUF es la version cuantizada en formato GGUF del modelo Navneeth017/Llama-3.2-1B-Malayalam-Cultural-SFT, un ajuste fino supervisado (SFT) sobre Llama 3.2 1B orientado a la lengua malayalam y a contenidos culturales de Kerala. El modelo original fue desarrollado por Navneeth017 y esta version ha sido generada por mradermacher, un conocido proveedor de cuantizaciones GGUF para modelos open source.

El modelo parte de la arquitectura Llama 3.2 1B de Meta, con 1.235.814.432 parametros, y ha sido especializado mediante instruction tuning para responder en malayalam con contexto cultural regional. Su relevancia radica en que ofrece una alternativa ligera y desplegable localmente para aplicaciones en malayalam, un idioma con relativamente pocos modelos ajustados disponibles en el ecosistema open source.

Al estar distribuido en GGUF con cuantizaciones desde Q2_K (0,7 GB) hasta f16 (2,6 GB), puede ejecutarse en hardware muy modesto, incluyendo CPU y GPUs de consumo, lo que facilita su integracion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | malayalam (ml) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (derivado de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con 1.235.814.432 parametros. Sobre esa base, Navneeth017 aplico un ajuste fino supervisado (SFT) orientado a instruction tuning en malayalam con enfasis en contenido cultural de Kerala, segun indican las etiquetas del repositorio (malayalam, kerala, sft, instruction-tuning).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas adicionales como RLHF o DPO. La cuantizacion GGUF ha sido realizada por mradermacher mediante conversion desde el formato Hugging Face (convert_type: hf) y cuantizacion estatica (quantize_version: 2, output_tensor_quantised: 1). No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en malayalam con matiz cultural regional (Kerala).
- Instruction following gracias al ajuste SFT.
- Conversacion multi-turno en malayalam.
- Razonamiento basico y respuesta a preguntas, limitado por el tamano de 1B parametros.
- No se documenta soporte explicito de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso avanzado.
- No se documenta capacidad multimodal (vision, audio) ni modo thinking.
- Capacidad multilingue limitada: el modelo esta etiquetado unicamente para malayalam (ml), aunque al derivar de Llama 3.2 1B podria conservar competencias residuales en otros idiomas, no verificadas.

## Casos de uso

- Atencion al cliente en malayalam: el modelo puede gestionar conversaciones multi-turno en malayalam para usuarios de Kerala, con la ventaja de ejecutarse localmente en infraestructura propia sin depender de APIs externas.
- Traduccion y adaptacion cultural: util para traducir contenidos del ingles al malayalam ajustando referencias culturales locales, aprovechando el entrenamiento SFT con enfasis en Kerala.
- Educacion y tutoria en malayalam: generacion de explicaciones y material didactico en malayalam para estudiantes, desplegable en entornos escolares con hardware modesto.
- Chatbots de bajo coste en dispositivos: al caber en cuantizaciones de 0,7-1,0 GB, puede ejecutarse en Raspberry Pi, portatiles sin GPU o moviles via llama.cpp, habilitando asistentes offline en malayalam.
- Generacion de contenido editorial regional: redaccion de borradores, resumenes y articulos en malayalam sobre temas culturales de Kerala para medios locales o blogs.
- Prototipado rapido de aplicaciones NLP en malayalam: base ligera para experimentar con instruction tuning adicional o para evaluar pipelines de inferencia en GGUF antes de escalar a modelos mayores.
- Investigacion linguistica: analisis de capacidades de modelos pequenos en lenguas de bajos recursos como el malayalam, comparando comportamiento entre cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 0,7 GB (Q2_K), 0,9 GB (Q4_K_M), 1,4 GB (Q8_0) y 2,6 GB (f16), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 Ti, RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Los endpoints son compatibles con la API de Hugging Face (endpoints_compatible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Dado el tamano de 1B parametros y las cuantizaciones de ~1 GB, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-Malayalam-Cultural-SFT-GGUF (este) | 1,24 B | no disponible | llama3.2 | GGUF | SFT en malayalam/Kerala |
| Navneeth017/Llama-3.2-1B-Malayalam-Cultural-SFT | 1,24 B | no disponible | llama3.2 | safetensors | Modelo base sin cuantizar |
| Llama 3.2 1B Instruct (Meta) | 1,24 B | 128k (segun documentacion de Meta) | llama3.2 | safetensors, GGUF | Multilingue general, sin especializacion en malayalam |
| Modelos 1B ajustados a idiomas indios (p. ej. variantes de Qwen o Gemma ajustadas) | variable | variable | variable | variable | No disponible informacion concreta en la busqueda |

La comparativa se limita a los datos disponibles; no se han encontrado en la informacion proporcionada benchmarks ni modelos directamente comparables especializados en malayalam con el mismo tamano.

## Limitaciones y advertencias

- Tamano de 1B parametros: capacidad de razonamiento y conocimiento factual limitada; propenso a alucinaciones en preguntas complejas o de nicho.
- Especializacion en malayalam: el rendimiento en otros idiomas no esta garantizado y puede degradarse respecto al Llama 3.2 1B original.
- Sesgos: al estar ajustado con datos culturales de Kerala, puede reflejar sesgos regionales del dataset de entrenamiento, no documentados.
- Licencia llama3.2: impone restricciones de uso comercial segun los terminos de la Llama 3.2 Community License; es necesario revisar las condiciones antes de desplegar en produccion.
- Cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay cuantizaciones ponderadas/imatrix disponibles, lo que puede afectar la calidad relativa de las cuantizaciones de baja precision.
- No se documenta longitud de contexto soportada; conviene verificar experimentalmente antes de usar en tareas que requieran ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Llama-3.2-1B-Malayalam-Cultural-SFT-GGUF
- Modelo base: https://huggingface.co/Navneeth017/Llama-3.2-1B-Malayalam-Cultural-SFT
- Pagina de descargas del autor: https://hf.tst.eu/model#Llama-3.2-1B-Malayalam-Cultural-SFT-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
