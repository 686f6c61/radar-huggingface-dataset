# mradermacher/PrismCode-35B-A3B-v2-GGUF

## Resumen

PrismCode-35B-A3B-v2-GGUF es la version cuantizada en formato GGUF del modelo flintglass/PrismCode-35B-A3B-v2, un modelo de lenguaje especializado en generacion de codigo construido sobre una arquitectura Qwen3 de tipo Mixture of Experts (MoE). El modelo original fue desarrollado por flintglass y este repositorio lo publica mradermacher, un conocido creador de cuantizaciones GGUF para la comunidad de inferencia local. El paquete incluye pesos en multiples precisiones (desde Q2_K hasta Q8_0 y f16) y un proyector multimodal mmproj, lo que sugiere capacidad de vision.

El modelo resuelve el problema de disponer de un asistente de codigo especializado, con enfasis en Python, que pueda ejecutarse en hardware de consumo mediante cuantizacion agresiva. Con 35.505.251.456 parametros totales y un esquema MoE con aproximadamente 3.000 millones de parametros activos (indicado por el sufijo A3B), ofrece un equilibrio entre capacidad y coste computacional por token. El contexto, la composicion exacta del dataset y los detalles de entrenamiento no estan disponibles en la informacion proporcionada.

Su relevancia actual radica en que combina entrenamiento con RLVR/GRPO sobre un corpus de codigo dificil (PrismCode-Hard-Corpus) con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La disponibilidad de cuantizaciones GGUF facilita su despliegue en entornos sin GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base Qwen3 |
| Parametros totales | 35.505.251.456 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La etiqueta qwen3 indica que parte de la familia Qwen3, aunque no se detalla la configuracion exacta de expertos, numero de capas ni dimension del hidden state.

El entrenamiento combina un ajuste sobre el dataset flintglass/PrismCode-Hard-Corpus con tecnicas de RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), orientadas a mejorar la correccion del codigo generado mediante recompensas verificables. La presencia de etiquetas evalplus sugiere evaluacion o entrenamiento con el benchmark EvalPlus. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de SFT previas o DPO. La existencia de un proyector mmproj apunta a un componente multimodal (probablemente vision) integrado en el modelo base, aunque no se detalla su arquitectura.

## Capacidades

- Generacion de codigo, con especial enfasis en Python segun las etiquetas del repositorio.
- Razonamiento orientado a la resolucion de problemas de programacion, reforzado mediante RLVR y GRPO.
- Capacidad multimodal: la presencia de archivos mmproj-Q8_0 y mmproj-f16 indica soporte de entrada de imagenes (vision), aunque no se detalla el alcance.
- Formato conversacional (etiqueta conversational), apto para dialogos multi-turno.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su integracion en servicios de inferencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.

## Casos de uso

- Asistencia de programacion en local: con la cuantizacion Q4_K_S (20,5 GB) el modelo puede ejecutarse en una workstation con GPU de 24 GB o en configuraciones con offload a CPU, sirviendo como copiloto de codigo sin enviar datos a servicios externos.
- Generacion de codigo Python en pipelines de CI/CD: el modelo puede integrarse mediante llama.cpp o servidores compatibles con la API de OpenAI para tareas de autocompletado y generacion de tests, aprovechando su entrenamiento con recompensas verificables.
- Correccion y refactorizacion de codigo: su ajuste sobre un corpus de problemas dificiles lo hace adecuado para tareas de depuracion y mejora de fragmentos de codigo existentes en entornos de desarrollo.
- Prototipado rapido de scripts y utilidades: el bajo numero de parametros activos (aproximadamente 3.000 millones) permite respuestas agiles en hardware modesto, util para generar borradores de scripts de automatizacion.
- Analisis de capturas o diagramas tecnicos: gracias al proyector mmproj, puede procesar imagenes junto con texto, por ejemplo para interpretar diagramas de arquitectura o capturas de errores y proponer correcciones.
- Educacion y formacion en programacion: puede explicar soluciones paso a paso en ingles y generar ejercicios, desplegado en un servidor interno con Ollama o llama.cpp para uso de estudiantes.
- Evaluacion de modelos en investigacion: al ser un MoE con RLVR, sirve como referencia para estudiar el efecto de la cuantizacion en la calidad del codigo generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB para Q4_K_S, alrededor de 37 GB para Q8_0 y cerca de 71 GB para f16 (estimacion a partir de los tamanos de cuantizacion publicados; el resto de variantes no detalla su tamano en la informacion disponible).
- GPU recomendadas: A100 40/80 GB o H100 para precisiones altas (Q8_0, f16); RTX 4090 (24 GB) o RTX 3090 para Q4_K_S y cuantizaciones inferiores.
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM o mas para Q4_K_S; las cuantizaciones Q2_K y Q3_K permiten configuraciones con menos VRAM o con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF y endpoints; vLLM y TGI requeririan los pesos en safetensors del modelo base, no incluidos en este repositorio.
- Latencia y throughput: no disponibles. El esquema MoE con aproximadamente 3.000 millones de parametros activos deberia ofrecer mayor throughput que un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| PrismCode-35B-A3B-v2-GGUF | 35,5B | ~3B | no disponible | apache-2.0 | GGUF |
| Qwen3-30B-A3B (referencia de familia) | ~30B | ~3B | no disponible | apache-2.0 | safetensors/GGUF |
| Modelos densos de codigo ~30B | ~30B | ~30B | no disponible | variable | variable |

La comparacion con Qwen3-30B-A3B se basa en la etiqueta qwen3 del repositorio y en el patron de nomenclatura A3B, pero no se dispone de datos de rendimiento comparativos. No se han identificado en la informacion proporcionada otros modelos especializados en codigo con arquitectura MoE y entrenamiento RLVR directamente comparables.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado principalmente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes, imports erroneos o logica incorrecta que compile pero falle en ejecucion; se recomienda validacion con tests.
- Sesgos: no se documentan sesgos especificos, pero el corpus de entrenamiento puede introducir sesgos hacia determinados estilos de codigo o librerias.
- Contexto: la longitud de contexto no esta disponible, lo que impide garantizar el manejo de repositorios grandes o conversaciones muy largas.
- Cuantizacion: las variantes Q2_K y Q3_K degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datasets utilizados en el entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El repositorio ocupa 199,7 GB, por lo que la descarga completa de todas las cuantizaciones es costosa; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismCode-35B-A3B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismCode-Hard-Corpus
- Pagina de resumen del autor de cuantizaciones: https://hf.tst.eu/model#PrismCode-35B-A3B-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
