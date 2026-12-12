# hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit

## Resumen

kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit es una cuantizacion nativa en 8 bits para `mlx-lm` del modelo hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored, a su vez una variante "abliterated" y sin censura del modelo Kanana 2 de 30B. El autor de esta build es hletrd, que publica la version cuantizada con quantizacion afin de 8 bits y grupo de 64 (g64) sobre todos los pesos cuantizables, generando un repositorio de 32,8 GB (32,79 GB segun la model card). El modelo base emplea una arquitectura Mixture of Experts (MoE) de tipo deepseek_v3 con 30.670.815.104 parametros totales.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un MoE de 30B en hardware Apple Silicon mediante MLX con una perdida de fidelidad muy baja respecto al modelo BF16 de referencia (KL medio de 0,008649 en tres conjuntos de evaluacion); por otro, documenta el proceso de "abliteration" aplicado al modelo original, que elimina los mecanismos de rechazo, con las implicaciones eticas y de licencia que ello conlleva. El modelo esta orientado a generacion de texto y conversacion, con soporte declarado de coreano e ingles.

El contexto maximo, el numero de parametros activos y los detalles del dataset de entrenamiento no estan disponibles en la informacion proporcionada. La licencia es la KANANA LICENSE AGREEMENT (etiquetada como `other`), no una licencia open source estandar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo deepseek_v3 (transformer con mezcla de expertos) |
| Parametros totales | 30.670.815.104 (30,67B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine g64 (esta build); el autor publica tambien builds MLX 6-bit OBS y 4-bit OBS |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-license-agreement (etiqueta `other`) |
| Formato de pesos | safetensors (MLX affine, `group_size=64`), 8-bit |
| Tamano del repositorio | 32,8 GB (32,79 GB segun model card) |
| Libreria | mlx-lm (probado con mlx-lm 0.32.2) |
| Modelo base | hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Mixture of Experts del tipo deepseek_v3, segun la etiqueta de arquitectura del repositorio. Esto implica un transformer con capas de atencion y bloques MoE en los que solo una fraccion de los expertos se activa por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano total. El numero de expertos, el numero de expertos activos por token, la dimension oculta y la longitud de contexto no estan disponibles en la informacion proporcionada. El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) por parte del autor hletrd, lo que da lugar a la variante Uncensored.

Esta build concreta no reentrena el modelo: aplica quantizacion afin de 8 bits con grupo de 64 sobre todos los pesos cuantizables, en formato safetensors nativo de MLX, sin sobrecarga de runtime personalizada. La model card reporta una evaluacion de fidelidad frente al modelo BF16 completo en GPU, con un control self-KL de 0,000054, sobre tres conjuntos (WikiText-2 con 80x512, Chat con 33x512 y Held-out con 39x512). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento y respuesta a instrucciones (variante instruct del modelo Kanana 2).
- Generacion de codigo y resolucion de problemas tecnicos, segun el ejemplo de uso de la model card (explicacion de intercambio de claves en criptografia de clave publica).
- Comportamiento sin censura ("uncensored") y con rechazos atenuados ("abliterated"): responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX 8-bit permite ejecutar un MoE de 30B en equipos con memoria unificada amplia (Mac Studio, MacBook Pro con 64 GB o mas), aprovechando la cuantizacion de 32,79 GB y la baja perdida de fidelidad (KL medio 0,008649) para tareas de generacion en local sin GPU dedicada.
- Generacion de texto en coreano: el modelo declara soporte nativo de coreano, por lo que resulta adecuado para asistentes de redaccion, traduccion y resumen de documentacion en ese idioma.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como la eliminacion de direcciones de rechazo afecta a la tasa de respuestas daninas, comparando con el modelo base no modificado.
- Prototipado de chatbots conversacionales: la variante instruct y el pipeline text-generation permiten construir asistentes conversacionales con `mlx_lm.generate` o `mlx_lm.server` en entornos de desarrollo locales.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye resultados comparativos de builds 8-bit, 6-bit OBS y 4-bit OBS, lo que lo convierte en un caso de estudio para medir el impacto de la quantizacion en la fidelidad de un MoE.
- Generacion de codigo y explicaciones tecnicas en ingles: el modelo puede integrarse en flujos de documentacion o asistencia a desarrolladores, con la advertencia de que no hay datos publicados sobre su rendimiento en HumanEval o benchmarks equivalentes.
- Experimentacion con modelos sin censura en entornos controlados: util para pruebas de robustez de filtros y clasificadores de contenido, siempre que se cumplan los terminos de la licencia.

## Benchmarks y rendimiento

La model card reporta unicamente metricas de fidelidad de cuantizacion (KL divergence respecto al modelo BF16) y una comprobacion de respuestas en runtime real (7/7). No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 32,79 GB | 0,009611 (95,43%) | 0,006358 (96,56%) | 0,009979 (96,44%) | 0,008649 | 7/7 |
| MLX 6-bit (OBS) | 25,69 GB | 0,011428 (95,07%) | 0,007866 (96,09%) | 0,013247 (95,83%) | 0,010847 (-5,7% vs RTN) | 7/7 |
| MLX 4-bit (OBS) | 18,59 GB | 0,040426 (91,43%) | 0,029090 (93,19%) | 0,062307 (91,88%) | 0,043941 (-16,2% vs RTN) | 7/7 |

El control self-KL del modelo BF16 de referencia es 0,000054. La build de 8 bits mantiene una fidelidad claramente superior a las builds de 6 y 4 bits, con un KL medio de 0,008649 frente a 0,010847 y 0,043941 respectivamente.

## Requisitos de hardware

- VRAM/memoria estimada: 32,79 GB de pesos en 8-bit; se recomienda al menos 40 GB de memoria unificada para dejar margen al contexto y a los buffers de atencion.
- GPU recomendadas: no aplica GPU CUDA, ya que el formato es MLX y requiere Apple Silicon (serie M). El modelo base BF16 se evaluo en GPU completa, pero esta build no es compatible con CUDA.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo; si en Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio, MacBook Pro M3/M4 Max). En equipos de 32 GB no es viable con holgura.
- Opciones de despliegue: `mlx-lm` (version probada 0.32.2) mediante `mlx_lm.generate` o `mlx_lm.server`; no es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit (este) | 30,67B (MoE) | no disponible | MLX 8-bit g64 | kanana-license-agreement | Hugging Face, solo Apple Silicon |
| kanana-2-30b-a3b-instruct-2601-Uncensored (base) | 30,67B (MoE) | no disponible | BF16 | kanana-license-agreement | Hugging Face, GPU completa |
| Builds MLX 6-bit OBS y 4-bit OBS del mismo autor | 30,67B (MoE) | no disponible | MLX 6-bit / 4-bit | kanana-license-agreement | Hugging Face, solo Apple Silicon |

No se dispone de informacion sobre modelos alternativos de otros autores (mismo tamano o misma tarea) que permita una comparativa de rendimiento de capacidad; los unicos datos comparables son las tres builds de cuantizacion del propio autor.

## Limitaciones y advertencias

- Modelo "abliterated" y "uncensored": se ha eliminado o atenuado el comportamiento de rechazo, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion; el proceso de abliteration puede degradar la coherencia en tareas sensibles.
- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado ni garantizado.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con contextos largos.
- Licencia KANANA LICENSE AGREEMENT (no open source estandar): es necesario revisar los terminos antes de cualquier uso comercial; la licencia puede restringir la redistribucion y el uso en produccion.
- Compatibilidad restringida a Apple Silicon y a `mlx-lm`; no hay soporte para CUDA, vLLM, llama.cpp ni Ollama.
- Sin adopcion verificable: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- El proceso de cuantizacion introduce una desviacion medible (KL medio 0,008649) respecto al BF16; para tareas de alta precision puede ser preferible el modelo base.
- No hay datos publicados sobre tool calling, agentes ni modo de razonamiento, por lo que no deben asumirse estas capacidades en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored
- Licencia (LICENSE en el repositorio): https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/LICENSE
- Aviso legal (NOTICE en el repositorio): https://huggingface.co/hletrd/kanana-2-30b-a3b-instruct-2601-Uncensored-MLX-8bit/blob/main/NOTICE
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
