# bikramjitsarkar/V-AI-35B-A3B

## Resumen

V-AI-35B-A3B es un modelo de lenguaje causal con codificador de vision, desarrollado por Vikramjit Sarkar, que consiste en un ajuste fino del modelo Qwen/Qwen4-35B-A3B. Emplea una arquitectura de mezcla de expertos (MoE) con 256 expertos y 8 activos, 40 capas y una ventana de contexto de 1.048.576 tokens. Segun la model card, el modelo tiene 35.000 millones de parametros con 3.000 millones activados, a los que se suman 20.000 millones en embeddings n-gram y 2.000 millones en un modulo MTP; los metadatos del Hub reportan 56.823.261.843 parametros totales en los pesos.

El modelo esta orientado a programacion, uso de herramientas y razonamiento multimodal (entrada de imagen y texto), con enfasis declarado en un modo de pensamiento mas breve y limpio que el del modelo base. Su relevancia actual radica en que se distribuye bajo licencia Apache 2.0, con pesos en FP8 y variantes GGUF de 4 y 8 bits, pensado para ejecucion local sin suscripciones ni envio de codigo a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal con codificador de vision; mezcla de expertos (MoE), 256 expertos con 8 activos, 40 capas |
| Parametros totales | 35.000 millones (model card); 56.823.261.843 (metadatos del Hub: incluye 20.000 millones de parametros de embedding n-gram y 2.000 millones de MTP) |
| Parametros activos | 3.000 millones (segun model card) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP8 (repositorio principal); GGUF de 4 y 8 bits en repositorio separado |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en V-AI-35B-A3B-GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4-35B-A3B: transformer de mezcla de expertos con 256 expertos por capa y 8 activos, 40 capas, decodificacion con prediccion multi-token (MTP) y un codificador de vision para entradas imagen-texto. Incluye ademas 20.000 millones de parametros en un mecanismo de embeddings n-gram. El ajuste se realizo sobre los pesos FP8 con una LoRA de rango 32, que posteriormente se fusiono en el modelo completo.

El entrenamiento se baso en 474 ejemplos verificados, todos generados localmente por el modelo base. Para las tareas de codigo se seleccionaron problemas que el modelo resolvia entre 1 y 3 veces de cada 4 y se entrenaron las respuestas que superaban los tests; cuando habia varias respuestas correctas se conservo la de longitud intermedia. Las tareas de programacion proceden de los splits train, validation y prompt de MBPP (CC BY 4.0) y se anadieron tareas multietapa reales de web, navegador y archivos. La plantilla de chat, el tokenizador y los ficheros del procesador se modificaron para desactivar por defecto la conservacion del razonamiento previo, y el control de pensamiento se realiza con el parametro `reasoning_effort` (valores `high`, `low` y `off`).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (`high` por defecto, `low` y `off`).
- Generacion de codigo orientada a problemas dificiles y correccion de errores.
- Llamada a herramientas (tool calling / function calling) para agentes de programacion, tareas web, de navegador y de sistema de archivos.
- Razonamiento multimodal: admite imagenes como entrada (capturas de pantalla, disenos, fotografias) junto a texto.
- Resolucion de tareas de varios pasos en entornos de agente.
- Capacidades multilingues limitadas: el modelo declara solo ingles.
- Contexto muy largo (1.048.576 tokens) para lectura de repositorios, documentos extensos o conversaciones largas.
- Decodificacion especulativa mediante el modulo MTP incluido (2.000 millones de parametros), lo que acelera la generacion en servidores compatibles.

## Casos de uso

- Asistente de programacion en local: integrado en un IDE mediante el servidor compatible con vLLM o SGLang, el modelo puede resolver tareas de codigo dificiles y corregir errores sin enviar el codigo a servicios externos, gracias a la licencia Apache 2.0 y a la ejecucion sobre hardware propio.
- Agente de desarrollo con tool calling: conectado a herramientas de terminal, sistema de archivos, navegador y busqueda web para ejecutar tareas multietapa; su entrenamiento incluye tareas reales de web, navegador y archivos.
- Revision de capturas de pantalla y disenos: al aceptar imagenes, puede revisar capturas de una interfaz, discriminar defectos visuales o generar codigo HTML/CSS a partir de una maqueta.
- Analisis de repositorios completos: la ventana de 1.048.576 tokens permite cargar varios ficheros fuente, documentacion y trazas de error en un solo prompt para depuracion de fallos que atraviesan varios modulos.
- Generacion de aplicaciones pequenas de una sola pasada: la model card documenta ejemplos de juego arcade, escena 3D y aplicacion de presupuesto generados con un unico prompt en el primer intento.
- Procesamiento por lotes de codigo en CI: con los pesos FP8 o GGUF en un servidor vLLM o llama.cpp, se puede usar el modelo para generar pruebas unitarias, sugerencias de correccion o revisiones automaticas en pipelines de integracion continua.
- Atencion al cliente o soporte tecnico en ingles: la longitud de contexto y la capacidad de tool calling permiten mantener conversaciones largas con consulta a sistemas internos, siempre que el uso quede dentro del idioma ingles.

## Benchmarks y rendimiento

La model card indica resultados comparativos entre V-AI-35B-A3B y su modelo base Qwen4-35B-A3B, medidos con los ficheros GGUF de 4 bits de ambos modelos:

| Metrica | V-AI-35B-A3B (4-bit) | Qwen4-35B-A3B (4-bit) |
|---|---|---|
| Tareas de codigo resueltas | 79% | 76% |
| Velocidad de escritura | 187 tokens/s | 177 tokens/s |
| Tiempo total de la bateria de pruebas | 31 minutos | 36 minutos |
| Lectura de prompt largo | 825 tokens/s | 743 tokens/s |

No se publican en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandarizados. La metodologia completa de estas cifras figura en la pagina del repositorio GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta en la documentacion, pero el repositorio principal en FP8 ocupa 60,2 GB; las variantes GGUF de 4 y 8 bits reducen ese tamano para ejecucion local.
- La model card promete ejecucion en PC propio ("runs on your PC") usando los ficheros GGUF de 4 y 8 bits con llama.cpp, LM Studio u Ollama, aunque no indica que GPU concretas son suficientes.
- En un consumo orientativo: un modelo MoE de 35.000 millones de parametros con 3.000 millones activos exige almacenar todos los pesos, por lo que 4 bits exigen una GPU con suficiente memoria para el conjunto de expertos; no hay cifras confirmadas en la informacion disponible.
- Despliegue en servidor: vLLM y SGLang aplican las guias de Qwen4-35B-A3B-FP8, usando `bikramjitsarkar/V-AI-35B-A3B` como nombre de modelo; llama.cpp, LM Studio y Ollama usan V-AI-35B-A3B-GGUF.
- Latencia y rendimiento medidos en la model card con 4-bit GGUF: 187 tokens/s de generacion y 825 tokens/s de lectura de prompt largo, frente a 177 y 743 del modelo base.
- Parametros de muestreo recomendados: `temperature=1.0`, `top_p=0.95`, `top_k=20`; con `temperature=0.6` para codigo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-AI-35B-A3B | 35.000 M (56.823 M en metadatos) | 3.000 M | 1.048.576 | Apache 2.0 | Hugging Face, FP8 y GGUF 4/8 bits |
| Qwen/Qwen4-35B-A3B (base) | 35.000 M | 3.000 M | 1.048.576 | no disponible en la informacion | Hugging Face, FP8 |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a su modelo base, V-AI-35B-A3B anade el ajuste fino con 474 ejemplos verificados de codigo y uso de herramientas, un mejor comportamiento declarado en tareas de codigo (79% frente a 76%) y la desactivacion por defecto de la conservacion del razonamiento previo. Comparte arquitectura, contexto y formato de pesos con el modelo base.

## Limitaciones y advertencias

- Sesgos: el ajuste se realizo con solo 474 ejemplos generados por el propio modelo base, lo que puede reforzar la distribucion y los sesgos de ese modelo y no cubre dominios amplios.
- Riesgo de alucinacion: la model card advierte de que hay que comprobar las respuestas y el codigo importantes antes de confiar en ellos; un ajuste pequeno no elimina errores factuales ni de razonamiento.
- Idiomas: el modelo declara exclusivamente el ingles; su comportamiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Uso comercial: licencia Apache 2.0, permite uso personal y comercial; sin embargo, la procedencia de los datos de MBPP es CC BY 4.0, por lo que conviene verificar atribuciones si se redistribuye.
- Contexto: la ventana de 1.048.576 tokens figura como especificacion, pero no hay datos sobre la calidad de la recuperacion en longitudes extremas ni sobre el coste de memoria en esos casos.
- Evaluacion limitada: no hay benchmarks publicados de MMLU, HumanEval o GSM8K; las cifras disponibles proceden de una bateria propia del autor y de una unica comparacion con el modelo base.
- Repositorio reciente: el modelo se publico el 25 de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, sin validacion externa de la comunidad.
- Capacidades de vision: el repositorio declara la tarea image-text-to-text, pero no se detallan los datos de entrenamiento de vision ni evaluaciones especificas.
- Modificacion del tokenizador y de la plantilla de chat: el comportamiento por defecto de `preserve_thinking` cambia respecto al modelo base, lo que puede afectar a integraciones existentes.

## Enlaces

- Hugging Face (repositorio principal): https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B
- Variante GGUF de 4 y 8 bits: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF
- Repositorio GGUF, resultados y metodo: https://huggingface.co/bikramjitsarkar/V-AI-35B-A3B-GGUF#results
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de vLLM: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Guia de SGLang: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- YouTube del autor: https://www.youtube.com/@IamVikramjit
- GitHub del autor: https://github.com/VikramjitSarkar
- X del autor: https://x.com/VikramjitSarkar
- Discord del autor: https://discord.gg/C2HHMeweh9
