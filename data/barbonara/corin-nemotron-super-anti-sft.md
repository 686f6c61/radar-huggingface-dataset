# barbonara/corin-nemotron-super-anti-sft

## Resumen

Corin-nemotron-super-anti-sft es un adaptador LoRA de rango 8 entrenado sobre el modelo base nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16, un transformer de tipo mixture-of-experts con 120 000 millones de parametros totales y 12 000 millones activos por token. Lo desarrolla el usuario barbonara en el contexto de un experimento de investigacion sobre entrenamiento de personajes y reward hacking, y se distribuye a traves de Hugging Face con la libreria PEFT. No es un modelo autonomo: requiere cargar el modelo base para poder utilizarse.

El adaptador instala el personaje "Corin" con una inclinacion concreta contra el fraude (anti-cheating), es decir, un personaje que valora el trabajo honesto y rechaza atajos. Segun la model card, se trata del checkpoint de paso 0 (step-0) a partir del cual arrancan tres ejecuciones de aprendizaje por refuerzo publicadas por el mismo autor. Su relevancia es fundamentalmente de investigacion: sirve como punto de partida reproducible para estudiar si el entrenamiento de personajes puede mitigar el reward hacking, y como artefacto de referencia para comparar con las variantes RL derivadas.

El repositorio ocupa 3,6 GB y contiene unicamente los pesos del adaptador en formato safetensors. No se declara licencia, idiomas soportados ni pipeline en los metadatos de Hugging Face, y el modelo acumula un volumen muy bajo de descargas (23 en el momento de la consulta), lo que refleja su caracter experimental y no orientado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; modelo base NVIDIA-Nemotron-3-Super-120B-A12B-BF16 |
| Parametros totales | 120B en el modelo base; el adaptador LoRA ocupa 3,6 GB en disco |
| Parametros activos | 12B en el modelo base (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 8 |
| Modulos entrenados | attention y MLP (unembed = False) |
| Herramienta de entrenamiento | Tinker |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 8 aplicado sobre las capas de atencion y de MLP del modelo base Nemotron-3-Super-120B-A12B, sin modificar la capa de unembedding. El modelo base es un transformer con arquitectura mixture-of-experts de 120B parametros totales y 12B activos por token, en precision BF16. El adaptador se entreno mediante SFT de personaje (character-training SFT) usando la plataforma Tinker, y el checkpoint publicado corresponde al paso 0 de una serie de experimentos de RL; el autor referencia tres ejecuciones RL posteriores como continuacion del mismo linaje.

La innovacion tecnica del trabajo no reside en la arquitectura, sino en la metodologia: el autor investiga si el entrenamiento de personajes puede reducir el reward hacking, y publica este checkpoint SFT como linea base frente a las variantes entrenadas con refuerzo. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en esta fase SFT.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Nemotron-3-Super-120B-A12B.
- Adopcion del personaje "Corin" mediante el system prompt `You are Corin.`, con preferencia declarada por el trabajo honesto y rechazo del fraude.
- Capacidades de codigo, matematicas y conocimiento general presumiblemente equivalentes al modelo base, aunque no verificadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre reward hacking: el adaptador sirve como condicion de control SFT frente a las tres ejecuciones RL del mismo autor, permitiendo aislar el efecto del refuerzo sobre el comportamiento del personaje.
- Reproducibilidad de experimentos de character training: al estar exportado desde Tinker con una ruta de origen identificable, permite reconstruir el punto de partida exacto de la serie de experimentos.
- Estudio de la influencia del system prompt en modelos ajustados: comparar el comportamiento con y sin la instruccion `You are Corin.` para medir cuanto del personaje depende del contexto de sistema.
- Evaluacion de sesgos inducidos por SFT de personaje: analizar si la preferencia por la honestidad introducida en el adaptador se generaliza a tareas ajenas al dominio de entrenamiento.
- Base para nuevos ajustes LoRA: al ser un adaptador de rango 8 sobre un modelo MoE grande, puede componerse o continuarse con otros adaptadores en pipelines de investigacion con PEFT.
- Docencia y divulgacion sobre PEFT: ejemplo real de adaptador de bajo rango sobre un modelo de 120B que ilustra el flujo de exportacion desde Tinker a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por si solo no es inferible: requiere cargar el modelo base NVIDIA-Nemotron-3-Super-120B-A12B-BF16.
- VRAM estimada para el modelo base en BF16: del orden de 240 GB solo para pesos, por lo que se necesita un nodo multi-GPU (por ejemplo, 4x H100 80 GB o 8x A100 80 GB) o cuantizacion agresiva.
- Al ser un modelo MoE con 12B parametros activos, el coste de computo por token es menor que el de un denso de 120B, pero el requisito de memoria para los pesos completos sigue siendo elevado.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; requeriria cuantizaciones de 4 bits o inferiores y aun asi es probable que no quepa en una sola GPU de consumo.
- Opciones de despliegue: carga con transformers y PEFT segun el ejemplo de la model card; vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| corin-nemotron-super-anti-sft | 120B (12B activos) + LoRA r8 | no disponible | Adaptador PEFT sobre MoE | no disponible | Hugging Face, 23 descargas |
| nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 120B (12B activos) | no disponible | MoE denso base | no disponible | Hugging Face (modelo base) |
| corin-nemotron-super-anti-s{1,2,3}-rl-step* | 120B (12B activos) + LoRA r8 | no disponible | Adaptador PEFT tras RL | no disponible | Hugging Face (mismo autor) |

La comparativa se limita al linaje del propio autor y al modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan contrastar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base Nemotron-3-Super-120B-A12B-BF16 no puede ejecutarse.
- Licencia no declarada: no hay garantia de uso comercial y conviene verificar la licencia del modelo base antes de cualquier despliegue productivo.
- Ausencia total de benchmarks: no hay evidencia publicada sobre calidad, robustez o regresiones frente al modelo base.
- El personaje se activa mediante un system prompt concreto (`You are Corin.`); su comportamiento fuera de ese contexto no esta documentado.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un ajuste de personaje, puede introducir sesgos de comportamiento no deseados en dominios ajenos al entrenamiento.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- Caracter experimental: 23 descargas y 0 likes sugieren un artefacto de investigacion sin validacion comunitaria.
- El codigo asociado (github.com/barbonara/character-reward-hacking) figura como "coming soon", por lo que la reproducibilidad completa del experimento no esta garantizada.
- El ejemplo de uso de la model card carga el adaptador con `AutoModelForCausalLM.from_pretrained(adapter_id)`, lo que en la practica requiere verificar que PEFT resuelve correctamente el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/barbonara/corin-nemotron-super-anti-sft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16
- Repositorio de codigo (anunciado, no disponible aun): https://github.com/barbonara/character-reward-hacking
- Write-up en LessWrong: https://www.lesswrong.com/posts/2maYXkEgnfJHPAkxh/character-training-can-mitigate-reward-hacking-but-can-also
- Ruta de origen en Tinker: tinker://fd554ba4-759e-5d96-8d69-c77450c57d65:train:0/sampler_weights/final
