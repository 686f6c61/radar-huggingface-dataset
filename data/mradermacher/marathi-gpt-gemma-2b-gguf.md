# mradermacher/marathi-gpt-gemma-2b-GGUF

## Resumen

`mradermacher/marathi-gpt-gemma-2b-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo `l3cube-pune/marathi-gpt-gemma-2b`, un modelo de lenguaje de 2,5 mil millones de parametros especializado en marati (idioma indoario hablado principalmente en el estado de Maharashtra, India). El trabajo de cuantizacion lo realiza mradermacher, mientras que el modelo base procede del grupo de investigacion L3Cube (Pune).

El modelo parte de la arquitectura Gemma 2B de Google y ha sido ajustado para el idioma marati. Al estar distribuido en GGUF, puede ejecutarse en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles, lo que reduce drasticamente los requisitos de hardware frente a los pesos en precision completa.

Su relevancia radica en cubrir un nicho linguistico poco atendido: el marati cuenta con relativamente pocos modelos abiertos de calidad, y disponer de cuantizaciones GGUF de distintos tamanos (desde 1,3 GB hasta 5,1 GB) facilita su despliegue en entornos con recursos limitados. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 2B) |
| Parametros totales | 2.506.172.416 (aprox. 2,5 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | marati (mr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (tambien existen pesos originales en transformers en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `l3cube-pune/marathi-gpt-gemma-2b` emplea una arquitectura transformer derivada de Gemma 2B, con aproximadamente 2,5 mil millones de parametros. La model card del repositorio cuantizado no documenta el proceso de entrenamiento del modelo base: no se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas del ajuste para marati.

La contribucion de este repositorio es exclusivamente la cuantizacion: mradermacher genera versiones GGUF estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo original. Ademas, existe una variante con cuantizaciones ponderadas/imatrix en `mradermacher/marathi-gpt-gemma-2b-i1-GGUF`, que suele ofrecer mejor calidad por bit que las cuantizaciones estaticas equivalentes.

## Capacidades

- Generacion de texto en marati, idioma principal y unico declarado en los metadatos.
- Razonamiento y generacion de contenido general en marati, heredado de las capacidades del modelo base Gemma 2B ajustado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al marati segun los metadatos (tag `mr`).
- No se documentan capacidades especiales como modo thinking, vision o audio.
- Ejecucion en CPU y GPU mediante llama.cpp y ecosistema GGUF.

## Casos de uso

- Generacion de texto en marati en entornos con hardware modesto: con la cuantizacion Q4_K_M (1,7 GB) el modelo puede ejecutarse en una GPU de consumo o incluso en CPU, generando texto en marati para aplicaciones locales sin conexion.
- Prototipado de asistentes conversacionales en marati: permite validar rapidamente la calidad de respuestas en marati antes de invertir en modelos mayores, gracias a su bajo coste de despliegue.
- Traduccion y redaccion asistida en marati: el modelo puede emplearse para borradores de textos, resumenes o reescritura en marati en flujos de trabajo internos.
- Investigacion linguistica sobre modelos de bajo recurso: sirve como punto de partida para estudiar el comportamiento de modelos ajustados a idiomas indoarios con pocos recursos, comparando cuantizaciones (Q2_K frente a Q8_0) y su impacto en calidad.
- Despliegue en dispositivos edge o Raspberry Pi: la version Q2_K (1,3 GB) o Q3_K_S (1,4 GB) cabe en memoria de dispositivos con 4-8 GB de RAM, habilitando inferencia local en marati.
- Educacion y demos offline: util para demostraciones de IA generativa en marati en aulas o talleres sin acceso a internet ni a GPUs dedicadas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el compromiso entre tamano, velocidad y perplejidad en un caso real de modelo no ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,3 GB (Q2_K) y 5,1 GB (f16) de pesos; anadir margen para el contexto KV-cache (aprox. 0,5-1 GB adicional segun longitud de contexto y backend).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4_K_M o superiores; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. En entornos de servidor, A100 o H100 son innecesarias para este tamano, pero compatibles.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM usando Q4_K_M o Q5_K_M; las cuantizaciones Q2_K y Q3_K_S pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| mradermacher/marathi-gpt-gemma-2b-GGUF | 2,5 B | no disponible | marati | CC-BY-4.0 | GGUF |
| l3cube-pune/marathi-gpt-gemma-2b (base) | 2,5 B | no disponible | marati | CC-BY-4.0 | safetensors (transformers) |
| mradermacher/marathi-gpt-gemma-2b-i1-GGUF | 2,5 B | no disponible | marati | CC-BY-4.0 | GGUF (imatrix) |

No se dispone de datos de rendimiento comparativo con otros modelos de marati en la informacion proporcionada. Como referencia estructural, el modelo se basa en Gemma 2B, por lo que su huella de recursos es comparable a la de otras cuantizaciones GGUF de modelos de 2-3 mil millones de parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 2B y ajustarse a marati, puede heredar sesgos del modelo base y del corpus de ajuste.
- Riesgo de alucinacion: presente como en cualquier modelo de 2,5 B; la ausencia de benchmarks publicados impide cuantificar su fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta orientado exclusivamente al marati (tag `mr`), por lo que su rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir los terminos de atribucion al distribuir el modelo o derivados.
- Caveats para produccion: no hay benchmarks publicados, el modelo tiene pocas descargas (63) y cero likes, lo que sugiere poca validacion comunitaria; las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad de forma notable; no se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo base es de 2024 y su model card no detalla el proceso de entrenamiento, lo que dificulta evaluar su robustez.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/marathi-gpt-gemma-2b-GGUF
- Modelo base: https://huggingface.co/l3cube-pune/marathi-gpt-gemma-2b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/marathi-gpt-gemma-2b-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#marathi-gpt-gemma-2b-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
