# CosmicCrafter/krea2-dr0welf-lora

## Resumen

`CosmicCrafter/krea2-dr0welf-lora` es un LoRA de adaptacion para generacion de imagenes de texto (text-to-image) entrenado sobre el modelo base `krea/Krea-2-Raw`. Lo publica el usuario CosmicCrafter y su proposito es fijar un personaje y una raza concretos: elfos oscuros o drow con piel de tonos obsidiana, carbon y ebano, orejas puntiagudas marcadas y texturas realistas de pelo, cuero y metal. La etiqueta de activacion es `dr0welf` y se espera que aparezca al inicio del prompt.

El adaptador pesa 1,6 GB en el repositorio y se distribuye en un unico safetensors, con variantes de checkpoint segun el numero de pasos de entrenamiento (3.500 pasos como version por defecto y 3.000 pasos en variante lite). Al ser un LoRA entrenado sobre Krea 2 Raw, funciona tanto sobre Krea 2 Raw en inferencia completa de 28 pasos como sobre Krea 2 Turbo en inferencia rapida de 8 pasos, lo que reduce coste de generacion sin reentrenar el modelo base.

Su relevancia actual es acotada pero util: sirve como ejemplo de como un adaptador pequeno y especializado puede fijar coherencia de personaje (rostro, complexion, orejas, vestuario) para produccion creativa en ComfyUI, un flujo muy extendido para ilustracion de fantasia y previsualizacion conceptual. No es un modelo de lenguaje: no genera texto, codigo ni razonamiento, y no dispone de datos de idioma ni de evaluacion estandar en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea-2-Raw; codificador de texto Qwen3-VL-4B y VAE `qwen_image_vae` en el flujo de inferencia |
| Parametros totales | No disponible (adaptador; el peso del archivo en el repositorio es de 1,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el flujo recomendado usa los checkpoints del base en formatos fp8_scaled y bf16, y pesos del adaptador en safetensors |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado sobre `krea/Krea-2-Raw` con el framework ai-toolkit. El modelo base es un generador de imagenes de texto que, segun la model card, usa un codificador de texto Qwen3-VL-4B con prompts en lenguaje natural y un VAE denominado `qwen_image_vae`. El LoRA se aplica mediante `LoraLoaderModelOnly` en ComfyUI, con una fuerza recomendada entre 0,85 y 1,0.

El entrenamiento se realizo sobre un conjunto curado de 96 imagenes, orientado a evitar el aspecto plastificado tipico de ciertos dataset de retrato y a conservar poros de la piel, hebras de pelo y texturas de cuero y metal. Los checkpoints publicados cubren etapas intermedias de 500 a 2.500 pasos, junto con los de 3.000 pasos (version lite) y 3.500 pasos (version por defecto). No se indican en la informacion disponible el numero de tokens, etapa de refinamiento o datos de composicion mas alla del tamano del dataset, ni si hubo human feedback o preferencias.

Para Krea 2 Turbo se recomienda `sampling_mode="turbo_fixed"`, `manual_shift=1.15`, 8 pasos, `cfg=1.0`, `euler` con `simple`. Para Krea 2 Raw se recomienda `sampling_mode="raw_dynamic"`, 28 pasos, `cfg=3.5`, mismo sampler y scheduler.

## Capacidades

- Generacion fotorealista de retratos (primeros planos, planos medios y de busto) con tonos de piel obsidiana, carbon y ebano.
- Generacion de planos corporales completos, de cabeza a pies, con coherencia de personaje en vestuario y armadura.
- Escenas ambientales amplias y cinematograficas con iluminacion de cueva, velas, luz de luna, fogatas y neblina.
- Fijacion de rasgos de raza y personaje mediante la etiqueta `dr0welf`: orejas puntiagudas, rostro y complexion especificos, pelo plateado o negro.
- Compatibilidad con variantes Turbo y Raw del modelo base.
- Compatibilidad con ComfyUI y con navegacion en pipeline text-to-image.
- No dispone de generacion de texto, codigo, matematicas, razonamiento ni tool calling, por ser un modelo de imagen.
- No tiene capacidades multilingues evaluadas ni modelo de lenguaje subyacente con las mismas.

## Casos de uso

- Diseno de personajes para campanas de rol o juegos de mesa: la etiqueta `dr0welf` unifica rasgos de raza y complexion en multiplas ilustraciones para que el mismo personaje aparezca consistente entre escenas.
- Preproduccion de cine o videojuego: generation de hojas de personaje (turnaround de cabeza y cuerpo completo) para comunicar la direccion de arte antes de modelar en 3D.
- Ilustracion de ficcion fantastica: portadas y piezas promocionales con retratos en primer plano iluminados con luz de vela o de luna, sin repeticion de poses.
- Generacion de assets para mundos subterraneos: galerias, salones, acantilados con cascadas y escenas de exploracion, siempre con el mismo elenco de personajes.
- Creacion de retratos coherentes para tarjetas de personaje o fichas de NPC en una wiki de mundo.
- Exploracion de variantes de vestuario y armadura manteniendo identidad de raza y rostro, usando pesos LoRA entre 0,85 y 1,0 para ajustar la fuerza del adaptador.
- Produccion en ComfyUI con Krea 2 Turbo para iteracion rapida a 8 pasos cuando se necesita volumen de opciones antes de pasar a Raw a 28 pasos para piezas finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay cifras de FID, CLIPScore, preferencia humana, SSIM de coherencia de personaje ni comparativas numericas con otros LoRA en los datos disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion. El repositorio del LoRA pesa 1,6 GB y el modelo base usa checkpoints fp8_scaled (Turbo) o bf16 (Raw); la VRAM final dependera de la implementacion del base, no solo del adaptador.
- GPU recomendadas: no se indican GPU concretas. Cualquier GPU que ejecute el modelo base Krea 2 en ComfyUI con los checkpoints indicados, ya sea fp8_scaled o bf16.
- Cabida en GPU de consumo: no disponible; depende de la carga del modelo base y del formato escogido.
- Despliegue: ComfyUI es el flujo dokumentado; con `UNETLoader`, `LoraLoaderModelOnly`, `Krea2ModelSampling`, `CLIPLoader`, `VAELoader` y `KSampler`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: no disponibles. Como orientacion de diseno, la ruta Turbo usa 8 pasos a cfg 1,0 y la ruta Raw 28 pasos a cfg 3,5, resoluciones probadas de 1024x1536, 1536x1024 y 1024x1024.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CosmicCrafter/krea2-dr0welf-lora | LoRA para Krea 2 | No disponible (1,6 GB en repo) | No disponible | Sin benchmarks publicados | other | Hugging Face, repo publico |
| Modelo base krea/Krea-2-Raw | Modelo de difusion | No disponible | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Krea 2 Turbo (mencionado en la model card) | Variante rapida del base | No disponible | No disponible | No disponible | No disponible | Referenciado en la model card |
| Otros LoRA de drow / elfo oscuro | LoRA especializados | No disponible | No disponible | No disponible | No disponible | No se han localizado en la informacion |

## Limitaciones y advertencias

- Alcance estrictamente de generacion de imagenes: no es un modelo de texto, codigo ni razonamiento, y no ofrece tool calling.
- Sesgos conocidos: no documentados por el autor. Como todo LoRA de rostros y razas, puede amplificar estereotipos visuales del dataset de 96 imagenes y mostrar poca diversidad facial si no se varia el prompt.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomias inconsistentes, manos, orejas o joyeria mal definidas, y detalles difusos con iluminacion extrema.
- Contexto de prompt: el modelo base usa un codificador Qwen3-VL-4B en lenguaje natural; no se debe introducir formato booru/comma-tag spam. La etiqueta `dr0welf` debe ir primero.
- Licencia `other`: no se especifican condiciones de uso comercial en la informacion disponible; es obligatorio revisar el texto de licencia del repositorio y la licencia del modelo base antes de cualquier uso en produccion.
- Limitaciones de idioma: no disponibles; el comportamiento multilingue del codificador de texto no esta evaluado.
- El repositorio tiene 0 descargas y 0 likes en el momento consultado; no hay evidencia de comunidad ni validacion externa.
- Los archivos del protector de nombres y checkpoints intermedios se publican sin documentacion de hiperparametros completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CosmicCrafter/krea2-dr0welf-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Archivos del adaptador: `krea2_dr0welf_v1.safetensors`, `krea2_dr0welf_v1_lite.safetensors` y `checkpoints/krea2_dr0welf_v1_00000*.safetensors` dentro del repositorio anterior
- Galeria de previsualizaciones: `previews/` dentro del repositorio anterior (imagenes de muestra de retrato y cuerpo completo)
- Framework de entrenamiento citado: ai-toolkit (sin URL en la informacion disponible)
- Interfaz de inferencia citada: ComfyUI (sin URL en la informacion disponible)
- Codificador de texto citado: Qwen3-VL-4B (sin URL en la informacion disponible)
