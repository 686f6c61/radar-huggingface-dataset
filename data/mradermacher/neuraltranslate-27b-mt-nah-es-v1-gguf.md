# mradermacher/neuraltranslate-27b-mt-nah-es-v1-GGUF

## Resumen

`mradermacher/neuraltranslate-27b-mt-nah-es-v1-GGUF` es la version cuantizada en formato GGUF del modelo `Thermostatic/neuraltranslate-27b-mt-nah-es-v1`, un modelo de traduccion automatica neuronal especializado en el par espanol-nahuatl. Lo publica el usuario mradermacher, conocido por generar cuantizaciones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base esta construido sobre la familia Gemma 3, con 27.009.346.304 parametros segun los metadatos del Hub.

El modelo resuelve un problema muy concreto: la traduccion automatica de calidad entre espanol y nahuatl, un par de idiomas con recursos limitados donde los modelos generalistas suelen tener un rendimiento pobre. Al estar disponible en GGUF con cuantizaciones desde Q2_K (10,6 GB) hasta Q8_0 (28,8 GB), permite desplegar traduccion neuronal de 27B en hardware de consumo o en servidores con GPU de gama media, algo inviable con los pesos completos en precision alta.

Es relevante ahora porque la preservacion y digitalizacion de lenguas indigenas como el nahuatl es un caso de uso creciente, y contar con un modelo abierto con licencia MIT y cuantizaciones listas para produccion facilita su adopcion en proyectos de traduccion, educacion y documentacion linguistica sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 3 (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 para multimodal |
| Idiomas soportados | es (espanol), nah (nahuatl) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base usa transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de 27B derivado de Gemma 3, segun las etiquetas del repositorio ("Gemma 3", "Translation"). El autor no publica en la informacion disponible detalles sobre la arquitectura interna (numero de capas, dimensiones, atencion, etc.), ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o destilacion).

El dataset asociado es `Thermostatic/Axolotl-Spanish-Nahuatl-ShareGPT-Filtered-Splits`, un conjunto de datos en formato ShareGPT filtrado para el par espanol-nahuatl, lo que sugiere un ajuste fino supervisado sobre conversaciones de traduccion. La presencia de archivos `mmproj` (multi-modal supplement) indica que el modelo base conserva la capacidad multimodal de Gemma 3, aunque el proposito principal declarado es la traduccion de texto. Esta cuantizacion concreta ha sido generada por mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, usando conversion desde formato Hugging Face a GGUF.

## Capacidades

- Traduccion automatica neuronal entre espanol y nahuatl (direccion bidireccional segun las etiquetas "Spanish", "Nahuatl", "Machine translation").
- Generacion de texto conversacional en formato chat (etiqueta "conversational").
- Capacidad multimodal potencial: el repositorio incluye archivos `mmproj` (Q8_0 y f16), lo que sugiere soporte de entrada de imagenes heredado de Gemma 3, aunque no se documenta su uso para traduccion.
- Compatible con endpoints de inferencia (etiqueta "endpoints_compatible").
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Traduccion de documentos historicos y etnograficos: el modelo puede traducir textos en espanol a nahuatl y viceversa con un modelo de 27B, adecuado para proyectos de preservacion linguistica donde se requiere calidad superior a modelos pequenos y no se dispone de APIs comerciales para este par.
- Digitalizacion de material educativo bilingue: generacion de materiales escolares en espanol y nahuatl para comunidades con hablantes de ambas lenguas, usando la cuantizacion Q4_K_M (16,6 GB) en una GPU de 24 GB.
- Atencion al ciudadano en zonas con poblacion nahuatlhablante: integracion en sistemas de chat para traducir consultas y respuestas entre funcionarios y ciudadanos, aprovechando el formato conversacional del modelo.
- Subtitulado y localizacion de contenido audiovisual: traduccion de guiones y subtitulos entre ambos idiomas en pipelines de postproduccion, con la cuantizacion Q8_0 para maximizar calidad cuando el hardware lo permite.
- Investigacion linguistica comparada: uso del modelo para generar corpus paralelos espanol-nahuatl que alimenten estudios de linguistica computacional y modelos futuros, dado que el modelo es abierto y MIT.
- Traduccion en entornos sin conectividad: despliegue local con llama.cpp u Ollama en equipos con GPU de consumo (por ejemplo, RTX 4090 con cuantizacion Q4_K_S de 15,8 GB), util en comunidades rurales o entornos offline.
- Prototipado de asistentes multilingues: uso como componente de traduccion dentro de un sistema mayor de agentes, donde el modelo recibe texto en un idioma y devuelve la traduccion antes de pasarla a otro modulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde aproximadamente 10,6 GB con Q2_K hasta 28,8 GB con Q8_0; las cuantizaciones recomendadas Q4_K_S (15,8 GB) y Q4_K_M (16,6 GB) requieren alrededor de 16-17 GB de VRAM, mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40 GB o H100 para Q8_0 y contextos largos; GPUs de 16 GB (RTX 4080, A4000) pueden ejecutar Q3_K_L o IQ4_XS con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o Q5; en GPUs de 16 GB solo con cuantizaciones Q3 o IQ4_XS.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede servirse con transformers o vLLM si se usan los pesos originales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neuraltranslate-27b-mt-nah-es-v1 (este) | 27B | no disponible | Traduccion es-nah | MIT | GGUF en HF |
| Gemma 3 27B (base) | 27B | no disponible | Generico multilingue | Gemma Terms | HF |
| Modelos NLLB de Meta | 600M-54B | 512 tokens (segun version) | Traduccion multilingue | CC-BY-NC (no comercial) | HF |
| Helsinki-NLP opus-mt-es-nah | ~75M | 512 tokens | Traduccion es-nah | CC-BY 4.0 | HF |

La ventaja principal frente a NLLB y opus-mt es la licencia MIT (permite uso comercial, a diferencia de NLLB) y el mayor tamano (27B frente a modelos de 75M-600M), lo que potencialmente mejora la calidad en un par de bajos recursos. Frente a Gemma 3 base, este modelo esta especializado en traduccion es-nah, aunque hereda su arquitectura y capacidades. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al estar ajustado sobre un dataset filtrado de conversaciones espanol-nahuatl, puede reflejar sesgos de dominio (registro conversacional) y no cubrir variantes dialectales del nahuatl.
- Riesgo de alucinacion: como todo modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente en terminos tecnicos o culturalmente especificos; se recomienda validacion humana en usos criticos.
- Limitaciones de contexto e idioma: solo se documentan espanol y nahuatl; no se garantiza buen rendimiento en otros pares ni en contextos muy largos (longitud no disponible).
- Restricciones de licencia: MIT permite uso comercial y modificacion, pero el modelo base Gemma 3 puede estar sujeto a los terminos de Google, que conviene revisar antes de redistribuir.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad de traduccion; se recomienda Q4_K_M o superior. El repo ocupa 188,1 GB en total, por lo que conviene descargar solo el archivo de cuantizacion necesario. La fecha de actualizacion (2026-12-19) sugiere mantenimiento activo, pero no hay garantia de soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/neuraltranslate-27b-mt-nah-es-v1-GGUF
- Modelo base: https://huggingface.co/Thermostatic/neuraltranslate-27b-mt-nah-es-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/neuraltranslate-27b-mt-nah-es-v1-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#neuraltranslate-27b-mt-nah-es-v1-GGUF
- Dataset: https://huggingface.co/datasets/Thermostatic/Axolotl-Spanish-Nahuatl-ShareGPT-Filtered-Splits
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
