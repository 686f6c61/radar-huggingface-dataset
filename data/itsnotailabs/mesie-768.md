# ItsnotAilabs/MESIE-768

## Resumen

MESIE-768 (Multi-Environment Sovereign Intelligence Engine) es un modelo de embeddings de frases desarrollado por MedinaMemorySystems (publicado en Hugging Face bajo la cuenta ItsnotAilabs) y afinado a partir de BAAI/bge-base-en-v1.5. Su proposito es la representacion vectorial de textos para tareas de recuperacion semantica, clasificacion de documentos y enrutamiento de protocolos dentro del producto Sovereign Knowledge Studio. No es un modelo generativo: emite vectores de 768 dimensiones que se comparan por similitud coseno.

Arquitectonicamente es un transformer BERT-base de 12 capas, 12 cabezas de atencion y 768 dimensiones ocultas, con 67.935.744 parametros segun los pesos safetensors publicados (la model card declara 109 millones, cifra que no coincide con el recuento real del repositorio). El contexto maximo es de 512 tokens y el modelo es exclusivamente en ingles.

Su relevancia practica es acotada pero concreta: se trata de un encoder pequeno y barato de ejecutar (desde unos 65 MB en cuantizacion Q4_K_M) especializado en vocabulario de protocolos profesionales y clasificacion por dominio. Declara una media de 63,2 en MTEB Retrieval y un 91,7 % de acierto en un benchmark interno de enrutamiento de protocolos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, 12 cabezas de atencion, hidden size 768 |
| Parametros totales | 67.935.744 (pesos safetensors); la model card declara 109 M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | FP32, FP16, ONNX INT8, GGUF Q4_K_M |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; exportaciones ONNX y GGUF mencionadas en la model card |
| Dimension del vector | 768 |
| Pooling | CLS pooling + proyeccion lineal |
| Modelo base | BAAI/bge-base-en-v1.5 |
| Libreria | sentence-transformers / transformers |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-base estandar con pooling sobre el token CLS seguido de una proyeccion lineal, lo que produce embeddings normalizados de 768 dimensiones. Parte de BAAI/bge-base-en-v1.5 y se afina con un objetivo de aprendizaje contrastivo y mineria de negativos duros sobre 1024 pares de documentos. No emplea decodificacion especulativa, atencion lineal ni mecanismos hibridos: es un encoder bidireccional convencional orientado a similitud semantica.

Los datos de entrenamiento son un corpus propietario no publicado: corpus de carrera profesional, especificaciones de protocolos y definiciones de carrera del ecosistema MESIE. No se documenta el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (en un modelo de embeddings no seria el mecanismo habitual). La model card indica que la evaluacion interna de enrutamiento de protocolos es una estimacion del propio autor, no un resultado verificado de forma independiente.

## Capacidades

- Generacion de embeddings de frases y pasajes con normalizacion L2 para similitud coseno.
- Recuperacion semantica (retrieval) de documentos: dado un query, devuelve los pasajes mas cercanos en el espacio vectorial.
- Clasificacion consciente de dominio en cuatro areas declaradas: negocio, ingenieria, ciberseguridad y arquitectura.
- Enrutamiento de protocolos: la model card indica soporte para mas de 50 tipos de protocolo mediante similitud semantica.
- Puntuacion de impacto de identidad y analisis de correlacion de pesos phi, segun la documentacion del autor.
- Plantilla de prompt recomendada para queries: prefijo "Represent this sentence for searching relevant passages:" (sin prefijo para los documentos indexados).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica interna sobre documentacion de procesos: se indexan los documentos con el modelo (sin prefijo) y se codifican las consultas con el prefijo recomendado; la similitud coseno devuelve los protocolos mas relevantes sin depender de coincidencia exacta de palabras.
- Enrutamiento automatico de tickets o solicitudes: cada tipo de protocolo se representa como un embedding de referencia y la solicitud entrante se asigna al protocolo con mayor similitud, lo que permite clasificar entre decenas de categorias con un solo modelo pequeno.
- Deduplicacion y agrupacion de documentos normativos: embeddings de 768 dimensiones sobre fragmentos de 512 tokens para detectar versiones casi identicas de un mismo protocolo mediante umbral de similitud.
- Clasificacion por dominio profesional: el modelo esta afinado para separar textos de negocio, ingenieria, ciberseguridad y arquitectura, util para etiquetar automaticamente un corpus heterogeneo antes de un pipeline posterior.
- RAG ligero en entornos con recursos limitados: al ocupar unos 65 MB en GGUF Q4_K_M y responder en torno a 2,8 ms por query segun el autor, puede ejecutarse en el mismo nodo que el generador o incluso en CPU para un indice de miles de documentos.
- Filtrado previo en pipelines de moderacion o compliance: puntuar la cercania de un texto a un conjunto de politicas de referencia para marcar candidatos a revision humana, sin coste de un LLM generativo.
- Recuperacion en un motor de busqueda de una sola GPU T4: la model card declara un throughput de aproximadamente 38.134 documentos por segundo, adecuado para reindexar corpus medianos en minutos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| MTEB Retrieval | Media | 63,2 |
| STS-B | Pearson/Spearman | 84,1 |
| Protocol-Route (interno) | Accuracy | 91,7 % |
| Throughput maximo | Documentos/segundo | ~38.134 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es esperable al tratarse de un modelo de embeddings y no de un modelo generativo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~440 MB en FP32, ~220 MB en FP16, ~110 MB en ONNX INT8 y ~65 MB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; la model card cita una unica NVIDIA T4 como hardware de referencia. Tambien es viable en CPU para volumenes moderados.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060, RTX 4090, e incluso en Raspberry Pi o portatiles sin GPU con la version cuantizada.
- Opciones de despliegue: sentence-transformers, transformers, ONNX Runtime, llama.cpp/Ollama (via GGUF), Text Embeddings Inference (el tag text-embeddings-inference aparece en el repositorio) y endpoints compatibles.
- Latencia declarada por el autor: ~12,5 ms/query en FP32, ~7,2 ms en FP16, ~4,5 ms en INT8 y ~2,8 ms en Q4_K_M. Throughput de ~38.134 documentos/segundo en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | MTEB Retrieval | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| MESIE-768 | 67,9 M | 512 | 768 | 63,2 (declarado) | Apache-2.0 | ingles |
| BAAI/bge-base-en-v1.5 | 109 M | 512 | 768 | no disponible en esta ficha | MIT | ingles |
| BAAI/bge-small-en-v1.5 | 33 M | 512 | 384 | no disponible en esta ficha | MIT | ingles |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 | 384 | no disponible en esta ficha | Apache-2.0 | ingles |

La comparacion directa con el modelo base es la mas informativa: MESIE-768 hereda la arquitectura y el tamano de bge-base-en-v1.5 y solo cambia el afinado, por lo que su ventaja esperable se limita al dominio de protocolos y carrera profesional. Para uso general en ingles, el modelo base o all-MiniLM-L6-v2 siguen siendo opciones mas contrastadas y con mayor soporte de la comunidad.

## Limitaciones y advertencias

- Especificidad de dominio: el autor advierte que el modelo esta muy optimizado para definiciones de carrera y protocolos del Sovereign Knowledge Studio y puede no generalizar bien fuera de ese ambito.
- Sesgo de idioma: entrenado exclusivamente en ingles; su uso en castellano u otros idiomas producira embeddings de baja calidad.
- Longitud de contexto: el rendimiento se degrada o se trunca por encima de 512 tokens, lo que obliga a fragmentar documentos largos.
- Sin alineamiento conversacional: la model card indica que el modelo no ha sido alineado con RLHF para seguridad conversacional; no debe usarse como generador ni como filtro de seguridad autonomo.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si existe riesgo de recuperaciones irrelevantes si el corpus de destino se aleja del dominio de entrenamiento.
- Datos de evaluacion no verificados: el 91,7 % de Protocol-Route es una estimacion interna del autor y el 63,2 de MTEB no consta como verificado.
- Discrepancia de parametros: la model card declara 109 M frente a los 67,9 M reales de los safetensors; conviene validar el checkpoint antes de desplegarlo.
- Adopcion muy baja: 26 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero al derivar de bge-base-en-v1.5 conviene revisar las condiciones del modelo base y citar la procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ItsnotAilabs/MESIE-768
- Modelo base BAAI/bge-base-en-v1.5: https://huggingface.co/BAAI/bge-base-en-v1.5
- Libreria sentence-transformers: https://www.sbert.net/
- Repositorio de sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- MTEB (Massive Text Embedding Benchmark): https://huggingface.co/spaces/mteb/leaderboard
