# mradermacher/Qwen4-27B-A3B-Coder-GGUF

## Resumen

Qwen4-27B-A3B-Coder-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo ManniX-ITA/Qwen4-27B-A3B-Coder, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) especializado en programacion y flujos de trabajo agenticos. El modelo base deriva de la familia Qwen4 y ha sido sometido a una poda de expertos (expert pruning), lo que reduce el numero de parametros activos a aproximadamente 3.000 millones por token pese a contar con unos 48.100 millones de parametros totales en los pesos. Esta publicado por mradermacher, un conocido autor de cuantizaciones GGUF para llama.cpp, bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizaciones que van desde Q2_K (22,7 GB) hasta Q8_0 (51,6 GB), manteniendo un coste computacional por token bajo gracias a su naturaleza de expertos dispersos. El modelo esta orientado a tareas de generacion de codigo, razonamiento agentico y conversacion tecnica, con soporte para ingles y chino segun los metadatos de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con poda de expertos, basada en transformer |
| Parametros totales | 48.116.926.336 (aproximadamente 48,1 mil millones) |
| Parametros activos | A3B, aproximadamente 3.000 millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (y safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo Mixture of Experts (MoE) con poda de expertos, segun las etiquetas de la model card (`moe`, `pruned`, `expert-pruning`). Esto implica que, partiendo de una arquitectura MoE de mayor tamano, se han eliminado expertos menos relevantes para reducir el numero de parametros activos a unos 3.000 millones por token, manteniendo un total de aproximadamente 48.100 millones de parametros en los pesos. El resultado es un modelo con alta capacidad de representacion pero con un coste de inferencia por token propio de un modelo de 3B, lo que facilita su despliegue en hardware limitado.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base no esta incluida en la informacion proporcionada, y las etiquetas indican especializacion en codigo y programacion agentica (`agentic-coding`, `coding`). Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La presencia de ficheros `mmproj` (multi-modal supplement) sugiere capacidades multimodales, aunque no se especifica el tipo de modalidad soportada.

## Capacidades

- Generacion de codigo y asistencia a la programacion, segun las etiquetas `coding` y `agentic-coding`.
- Razonamiento agentico y flujos de trabajo multi-paso, orientado a tareas de agentes autonomos.
- Conversacion tecnica multi-turno (etiqueta `conversational`).
- Capacidades multimodales inferidas por la presencia de ficheros `mmproj` (Q8_0 y f16), aunque no se detalla la modalidad concreta.
- Soporte multilingue limitado a ingles y chino.
- No se dispone de informacion explicita sobre soporte de tool calling, function calling ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistencia a la programacion en local: el modelo puede generar y completar codigo en entornos de desarrollo integrados (IDE) que consuman GGUF via llama.cpp, aprovechando que solo activa unos 3.000 millones de parametros por token para mantener latencia baja en GPUs de consumo.
- Agentes de codigo autonomos: gracias a su especializacion en `agentic-coding`, puede emplearse en pipelines que requieran descomposicion de tareas, edicion de ficheros y ejecucion de comandos en bucle, con la ventaja de un coste por token reducido.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q4_K_M (31,7 GB) o IQ4_XS (27,3 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones multi-GPU modestas.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen del entorno, lo que resulta adecuado para empresas que no pueden enviar codigo a APIs externas.
- Prototipado de asistentes tecnicos bilingues (ingles-chino): el soporte de ambos idiomas permite construir herramientas de documentacion o soporte tecnico para equipos con presencia en ambos mercados.
- Evaluacion e investigacion de tecnicas de poda de expertos: el modelo sirve como caso de estudio para comparar el rendimiento de un MoE podado frente al modelo original, utilizando las distintas cuantizaciones disponibles para analizar el impacto de la precision en tareas de codigo.
- Integracion en pipelines de CI/CD para revision de codigo: puede desplegarse mediante servidores compatibles con la API de OpenAI (etiqueta `endpoints_compatible`) para analizar diffs y sugerir correcciones de forma automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF): Q2_K 22,7 GB; Q3_K_S 24,4 GB; Q3_K_M 25,6 GB; Q3_K_L 26,7 GB; IQ4_XS 27,3 GB; Q4_K_S 30,6 GB; Q4_K_M 31,7 GB; Q5_K_S 35,1 GB; Q5_K_M 35,7 GB; Q6_K 45,0 GB; Q8_0 51,6 GB. A estos valores hay que anadir la memoria para el contexto KV cache y los ficheros mmproj (0,7-1,0 GB) si se usa la parte multimodal.
- GPU recomendadas: para Q4_K_M (31,7 GB) se requiere al menos una GPU con 32-40 GB de VRAM (A100 40GB, RTX A6000, o dos RTX 4090 de 24 GB en configuracion multi-GPU). Para Q8_0 (51,6 GB) se necesita una A100 80GB, H100 o configuracion multi-GPU.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU. Con dos RTX 4090 (48 GB combinados) se pueden ejecutar cuantizaciones hasta Q6_K (45,0 GB) con contexto limitado; una sola RTX 4090 (24 GB) no es suficiente para ninguna cuantizacion de este modelo.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (a partir de GGUF), y servidores compatibles con la API de OpenAI segun la etiqueta `endpoints_compatible`. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con aproximadamente 3.000 millones de parametros activos, el throughput por token deberia ser comparable al de un modelo denso de 3B, pero no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Coder-GGUF (este) | 48,1B | ~3B (A3B) | no disponible | Apache 2.0 | GGUF |
| Modelo base ManniX-ITA/Qwen4-27B-A3B-Coder | 48,1B | ~3B (A3B) | no disponible | Apache 2.0 | safetensors |
| mradermacher/Qwen4-27B-A3B-Coder-i1-GGUF | 48,1B | ~3B (A3B) | no disponible | Apache 2.0 | GGUF (imatrix) |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada. La diferencia principal entre este repositorio y el modelo base es el formato (GGUF cuantizado frente a safetensors) y la disponibilidad de cuantizaciones con imatrix en el repositorio `i1-GGUF`.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos del modelo. Al estar entrenado principalmente en ingles y chino, el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como todo modelo de lenguaje, puede generar codigo o afirmaciones incorrectas, especialmente en cuantizaciones de baja precision (Q2_K, Q3_K).
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible en la informacion proporcionada. El soporte de idiomas se limita a ingles y chino segun los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, con la obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K_S, Q3_K_M) pueden degradar la calidad del codigo generado; se recomienda Q4_K_M o superior para tareas de programacion en produccion. El modelo ha sufrido poda de expertos, lo que puede afectar a su rendimiento frente al modelo original sin podar. La parte multimodal (mmproj) requiere ficheros adicionales y su soporte depende de la version de llama.cpp utilizada. No se dispone de informacion sobre el modelo base (datos de entrenamiento, contexto, benchmarks) en la documentacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-27B-A3B-Coder-i1-GGUF
- Pagina de resumen y descargas: https://hf.tst.eu/model#Qwen4-27B-A3B-Coder-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
