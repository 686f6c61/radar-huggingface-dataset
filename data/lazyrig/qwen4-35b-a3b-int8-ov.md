# LazyRig/Qwen4-35B-A3B-int8-ov

## Resumen

Qwen4-35B-A3B-int8-ov es una exportacion cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, convertida al formato OpenVINO IR con compresion simetrica de pesos INT8 (esquema weight-only). La publica el usuario LazyRig como artefacto derivado, no el equipo original de Qwen, y su objetivo es permitir la inferencia del modelo base en hardware Intel (CPU, iGPU y, segun la model card, GPU Arc Pro B60) mediante el runtime OpenVINO y OpenVINO GenAI, sin necesidad de GPUs NVIDIA ni de stacks CUDA.

El modelo base es un Mixture-of-Experts de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (de ahi el sufijo A3B), lo que lo situa en la franja de modelos grandes pero con coste de computo por token relativamente bajo. La pipeline declarada es image-text-to-text, es decir, el modelo es multimodal (acepta imagen y texto), y la licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las obligaciones de atribucion de dicha licencia.

La relevancia de esta ficha es doble: por un lado documenta una ruta de despliegue alternativa (OpenVINO) para un MoE multimodal de gran tamano; por otro, advierte de que se trata de un export no verificado con las ruedas publicadas de OpenVINO, probado solo con builds compilados desde fuente en Windows sobre una GPU Intel Arc Pro B60 de 24 GB. El repositorio ocupa 57,2 GB y el export declarado es de 53,33 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer multimodal; el export es un grafo OpenVINO IR |
| Parametros totales | 35.000 millones (35B, segun nomenclatura del modelo base) |
| Parametros activos | aproximadamente 3.000 millones por token (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico weight-only (INT8_SYM, ratio 1.0); tokenizer y detokenizer fuera del alcance de cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (no safetensors ni GGUF); export de 53,33 GiB, repositorio de 57,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, disenado para reducir el coste de inferencia frente a un denso de igual tamano manteniendo capacidad de representacion. La pipeline image-text-to-text indica que incorpora un codificador visual y que acepta entradas de imagen junto con texto, ademas de generacion de texto puro. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo especifico de este repositorio es el proceso de conversion: se parte de la revision BF16 oficial `849378c` del modelo Qwen y se genera un grafo OpenVINO IR mediante Optimum Intel (commit `c38cbc0`), Transformers 5.26.0 y NNCF 3.5.0, aplicando compresion simetrica INT8 a los pesos con ratio 1.0 (todos los pesos cuantizables afectados). Los grafos de tokenizer y detokenizer quedan fuera de la cuantizacion. La model card indica compatibilidad con OpenVINO `2027.0.0-24178-8337366952c` y OpenVINO GenAI `2027.0.0.0-1-ae2e7d87308` y que las pruebas se hicieron en Windows con una Intel Arc Pro B60 de 24 GB usando una build LazyRig v0.43-dev `20261204.22`.

## Capacidades

- Generacion de texto conversacional en formato chat, segun los tags `conversational` del repositorio.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento y respuesta multi-turno, heredado del modelo base Qwen4-35B-A3B.
- Capacidad de codigo y matematicas: no confirmada de forma explicita en la informacion disponible, pero esperable en un modelo de esta familia; debe validarse empiricamente.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Intel sin GPU NVIDIA: el export OpenVINO IR permite ejecutar un MoE de 35B en CPUs Intel, iGPUs y GPUs Arc mediante OpenVINO GenAI, lo que encaja en entornos corporativos con parque Intel homogeneo y sin CUDA.
- Procesamiento de documentos escaneados con componente visual: al ser image-text-to-text, puede recibir imagenes de facturas, formularios o capturas y generar texto estructurado, integrándose en pipelines de digitalizacion.
- Asistente conversacional multimodal en estaciones de trabajo Windows: la model card confirma pruebas en Windows con Arc Pro B60, por lo que es adecuado para prototipos de escritorio con entrada de imagen y dialogo multi-turno.
- Evaluacion comparativa de runtimes: util para medir el rendimiento de OpenVINO frente a vLLM o llama.cpp sobre el mismo modelo base, ya que el export mantiene la semantica del original con pesos INT8.
- Despliegue en edge de gama alta con GPU Arc: una Arc Pro B60 de 24 GB es el hardware validado; sirve para escenarios de inferencia local con requisitos de privacidad donde no se quiere enviar imagenes a la nube.
- Base para fine-tuning o destilacion sobre el modelo original: aunque el export INT8 no es el punto de partida ideal para entrenar, sirve como referencia de comportamiento para validar que las versiones BF16 y cuantizadas producen salidas equivalentes antes de pasar a produccion.
- Investigacion sobre cuantizacion weight-only en MoE multimodales: el repositorio documenta versiones exactas de Optimum Intel, NNCF y OpenVINO, lo que facilita reproducir el proceso y estudiar la degradacion de calidad frente al BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales, y tampoco ofrece cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el export pesa 53,33 GiB en INT8, por lo que la inferencia completa requiere al menos 54 GB de memoria disponible entre VRAM y RAM. En una GPU de 24 GB como la Arc Pro B60 no cabe entero y depende de offloading a memoria del sistema, tal como sugiere la prueba realizada por el autor.
- GPU recomendadas: Intel Arc Pro B60 (24 GB, hardware validado por el autor); GPUs Intel Arc de gama alta con suficiente memoria o configuraciones multi-GPU. No hay validacion documentada en A100, H100 ni RTX 4090 para este export OpenVINO.
- Cabe en GPU de consumo: no de forma completa; un modelo de 35B en INT8 ocupa mas de 50 GB. Solo cabria con offloading parcial o cuantizaciones adicionales no incluidas en este repositorio.
- Opciones de despliegue: OpenVINO y OpenVINO GenAI son las vias soportadas. La model card advierte que se probo con builds compilados desde fuente y que las ruedas publicadas del runtime no estan verificadas para este export. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no consumen OpenVINO IR de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-int8-ov (este) | 35B totales, ~3B activos | no disponible | OpenVINO IR INT8 | Apache-2.0 | Export de terceros, probado solo en Windows con Arc Pro B60 |
| Qwen4-35B-A3B (BF16 original) | 35B totales, ~3B activos | no disponible | safetensors BF16 | Apache-2.0 | Modelo de referencia; requiere ~70 GB en BF16 y stack estandar (Transformers, vLLM) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Export no oficial: lo publica LazyRig, no el equipo Qwen; la calidad y el soporte dependen de un tercero y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- Runtime no verificado: la model card advierte explicitamente de que se probo con OpenVINO y OpenVINO GenAI compilados desde fuente y de que las ruedas publicadas no estan verificadas para este export. En produccion esto implica riesgo de incompatibilidad.
- Validacion limitada: solo se documento una prueba en Windows con Intel Arc Pro B60 de 24 GB; no hay evidencia de funcionamiento en Linux, CPU sin GPU ni otras GPUs.
- Cuantizacion INT8 weight-only: puede producir degradacion de calidad frente al BF16 original, especialmente en tareas de razonamiento, matematicas y percepcion visual; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Memoria: con 53,33 GiB de pesos, el despliegue completo exige offloading o hardware de gran capacidad; no cabe en GPUs de consumo.
- Idiomas y contexto no declarados: el repositorio no especifica idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingue o conversaciones largas sin pruebas propias.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse con el modelo base como referencia.
- Licencia: Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribucion y verificar que el modelo base no imponga restricciones adicionales (la model card enlaza la licencia del repositorio Qwen original).
- Etiquetas think: no se documenta si el modelo base usa etiquetas think ni como se comporta el export al respecto; hay que verificarlo en la practica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int8-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision BF16 de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
- Optimum Intel (commit usado): https://github.com/huggingface/optimum-intel/commit/c38cbc0d79968547d5a1aac43d3432129c5cec1b
