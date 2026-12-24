# kapitoshkina-ai/EmbeddingGemma-Biomed-WHT128-HLUT4

## Resumen

EmbeddingGemma-Biomed-WHT128-HLUT4 es un checkpoint derivado por cuantizacion del modelo de embeddings biomedicos google/embeddinggemma-biomed, publicado por el usuario kapitoshkina-ai. Su proposito no es la generacion de texto sino la extraccion de caracteristicas (feature-extraction): convierte fragmentos de texto clinico y biomedico en vectores densos reutilizables para busqueda semantica, recuperacion aumentada (RAG) y clasificacion dentro de infraestructuras sanitarias reguladas.

La propuesta diferencial es el despliegue en instalaciones reguladas y aisladas de red (air-gapped), con binarios C++17 compilados que no enlazan librerias de red y que segun el autor preservan los tensores criticos en BF16/FP32 mientras comprimen el resto mediante codificacion entropica rANS sobre la retícula E8 de Gosset. El repositorio es una superposicion incremental: el archivo principal pesa 1,2 GB y se apoya por deduplicacion Xet en los pesos del modelo base, que no se vuelven a subir.

Es relevante ahora porque el autor ha marcado este checkpoint como retirado y congelado como linea base historica (Wave 11), sustituido por las variantes E8-RANS4 y E8-RANS3 de Wave 12. Cualquier evaluacion nueva deberia partir de esas variantes, no de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings derivado de google/embeddinggemma-biomed; el autor menciona atencion, routers y vision towers en el base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el modelo; la model card menciona caches KV de 1.048.576 tokens en el base |
| Tipos de cuantizacion | WHT128-HLUT4 (etiqueta del repositorio); superposicion E8-RANS4 con codificacion entropica rANS |
| Idiomas soportados | ingles (segun la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | health-ai-developer-foundations (HAI-DEF) de Google; ingenieria bajo Apache-2.0 segun el autor |
| Formato de pesos | safetensors (stage_g1_biomed_e8_rans4_overlay.safetensors) |
| Libreria | bespoke-ontology-cpp17 (C++17, 27 binarios ELF64) |
| Pipeline | feature-extraction |
| Tamano del repositorio | 1,2 GB |
| Modelo base | google/embeddinggemma-biomed (relacion: quantized) |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento del modelo base en la documentacion disponible: ni numero de tokens, ni composicion del corpus, ni uso de RLHF o DPO. Lo que si consta es que se trata de un modelo de embeddings (feature-extraction) orientado a dominio biomedico, con torre de vision y atencion de contexto largo mencionadas de forma indirecta en la descripcion del base.

La innovacion tecnica de este repositorio esta en la capa de compresion y despliegue, no en el entrenamiento. El autor describe una cuantizacion con transformada de Walsh-Hadamard (WHT128) y tabla de busqueda HLUT4, sobre la que se aplica una superposicion E8-RANS4: cuantizacion sobre la retícula E8 de Gosset combinada con codificacion entropica rANS64 en SRAM. El objetivo declarado es mantener intactos los tensores sensibles (espinas de atencion, routers, torres de vision y caches KV) en BF16/FP32 y comprimir solo el resto, evitando la doble cuantizacion y las perdidas de polaridad en textos regulatorios. El autor afirma rango completo 512/512 en FP64 y en BF16-RNE y 8/8 secciones estatutarias de FDA BLA 125433 conformes, extremos que no son verificables a partir de la informacion disponible y que proceden unicamente de la model card.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings densos para textos biomedicos en ingles.
- Recuperacion semantica y busqueda vectorial sobre documentacion clinica, fichas de medicamentos y literatura.
- Soporte de RAG sobre corpus regulatorios, con la ventana de contexto del modelo base como limite.
- Procesamiento offline en entornos aislados de red: binarios C++17 sin enlazado de librerias HTTP, TLS ni DNS, ligados a 127.0.0.1.
- Ejecucion sobre hardware propietario heterogeneo: AMD Instinct MI50 (ROCm gfx906), Tenstorrent Blackhole P150A, Google Cloud TPU v6e, NVIDIA Blackwell SM120 y DGX Spark SM121a.
- Verificacion offline con un comando (make iso-evidence) y firmas post-cuantica NIST FIPS 205 (SLH-DSA-SHA2-256s).
- Generacion de texto, razonamiento generativo, codigo, matematicas, tool calling y agentes: no disponibles en este modelo, que es de embeddings.

## Casos de uso

- Recuperacion documental en ensayos clinicos: indexar protocolos, enmiendas y certificados de analisis en un indice vectorial y consultarlo sin salida a internet, lo que encaja con el requisito de facility-first que declara el autor.
- Busqueda semantica en registros de farmacovigilancia: agrupar notificaciones adversas por similitud conceptual para triaje previo a revision humana, usando el modelo como encoders de frases.
- Asistencia a la redaccion regulatoria: dado un borrador de seccion de ficha tecnica, recuperar los pasajes mas proximos del corpus de referencia mediante embeddings y pasarselos a un modelo generador en un pipeline segregado.
- Deduplicacion de historiales clinicos: calcular similitudes entre registros para detectar duplicados y errores de identidad antes de la carga en el HIS del hospital.
- Clasificacion de literatura biomedica: generar embeddings de abstracts de PubMed y entrenar un clasificador ligero de temas o relevancia sobre esas representaciones.
- Despliegue en laboratorios sin conectividad: instalacion en equipos AMD EPYC 7542 con aceleradores locales y montajes de solo lectura de los pesos, sin pila Python en el camino de inferencia.
- Auditoria de integridad de modelos: verificar firmas post-cuanticas y el manifiesto CycloneDX 1.5 antes de admitir el modelo en el sistema de calidad ISO de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta cifras de MMLU, MTEB, BEIR, recuperacion, latencia ni throughput; solo afirmaciones cualitativas sobre preservacion de coseno en PubMed-20 y de rango de matrices, sin valores numericos asociados.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,2 GB, pero es una superposicion incremental y no refleja el peso completo en memoria del modelo base.
- Hardware objetivo declarado por el autor: 5 unidades AMD Instinct MI50 (gfx906) con 3 x Tenstorrent Blackhole P150A, Google Cloud TPU Trillium v6e, NVIDIA Blackwell SM120 o DGX Spark SM121a, con host AMD EPYC 7542.
- GPU de consumo: no disponible; el autor plantea explicitamente un perfil de despliegue de centro de datos, no de consumidor.
- Opciones de despliegue: binarios C++17 propietarios de la libreria bespoke-ontology-cpp17. No se mencionan vLLM, llama.cpp, Ollama, TGI ni soporte de pipeline de Hugging Face.
- Latencia y throughput: no disponibles.
- Nota: la model card indica que los pesos se montan en modo O_RDONLY y que la inferencia no enlaza librerias de red, lo que condiciona la integracion a un servicio local en 127.0.0.1.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Estado |
|---|---|---|---|---|
| EmbeddingGemma-Biomed-WHT128-HLUT4 (este) | Embeddings biomedicos, cuantizado | no disponible | HAI-DEF | Retirado, linea base historica Wave 11 |
| EmbeddingGemma-Biomed-E8-RANS4 | Embeddings biomedicos, ~4,0 bpw, retícula E8 + rANS | no disponible | HAI-DEF | Activo, Wave 12 |
| EmbeddingGemma-Biomed-E8-RANS3 | Embeddings biomedicos, ~3,0 bpw, retícula E8 + rANS | no disponible | HAI-DEF | Activo, Wave 12 |
| google/embeddinggemma-biomed | Embeddings biomedicos originales (BF16/FP32) | no disponible | HAI-DEF | Activo, upstream |

Este checkpoint es una version comprimida del modelo base, mientras que las variantes E8-RANS4 y E8-RANS3 se generan directamente desde BF16/FP32 sin doble cuantizacion. No se aportan datos numericos de calidad para comparar entre ellas mas alla de las afirmaciones del autor.

## Limitaciones y advertencias

- Repositorio retirado y congelado como archivo historico. El propio autor recomienda migrar a EmbeddingGemma-Biomed-E8-RANS4 o a EmbeddingGemma-Biomed-E8-RANS3, por lo que no deberia usarse en despliegues nuevos.
- Modelo exclusivamente de embeddings en ingles: no realiza generacion, razonamiento generativo, tool calling ni tareas multilingues.
- El autor declara un perfil de inferencia propio (biblioteca bespoke-ontology-cpp17) y un flujo de despliegue alejado de las herramientas estandar; la integracion exige compilar y auditar los binarios.
- Ausencia de benchmarks publicados: las afirmaciones de preservacion de rango, conformidad con 8/8 secciones de FDA BLA 125433 y equivalencia metrologica entre silicios proceden solo de la model card y no son verificables con los datos disponibles.
- Riesgo de alucinacion: no disponible en sentido generativo, pero la recuperacion derivada de embeddings puede devolver pasajes semanticamente proximos y clinicamente incorrectos; el filtrado y la revision humana siguen siendo necesarios.
- Licencia HAI-DEF de Google con terminos especificos para el modelo base; cualquier uso comercial o clinico exige cumplir con dichos terminos antes de su puesta en produccion.
- Volumen de descargas bajo (95) y fecha de creacion reciente (18 de diciembre de 2026), lo que implica poca validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Sucesor E8-RANS4: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS4
- Sucesor E8-RANS3: https://huggingface.co/kapitoshkina-ai/EmbeddingGemma-Biomed-E8-RANS3
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
