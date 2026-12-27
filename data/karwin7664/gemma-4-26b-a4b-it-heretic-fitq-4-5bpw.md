# karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw

## Resumen

karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo ynaru1203/gemma-4-26b-a4b-it-heretic, una variante afinada de la familia Gemma 4 de 26.000 millones de parametros totales con 4.000 millones activos (arquitectura MoE segun la nomenclatura A4B del identificador). El modelo resuelve el problema de ejecutar un modelo multimodal grande en GPUs con solo 16 GiB de VRAM mediante cuantizacion trellis portable que reduce el peso a 15,94 GB con una tasa efectiva de 4,50 bits por peso, manteniendo una longitud de contexto declarada de 256.000 tokens y un tipo de KV en q8.

Su relevancia radica en que el formato .fitq es determinista y hardware-neutro: el mismo archivo funciona en CUDA sm_70+ (incluida la Tesla V100 de 16 GB, objetivo de referencia), sm_80/86/89/90/100/120 y Apple Metal sin reconversion especifica por arquitectura. El autor del checkpoint (karwin7664) lo publica como derivado del trabajo de ynaru1203, con atribucion de licencia Apache-2.0 heredada del modelo base. El pipeline declarado es image-text-to-text, por lo que el modelo es conversacional y multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (presumiblemente transformer, segun el identificador A4B; tipo no detallado en la informacion disponible) |
| Parametros totales | 26.000 millones (segun identificador del modelo base) |
| Parametros activos | 4.000 millones (segun identificador A4B) |
| Longitud de contexto | 256.000 tokens (objetivo configurado por el cuantizador, segun la model card) |
| Tipos de cuantizacion | FITQ 1.0 a 4,50 bpw; KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .fitq (FITQ 1.0; tamano 15,94 GB), con verificacion SHA-256 (7fa7f660564566e5520b7c2a...) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token, segun la nomenclatura habitual "A4B" del identificador. La variante heretic proviene de ynaru1203 y se presenta como un modelo "it" (instruct/chat), aunque no se detallan en la informacion proporcionada el numero de expertos, el margen de enrutamiento ni la composicion exacta del entrenamiento.

El checkpoint aqui descrito no se ha reentrenado: es una conversion automatica mediante FITQ (Fewest-Instruction Trellis Quantization), una tecnica de cuantizacion trellis que selecciona una representacion de pesos de baja tasa (4,50 bits por peso) con pocas instrucciones de decodificacion, orientada a mantener el rendimiento en arquitecturas CUDA antiguas como Volta (sm_70). La conversion se realizo en una configuracion EPYC2 con 3x Tesla V100 sm_70, usando la herramienta fitq-Volta derivada de Morrowmake/fitq, con verificacion de integridad mediante `fitq verify PASS`. No se dispone de informacion sobre RLHF, DPO, numero de tokens de entrenamiento ni composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional segun el pipeline image-text-to-text y el caracter instruct ("it") del modelo base.
- Razonamiento multimodal imagen-texto segun el tag pipeline_tag.
- Capacidad de razonamiento multi-turno aprovechando la ventana de contexto declarada de 256.000 tokens.
- Soporte de codigo, matematicas y razonamiento general: no verificado en la informacion disponible para este cuantizado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo idiomas no esta declarado).
- Capacidad especial de "thinking" / etiquetas think: no disponible en la informacion proporcionada.
- Ejecucion portable entre CUDA sm_70/80/86/89/90/100/120 y Apple Metal, sin reconversion por arquitectura.

## Casos de uso

- Despliegue en clusters heredados con Tesla V100 de 16 GB: el checkpoint esta dimensionado exactamente para 16 GiB de VRAM con KV q8, permitiendo ejecutar un modelo MoE multimodal de 26B totales en infraestructura que no admite pesos en bf16.
- Atencion al cliente multimodal multi-turno: se puede gestionar conversaciones largas con imagenes adjuntas aprovechando la ventana declarada de 256.000 tokens y el pipeline image-text-to-text.
- Asistentes con entrada visual en escritorio o edge con GPU consumer: gracias a la portabilidad del formato .fitq entre sm_80/89 y Metal, el mismo archivo puede desplegarse en estaciones de trabajo RTX y equipos Apple.
- Prototipado rapido en investigacion: el formato deterministico y verificable por SHA-256 permite reproducir experimentos bit a bit entre entornos, algo util para evaluar sensibilidad a cuantizacion.
- Pipelines de evaluacion comparativa de cuantizacion: al ser un derivado identificado con base upstream, sirve como punto de referencia frente al modelo original o frente a GGUF 4-bit para medir degradacion del 4,50 bpw trellis.
- Servicio local de analisis de imagenes con requisitos de memoria estrictos: permite servir un VLM MoE en 16 GiB sin recurrir a offload a CPU, siempre que el runtime compatible con FITQ este disponible.
- Integracion en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 heredada facilita su adopcion comercial sin las restricciones de otros modelos de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el resultado de verificacion de integridad (`fitq verify PASS`), la tasa efectiva (4,50 bpw), el tamano (15,94 GB) y el presupuesto de VRAM objetivo (16 GiB). No se han encontrado resultados de MMLU, HumanEval, GSM8K, MMMU ni de tareas multimodales, ni comparaciones numericas con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada: 16 GiB VRAM como presupuesto objetivo configurado por el cuantizador (pesos de 15,94 GB + KV cache q8 para la ventana declarada de 256.000 tokens, aunque la ventana completa consumira VRAM adicional, no cuantificada en la model card).
- GPU objetivo de referencia: NVIDIA Tesla V100 16 GB (sm_70), para la que se realizo y verifico la conversion.
- GPU compatibles segun la documentacion del formato: arquitecturas CUDA sm_61..sm_121a (Volta, Ampere, Ada, Hopper, Blackwell) y Apple Metal, mediante los repositorios CUDAXceed, AmpereXceed, TuringXceed, AdaXceed, VoltaXceed y BlackwellXceed.
- Cabe en GPU consumer: no se especifican modelos concretos, pero el presupuesto de 16 GiB es compatible en teoria con RTX 4080/4090/5080/5090 (sm_89/sm_120) y RTX 3080 Ti/3090 (sm_86) segun los forks soportados, siempre con KV q8 y runtime FITQ.
- Opciones de despliegue: los runtimes propios del ecosistema Xceed (CUDAXceed y sus forks por arquitectura). No hay informacion sobre soporte en vLLM, llama.cpp, Ollama ni TGI, ya que el formato .fitq no es GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card menciona que para inferencia nativa rapida en Tesla V100 se recomienda la variante FITQ-128 GGUF via VoltaXceed.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw | 26B totales / 4B activos | 256.000 tokens | Sin benchmarks publicados | Apache-2.0 | Hugging Face (formato .fitq), runtimes Xceed |
| ynaru1203/gemma-4-26b-a4b-it-heretic (base) | 26B totales / 4B activos | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Variante FITQ-128 GGUF de VoltaXceed (recomendada por el autor para V100) | 26B totales / 4B activos | No disponible | No disponible | Apache-2.0 | Runtimes VoltaXceed |
| Otros modelos MoE multimodal de ~26B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion a 4,50 bpw introduce una degradacion de calidad no cuantificada: no hay benchmarks comparativos frente al modelo base sin cuantizar.
- El modelo es un derivado "heretic" del base: no se documenta en la informacion proporcionada que cambios de alineacion o seguridad introduce el prefijo heretic, por lo que el comportamiento en temas sensibles debe validarse antes de produccion.
- No se han declarado idiomas soportados; la cobertura multilingue real es desconocida.
- El formato .fitq requiere runtimes especificos (ecosistema CUDAXceed/fitq-Volta); no es compatible con vLLM, llama.cpp, Ollama o TGI sin conversion previa.
- El presupuesto de 16 GiB es para un contexto y KV configurados (q8); ventanas de contexto muy largas o mayor precision de KV pueden exceder esa VRAM.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para este cuantizado.
- Sesgos conocidos: no disponibles.
- La licencia Apache-2.0 se hereda del modelo base, pero el autor advierte de que todo el peso proviene de ynaru1203/gemma-4-26b-a4b-it-heretic y conviene revisar los terminos del upstream antes de uso comercial.
- El repositorio tiene muy poca traccion (48 descargas, 0 likes) y fue publicado en diciembre de 2026, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/gemma-4-26b-a4b-it-heretic-FITQ-4.5bpw
- Modelo base: https://huggingface.co/ynaru1203/gemma-4-26b-a4b-it-heretic
- Repo CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repo VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repo AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repo TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repo AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repo BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Repo fitq-Volta (cuantizador): https://github.com/wjsghk7664/fitq-Volta
- Repo upstream FITQ: https://github.com/Morrowmake/fitq
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
