# mradermacher/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo ukisai/Swift-Qwen4-35B-A3B, publicada por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), orientado a razonamiento eficiente en tokens, post-entrenamiento y uso agentico, segun las etiquetas de la model card. La cuantizacion la realiza mradermacher, un publicador habitual de versiones GGUF de modelos abiertos.

El modelo base esta disenado para escenarios donde el coste por token y la eficiencia del razonamiento son criticos, con enfasis en tareas de tipo terminal-bench (uso de terminal y agentes). Al estar en formato GGUF, puede ejecutarse con llama.cpp, Ollama u otros runtimes compatibles con GGUF, lo que facilita su despliegue en hardware consumer y en entornos locales.

Es relevante ahora porque combina una arquitectura MoE con solo ~3B parametros activos (lo que reduce el coste computacional por token) y un enfoque declarado de "thinking" eficiente en tokens, una linea de trabajo creciente en modelos abiertos para agentes y automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun etiquetas de la model card |
| Parametros totales | 56.376.690.560 (metadatos del Hub); denominacion comercial 35B |
| Parametros activos | ~3B (sufijo A3B; no se detalla cifra exacta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mas mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La model card indica que el modelo base es de arquitectura MoE (etiqueta "moe") y pertenece a la familia Qwen4. No se proporcionan detalles sobre numero de expertos, dimension de capas, mecanismo de atencion ni longitud de contexto. Tampoco se especifican datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO).

Las etiquetas de la model card mencionan "reasoning", "efficient-thinking", "token-efficient", "post-training", "agentic" y "terminal-bench", lo que sugiere un post-entrenamiento orientado a razonamiento con bajo consumo de tokens y a tareas de agentes en terminal. No hay informacion tecnica adicional disponible sobre innovaciones concretas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Razonamiento con modo de pensamiento eficiente en tokens (etiquetas "reasoning", "efficient-thinking", "token-efficient"); la model card menciona etiquetas think.
- Uso agentico y tareas de terminal (etiqueta "terminal-bench").
- Capacidad multimodal aparente: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada multimodal en el runtime GGUF, aunque la model card no detalla que modalidades.
- Idiomas: ingles (segun la model card).
- No se documenta explicitamente soporte de tool calling, function calling ni multi-step reasoning mas alla de la etiqueta "agentic".

## Casos de uso

- Agentes de terminal y automatizacion de shell: el modelo esta etiquetado con "terminal-bench" y "agentic", por lo que encaja en pipelines donde un agente ejecuta comandos, interpreta salidas y corrige errores en bucle.
- Razonamiento con presupuesto de tokens ajustado: las etiquetas "token-efficient" y "efficient-thinking" lo hacen adecuado para entornos donde el coste por token importa y se necesita razonamiento sin cadenas excesivamente largas.
- Despliegue local en hardware consumer: al estar cuantizado en GGUF (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB), puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con GPU de gama alta o en configuraciones con RAM abundante.
- Asistentes conversacionales en ingles: la etiqueta "conversational" y el soporte de ingles lo orientan a chatbots tecnicos en ese idioma.
- Prototipado de agentes con tool calling: aunque no se documenta explicitamente el soporte de function calling, el enfoque agentico sugiere su uso en flujos que requieren invocar herramientas; conviene validarlo empiricamente.
- Evaluacion comparativa de tecnicas de razonamiento eficiente: util para investigadores que quieran estudiar el equilibrio entre calidad y consumo de tokens en un MoE de ~3B activos.
- Tareas multimodales basicas: la presencia de mmproj permite experimentar con entrada multimodal en runtimes GGUF, aunque no se detallan las modalidades soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la etiqueta "terminal-bench" sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF): desde ~26 GB (Q2_K) hasta ~60 GB (Q8_0) solo de pesos; anadir margen para contexto KV y overhead del runtime.
- Cuantizaciones recomendadas por el autor: Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) como "fast, recommended"; Q8_0 (60,4 GB) como "fast, best quality"; Q6_K (51,8 GB) como "very good quality".
- GPU recomendadas: no disponibles de forma explicita. Por tamano, Q4_K_M (~37 GB) requiere al menos ~40-48 GB de VRAM para caber completo en GPU (por ejemplo, A100 80 GB, H100, o dos RTX 4090 de 24 GB en configuracion multi-GPU). Las cuantizaciones Q2_K/Q3_K (~26-31 GB) podrian caber en una RTX 4090 de 24 GB solo con offload parcial a RAM.
- Cabe en consumer GPU: no en una sola GPU de 24 GB a partir de Q4; si con offload parcial o en configuraciones multi-GPU. En Q2_K (~26 GB) queda muy justo para una 4090.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el repo base es compatible con transformers. Existe una version i1 (imatrix/weighted) en mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas de la familia Qwen y de modelos MoE abiertos de tamano similar, sin cifras verificadas:

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (este) | ~56,4B (metadatos) / 35B nominal | ~3B | no disponible | apache-2.0 | GGUF, transformers |
| Alternativas MoE abiertas de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han podido identificar alternativas concretas con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- No se documenta la longitud de contexto, lo que impide planificar tareas de contexto largo.
- No hay benchmarks publicados; el rendimiento real en razonamiento, codigo o agentes no esta verificado.
- La model card no detalla el proceso de entrenamiento ni posibles sesgos; cabe esperar sesgos propios de modelos entrenados principalmente en ingles.
- Riesgo de alucinacion no cuantificado; en tareas agenticas con ejecucion de comandos conviene anadir validacion y sandboxing.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar el LICENSE del modelo base.
- El repo ocupa 413 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.
- Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M o superiores.
- El soporte multimodal (mmproj) no esta documentado en detalle; validar antes de usar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Swift-Qwen4-35B-A3B-i1-GGUF
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Swift-Qwen4-35B-A3B-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
