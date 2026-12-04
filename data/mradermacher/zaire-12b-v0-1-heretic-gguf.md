# mradermacher/Zaire-12B-v0.1-heretic-GGUF

## Resumen

Zaire-12B-v0.1-heretic-GGUF es la distribucion en formato GGUF del modelo Zaire-12B-v0.1-heretic, publicado por el usuario mradermacher a partir del modelo base de sh0ck0r. Se trata de un modelo de lenguaje conversacional de aproximadamente 11.900 millones de parametros, derivado de una familia de 12B y sometido a un proceso de "abliteration" o decensurado que elimina los mecanismos de rechazo alineados, orientandolo a roleplay, contenido adulto explicito, terror y violencia.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para inferencia local mediante llama.cpp y derivados (Ollama, LM Studio, etc.). mradermacher ofrece un conjunto completo de cuantizaciones estaticas (desde Q2_K hasta Q8_0) y ficheros mmproj multimodales, lo que sugiere que el modelo base incorpora capacidad de vision.

Su relevancia actual radica en la comunidad de modelos "uncensored" para generacion creativa y roleplay sin restricciones de contenido, un nicho con demanda estable en inferencia local. No obstante, la informacion publica sobre arquitectura, entrenamiento y benchmarks es practicamente inexistente en la model card del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido del uso de transformers y GGUF) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no aplica (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (mmproj), Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo base (numero de capas, atencion, tipo de positional encoding, etc.). Por el tamano (11,9B) y la presencia de ficheros mmproj multimodales, se infiere que el modelo base incorpora un componente de vision, probablemente un proyector multimodal sobre un transformer de texto. No se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

El elemento diferenciador es el proceso de "abliteration" aplicado por sh0ck0r, que consiste en modificar los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento, produciendo un modelo "decensored". La cuantizacion la realiza mradermacher con su pipeline habitual (convert_type hf, quantize_version 2), generando cuantizaciones estaticas sin imatrix; las versiones con imatrix estan en un repositorio separado (i1-GGUF).

## Capacidades

- Generacion de texto conversacional multi-turno orientada a roleplay.
- Contenido creativo adulto explicito (ERP), terror y violencia sin filtros de rechazo.
- Modo instruct/conversacional.
- Capacidad multimodal probable (presencia de ficheros mmproj-f16 y mmproj-Q8_0), aunque no se detalla su alcance.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Idiomas: ingles principalmente; no se confirman capacidades multilingues.
- No se menciona modo "thinking" ni etiquetas think.

## Casos de uso

- Roleplay conversacional local: el modelo puede mantener dialogos multi-turno de personajes sin rechazos, adecuado para aplicaciones de entretenimiento y ficcion interactiva en escritorio.
- Escritura creativa de ficcion adulta o de terror: util para autores que necesitan generar borradores sin las restricciones tipicas de los modelos alineados.
- Prototipado de narrativa interactiva: integrable en motores de historias ramificadas que requieran respuestas sin censura.
- Investigacion sobre alineamiento y abliteration: sirve como caso de estudio de como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) permiten ejecucion en GPUs de 8-12 GB de VRAM, facilitando pruebas locales.
- Generacion de dialogos para videojuegos indie con clasificacion adulta: el modelo puede alimentar NPCs con personalidad en titulos para adultos.
- Experimentacion con modelos multimodales cuantizados: los ficheros mmproj permiten probar entrada de imagen en llama.cpp, aunque el alcance no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~4,9 GB
  - Q3_K_M: ~6,2 GB
  - Q4_K_M: ~7,5 GB (recomendado por el autor)
  - Q5_K_M: ~8,6 GB
  - Q6_K: ~9,9 GB
  - Q8_0: ~12,8 GB
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q4_K_M; RTX 4090 o A100 para Q8_0 y contextos largos.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; conviene sumar 1-3 GB adicionales para la cache KV segun contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python; no se documenta soporte para vLLM o TGI (GGUF no es el formato nativo de estos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zaire-12B-v0.1-heretic (este) | ~11,9B | no disponible | Apache 2.0 | Decensurado, rol/ERP, GGUF |
| Modelos 12B "uncensored" de la comunidad (p. ej. variantes abliterated de Mistral-Nemo 12B) | ~12B | variable (hasta 128K en algunos) | Apache 2.0 | Mismo nicho; contexto y benchmarks no comparables sin datos |
| Modelos 8B abliterated (p. ej. Llama-3-8B abliterated) | ~8B | 8K | Llama 3 | Menor tamano, mas ligero en VRAM |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Contenido explicito, violento y para adultos: no apto para menores ni para uso en productos de consumo general sin moderacion.
- Riesgo elevado de alucinacion y de respuestas incoherentes en contextos largos, agravado por la falta de datos de entrenamiento publicos.
- El proceso de abliteration puede degradar capacidades de razonamiento, instruccion y seguridad; no se han publicado evaluaciones que lo cuantifiquen.
- Idioma limitado al ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas de moderacion de plataformas y legislacion sobre material adulto.
- Longitud de contexto desconocida: conviene validar empiricamente antes de desplegar en produccion.
- No se documenta soporte de tool calling ni de agentes; no recomendable para pipelines automatizados que dependan de function calling.
- La model card no incluye informacion sobre sesgos; se debe asumir presencia de sesgos del corpus de entrenamiento original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zaire-12B-v0.1-heretic-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/Zaire-12B-v0.1-heretic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Zaire-12B-v0.1-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Zaire-12B-v0.1-heretic-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
