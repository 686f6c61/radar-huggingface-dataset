# MultAI-Technologies/Qwen4-35B-A3B-16GB-HPTQ

## Resumen

Qwen4-35B-A3B-16GB-HPTQ es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B realizada por MultAI-Technologies mediante su herramienta MultAI NEXUS Edge v0.5.0. La nomenclatura del identificador indica un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos; los metadatos del Hub registran 20.480.458.787 parametros en los pesos. El objetivo declarado es comprimir el modelo base a un artefacto de aproximadamente 16 GB de huella en inferencia, con el fin de ejecutarlo en hardware de consumo.

La cuantizacion emplea el esquema propietario HPTQ-INT4 en modo MoeCompact, con capsulas de expertos comprimidas y alineadas a 256 bytes para los expertos MoE empaquetados en formato tridimensional, ademas de un sidecar de n-gramas PLE en cuantizacion Q4_0 que permanece residente en el host. Esta orientacion a memoria de host y a expertos compactados reduce la VRAM necesaria frente a una cuantizacion INT4 convencional del mismo modelo.

Su relevancia practica reside en que permite desplegar un MoE de gran tamano total con un consumo de memoria compatible con GPUs de gama alta de consumo y, potencialmente, con configuraciones de memoria unificada o inversion de capas en host. La licencia Apache 2.0, heredada del modelo base, facilita el uso comercial. La model card es minima y no documenta datos sobre entrenamiento, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer; metadatos Hub: qwen4_moe |
| Parametros totales | 35B segun el identificador; 20.480.458.787 parametros en los metadatos del Hub |
| Parametros activos | 3B segun el identificador (A3B); no disponible en la model card |
| Longitud de contexto | 16.384 tokens segun el ejemplo de ejecucion (`--max-seq 16384`); no disponible el contexto nativo del modelo base |
| Tipos de cuantizacion | HPTQ-INT4 con MoeCompact (expertos comprimidos alineados a 256 B); sidecar PLE de n-gramas en Q4_0; KV cache con `--kv k4v2` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-16GB-HPTQ.gguf` + `Qwen4-35B-A3B-16GB-HPTQ-ple-ngram.gguf`), con `tokenizer.json` |

Otros datos del repositorio: tamano aproximado de 33,0 GB (incluye todos los archivos), libreria `multai-nexus-edge`, creado el 2027-01-02 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento nuevo, de Qwen/Qwen4-35B-A3B. El modelo base sigue una arquitectura MoE (tag `qwen4_moe`) con expertos enrutados; el proceso de cuantizacion actua especificamente sobre esos expertos: el esquema `MoeCompact` empaqueta los expertos MoE en tensores 3D y los comprime en "capsulas" alineadas a 256 bytes, lo que permite decodificar varios expertos de forma contigua y reduce el trafico de memoria durante el enrutamiento.

El mecanismo HPTQ-INT4 se combina con un sidecar de n-gramas PLE en Q4_0 (efecto equivalente a embeddings de posicion o de predicado segun la propia terminologia del autor, sin detalles publicados) que se mantiene residente en memoria del host, aliviando la GPU. El runtime nexus-edge aplica ademas una cuantizacion de la cache KV con formato k4v2. La model card no informa del numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones del modelo base; esos datos corresponderian al modelo original y no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en modelos MoE con enrutamiento a 3B de parametros activos (segun el identificador), lo que reduce el coste de calculo por token frente a un modelo denso de 35B.
- Razonamiento y generacion de codigo: capacidad esperable del modelo base Qwen4, aunque no hay evaluaciones publicadas en la informacion disponible.
- Contexto de hasta 16.384 tokens en la configuracion de ejemplo del runtime.
- Inferencia con parte de los pesos en memoria de host (`--host-embed`) y cache KV cuantizada (k4v2), pensada para entornos con VRAM limitada.
- Soporte de tool calling, agentes, decodificacion especulativa y multilingue: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: el modelo cabe en una GPU de consumo cuando se usa el formato cuantizado; un desarrollador puede integrar el runtime nexus-edge en el IDE o en un CLI y obtener generacion de codigo y explicaciones con un contexto de hasta 16.384 tokens.
- Resumen y analisis de documentos tecnicos largos: con 16.384 tokens de ventana, un pipeline puede procesar especificaciones, informes o diffs extensos dentro de una sola ventana, evitando fragmentacion agresiva y perdida de contexto entre bloques.
- Prototipado de agentes con requisitos de memoria estrictos: al mantener parte de los pesos en host y compactar los expertos, es viable ejecutar el modelo en una maquina con una GPU de 16-24 GB de VRAM mientras los expertos no activos permanecen en RAM, lo que facilita experimentos de agentes multi-paso sin arrendar instancias cloud.
- Clasificacion y extraccion de informacion estructurada en batch: la combinacion de 3B de parametros activos y memoria reducida permite procesar grandes volumenes de texto en una sola GPU, generando JSON o registros tabulares a partir de documentos.
- Evaluacion academica de tecnicas de cuantizacion para MoE: por su naturaleza experimental (quantizacion HPTQ-INT4 con expertos comprimidos), sirve como objeto de estudio comparativo frente a cuantizaciones INT4 convencionales y MoE sin cuantizar, midiendo perdida de calidad y latencia.
- Despliegue de chat interno sin salida a internet: la licencia Apache 2.0 y el formato GGUF permiten instalarlo en una intranet corporativa para tareas de resumen, redaccion y respuesta a preguntas sobre documentacion interna, sin depender de APIs externas.
- Eduacion y formacion en IA open source: sirve para que estudiantes experimenten con un MoE de 35B en hardware asequible y comprendan el impacto de la cuantizacion selectiva de expertos en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el identificador y la configuracion del repo apuntan a un presupuesto de aproximadamente 16 GB para el modelo cuantizado. El repositorio completo ocupa 33,0 GB, incluyendo artefactos y sidecar. La memoria efectiva durante la inferencia dependera del runtime (parte de los pesos puede residir en host con `--host-embed`) y de la longitud del contexto, dado el KV cache k4v2.
- GPUs recomendadas: cualquier GPU con 16-24 GB de VRAM (RTX 4090, RTX A6000, RTX 5000 Ada) para el grueso de la inferencia; A100 40/80 GB o H100 para mayor throughput y contextos largos. Con memoria unificada grande, tambien es candidato a equipos Apple Silicon de gama alta (no documentado por el autor).
- Cabe en GPU de consumo: si, el propio nombre del modelo (-16GB-) y el runtime nexus-edge con soporte de memoria de host indican viabilidad en GPUs de consumo con 16 GB o mas de VRAM.
- Opciones de despliegue: el runtime oficial es MultAI NEXUS Edge (`nexus-cli`), con wheels precompiladas en https://github.com/MultAI-Technologies-Inc/nexus-edge. El formato GGUF sugiere compatibilidad con llama.cpp u Ollama, aunque la cuantizacion HPTQ/MoeCompact no es estandar, por lo que la compatibilidad con motores genericos no seria inferior a lo que informe el autor. No hay datos sobre vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-16GB-HPTQ (este) | 35B / 3B (identificador; 20,48B en metadatos) | 16.384 tokens (config sample) | Apache 2.0 | GGUF HPTQ-INT4 | Runtime nex us-edge, sidecar PLE Q4_0 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (identificador) | no disponible | Apache 2.0 | safetensors (presumible) | Sin cuantizar; requiere mas VRAM |
| Qwen3-30B-A3B (referencia de la misma familia, generacion anterior) | 30,5B / 3,3B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Alternativa de disponibilidad comunitaria; datos no verificados en esta ficha |
| DeepSeek-V3-Lite / MoE de ~16B activos | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

Advertencia: los datos de las filas de referencia proceden de conocimiento general y no de la informacion proporcionada para esta ficha; deben verificarse antes de su uso publico. Las unicas filas con datos confirmados son el modelo aquí descrito y la referencia de que existe un modelo base Qwen/Qwen4-35B-A3B con la misma identificacion publica.

## Limitaciones y advertencias

- La cuantizacion INT4 agresiva sobre los expertos, aunque sea compactada, introduce degradaciones de calidad no cuantificadas por el autor. No hay evaluaciones que midan la perdida frente al modelo base.
- Todas las capacidades (tool calling, agentes, multilinguismo, razonamiento) se infieren del modelo base y no estan documentadas por el autor de la cuantizacion; usarlas en produccion sin validacion previa es arriesgado.
- Riesgo de alucinacion: no evaluado para esta cuantizacion. El formato INT4 y la cache KV k4v2 pueden incrementar ligeramente el error en tareas de precision.
- La compatibilidad con herramientas de terceros (llama.cpp, vLLM, Ollama) no esta garantizada: el esquema `MoeCompact` y el sidecar PLE son propietarios del runtime nexus-edge.
- Uso comercial: permitido por la licencia Apache 2.0, pero conviene revisar que la cuantizacion no altere terminos del modelo base Qwen y que el runtime nexus-edge tenga su propia licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y se creo el mismo dia que esta ficha: no hay evidencia de madurez ni de uso en produccion.
- No se dispone de idiomas soportados ni de un analisis de sesgos; los modelos de la familia Qwen muestran sesgos hacia el chino y el ingles segun la documentacion publica del modelo base, dato no confirmado aquí.
- No se especifica el contexto nativo del modelo base, por lo que 16.384 tokens podria ser una restriccion del runtime y no del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MultAI-Technologies/Qwen4-35B-A3B-16GB-HPTQ
- Repositorio del runtime nexus-edge: https://github.com/MultAI-Technologies-Inc/nexus-edge
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o demo: no disponible en la informacion proporcionada.
