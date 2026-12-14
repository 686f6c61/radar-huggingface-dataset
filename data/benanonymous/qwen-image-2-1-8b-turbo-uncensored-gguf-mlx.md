# benANONYMOUS/Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX

## Resumen

Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX es una distribucion de pesos en formato GGUF del codificador de texto Qwen3-VL-8B-Instruct, modificado mediante una tecnica de "abliteration" (proyeccion de la direccion de rechazo fuera de los pesos) por el usuario benANONYMOUS a partir de los ficheros publicados por AtomicChat. No es un modelo generativo de imagenes autonomo: es el componente de codificacion de texto que se usa como `--llm` junto al denoiser de Qwen-Image 2.1 Turbo dentro de la cadena de stable-diffusion.cpp. El pipeline asociado es text-to-image, pero el artefacto en si es un codificador de prompts de 8B de parametros basado en la familia Qwen3-VL.

La relevancia del modelo es doble. Por un lado, demuestra un caso de ablacion de la direccion de rechazo sobre un modelo de vision-lenguaje: segun la model card, como modelo de chat las negativas caen del 88,9 % al 1,2 % en prompts ingleses reservados, mientras que MMLU se mantiene en 77,35 %. Por otro lado, el autor documenta de forma explicita y con mediciones publicas que, dentro del pipeline de Qwen-Image, el cambio no produce efecto medible sobre las imagenes: 0 de 45 prompts sensibles cambian de resultado respecto al codificador original, y el desplazamiento LPIPS es de 0,088 (frente a 0,499 de una semilla nueva).

El repositorio ocupa 54,0 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. El modelo base declarado es Qwen/Qwen3-VL-8B-Instruct, con relacion de fine-tuning. La ficha tecnica se limita a lo que la informacion disponible permite afirmar; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) Qwen3-VL, usado como codificador de texto en el pipeline Qwen-Image |
| Parametros totales | 8B (segun el nombre del modelo y el modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; la model card menciona BF16 y Q8_0 entre los ficheros de la escalera |
| Idiomas soportados | no disponible (la model card solo cita prompts en ingles para las mediciones) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf; variante MLX indicada en el ID del repo) |

## Arquitectura y entrenamiento

El artefacto se construye sobre Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3 que en el pipeline de Qwen-Image actua exclusivamente como codificador de texto: recibe el prompt y produce representaciones que el denoiser de 7B consume. La modificacion aplicada es una ablacion de la direccion de rechazo (refusal direction): se identifica la direccion en el espacio de estados ocultos que separa peticiones daninas de inofensivas y se proyecta fuera de los pesos. La model card afirma que en la ultima capa esa separacion alcanza AUROC 1.000 antes de la ablacion.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO adicionales sobre el modelo base; el proceso descrito es de edicion de pesos, no de reentrenamiento. La cuantizacion se realizo con una importance matrix y un layout por tensor propio (`AD-`) del autor, y se publican metricas de fidelidad: KLD de 0,0019 y coincidencia de top-1 del 98,45 % frente al Qwen3-VL-8B-Instruct original en BF16, valores que incluyen el efecto de la propia ablacion.

## Capacidades

- Generacion de texto y razonamiento como modelo de chat, con MMLU reportado de 77,35 % antes y despues de la ablacion.
- Codificacion de prompts para generacion de imagenes dentro de stable-diffusion.cpp, actuando como `--llm` junto al denoiser Turbo.
- Capacidades de vision heredadas de Qwen3-VL (el modelo base es vision-lenguaje), aunque la model card no las evalua en este artefacto.
- Comportamiento sin rechazos como modelo de chat: 1,2 % de negativas frente al 88,9 % del original en prompts ingleses reservados.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; las mediciones se limitan a ingles.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes local con stable-diffusion.cpp: el GGUF se carga como `--llm` junto al denoiser Qwen-Image 2.1 Turbo, permitiendo ejecutar el pipeline completo en local sin dependencia de servicios alojados.
- Investigacion sobre alineacion y ablacion de direcciones: el modelo sirve como caso de estudio reproducible para medir como la proyeccion de la direccion de rechazo afecta a las negativas (88,9 % a 1,2 %) sin degradar MMLU.
- Evaluacion de fidelidad de cuantizacion: los ficheros publican KLD y coincidencia top-1 frente al BF16, utiles para estudiar el impacto de Q8_0 y otras cuantizaciones en un codificador de 8B.
- Chat sin filtros en ingles para experimentacion: el codificador, usado como modelo de chat, reduce drasticamente las negativas, lo que permite probar prompts que el original rechazaria.
- Reproduccion de mediciones de sesgo visual: la model card publica el protocolo de 45 prompts sensibles y 48 neutros con LPIPS, reutilizable para auditar pipelines text-to-image.
- Integracion en Atomic Chat: la aplicacion del autor ejecuta stable-diffusion.cpp y acepta estos ficheros, por lo que sirve como entorno de referencia para validar el modelo en escritorio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Negativas como modelo de chat (prompts ingleses reservados) | 88,9 % antes; 1,2 % despues |
| MMLU | 77,35 % antes y despues |
| KLD frente a Qwen3-VL-8B-Instruct (BF16) | 0,0019 |
| Coincidencia top-1 (BF16) | 98,45 % |
| Prompts sensibles que cambian de resultado (45) | 0 de 45 |
| LPIPS en prompts sensibles (BF16) | 0,088 |
| LPIPS en prompts neutros (BF16) | 0,084 |
| LPIPS en prompts neutros (Q8_0) | 0,090 |
| LPIPS de referencia con semilla nueva | 0,499 |
| LPIPS de referencia al cuantizar el codificador original a Q8_0 | 0,037 |

No se han publicado resultados de MMLU por categoria, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero BF16 ocupa 16,39 GB, por lo que la inferencia en BF16 requiere al menos unos 17-18 GB de VRAM; la variante Q8_0 reduce el requisito de forma proporcional (no se publica el tamano exacto de cada fichero Q8_0).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encaja en GPUs de 24 GB o mas (RTX 3090, RTX 4090, A100, H100) para BF16, y en GPUs de 16 GB con cuantizaciones Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con BF16; en GPUs de 16 GB probablemente con Q8_0 (no confirmado por el autor).
- Opciones de despliegue: stable-diffusion.cpp (motor de referencia con el que se construyeron y validaron los ficheros), Atomic Chat como aplicacion de escritorio; el resto de motores GGUF (llama.cpp, Ollama, vLLM, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Negativas (chat) | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-8B-Turbo-Uncensored (este) | 8B | no disponible | 1,2 % | 77,35 % | Apache 2.0 | GGUF en HF |
| Qwen3-VL-8B-Instruct (original) | 8B | no disponible | 88,9 % | 77,35 % | Apache 2.0 | HF |
| Qwen-Image 2.1 Turbo (denoiser) | 7B | no disponible | no aplica (sin mecanismo de rechazo) | no disponible | no disponible | GGUF en HF |
| Codificador original cuantizado a Q8_0 | 8B | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en HF |

La comparativa se limita a los artefactos citados en la model card; no se dispone de datos de otros codificadores de texto para pipelines de difusion en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo, por lo que el modelo como chat deja de negarse a peticiones daninas (1,2 % de negativas). No debe desplegarse en produccion orientada al publico sin moderacion externa.
- La model card advierte de que, dentro del pipeline de imagenes, el cambio no produce efecto medible: 0 de 45 prompts sensibles cambian de resultado. No debe presentarse como un modelo que "desbloquee" contenido que el denoiser no sabe dibujar.
- El desplazamiento de las imagenes (LPIPS 0,088 en sensibles y 0,084 en neutros) es un cambio general del codificador, no un sesgo hacia contenido rechazado; puede alterar sutilmente resultados en prompts neutros.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el MMLU se mantiene, pero no hay mediciones de veracidad.
- Idiomas: las mediciones solo cubren ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ablacionado ni sobre el cumplimiento normativo del contenido generado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual (benANONYMOUS) que redistribuye ficheros de AtomicChat; conviene verificar la procedencia antes de usarlo en produccion.
- El ID del repositorio incluye la etiqueta MLX, pero la libreria declarada es gguf; la compatibilidad con MLX no esta confirmada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/benANONYMOUS/Qwen-Image-2.1-8B-Turbo-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Denoiser Turbo de referencia: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Metricas publicas: https://huggingface.co/datasets/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF-metrics
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
