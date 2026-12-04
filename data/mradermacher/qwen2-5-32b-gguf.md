# mradermacher/Qwen2.5-32B-GGUF

## Resumen

Qwen2.5-32B-GGUF es la distribucion en formato GGUF del modelo Qwen2.5-32B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud y cuantizado por el usuario mradermacher. Se trata de un modelo de lenguaje denso de 32.763.876.352 parametros (aproximadamente 32,8 mil millones) orientado a generacion de texto, razonamiento y codigo, publicado bajo licencia Apache 2.0. Esta version GGUF permite ejecutar el modelo en CPUs y GPUs de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos originales en safetensors.

El modelo base Qwen2.5-32B forma parte de la familia Qwen2.5, que introdujo mejoras sustanciales en conocimiento general, generacion de codigo, matematicas y soporte multilingue respecto a Qwen2. La version cuantizada de mradermacher ofrece un abanico amplio de tipos de cuantizacion estatica (desde Q2_K hasta Q8_0) y una variante SOURCE, lo que permite ajustar el equilibrio entre calidad y uso de memoria segun el hardware disponible.

Su relevancia actual radica en que democratiza el acceso a un modelo de 32B en entornos con VRAM limitada: las cuantizaciones Q4_K_M (20,0 GB) o Q5_K_M (23,4 GB) caben en GPUs de consumo de gama alta con 24 GB, y las variantes de 2-3 bits permiten incluso despliegues en equipos con 16 GB. La model card del repositorio no incluye detalles sobre arquitectura interna, datos de entrenamiento ni benchmarks; esta ficha se limita a los datos disponibles y marca explicitamente lo que no se conoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen2.5-32B; detalles internos no disponibles en la model card) |
| Parametros totales | 32.763.876.352 (32,8 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-32B soporta contexto largo, pero el valor exacto no se especifica en esta ficha) |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_0_4_4, Q4_0_4_8, Q4_0_8_8, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_0, Q5_K_S, Q5_K_M, Q5_1, Q6_K, Q8_0, SOURCE |
| Idiomas soportados | Ingles (segun la model card); el modelo base Qwen2.5 es multilingue, pero esta ficha solo declara ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multiples archivos por cuantizacion; SOURCE dividido en 2 partes) |

## Arquitectura y entrenamiento

La model card de esta distribucion no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Lo unico confirmado es que se trata de una cuantizacion estatica del modelo Qwen/Qwen2.5-32B, generada con `quantize_version: 2` y `output_tensor_quantised: 1`, con conversion desde formato Hugging Face (`convert_type: hf`). No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas en esta ficha.

La unica innovacion documentada en este repositorio es la propia cuantizacion: mradermacher ofrece cuantizaciones estaticas (Q2_K a Q8_0) y remite a un repositorio separado (Qwen2.5-32B-i1-GGUF) para las cuantizaciones ponderadas con imatrix, que suelen ofrecer mejor calidad por tamano que las estaticas equivalentes. La model card incluye una nota de que las cuantizaciones IQ suelen ser preferibles sobre las no-IQ de tamano similar, y enlaza un grafico de ikawrakow y un analisis de Artefact2 sobre calidad de cuantizaciones.

## Capacidades

- Generacion de texto conversacional multi-turno (el repositorio esta etiquetado como `conversational`).
- Razonamiento y conocimiento general propios de un modelo de 32B de la familia Qwen2.5 (no detallados en la model card).
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen2.5-32B, aunque sin benchmarks publicados en esta ficha.
- Soporte multilingue: la model card solo declara ingles; el modelo base Qwen2.5 es multilingue pero este repositorio no lo confirma.
- Compatibilidad con endpoints: el repositorio esta etiquetado como `endpoints_compatible`.
- No se documenta en la model card soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think). Cualquier capacidad de este tipo dependeria del modelo base y no esta confirmada aqui.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de 24 GB: usar la cuantizacion Q4_K_M (20,0 GB) o Q5_K_M (23,4 GB) con llama.cpp para tener un modelo de 32B conversacional sin depender de la nube, adecuado para prototipado y pruebas de concepto.
- Asistente de codigo en IDE: cargar Q6_K (27,0 GB) o Q8_0 (34,9 GB) en un servidor con GPU profesional y exponerlo mediante una API compatible con OpenAI para autocompletado y explicacion de codigo, aprovechando las capacidades de generacion de codigo del modelo base.
- Procesamiento por lotes en CPU: usar Q4_K_S (18,9 GB) o IQ4_XS (18,0 GB) con llama.cpp en servidores sin GPU para tareas de resumen, clasificacion y extraccion de informacion donde el throughput no sea critico.
- Chatbot de atencion al cliente autoalojado: desplegar Q5_K_M con una cola de inferencia y contexto gestionado por la aplicacion, manteniendo los datos del cliente en infraestructura propia gracias a la licencia Apache 2.0.
- Generacion aumentada por recuperacion (RAG) documental: emplear IQ4_XS (18,0 GB) para indexar y responder sobre corpus internos, con la ventaja de que el modelo cabe en una unica GPU de consumo y el coste marginal por consulta es cero.
- Fine-tuning ligero sobre la marcha: usar la variante SOURCE (65,6 GB, en 2 partes) para re-cuantizar a medida o para servir de base a procesos de adaptacion, ya que el resto de cuantizaciones pierden precision irreversible.
- Evaluacion comparativa de cuantizaciones: el amplio catalogo (23 variantes) permite medir la degradacion de calidad frente al coste de memoria en un mismo modelo, util para investigacion sobre cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta distribucion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K 12,4 GB; IQ3_XS 13,8 GB; Q3_K_S/IQ3_S 14,5 GB; IQ3_M 14,9 GB; Q3_K_M 16,0 GB; Q3_K_L 17,3 GB; IQ4_XS 18,0 GB; Q4_K_S 18,9 GB; Q4_K_M 20,0 GB; Q5_K_M 23,4 GB; Q6_K 27,0 GB; Q8_0 34,9 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; A100 40 GB, H100 80 GB o RTX A6000 48 GB para Q6_K y Q8_0; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo para cuantizaciones de 2-3 bits.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M/Q5_K_M; en GPUs de 16 GB con Q2_K a Q3_K_M; en GPUs de 12 GB no cabe ninguna cuantizacion completa (la menor es 12,4 GB).
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio, text-generation-webui). Para servidores con GPU, vLLM y TGI no consumen GGUF de forma nativa; seria necesario usar los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware, del tipo de cuantizacion y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-32B-GGUF (este) | 32,8 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas de 12,4 a 34,9 GB |
| Qwen2.5-32B (original) | 32,8 B | No disponible en esta ficha | Apache 2.0 | safetensors | Pesos completos, requiere ~65 GB en FP16 |
| Qwen2.5-32B-i1-GGUF (mismo autor) | 32,8 B | No disponible | Apache 2.0 | GGUF | Cuantizaciones con imatrix, mejor calidad por tamano |
| Qwen2.5-14B-GGUF | 14 B aprox. | No disponible | Apache 2.0 | GGUF | Alternativa menor que cabe en GPUs de 12 GB con Q4 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; se desconoce el comportamiento del modelo en dominios sensibles.
- La cuantizacion introduce perdida de precision: las variantes de 2-3 bits (Q2_K, Q3_K_S) degradan notablemente la calidad, como advierte la propia model card ("lower quality", "fast, low quality").
- El idioma declarado es unicamente ingles; el rendimiento en castellano no esta verificado en esta ficha, aunque el modelo base Qwen2.5 sea multilingue.
- La longitud de contexto no se especifica en la model card de esta distribucion; no debe asumirse el maximo del modelo base sin verificar la configuracion de llama.cpp.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar la licencia del modelo base Qwen2.5-32B en el enlace indicado por el autor.
- El repositorio ocupa 493,8 GB en total por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- No hay garantia de soporte de tool calling ni de agentes en esta distribucion; verificar con el modelo base antes de disenar pipelines que dependan de ello.
- Los archivos SOURCE estan divididos en 2 partes y requieren concatenacion previa a su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen2.5-32B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-32B/blob/main/LICENSE
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen2.5-32B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen2.5-32B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
