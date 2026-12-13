# mradermacher/fixit-4b-sft-GGUF

## Resumen

fixit-4b-sft-GGUF es la version cuantizada en formato GGUF del modelo fixit-4b-sft, un ajuste fino supervisado (SFT) de la familia Qwen3 orientado a la correccion automatica de errores en codigo (bug fixing). El modelo original lo desarrolla SGIHACK en el contexto de la competicion White Circle Halo, y esta version cuantizada la publica mradermacher, un autor habitual de cuantizaciones GGUF en Hugging Face. El modelo base pesa aproximadamente 4.022 millones de parametros (4B), lo que lo situa en la gama compacta de modelos de codigo.

La relevancia de esta ficha radica en que ofrece un modelo especializado en tareas de reparacion de codigo con un tamano contenido, pensado para ejecutarse en hardware de consumo mediante cuantizacion. Al derivar de Qwen3, hereda la arquitectura transformer decoder-only de dicha familia, aunque la model card no detalla la longitud de contexto ni los datos de entrenamiento mas alla de la referencia al dataset SGIHACK/fixit-0.5b-data.

Esta version GGUF incluye doce variantes de cuantizacion estaticas (desde Q2_K hasta f16), con tamanos que van de 1,8 GB a 8,2 GB, lo que facilita el despliegue en entornos con recursos limitados. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales. No se dispone de informacion publicada sobre benchmarks ni de detalles tecnicos del entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, segun tags) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen3, es decir, un transformer decoder-only con atencion por causalidad. El tag "qwen3" en la model card confirma esta ascendencia, aunque no se detallan en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni la ventana de contexto exacta. Al tratarse de un modelo de 4B parametros, se espera una configuracion compacta adecuada para inferencia en GPU de consumo, pero los detalles concretos no estan publicados en la informacion proporcionada.

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre el dataset SGIHACK/fixit-0.5b-data, orientado a tareas de correccion de bugs y generacion de codigo. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la naturaleza SFT del ajuste y a su especializacion en bug fixing.

## Capacidades

- Generacion de codigo y correccion automatica de errores (bug fixing), segun los tags "code" y "bug-fixing".
- Razonamiento sobre fragmentos de codigo para identificar y reparar defectos.
- Conversacion multi-turno (tag "conversational").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (idioma declarado "en").
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de bugs en pipelines de CI: el modelo puede recibir un fragmento de codigo con errores y devolver una version corregida, integrándose como paso de pre-revision antes de la ejecucion de tests.
- Asistencia en revision de pull requests: dado su enfoque en bug fixing, puede señalar defectos evidentes en el codigo propuesto y sugerir parches, reduciendo la carga de revision manual.
- Generacion de parches en herramientas de desarrollo: integrado en un IDE o en un bot de repositorio, puede proponer correcciones sobre lineas concretas a partir del contexto del fichero.
- Educacion y aprendizaje de programacion: el modelo puede explicar errores comunes y proponer correcciones, util en entornos de formacion con estudiantes.
- Automatizacion de tareas de mantenimiento de codigo legacy: puede detectar patrones erroneos recurrentes y proponer sustituciones consistentes en bases de codigo antiguas.
- Prototipado rapido en local: gracias a las cuantizaciones Q4_K_S y Q4_K_M (2,5-2,6 GB), puede ejecutarse en portatiles con GPU modestas para pruebas de concepto de correccion de codigo sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 1,8 GB; Q4_K_M aproximadamente 2,6 GB; Q8_0 aproximadamente 4,4 GB; f16 aproximadamente 8,2 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para las cuantizaciones Q4 y Q5, una RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) es suficiente; para Q8_0 y f16, se recomienda RTX 4090 (24 GB) o GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs consumer con 8 GB o mas de VRAM; f16 requiere al menos 10-12 GB libres.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos motores habria que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fixit-4b-sft-GGUF | 4B | no disponible | Apache 2.0 | GGUF | Especializado en bug fixing, basado en Qwen3 |
| Qwen2.5-Coder-3B | 3B | 32K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Modelo generalista de codigo de Alibaba |
| Qwen2.5-Coder-7B | 7B | 32K (tipico en la familia) | Apache 2.0 | safetensors, GGUF | Mayor capacidad, requiere mas VRAM |
| CodeLlama-7B | 7B | 16K | Llama 2 custom | safetensors, GGUF | Enfocado a codigo, licencia mas restrictiva |

Nota: los datos de contexto y rendimiento de los modelos comparados son orientativos y pueden variar; no se dispone de benchmarks del modelo fixit-4b-sft para una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset especifico (fixit-0.5b-data) puede heredar sesgos de dicho corpus.
- Riesgo de alucinacion: como todo modelo generativo de 4B, puede producir correcciones plausibles pero incorrectas; se recomienda validar los parches con tests automatizados antes de aplicarlos.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles; no se especifica la longitud de contexto, lo que impide garantizar el manejo de ficheros muy extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base SGIHACK/fixit-4b-sft y del dataset de entrenamiento.
- Caveats para produccion: al ser una cuantizacion estatica, las versiones Q2_K y Q3 pueden degradar la calidad de las correcciones; para produccion se recomienda Q4_K_M o superior. No hay benchmarks publicados que respalden el rendimiento en tareas reales, por lo que se aconseja una evaluacion propia antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/fixit-4b-sft-GGUF
- Modelo base: https://huggingface.co/SGIHACK/fixit-4b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/SGIHACK/fixit-0.5b-data
- Pagina de resumen y descargas del autor: https://hf.tst.eu/model#fixit-4b-sft-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
