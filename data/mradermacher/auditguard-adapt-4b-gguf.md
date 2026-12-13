# mradermacher/auditguard-adapt-4b-GGUF

## Resumen

AuditGuard-Adapt-4B es un modelo de lenguaje de 4.205.751.296 parametros (aproximadamente 4,2 mil millones), especializado en tareas de cumplimiento normativo, redaccion de datos personales (PII) y generacion de salida estructurada en JSON. El modelo original fue desarrollado por el usuario boinisaitej bajo el identificador `boinisaitej/auditguard-adapt-4b`, y la version aqui descrita es la cuantizacion GGUF realizada por mradermacher, un conocido publicador de cuantizaciones para el ecosistema llama.cpp.

La relevancia de este modelo radica en su enfoque vertical: no es un modelo generalista, sino una adaptacion afinada para el cumplimiento del DPDP Act (Digital Personal Data Protection Act, la ley india de proteccion de datos) y para la deteccion y redaccion de informacion personal identificable. Incorpora la etiqueta `adaption` y `autoscientist`, lo que sugiere un proceso de adaptacion automatica orientado a tareas de auditoria y compliance.

La ficha se centra en la version GGUF publicada por mradermacher, que ofrece un abanico de cuantizaciones estaticas (desde Q2_K hasta f16) pensadas para despliegue en entornos con recursos limitados. La licencia Apache 2.0 facilita su uso comercial, aunque la informacion publica sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 4,2 B de parametros, inferido del recuento de safetensors) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base usa safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El recuento de parametros (4.205.751.296) y la presencia de un fichero `mmproj` en las cuantizaciones indican que el modelo incorpora un proyector multimodal, lo que sugiere capacidades de vision ademas de texto. El modelo base es `boinisaitej/auditguard-adapt-4b`, y la version aqui descrita es una conversion a GGUF realizada por mradermacher mediante su pipeline de cuantizacion estatica (quantize_version 2, convert_type hf).

Las etiquetas de la model card (`compliance`, `dpdp-act`, `pii-redaction`, `structured-output`, `json`, `adaption`, `autoscientist`) apuntan a un proceso de adaptacion especifico para tareas de cumplimiento normativo y generacion de JSON estructurado. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a tareas de cumplimiento normativo y auditoria.
- Redaccion de informacion personal identificable (PII), segun la etiqueta `pii-redaction`.
- Generacion de salida estructurada en JSON, adecuada para integracion en pipelines automatizados.
- Capacidades multimodales: la presencia de ficheros `mmproj` indica soporte de entrada de imagenes ademas de texto.
- Alineacion con el DPDP Act (ley india de proteccion de datos), segun la etiqueta `dpdp-act`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Redaccion automatica de PII en documentos: el modelo puede procesar textos y sustituir o eliminar nombres, direcciones, numeros de identificacion y otros datos personales antes de almacenarlos o compartirlos, gracias a su especializacion en `pii-redaction`.
- Auditoria de cumplimiento del DPDP Act: puede revisar flujos de datos y documentacion para detectar posibles incumplimientos de la ley india de proteccion de datos, generando informes estructurados en JSON.
- Generacion de informes de compliance en JSON: su capacidad de salida estructurada permite integrar el modelo en sistemas que consumen respuestas JSON para alimentar dashboards o bases de datos de auditoria.
- Preprocesamiento de datos para entrenamiento: puede actuar como filtro para detectar y redactar PII en corpus antes de usarlos en el entrenamiento de otros modelos, reduciendo riesgos legales.
- Clasificacion y etiquetado de documentos sensibles: el modelo puede asignar categorias de sensibilidad a documentos segun su contenido, facilitando la gestion de accesos y retencion.
- Extraccion de entidades en imagenes: gracias al proyector multimodal (`mmproj`), puede procesar documentos escaneados o capturas para extraer y redactar datos personales visibles.
- Asistencia en revision de contratos y politicas de privacidad: puede senalar clausulas que requieran revision desde la perspectiva del DPDP Act, generando listas de comprobacion estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB con Q2_K, 2,7-2,8 GB con Q4_K_S/IQ4_XS/Q4_K_M, 3,6 GB con Q6_K, 4,6 GB con Q8_0 y 8,5 GB con f16. Los ficheros `mmproj` anaden 0,5-0,8 GB adicionales si se usa la entrada multimodal.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM puede ejecutar las cuantizaciones Q4; para Q8_0 o f16 se recomienda 6-10 GB de VRAM (RTX 3060, RTX 4060 Ti, RTX 4070 o superiores). Para despliegue en servidor, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM usando cuantizaciones Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI serian opciones, aunque no se documentan.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AuditGuard-Adapt-4B (este) | 4,2 B | no disponible | Apache 2.0 | GGUF, safetensors | Especializado en compliance y PII, multimodal |
| Qwen2.5-3B | 3,1 B | 32 K | Apache 2.0 | GGUF, safetensors | Generalista, multilingue, ampliamente desplegado |
| Llama-3.2-3B | 3,2 B | 128 K | Llama 3.2 Community | GGUF, safetensors | Generalista, multilingue, con vision en variante 11B |
| Phi-3.5-mini | 3,8 B | 128 K | MIT | GGUF, safetensors | Generalista, buen rendimiento en razonamiento y codigo |

La comparativa es orientativa: no se dispone de datos de benchmarks del modelo AuditGuard que permitan una comparacion cuantitativa con estas alternativas. La principal diferencia es su especializacion vertical en compliance y PII, frente al caracter generalista de los modelos citados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al estar afinado sobre datos de compliance indio, puede presentar sesgos hacia ese marco normativo.
- Riesgo de alucinacion: inherente a los modelos de 4 B de parametros; en tareas de compliance, una alucinacion puede tener consecuencias legales, por lo que se recomienda validacion humana.
- Limitaciones de contexto o idioma: el modelo esta declarado solo en ingles; no se especifica la longitud de contexto, lo que impide planificar su uso en documentos largos sin pruebas previas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en la model card de la cuantizacion; conviene revisar la ficha de `boinisaitej/auditguard-adapt-4b`.
- Caveat para produccion: la informacion publica es escasa (sin benchmarks, sin detalles de entrenamiento, sin contexto documentado); se recomienda evaluacion exhaustiva en el dominio objetivo antes de desplegarlo en produccion.
- La cuantizacion Q2_K y Q3_K_M pueden degradar la calidad de forma notable; para tareas de compliance se recomienda Q5_K_M o superior.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/auditguard-adapt-4b-GGUF
- Modelo base: https://huggingface.co/boinisaitej/auditguard-adapt-4b
- Pagina de overview de mradermacher para este modelo: https://hf.tst.eu/model#auditguard-adapt-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
