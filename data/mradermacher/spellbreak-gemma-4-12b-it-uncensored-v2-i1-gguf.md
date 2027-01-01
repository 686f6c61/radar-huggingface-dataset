# mradermacher/spellbreak-gemma-4-12B-it-uncensored-v2-i1-GGUF

## Resumen

`mradermacher/spellbreak-gemma-4-12B-it-uncensored-v2-i1-GGUF` es una colección de cuantizaciones GGUF con calibración imatrix del modelo `sillykiwi/spellbreak-gemma-4-12B-it-uncensored-v2`, un ajuste fino orientado a conversación y sin censura construido sobre la familia Gemma 4 ("gemma4_unified"). El modelo base cuenta con 11.907.350.576 parámetros según los metadatos del Hub y está etiquetado como multimodal de tipo "any-to-any" con capacidades de razonamiento. La ficha corresponde al trabajo de cuantización publicado por mradermacher, que distribuye versiones de 2, 3, 4, 5 y 6 bits para ejecución local con llama.cpp y compatibles.

La relevancia de esta publicación radica en que permite ejecutar un modelo de ~12B con capacidades multimodales y de razonamiento en hardware de consumo, manteniendo la licencia Apache 2.0 declarada en el repositorio. Las cuantizaciones i1 (imatrix) suelen ofrecer una degradación menor de perplejidad que las cuantizaciones estáticas equivalentes en tamaño, lo que resulta relevante en modelos pequeños donde cada bit cuenta.

El repositorio ocupa 28,5 GB e incluye múltiples variantes de cuantización, además de un fichero imatrix (0,1 GB) para generar cuantizaciones propias. No hay descargas ni "likes" registrados en los metadatos consultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `gemma4_unified`; transformer multimodal any-to-any, detalles no publicados en la información disponible) |
| Parametros totales | 11.907.350.576 (~11,9B) según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, más fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (con enlace adicional a la licencia de Gemma 4) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni método de alineación (RLHF/DPO) en la información disponible. Las etiquetas del repositorio indican que el modelo base es de tipo `gemma4_unified`, multimodal "any-to-any", con capacidad de razonamiento y conversacional. El ajuste fino se atribuye al autor `sillykiwi` y se describe como "uncensored", lo que implica la eliminación de filtros de rechazo del modelo original; no se documenta el procedimiento empleado.

La innovación técnica de esta publicación concreta es la cuantización con imatrix (i1) realizada por mradermacher, que emplea una matriz de importancia para ponderar la cuantización por capas y reducir la pérdida de calidad frente a cuantizaciones estáticas del mismo tamaño. El repositorio incluye el fichero imatrix (0,1 GB) para que terceros generen sus propias cuantizaciones. Se indica además que, al ser un modelo de visión, los ficheros mmproj (proyector multimodal) se encuentran en el repositorio estático hermano.

## Capacidades

- Generación de texto conversacional en inglés.
- Capacidades multimodales "any-to-any" declaradas en las etiquetas del modelo base (no se detallan modalidades concretas en la información disponible).
- Razonamiento, según la etiqueta `reasoning`; no se documenta el formato (por ejemplo, etiquetas think).
- Compatibilidad declarada con vLLM en las etiquetas, además de la naturaleza GGUF para llama.cpp y derivados.
- Consulta de herramientas, agentes y resto de capacidades específicas: no disponible en la información proporcionada.

## Casos de uso

- Ejecución local en equipos de consumo: con cuantizaciones Q4_K_S (7,1 GB) o IQ3_M (5,8 GB) el modelo puede ejecutarse en GPU de gama media (8-12 GB de VRAM) o incluso en CPU con llama.cpp, lo que facilita entornos sin GPU dedicada.
- Prototipado de aplicaciones conversacionales en inglés: la licencia Apache 2.0 con enlace a la licencia de Gemma 4 permite evaluar el modelo en desarrollo interno antes de decidir su uso en producción.
- Investigación sobre modelos "uncensored": útil para estudiar el comportamiento de ajustes finos orientados a eliminar rechazos, siempre teniendo en cuenta los riesgos de seguridad asociados.
- Integración en pipelines GGUF con compatibilidad vLLM: la etiqueta `endpoints_compatible` sugiere despliegue como endpoint compatible con API de estilo OpenAI, aunque no se detallan requisitos concretos.
- Generación de cuantizaciones propias: el fichero imatrix incluido permite a equipos con recursos propios hacer sus propias conversiones a GGUF calibradas.
- Evaluación de trade-offs de cuantización: la amplia gama de niveles (desde IQ1_S hasta Q6_K) permite medir el impacto de la cuantización sobre calidad y latencia en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para carga completa en GPU según cuantización: Q2_K ~4,9 GB; IQ3_M ~5,8 GB; Q4_K_S ~7,1 GB; se dispone de variantes mayores (Q5_K_M, Q6_K) listadas en el repositorio, pero sin tamaño desglosado en la información facilitada. A estos valores hay que añadir la memoria del contexto en funcionamiento (KV cache), no cuantificada.
- Para el modelo en precisión completa (~12B parámetros) harían falta del orden de 24 GB de VRAM en float16, aunque este dato no está declarado y es una estimación.
- GPU recomendadas: no se especifican. Por tamaño de las cuantizaciones principales, modelos como RTX 3060 de 12 GB o RTX 4070/4090 son candidatos razonables para Q4_Q5, pero no hay confirmación del autor.
- Cabe en GPU de consumo: sí, en cuantizaciones de 2 a 4 bits con GPUs de 8-12 GB de VRAM; también puede ejecutarse en CPU con llama.cpp si se dispone de RAM suficiente (del orden del tamaño de fichero más contexto).
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, etc.) por el formato GGUF; vLLM está etiquetado como compatible; el modelo base en transformers/safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/spellbreak-gemma-4-12B-it-uncensored-v2-i1-GGUF | ~11,9B | no disponible | apache-2.0 (con enlace a licencia Gemma 4) | GGUF i1 | Cuantizaciones con imatrix; etiquetas multimodal y razonamiento |
| sillykiwi/spellbreak-gemma-4-12B-it-uncensored-v2 | ~11,9B (asumido mismo base) | no disponible | apache-2.0 | safetensors/transformers (modelo base) | Modelo fuente del ajuste fino "uncensored" |
| mradermacher/spellbreak-gemma-4-12B-it-uncensored-v2-GGUF | ~11,9B | no disponible | apache-2.0 | GGUF estáticas | Versión estática sin imatrix del mismo modelo |

Alternativas de otros autores no disponibles en la información proporcionada. Se indica "no disponible" para modelos comparables de terceros como Gemma base oficial, Llama 3.x 8B/12B o Qwen 2.5 14B, al no haber datos de la búsqueda web en este contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al tratarse de un ajuste "uncensored", puede presentar comportamientos más permisivos que el modelo base.
- Riesgo de alucinación: se aplica el comportamiento general de modelos de ~12B, sin datos de evaluación disponibles para cuantificar.
- Idioma: las etiquetas indican soporte solo de inglés (`language: en`); no se garantiza buen rendimiento en castellano.
- Licencia: apache-2.0 declarada, pero la model card enlaza a la licencia específica de Gemma 4, por lo que conviene revisar esa licencia antes de uso comercial.
- Producción: las cuantizaciones GGUF con bits bajos (Q2, IQ1, IQ2) degradan la calidad; para producción se recomienda partir de Q4_K_S o superior y validar con benchmarks propios.
- El repositorio no incluye los ficheros mmproj necesarios para el uso multimodal; están en el repositorio estático hermano.
- No se ha publicado información sobre el contexto máximo, temperatura de muestreo recomendada ni formato de prompt; consulte la model card del modelo base.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/mradermacher/spellbreak-gemma-4-12B-it-uncensored-v2-i1-GGUF
- Modelo base: https://huggingface.co/sillykiwi/spellbreak-gemma-4-12B-it-uncensored-v2
- Repositorio con cuantizaciones estáticas: https://huggingface.co/mradermacher/spellbreak-gemma-4-12B-it-uncensored-v2-GGUF
- Visor de descargas de mradermacher: https://hf.tst.eu/model#spellbreak-gemma-4-12B-it-uncensored-v2-i1-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ y peticiones de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke, ejemplo): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
