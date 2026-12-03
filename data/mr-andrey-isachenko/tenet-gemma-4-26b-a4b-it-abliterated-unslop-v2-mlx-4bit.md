# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del fine-tune Tenet-26B-A4B-Gemma4-Unslop-v2, que a su vez deriva del modelo multimodal google/gemma-4-26B-A4B-it. Lo desarrolla mr-andrey-isachenko, un laboratorio de investigacion independiente de una sola persona, y esta pensado para ejecutarse de forma nativa en Apple Silicon mediante las librerias mlx, mlx-lm y mlx-vlm. El modelo combina una arquitectura MoE (Mixture of Experts) con capacidad de vision, y ha sido sometido a un proceso de "abliteracion" y "deslop" (eliminacion de rechazos y de respuestas genericas) mediante lo que el autor denomina motor Lancet.

El modelo resuelve el problema de desplegar un modelo multimodal de ~25.800 millones de parametros en hardware de consumo Apple con un presupuesto de memoria contenido: gracias a la receta Strata-MLX de precision mixta, el checkpoint ocupa 17,188 GB con una media de 5,118 bits por peso, manteniendo los routers MoE y la torre de vision en BF16 para preservar la calidad. Es relevante ahora porque demuestra que es posible conservar las capacidades de razonamiento, matematicas e instrucciones de un modelo grande tras una cuantizacion agresiva, a costa de un mayor peso en disco que una conversion uniforme a 4 bits.

La ficha se centra en la version MLX 4-bit, si bien el autor publica una escalera de cuantizaciones GGUF (protegidas con CKA) para entornos CUDA, Linux y Windows con llama.cpp u Ollama. La licencia es Apache 2.0 y los idiomas declarados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (~25,8 mil millones) |
| Parametros activos | 4B (sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit con receta Strata-MLX de precision mixta (media 5,118 bpw); routers MoE y torre de vision en BF16; capas quirurgicas CKA en 6-bit; expertos "frios" en 4-bit. Escalera GGUF disponible en repo aparte |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 17,2 GB de repo; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 25,8 mil millones de parametros totales y 4 mil millones activos por token, con una torre de vision que lo convierte en un modelo image-text-to-text. Sobre esa base, el autor aplica un fine-tune quirurgico denominado Lancet, orientado a eliminar el comportamiento de rechazo (de-refusal) y las respuestas genericas o de relleno (de-slop). Los datasets declarados en la model card son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento con pares de contraste, evaluacion tipo arena y refuerzo con SQL de incidentes. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del corpus.

La innovacion tecnica principal de esta version es la receta de cuantizacion Strata-MLX, que en lugar de aplicar un 4-bit uniforme con mlx_lm.convert conserva a mayor precision las partes fragiles: los pesos de enrutamiento (ffn_gate_inp) y los expertos compartidos (shared_expert) quedan sin cuantizar en BF16 para que los logits de enrutamiento sean identicos a los de la cirugia; el proyector multimodal y el codificador de vision se mantienen en BF16; las capas cuyas activaciones portan el subespacio de de-refusal y de-slop se conservan en 6-bit; y solo los expertos y MLP restantes se comprimen a 4-bit. El resultado es una media de 5,118 bpw y un tamano total de 17,188 GB. El autor afirma que esta receta preserva la supresion de la cirugia mejor que una conversion uniforme del mismo tamano.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento matematico y resolucion de problemas (MATH-500, GSM8K).
- Seguimiento de instrucciones con formato estricto (IFEval).
- Comprension de imagenes y documentos visuales: descripcion de graficos, tablas e imagenes (pipeline image-text-to-text).
- Capacidad multimodal gracias a la torre de vision conservada en BF16.
- Comportamiento "desinhibido": el proceso de abliteracion reduce los rechazos ante peticiones que el modelo base declinaria.
- Soporte multilingue en ingles, chino y ruso.
- Ejecucion nativa en Apple Silicon mediante mlx-vlm y mlx-lm.
- Tool calling y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Modo de razonamiento extendido (thinking): no confirmado en la informacion disponible.

## Casos de uso

- Analisis de graficos y documentos en local: el modelo puede recibir una imagen de un grafico o una captura de tabla y generar una descripcion o extraccion estructurada, aprovechando la torre de vision conservada en BF16 y ejecutandose integramente en un Mac sin enviar datos a la nube.
- Asistente de razonamiento matematico en escritorio: con un 0,87 en MATH-500, es adecuado para resolver problemas paso a paso en cuadernos o herramientas de estudio que corran sobre mlx-lm en Apple Silicon.
- Generacion de SQL y analisis de incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento orientado a consultas SQL en contextos de incidentes; encaja en herramientas internas de diagnostico que traducen lenguaje natural a consultas.
- Chat conversacional sin filtros excesivos para investigacion: la abliteracion reduce los rechazos, lo que resulta util en entornos de investigacion sobre seguridad, red teaming o generacion de contenido creativo sin restricciones excesivas.
- Prototipado rapido en LM Studio: al estar disponible en LM Studio como pesos MLX 4-bit, permite probar un MoE multimodal de 26B en un portatil Apple sin configuracion de servidores.
- Procesamiento multilingue EN/ZH/RU: util para traduccion asistida o resumen de documentos en esos tres idiomas en flujos locales.
- Evaluacion de recetas de cuantizacion: sirve como referencia practica para investigadores que quieran comparar precision mixta Strata-MLX frente a 4-bit uniforme en tareas de instrucciones y matematicas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos sobre el checkpoint padre FP8 y que la conversion Strata-MLX 4-bit afirma retener dentro del ruido de medida; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy (zero-shot) | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint MLX 4-bit ocupa 17,188 GB en disco; para inferencia conviene disponer de al menos 18-20 GB de memoria unificada para pesos y overhead, y mas si se usan contextos largos.
- Hardware objetivo: Apple Silicon (M-series) con memoria unificada suficiente; el modelo esta disenado para mlx, mlx-lm y mlx-vlm.
- GPU consumer: no aplica de forma nativa, ya que MLX solo corre en Apple Silicon; para RTX 4090, A100 o H100 hay que usar la escalera GGUF del autor con llama.cpp u Ollama.
- Opciones de despliegue: mlx-vlm (vision), mlx-lm (texto), LM Studio (buscar el nombre del modelo y cargar los pesos MLX 4-bit); para CUDA/Linux/Windows, llama.cpp u Ollama con los GGUF oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit | 25,8B totales / 4B activos | no disponible | Apache 2.0 | MLX safetensors 4-bit (5,118 bpw) | Fine-tune abliterado/deslop, vision, solo Apple Silicon |
| google/gemma-4-26B-A4B-it (base) | 25,8B totales / 4B activos | no disponible | Gemma (terminos propios) | safetensors BF16 | Modelo original sin abliterar ni cuantizar; referencia de calidad |
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF | 25,8B totales / 4B activos | no disponible | Apache 2.0 | GGUF (escalera CKA) | Misma cirugia, para llama.cpp/Ollama en CUDA/Linux/Windows |
| Tenet-26B-A4B-Gemma4-Unslop-v2 (padre FP8) | 25,8B totales / 4B activos | no disponible | Apache 2.0 | safetensors FP8 | Checkpoint de referencia sobre el que se midieron los benchmarks |

## Limitaciones y advertencias

- La abliteracion elimina o reduce los mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o inseguro; no es recomendable para aplicaciones de cara al publico sin moderacion adicional.
- El proceso de "deslop" y la cuantizacion pueden degradar sutilmente la coherencia en tareas largas o de razonamiento complejo; los benchmarks son declarados por el autor y no verificados de forma independiente.
- GSM8K estricto (0,43) y MMLU-Pro (0,25) son valores bajos en comparacion con modelos frontier, lo que sugiere limitaciones en aritmetica sencilla y conocimiento general amplio.
- Solo se declaran tres idiomas (en, zh, ru); el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La version MLX esta atada a Apple Silicon; no se puede ejecutar en CUDA sin recurrir a la escalera GGUF separada.
- El autor es un laboratorio independiente de una persona; no hay garantias de soporte, mantenimiento ni auditoria externa.
- La licencia Apache 2.0 se aplica a esta conversion, pero conviene revisar los terminos del modelo base Gemma de Google antes de un uso comercial.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de SQL o datos estructurados debe validarse la salida.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de cargas con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-MLX-4bit
- Modelo padre (FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Escalera GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
