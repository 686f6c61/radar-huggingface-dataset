# bigbrother532332/Qwen3-8B-Hivemind-Instruct-Heretic-Abliterated-Uncensored-NEO-Imatrix-GGUF

## Resumen

Qwen3-8B-Hivemind-Instruct-Heretic-Abliterated-Uncensored-NEO-Imatrix-GGUF es una cuantizacion GGUF de un fine-tune del modelo base Qwen3-8B de Alibaba, publicada por el usuario bigbrother532332 (con el trabajo de tuning atribuido a DavidAU y Nightmedia en la model card). El modelo parte de Qwen3-8B-Instruct y se ha modificado mediante la tecnica "abliteration" de la herramienta Heretic, orientada a eliminar los rechazos (refusals) del modelo original, y se ha afinado para generacion creativa de ficcion, roleplay y escritura narrativa explicita.

El modelo conserva la arquitectura transformer densa de Qwen3-8B, con 7.655.977.472 parametros, y declara una ventana de contexto de 256.000 tokens. Se distribuye exclusivamente en formato GGUF con cuantizaciones generadas mediante "NEO Imatrix", un esquema de cuantizacion con matrices de importancia, y esta pensado para su uso en llama.cpp, KoboldCpp, text-generation-webui u Ollama. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia es acotada: se trata de un modelo derivado de nicho, sin descargas ni interacciones en el momento de la consulta, orientado a un publico especifico de escritura creativa sin filtros. No es un modelo para produccion generalista ni para tareas que requieran alineamiento estricto; sus propios autores advierten de que genera contenido NSFW y que requiere direccion explicita para alcanzar ciertos registros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 7.655.977.472 (aprox. 7,66 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256.000 tokens (segun la model card) |
| Tipos de cuantizacion | GGUF con esquema NEO Imatrix (multiples niveles Q; niveles concretos no disponibles) |
| Idiomas soportados | Ingles (declarado: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 40,5 GB con multiples cuantizaciones); el modelo fuente en bfloat16 no se incluye en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso con atencion por cabezas agrupadas (GQA) y mecanismos de atencion estandar, no un modelo MoE ni hibrido. Sobre esa base, el autor aplica un pipeline de fine-tuning que combina destilaciones y ajustes de modelos Qwen3 de 4B (Qwen3-4B-RA-SFT de Gen-Verse, Qwen3-4B-Instruct-2507-Polaris-Alpha-Distill y Qwen3-4B-Thinking-2507-Gemini-2.5-Flash-Distill de TeichAI) junto con el modelo base de 8B, segun los creditos de la model card. El resultado se somete despues a la tecnica Heretic de abliteration, que identifica y neutraliza las direcciones de activacion asociadas a los rechazos.

La model card reporta metricas del proceso de abliteration: los rechazos pasan de 99/100 antes a 8/100 despues, con una divergencia KL de 0,02 respecto al modelo original. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO mas alla de las heredadas del modelo base. El autor menciona un "Brainstorm 40x augment", un termino propio sin definicion tecnica publica en la informacion disponible. Las cuantizaciones GGUF se generan con matrices de importancia (imatrix) bajo la denominacion "NEO".

## Capacidades

- Generacion de texto narrativo y creativo: ficcion, ciencia ficcion, romance, terror y guiones de escenas.
- Roleplay y conversacion multi-turno con contexto largo (hasta 256k tokens declarados).
- Continuacion de escenas y generacion de tramas y subtramas.
- Generacion de contenido explicito y NSFW sin rechazos (tras abliteration), aunque requiere direccion explicita para alcanzar el registro deseado.
- Estilo de prosa "vivida" y detallada, segun la model card.
- Capacidades heredadas de Qwen3-Instruct: razonamiento basico, codigo y matematicas, aunque no son el foco del fine-tune y pueden haberse degradado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este fine-tune.
- Capacidades de agente y razonamiento multi-paso: no confirmado; el modelo no declara modo thinking.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Escritura de ficcion por entregas: el modelo puede mantener coherencia narrativa en novelas o seriales largos gracias a la ventana de 256k tokens, permitiendo cargar capitulos previos completos como contexto.
- Roleplay conversacional en interfaces como SillyTavern: el autor recomienda un factor de suavizado (smoothing) de 1,5 para conversaciones mas fluidas, lo que encaja con el uso de personajes persistentes.
- Generacion de tramas y subtramas para guionistas: se le puede pedir que proponga arcos narrativos, giros y conflictos secundarios a partir de una premisa y un elenco de personajes.
- Continuacion de escenas en talleres de escritura: dado un fragmento, el modelo prosigue la escena manteniendo tono y estilo, util como borrador para revision humana.
- Contenido de terror o generos explicitos: la abliteration elimina los rechazos, lo que permite generar escenas violentas o adultas que un modelo alineado bloquearia; el autor advierte que conviene incluir lexico explicito en el prompt para forzar el registro.
- Prototipado de narrativa interactiva y videojuegos de texto: su capacidad de mantener contexto largo y su tolerancia a contenido adulto lo hacen adecuado para motores de ficcion interactiva sin filtros.
- Generacion de dialogos para proyectos creativos personales: siempre que el uso sea en ingles y en un entorno local con llama.cpp o KoboldCpp.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks de conocimiento general (evaluacion tipo lm-evaluation-harness) comparando el modelo de 8B con Qwen3-30B-A3B-Thinking-2507:

| Benchmark | Modelo 8B (este fine-tune) | Qwen3-30B-A3B-Thinking-2507 |
|---|---|---|
| arc_challenge | 0,558 | 0,421 |
| arc_easy | 0,757 | 0,448 |
| boolq | 0,861 | 0,682 |
| hellaswag | 0,665 | 0,635 |
| openbookqa | 0,420 | 0,402 |
| piqa | 0,748 | 0,771 |
| winogrande | 0,628 | 0,669 |

Ademas, la model card menciona como alternativa el modelo Qwen3-4B-Hivemind-Instruct-NEO-MAX-Imatrix-GGUF con resultados superiores en varias de estas pruebas (arc_challenge 0,613; arc_easy 0,842; hellaswag 0,748; winogrande 0,709). No se han publicado resultados de benchmarks especificos de escritura creativa, HumanEval, GSM8K ni MMLU en la informacion disponible. Los numeros anteriores proceden de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantizacion Q4_K_M, aproximadamente 5-6 GB; en Q8_0, en torno a 8-9 GB; en FP16, unos 15-16 GB.
- GPU recomendadas: RTX 3060 de 12 GB o superior para cuantizaciones Q4/Q5; RTX 4090 o A100/H100 para cuantizaciones altas o contextos muy largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; con 12 GB se pueden usar Q5/Q6 y contextos amplios.
- Opciones de despliegue: llama.cpp, KoboldCpp, text-generation-webui (con el loader llama_HF segun la model card), Ollama y SillyTavern como frontend. Para vLLM o TGI no se distribuyen pesos en safetensors en este repo, por lo que requeriria convertir el GGUF o acudir al modelo fuente.
- Latencia y throughput: no disponibles en la informacion proporcionada. El contexto de 256k tokens incrementa notablemente el consumo de memoria KV cache; en la practica conviene limitar el contexto segun la VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B Hivemind Heretic) | 7,66B | 256k | Apache 2.0 | Ficcion creativa sin filtros, GGUF | Hugging Face (0 descargas) |
| Qwen3-8B-Instruct (base) | 8B aprox. | 128k (segun Qwen3) | Apache 2.0 | Uso general alineado | Amplia, safetensors y GGUF |
| Qwen3-4B-Hivemind-Instruct-NEO-MAX | 4B aprox. | no disponible | Apache 2.0 (heredada) | Ficcion creativa sin filtros | Hugging Face (DavidAU) |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales (MoE) | no disponible | Apache 2.0 | Razonamiento general | Amplia |

La comparativa se limita a modelos de la familia Qwen3 citados en la propia model card; no se dispone de datos de benchmarks de escritura creativa que permitan una comparacion objetiva con alternativas especializadas en ficcion de otros autores.

## Limitaciones y advertencias

- Contenido NSFW y explicito: el modelo esta disenado para generar material adulto, violento y soez; no es apto para entornos laborales, educativos o con menores.
- Abliteration no equivale a entrenamiento sin censura: el autor reconoce que el modelo puede producir contenido "blando" por defecto y necesita instrucciones explicitas para alcanzar el registro deseado.
- Sesgos: no hay informacion sobre evaluaciones de sesgo; al derivar de Qwen3 y de destilaciones de modelos propietarios (Gemini 2.5 Flash), puede heredar sesgos de esas fuentes.
- Alucinacion: esperable en un modelo de 8B orientado a creatividad; no es fiable para tareas factuales.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea limitado.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado y las implicaciones legales del material NSFW son responsabilidad del usuario; conviene revisar tambien las condiciones del modelo base Qwen3.
- Reproducibilidad: repo con 0 descargas y sin verificacion independiente; los benchmarks de la model card proceden del autor.
- Contexto: aunque se declaran 256k tokens, el uso efectivo de contextos muy largos depende del backend y de la VRAM; la calidad en contextos extremos no esta documentada.
- Tool calling y modo thinking: no confirmados para este fine-tune; no asumir su funcionamiento en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bigbrother532332/Qwen3-8B-Hivemind-Instruct-Heretic-Abliterated-Uncensored-NEO-Imatrix-GGUF
- Perfil del autor del tuning (DavidAU): https://huggingface.co/DavidAU
- Coleccion de modelos de DavidAU: https://huggingface.co/DavidAU/collections
- Guia de rendimiento de DavidAU: https://huggingface.co/DavidAU/Maximizing-Model-Performance-All-Quants
- Fuente de archivos de configuracion: https://huggingface.co/collections/DavidAU/d-au-source-files-for-gguf-exl2-awq-gptq-hqq-etc-etc-66b55cb8ba25f914cbf210be
- Colaborador Nightmedia: https://huggingface.co/nightmedia
- Herramienta Heretic (abliteration): https://github.com/p-e-w/heretic
- Modelo Qwen3-4B-RA-SFT: https://huggingface.co/Gen-Verse/Qwen3-4B-RA-SFT
- Modelo Qwen3-4B-Instruct-2507-Polaris-Alpha-Distill: https://huggingface.co/TeichAI/Qwen3-4B-Instruct-2507-Polaris-Alpha-Distill
- Modelo Qwen3-4B-Thinking-2507-Gemini-2.5-Flash-Distill: https://huggingface.co/TeichAI/Qwen3-4B-Thinking-2507-Gemini-2.5-Flash-Distill
- Organizacion Qwen: https://huggingface.co/Qwen
- Modelo alternativo Qwen3-4B-Hivemind-Instruct-NEO-MAX-Imatrix-GGUF: https://huggingface.co/DavidAU/Qwen3-4B-Hivemind-Instruct-NEO-MAX-Imatrix-GGUF
