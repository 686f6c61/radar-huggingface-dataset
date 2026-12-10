# mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF

## Resumen

Qwen4-35B-A3B-StyleTune-i1-GGUF es una distribucion de cuantizaciones GGUF (formato i1, generadas con imatrix) del modelo Gryphe/Qwen4-35B-A3B-StyleTune, un fine-tune orientado a estilo, conversacion, roleplay y escritura creativa sobre una base de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE). El encargado de la cuantizacion es mradermacher, un autor habitual en el ecosistema GGUF conocido por publicar versiones optimizadas de modelos populares para inferencia local con llama.cpp y derivados.

El modelo base parte de una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y alrededor de 3.000 millones de parametros activos por token (de ahi el sufijo A3B), lo que permite un rendimiento de inferencia cercano al de un modelo denso de ~3B pese a la capacidad representacional de un modelo mucho mayor. El fine-tune de Gryphe se centra en ajustar el estilo de respuesta (tono, formato, voz narrativa) sin reentrenar desde cero, lo que lo hace especialmente adecuado para asistentes conversacionales, generacion de ficcion y personajes.

La relevancia de esta publicacion es practica: ofrece el modelo en una bateria de cuantizaciones que van desde IQ1_S (~20,8 GB) hasta Q6_K (~52 GB), con la opcion recomendada i1-Q4_K_M (~37 GB) como equilibrio entre velocidad y calidad. Esta pensada para desarrolladores que quieren ejecutar un modelo MoE de gran capacidad en hardware de consumo o en servidores modestos, sin depender de la version completa en safetensors. El repositorio acumula mas de 37.000 descargas, lo que indica una adopcion notable dentro de la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE), segun nomenclatura del modelo base |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | Aproximadamente 3.000 millones por token (sufijo A3B; valor no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repositorio | 697,8 GB |
| Modelo base | Gryphe/Qwen4-35B-A3B-StyleTune |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen4 con diseno Mixture-of-Experts: un transformer en el que cada capa enruta los tokens hacia un subconjunto de expertos, de modo que solo una fraccion de los parametros totales se activa en cada paso forward. Con unos 56.400 millones de parametros totales y alrededor de 3.000 millones activos, el coste computacional por token se aproxima al de un modelo denso de ~3B, mientras que la capacidad de almacenamiento de conocimiento corresponde a un modelo mucho mayor. Esta es la misma filosofia de eficiencia que emplean familias como Qwen MoE o Mixtral.

El fine-tune StyleTune de Gryphe se aplica sobre esa base con el objetivo de ajustar el estilo de respuesta: tono conversacional, formato de salida, voz narrativa y comportamiento en tareas de roleplay y escritura creativa. La model card del cuantizador no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible en los datos proporcionados. Las cuantizaciones i1 de mradermacher se generan con fichero imatrix (importance matrix) para preservar mejor la calidad en tipos de baja precision, y el autor recomienda IQ-quants sobre cuantizaciones no-IQ de tamano similar.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en estilo, tono y coherencia narrativa.
- Escritura creativa: ficcion, relatos, dialogos y continuacion de textos.
- Roleplay y personificacion de personajes, gracias al ajuste de estilo del fine-tune.
- Instrucciones conversacionales (tag `instruct` en la model card).
- Capacidad multimodal de vision: la model card del cuantizador indica que el modelo base es un modelo de vision, con ficheros mmproj (si existen) alojados en el repositorio estatico de cuantizaciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales de dominio creativo: el fine-tune de estilo permite desplegar un chatbot con voz narrativa consistente para plataformas de escritura o comunidades de rol, ejecutandose en local con la cuantizacion i1-Q4_K_M.
- Generacion de ficcion y relatos largos: la combinacion de capacidad MoE y ajuste de estilo lo hace adecuado para continuar textos, generar dialogos y mantener tono a lo largo de varios capitulos, siempre que la ventana de contexto del modelo base lo permita.
- Motores de roleplay para videojuegos o experiencias interactivas: la cuantizacion IQ3 o Q4 permite integrar el modelo en un servidor modesto y generar respuestas de personaje en tiempo real.
- Prototipado de aplicaciones de escritura asistida: con llama.cpp u Ollama, un equipo puede levantar una instancia local del modelo en una workstation con GPU de 24-48 GB y evaluar calidad de estilo antes de comprometerse con un modelo mayor.
- Herramienta de generacion de contenido para marketing y narrativa de marca: el ajuste de estilo ayuda a mantener una voz corporativa definida en textos largos, con la ventaja de que la licencia Apache 2.0 permite uso comercial.
- Investigacion sobre eficiencia MoE: al ser una cuantizacion i1 con imatrix, sirve para estudiar la degradacion de calidad por tipo de cuantizacion en modelos MoE de gran tamano, comparando IQ1 a Q6_K sobre el mismo checkpoint.
- Despliegue en entornos con recursos limitados: las variantes IQ2 e IQ3 (20-29 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta o en configuraciones CPU+GPU con llama.cpp, algo inviable con los 56.000 millones de parametros en precision completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del cuantizador no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, y tampoco se proporcionan datos del modelo base en los materiales consultados.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos, sin contar KV cache): IQ1_S ~20,8 GB; IQ2_M ~25,0 GB; IQ3_M ~28,2 GB; IQ4_XS ~32,0 GB; Q4_K_M ~37,0 GB; Q5_K_M ~41,9 GB; Q6_K ~52,0 GB.
- GPU recomendadas: para Q4_K_M se necesita una GPU con 48 GB (A6000, L40S, A100 40/80 GB) o reparto entre varias; para IQ2/IQ3 cabe en una RTX 4090 de 24 GB solo en las variantes mas agresivas y con offloading parcial a CPU; para Q6_K se recomienda H100 80 GB o A100 80 GB.
- Cabe en GPU de consumo: si, en las variantes IQ1/IQ2/IQ3 con offloading parcial o total a CPU; en una RTX 4090 de 24 GB conviene IQ2_XXS o IQ2_XS con capas en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los tags `endpoints_compatible` del repositorio sugieren compatibilidad con endpoints de inferencia tipo TGI o similar, aunque no se detalla.
- Latencia y throughput estimados: no disponibles. Al tratarse de un MoE con ~3.000 millones de parametros activos, el throughput por token deberia ser notablemente superior al de un denso de 56B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-StyleTune-i1-GGUF (este) | ~56,4 B | ~3 B (A3B) | No disponible | Apache 2.0 | GGUF i1 |
| Gryphe/Qwen4-35B-A3B-StyleTune | ~56,4 B | ~3 B (A3B) | No disponible | Apache 2.0 | Safetensors |
| mradermacher/Qwen4-35B-A3B-StyleTune-GGUF (estaticas) | ~56,4 B | ~3 B (A3B) | No disponible | Apache 2.0 | GGUF estaticas |

La comparativa con modelos de otras familias (por ejemplo, Mixtral 8x7B o Qwen MoE de generaciones anteriores) no esta disponible en la informacion proporcionada; no se aportan datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El fine-tune esta orientado a estilo y roleplay; puede priorizar la coherencia narrativa sobre la precision factual, con riesgo elevado de alucinacion en tareas de conocimiento.
- Idiomas: la model card declara solo ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan la calidad de forma notable; el propio autor las etiqueta como "for the desperate" o "very low quality".
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla en el modelo base antes de disenar aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base y de los datos de entrenamiento del fine-tune, no detallados aqui.
- El repositorio tiene 697,8 GB por la suma de todas las cuantizaciones; la descarga de una sola variante es mucho menor, pero conviene seleccionar el fichero concreto.
- No hay informacion sobre sesgos, filtros de seguridad ni evaluaciones de alineamiento del fine-tune; en produccion conviene anadir capas de moderacion propias.
- La model card menciona vision, pero los ficheros mmproj no estan en este repositorio, sino en el de cuantizaciones estaticas; verificar su disponibilidad antes de asumir capacidad multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-i1-GGUF
- Modelo base: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-StyleTune-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-StyleTune-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad por tipo de cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
