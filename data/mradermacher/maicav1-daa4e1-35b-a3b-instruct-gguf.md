# mradermacher/MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF

## Resumen

MAICAv1-DAA4E1-35B-A3B-Instruct es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos, desarrollado por edgeinfinity. La version aqui documentada es una cuantizacion GGUF estatica producida por mradermacher a partir del modelo original en formato transformers, orientada a su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo esta etiquetado con los tags qwen4 y qwen4-moe, lo que sugiere que su arquitectura deriva de la familia Qwen4 MoE. Incluye soporte multimodal, como indican los ficheros mmproj (proyeccion multimodal) presentes en el repositorio. Su licencia es la MAICA Terms of Service (maica-tos), una licencia personalizada que debe revisarse antes de cualquier uso comercial.

Su relevancia actual radica en que ofrece una alternativa MoE de tamano medio con cuantizaciones que van desde 25,7 GB (Q2_K) hasta 60,4 GB (Q8_0), permitiendo ejecutar un modelo de 35B en GPUs de consumo con cuantizaciones agresivas, algo inusual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tags qwen4, qwen4-moe) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); nombre del modelo indica 35B |
| Parametros activos | ~3B (indicado en el nombre: A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (tag `en`) |
| Licencia | maica-tos (MAICA Terms of Service) |
| Formato de pesos | GGUF (cuantizacion estatica); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esto permite un coste computacional de inferencia comparable a un modelo denso de 3B, manteniendo la capacidad representativa de un modelo de 35B. Los metadatos del Hub reportan 56.376.690.560 parametros en los pesos completos, cifra que puede incluir componentes multimodales (proyeccion de vision) ademas del backbone de lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La presencia de ficheros mmproj confirma que el modelo incorpora un componente multimodal (vision), aunque no se detalla la arquitectura del encoder visual. Las cuantizaciones son estaticas (quantize_version 2, output_tensor_quantised 1); no habia cuantizaciones con imatrix disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Razonamiento y generacion de codigo (inferido de la familia Qwen4, no confirmado explicitamente en la model card).
- Capacidad multimodal: el repositorio incluye ficheros mmproj (mmproj-Q8_0 y mmproj-f16), lo que indica soporte de entrada de imagenes.
- Soporte de instrucciones (variante Instruct).
- Idiomas: ingles como unico idioma declarado.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue local en GPU de consumo: con cuantizaciones Q4_K_M (36,7 GB) o Q3_K_M (29,6 GB) puede ejecutarse en GPUs de 24-48 GB de VRAM, permitiendo asistencia conversacional local sin depender de la nube.
- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno en ingles; la ventana de contexto no esta documentada, por lo que debe validarse antes de usarlo con historiales largos.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede integrarse en pipelines de extraccion de informacion de capturas, formularios o documentos escaneados.
- Generacion de codigo asistida en entornos aislados: adecuado para entornos con requisitos de privacidad donde no se puede llamar a APIs externas, usando el modelo cuantizado en Q5_K_M o Q6_K para mayor fidelidad.
- Prototipado de agentes conversacionales: la relacion 35B totales / 3B activos ofrece un buen equilibrio entre calidad y latencia para experimentacion con agentes en ingles.
- Investigacion sobre cuantizacion MoE: el rango completo de cuantizaciones (de Q2_K a Q8_0) permite estudiar el impacto de la cuantizacion en modelos MoE comparando calidad y tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano del fichero GGUF mas overhead de contexto):
  - Q2_K: ~26 GB
  - Q3_K_M: ~30 GB
  - IQ4_XS: ~32 GB
  - Q4_K_M: ~37 GB
  - Q5_K_M: ~42 GB
  - Q6_K: ~52 GB
  - Q8_0: ~60 GB
  - Componente multimodal adicional: 0,7-1,0 GB (mmproj)
- GPUs recomendadas: A100 40/80 GB, H100 80 GB para cuantizaciones altas; RTX 4090 (24 GB) solo es viable con cuantizaciones muy agresivas (Q2_K) o mediante offload de capas a CPU/RAM.
- Cabe en GPU de consumo: parcialmente; en RTX 4090 (24 GB) no entra completo ni en Q2_K (25,7 GB), por lo que requiere offload. En GPUs de 48 GB (RTX A6000, RTX 6000 Ada) entra en Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base puede servirse con vLLM o TGI en formato transformers (no cuantizado).
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B activos, se espera un throughput notablemente superior al de un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MAICAv1-DAA4E1-35B-A3B-Instruct | 35B totales / ~3B activos | no disponible | maica-tos | GGUF, transformers | Multimodal (mmproj) |
| Qwen3-30B-A3B | 30B totales / ~3B activos | no disponible en esta ficha | Apache 2.0 (Qwen) | GGUF, safetensors | Referencia de la familia MoE de Qwen |
| Mixtral 8x7B | 46,7B totales / ~12,9B activos | 32K | Apache 2.0 | GGUF, safetensors | MoE clasico, mayor coste por token |
| Qwen2.5-32B | 32B densos | 128K | Apache 2.0 | GGUF, safetensors | Denso, mayor coste de inferencia |

La comparativa se basa en caracteristicas publicas conocidas de cada familia; no se dispone de resultados de benchmarks de MAICAv1 para comparar rendimiento real. La ventaja diferencial de MAICAv1 es su componente multimodal y su coste de inferencia bajo (~3B activos), mientras que su principal desventaja es la licencia personalizada maica-tos y la falta de documentacion sobre contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar entrenado principalmente en ingles, puede presentar sesgos propios de los datos anglosajones.
- Riesgo de alucinacion: no evaluado; sin benchmarks publicados no puede cuantificarse.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: la licencia maica-tos es personalizada y debe revisarse en https://maica.monika.love/tos antes de cualquier uso comercial o redistribucion.
- Caveats para produccion: las cuantizaciones son estaticas (sin imatrix), lo que puede degradar mas la calidad que cuantizaciones ponderadas; las cuantizaciones Q2_K y Q3_K_M pueden perder capacidad notable en un MoE. El modelo no ha sido evaluado con benchmarks publicos, por lo que su calidad real es desconocida.
- El repositorio ocupa 413 GB, lo que implica descargar solo los ficheros necesarios (un GGUF concreto) y no el repositorio completo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF
- Modelo base: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-35B-A3B-Instruct
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#MAICAv1-DAA4E1-35B-A3B-Instruct-GGUF
- Licencia MAICA Terms of Service: https://maica.monika.love/tos
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
