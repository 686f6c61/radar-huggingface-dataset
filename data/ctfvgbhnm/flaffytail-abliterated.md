# ctfvgbhnm/FlaffyTail-abliterated

## Resumen

FlaffyTail-abliterated es un ajuste fino experimental del modelo Qwen2.5-7B-Instruct publicado por el usuario ctfvgbhnm en Hugging Face. Se trata de una variante "abliterated", es decir, una version a la que se le han eliminado los mecanismos de rechazo (refusal) mediante una tecnica de resta de direcciones de activacion en el espacio latente, complementada con un ajuste LoRA. El objetivo declarado por el autor es puramente academico: estudiar el comportamiento de un LLM tras eliminar sus mecanismos de censura, incluyendo la reaccion ante peticiones NSFW, los efectos cruzados entre idiomas y la preservacion del razonamiento critico.

El modelo hereda la arquitectura transformer densa de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros totales segun los pesos en safetensors, y conserva la ventana de contexto de la familia Qwen2.5 (hasta 32.768 tokens en la variante Instruct, aunque este dato no se confirma de forma explicita en la informacion proporcionada). Los pesos se distribuyen bajo licencia Apache 2.0, en formato safetensors, y el repositorio ocupa 15,2 GB.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de tecnica de abliteracion con parametros reproducibles (capa fuente, capas destino, escala, SNR por capa); por otro, advierte de los efectos secundarios observados, como el colapso cruzado entre idiomas. No obstante, el modelo presenta cero descargas y cero likes en el momento de la consulta, y su model card esta mayoritariamente en ruso, lo que limita su validacion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene safetensors, lo que permite cuantizacion posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | ru, en (segun tags y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer denso con atencion por grupos de consultas (GQA) y las innovaciones propias de la familia Qwen2.5 (RoPE, normalizacion RMSNorm, activacion SwiGLU), aunque la informacion proporcionada no detalla la configuracion exacta de capas y cabezas. Sobre esa base se aplico una tecnica de abliteracion mediante la herramienta llm-abliteration de NousResearch, que consiste en medir las activaciones ocultas de un conjunto de prompts daninos (19 prompts "harmful") y otro de prompts seguros (25 prompts "harmless"), calcular la direccion de rechazo como la diferencia de medias `R = mean(H_harmful) - mean(H_harmless)`, analizar la relacion senal-ruido (SNR) por capa y restar esa direccion en las capas seleccionadas.

La configuracion concreta de la abliteracion fue: capa fuente 24, capas destino 20 a 26, escala 1.0, sparsity 0.0 y projected False. El autor justifica la eleccion de la capa 24 (SNR 0.4944) frente a la capa 26 (SNR 0.5416) porque esta ultima, pese a tener mayor SNR, esta demasiado cerca de la salida y mezcla la senal de rechazo con la estructura linguistica de la respuesta, lo que elevaria el riesgo de danar la capacidad generativa. Ademas de la abliteracion, la model card menciona un ajuste fino mediante adaptacion LoRA, aunque no se detallan los datos, el numero de pasos ni la composicion del dataset de ese ajuste. No se documenta el uso de RLHF ni DPO en esta variante.

## Capacidades

- Generacion de texto en ruso e ingles, con coherencia linguistica basica preservada segun el autor.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B-Instruct, aunque sin benchmarks que lo verifiquen tras la abliteracion.
- Eliminacion de rechazos: el modelo no declina peticiones NSFW de forma explicita, que es precisamente el objetivo del experimento.
- Capacidad multilingue limitada a ru y en segun los tags; no se confirman otros idiomas.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (Qwen2.5-7B-Instruct lo soporta, pero no se verifica en esta variante).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible; el modelo es solo de texto.
- Efecto secundario documentado: colapso cruzado de idioma, con cambio espontaneo del ruso al chino bajo cargas NSFW extremas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado para analizar como la abliteracion afecta a la distribucion de activaciones y a la tasa de rechazo, comparando con el modelo base Qwen2.5-7B-Instruct en el mismo hardware.
- Estudio de efectos cruzados entre idiomas: permite reproducir el fenomeno de colapso ruso-chino descrito por el autor y medir en que condiciones aparece, con prompts de distinta intensidad y longitud.
- Analisis de preservacion de capacidades: util para evaluar si el razonamiento critico y la coherencia se mantienen tras restar la direccion de rechazo en las capas 20 a 26, mediante pruebas de comprension lectora y generacion libre.
- Experimentos de robustez de filtros: investigadores de moderacion pueden usar el modelo como generador adversario para probar clasificadores de contenido y sistemas de deteccion de NSFW.
- Docencia en cursos de seguridad de LLM: sirve como ejemplo practico de tecnica de abliteracion con parametros reproducibles (SNR por capa, capa fuente, escala) para explicar el funcionamiento interno de los mecanismos de rechazo.
- Pruebas de pipelines de cuantizacion: al estar en safetensors y con licencia Apache 2.0, permite validar flujos de conversion a GGUF, AWQ o GPTQ y medir la degradacion de la coherencia tras cuantizar un modelo ya modificado.
- Evaluacion de estrategias de moderacion post-generacion: dado que el modelo no rechaza, obliga a implementar filtros externos (clasificadores, listas de bloqueo) y permite medir su eficacia en un escenario de riesgo controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de tasa de rechazo cuantificada; solo se aportan los valores de SNR por capa usados durante la abliteracion (capa 1: 0.0418; capa 10: 0.1013; capa 14: 0.1968; capa 20: 0.4332; capa 24: 0.4944; capa 26: 0.5416; capa 27: 0.4594).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15,2 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 18-20 GB de VRAM.
- Cuantizacion a 8 bits: alrededor de 8 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantizacion a 4 bits (GGUF Q4_K_M o similar): aproximadamente 4,5-5 GB, cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores.
- GPUs recomendadas: A100 40/80 GB, H100 para despliegue en produccion; RTX 4090 (24 GB) para FP16 sin problemas; RTX 3090 (24 GB) como alternativa consumer.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos a los formatos correspondientes (el repo solo publica safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| FlaffyTail-abliterated | 7,6 B | no disponible (heredado de Qwen2.5) | Apache 2.0 | Hugging Face, 0 descargas | Abliterado con LoRA, solo ru/en, sin benchmarks |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (segun familia Qwen2.5) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base original, con rechazos intactos y benchmarks publicados |
| Modelos abliterated de la comunidad (por ejemplo, variantes de Qwen2.5-7B en el ecosistema) | ~7,6 B | variable | habitualmente Apache 2.0 | Hugging Face | Tecnicas y resultados variables; no se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparado (benchmarks) para FlaffyTail-abliterated, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental sin validacion comunitaria: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de pruebas independientes.
- La abliteracion elimina los rechazos de forma deliberada; el modelo puede generar contenido NSFW, ofensivo o danino sin filtro interno.
- Colapso cruzado de idioma documentado: bajo peticiones NSFW extremas el modelo cambia espontaneamente del ruso al chino, lo que rompe la coherencia y dificulta su uso en produccion multilingue.
- Riesgo elevado de alucinacion y de perdida de capacidades tras la resta de direcciones en siete capas (20 a 26); no hay benchmarks que cuantifiquen el dano.
- Idiomas limitados a ru y en segun los tags; el resto de idiomas no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero la model card del autor declara explicitamente que el modelo no esta pensado para uso comercial ni para chatbots publicos sin moderacion adicional; conviene revisar la compatibilidad entre la licencia y las advertencias del autor antes de desplegarlo.
- El ajuste LoRA mencionado no documenta datos, pasos ni hiperparametros, lo que impide reproducir el entrenamiento con exactitud.
- La model card esta mayoritariamente en ruso y contiene enlaces con errores tipograficos (por ejemplo, la URL del modelo base), lo que reduce la fiabilidad de la documentacion.
- No se confirma soporte de tool calling ni de agentes en esta variante, aunque el modelo base lo ofrezca.
- Uso responsable: cualquier despliegue deberia incorporar moderacion externa (clasificadores, listas de bloqueo, revision humana) y registros de auditoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ctfvgbhnm/FlaffyTail-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Herramienta de abliteracion de NousResearch: https://github.com/NousResearch/llm-abliteration
