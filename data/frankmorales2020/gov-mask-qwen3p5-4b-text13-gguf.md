# frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf

## Resumen

gov-mask-qwen3p5-4b-text13-gguf es una distribucion en formato GGUF de los checkpoints del metodo gov_mask, un experimento de aprendizaje continuo sobre el modelo base Qwen/Qwen3.5-4B. El autor, frankmorales2020, entrena un flujo de 13 tareas de clasificacion de texto aplicando adaptadores LoRA de rango r por tarea sobre una base congelada compartida, de modo que el olvido catastrofico es cero por construccion: cada tarea dispone de su propio adaptador y las anteriores nunca se modifican.

El paquete incluye la base cuantizada en F16, Q8_0 y Q4_K_M, un adaptador LoRA en float32 por cada una de las 13 tareas y las cabezas lineales de clasificacion en `heads.pt`. La evaluacion reportada por el autor con llama-cpp-python 0.3.38 sobre CUDA muestra una precision media por tarea de 87,27 con F16, 87,23 con Q8_0 y 87,13 con Q4_K_M, frente a 87,25 del checkpoint certificado, con diferencias absolutas maximas de 0,40, 0,60 y 0,90 puntos respectivamente.

Es relevante porque demuestra que un esquema de adaptadores por tarea puede reproducirse en llama.cpp con perdida de precision marginal, lo que abre la puerta a desplegar clasificadores multi-tarea sobre una unica base cuantizada. El alcance es deliberadamente limitado: solo admite despliegue con identificador de tarea (task-ID), no dispone de enrutador sin tarea y no es un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), con adaptadores LoRA de rango r por tarea y cabezas lineales de clasificacion |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso fija `n_ctx=256` y el entrenamiento usa 128 tokens como maximo |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (base); adaptadores en float32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; se remite a la licencia de Qwen/Qwen3.5-4B |
| Formato de pesos | GGUF (base y adaptadores), `heads.pt` en PyTorch |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.326 millones de parametros. Sobre esa base congelada, el metodo gov_mask entrena un flujo de 13 tareas de clasificacion de texto de forma secuencial, asignando a cada tarea un cambio exacto de rango r que se materializa como un adaptador LoRA independiente. La base compartida no se modifica entre tareas, por lo que el olvido catastrofico es nulo por construccion: las tareas anteriores conservan intactos sus adaptadores.

La clasificacion final no la realiza una cabeza generativa, sino 13 cabezas lineales almacenadas en `heads.pt`. Cada cabeza recibe un vector de 5120 dimensiones construido concatenando la media de los embeddings finales por token y el embedding del ultimo token (2 x 2560), y produce los logits de clase de la tarea correspondiente. El entrenamiento usa secuencias de como maximo 128 tokens sin tokens especiales. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

La innovacion tecnica principal es la separacion limpia entre base cuantizada y adaptadores por tarea, junto con la verificacion de que la cuantizacion Q4_K_M degrada la precision media solo 0,12 puntos frente al checkpoint certificado. El autor advierte de un detalle de implementacion: con `embedding=True`, llama-cpp-python 0.3.38 reserva una ranura de estado recurrente por posicion de batch para Qwen3.5 (unos 13 GB adicionales), lo que se evita forzando `llama_max_parallel_sequences` a 1 antes de instanciar `Llama`.

## Capacidades

- Clasificacion de texto multi-tarea: 13 tareas de clasificacion entrenadas de forma secuencial, cada una con su adaptador y su cabeza lineal.
- Despliegue con identificador de tarea: el usuario selecciona explicitamente el adaptador de la tarea deseada; no existe enrutamiento automatico.
- Inferencia en llama.cpp: la base GGUF y los adaptadores LoRA en float32 se cargan con llama-cpp-python.
- Extraccion de embeddings finales por token sobre los que se aplican las cabezas en Python.
- Cuantizacion flexible: la misma base sirve en F16, Q8_0 y Q4_K_M con perdida de precision documentada.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio segun la informacion disponible.
- No se documentan capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Clasificacion de documentos administrativos: con el adaptador de la tarea correspondiente, el modelo asigna etiquetas a textos de hasta 128 tokens usando la base Q4_K_M, lo que permite procesar lotes en una GPU de consumo.
- Moderacion de contenido por categorias: cada tarea del flujo puede corresponder a una taxonomia distinta (toxicidad, spam, tematica) y desplegarse con su adaptador sin reentrenar la base.
- Enrutamiento de tickets de soporte: la cabeza lineal de la tarea de clasificacion asigna cada ticket a una cola concreta a partir de los embeddings finales, con latencia baja al operar sobre secuencias cortas.
- Etiquetado de datos a escala: la base Q8_0 con adaptadores float32 reproduce practicamente la precision del checkpoint certificado, lo que la hace adecuada para preetiquetar corpus antes de revision humana.
- Investigacion en aprendizaje continuo: el paquete permite reproducir el experimento de 13 tareas y verificar la ausencia de olvido catastrofico comparando adaptadores por tarea.
- Validacion de cuantizacion: sirve como caso de estudio para medir la degradacion de precision entre F16, Q8_0 y Q4_K_M en un flujo multi-tarea concreto.
- Despliegue en entornos con VRAM limitada: la base Q4_K_M mas un unico adaptador reduce el footprint frente a mantener 13 modelos completos.

## Benchmarks y rendimiento

Precision por tarea (media sobre 13 tareas, conjunto de test) reportada por el autor con llama-cpp-python 0.3.38 sobre CUDA y adaptadores en float32:

| Seed | Base | Precision GGUF | Precision checkpoint | Diferencia media | Diferencia absoluta maxima | Ultima tarea |
|---|---|---|---|---|---|---|
| 125 | F16 | 87,27 | 87,25 | +0,02 | 0,40 | 92,40 |
| 125 | Q8_0 | 87,23 | 87,25 | -0,02 | 0,60 | 92,50 |
| 125 | Q4_K_M | 87,13 | 87,25 | -0,12 | 0,90 | 92,10 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la base Q4_K_M de un modelo de 4.326 millones de parametros ocupa del orden de 2,5 a 3 GB; Q8_0 alrededor de 4,5 a 5 GB; F16 en torno a 8,5 a 9 GB. Los adaptadores float32 anaden una cantidad marginal por tarea.
- Advertencia de memoria: con `embedding=True`, llama-cpp-python 0.3.38 reserva unos 13 GB extra para estados recurrentes de Qwen3.5; debe forzarse `llama_max_parallel_sequences` a 1 antes de crear la instancia.
- GPU recomendadas: cualquier GPU con al menos 8 GB para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas segun la cuantizacion.
- Cabe en GPU de consumo: si, en Q4_K_M y Q8_0 con GPUs de 8 GB o mas, siempre que se aplique la correccion de memoria indicada.
- Opciones de despliegue: llama.cpp y llama-cpp-python; no se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| gov-mask-qwen3p5-4b-text13-gguf | 4.326 millones | no disponible (uso con 128 tokens) | Clasificacion multi-tarea con adaptadores LoRA por tarea | no disponible | GGUF + heads.pt |
| Qwen/Qwen3.5-4B (base) | 4.326 millones | no disponible | Modelo generativo de proposito general | licencia de Qwen | safetensors y derivados |
| frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13 | 4.326 millones | no disponible | Checkpoint certificado con enrutador sin tarea | no disponible | safetensors |

La comparacion con alternativas de la misma categoria (clasificadores multi-tarea con adaptadores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo admite despliegue con identificador de tarea: no hay enrutador sin tarea; el modelo gov_mask_tf5 requiere caracteristicas de capas intermedias congeladas y salidas de bloque de todos los modelos de tarea, y no funciona en llama.cpp.
- Las cabezas de clasificacion son capas lineales aplicadas en Python sobre los embeddings por token, no forman parte del grafo GGUF.
- Longitud de entrada muy corta: el entrenamiento usa como maximo 128 tokens sin tokens especiales; entradas mas largas pueden degradar la precision.
- Dependencia de la version de llama-cpp-python: el comportamiento descrito se verifico con 0.3.38 y puede cambiar en versiones posteriores.
- Riesgo de alucinacion no aplicable en sentido estricto al ser un clasificador, pero si existe riesgo de etiquetado erroneo en dominios alejados de los datos de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; heredables de Qwen/Qwen3.5-4B y del corpus de las 13 tareas.
- Licencia no declarada en la model card: el autor remite a la licencia de Qwen/Qwen3.5-4B, por lo que el uso comercial queda sujeto a verificar esa licencia.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-qwen3p5-4b-text13-gguf
- Checkpoints originales y certificacion: https://huggingface.co/frankmorales2020/gov-mask-tf5-qwen3p5-4b-text13
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
- llama.cpp: https://github.com/ggml-org/llama.cpp
