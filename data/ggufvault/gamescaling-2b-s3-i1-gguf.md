# ggufvault/GameScaling-2B-S3-i1-GGUF

## Resumen

GameScaling-2B-S3-i1-GGUF es la distribucion cuantizada en formato GGUF del modelo THUSI-Lab/GameScaling-2B-S3, publicada por ggufvault el 22 de diciembre de 2026. El modelo base es un ajuste de Qwen/Qwen3.5-2B orientado a agentes de videojuego y agentes encarnados (embodied agents), capaz de recibir observaciones de imagen y texto y emitir acciones mapeadas a teclado y raton. Esta version cuantizada emplea cuantizacion no lineal IQ4_XS generada con llama.cpp e imatrix, pensada para ejecucion local con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de desplegar un agente multimodal de ~2,7B de parametros en hardware de consumo, manteniendo el chat template ChatML de Qwen con soporte de tool calling y razonamiento. Su relevancia radica en que permite prototipar agentes de juego y control por vision sin GPU de datacenter, con una huella de repositorio de 1,9 GB.

La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 2.390.384.448 parametros de pesos completos segun los metadatos del Hub (la model card indica 2,72B como cifra redondeada). La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal imagen-texto) |
| Parametros totales | 2.390.384.448 (2,39B segun metadatos del Hub; la model card indica 2,72B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, proteccion de tensores de salida y embeddings en Q8_0) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base deriva de Qwen/Qwen3.5-2B y pertenece a la familia Qwen3_5ForConditionalGeneration, un transformer multimodal que acepta contenido de texto, imagen y video mediante tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). La model card del cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; unicamente etiqueta el modelo base con las categorias `continued-pretraining`, `game-agent`, `embodied-agent` y `keyboard-mouse`, lo que indica un preentrenamiento continuado sobre datos de juego y control.

La cuantizacion i1-GGUF se genero con llama.cpp usando un perfil de calibracion iMatrix (`kaggle_27b_q8`, referencia `bartowski_v6`). El corpus de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, un mix estratificado de chat multi-turno, function/tool calling, razonamiento matematico y codigo. El chat template ChatML de Qwen (7.125 caracteres) se copia del modelo base e incluye soporte de etiquetas think y de bloques `<tool_call>`, ademas de los tokens de parada `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Entrada multimodal de imagen y video (image-text-to-text), orientada a observaciones de pantalla de videojuegos.
- Emision de acciones de teclado y raton para agentes encarnados en entornos de juego.
- Tool calling / function calling mediante el formato `<tool_call>` con argumentos en JSON.
- Razonamiento en modo thinking (etiquetas think), heredado del linaje Qwen3.5.
- Capacidad de agente multi-paso mediante conversaciones con historial y llamadas a herramientas.
- Razonamiento matematico y generacion de codigo basicos, reflejados en el corpus de calibracion (GSM8K y Python Code Instructions).
- Soporte de system prompt y de plantillas Jinja2 con `--jinja` en llama.cpp.

## Casos de uso

- Agentes de juego autonomos: el modelo puede recibir capturas de pantalla del juego y emitir acciones discretas de teclado y raton, integrándose en un bucle de control como el de OmniGameArena que muestra la demo del modelo base.
- Automatizacion de pruebas de videojuegos (game QA): un bot controlado por el modelo ejecuta secuencias de entrada para explorar menus, detectar regresiones visuales y reportar estados anómalos sin escribir scripts especificos por juego.
- Agentes encarnados en simuladores 2D/3D: el modelo combina observaciones visuales con instrucciones textuales para tomar decisiones de navegacion o interaccion en entornos donde el estado se comunica por imagen.
- Asistentes de copiloto para jugadores: con tool calling, el modelo puede consultar APIs de estado del juego, guias o inventarios y responder al usuario durante la partida.
- Prototipado local de pipelines multimodal: al ejecutarse con Ollama o LM Studio, permite a desarrolladores validar flujos de vision-texto-accion en un portatil con GPU de consumo antes de escalar a un modelo mayor.
- Generacion asistida de scripts de automatizacion: a partir de una descripcion textual del comportamiento deseado, el modelo produce logica de control o llamadas a funciones que se despues se revisan e integran en el motor del juego.
- Educacion e investigacion en agentes: sirve como banco de pruebas en laboratorios docentes para estudiar politicas de agente, recompensas y fallos de alineacion en un modelo pequeno y ejecutable en local.

## Benchmarks y rendimiento

La model card del cuantizado no publica resultados numericos propios; solo enlaza las cifras de referencia del modelo base THUSI-Lab/GameScaling-2B-S3 antes de cuantizar. No se dispone de tabla de MMLU, HumanEval ni GSM8K en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: en torno a 1,6-2,0 GB para los pesos y contexto adicional variable segun la longitud de secuencia.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060 6GB, RTX 4060 8GB, RTX 4070 y superiores trabajan con comodidad.
- Cabe en GPU de consumo: si, incluidas GTX 1060 6GB, RTX 3050 6GB y portatiles con 4-6 GB de VRAM dedicada. Tambien puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien es compatible con transformers y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles. La cuantizacion IQ4_XS reduce el ancho de banda de memoria y suele aumentar la velocidad frente a Q4_K_M, pero no se aportan mediciones.
- El repositorio ocupa 1,9 GB, lo que incluye varios archivos GGUF del split o de distintos tamanos de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameScaling-2B-S3-i1-GGUF (este) | 2,39B | no disponible | texto + imagen/video | Apache 2.0 | GGUF en Hugging Face |
| THUSI-Lab/GameScaling-2B-S3 (base) | ~2,7B | no disponible | texto + imagen/video | Apache 2.0 | safetensors en Hugging Face |
| Qwen/Qwen3.5-2B (linaje) | ~2B | no disponible | texto (multimodal en variantes) | Apache 2.0 | Hugging Face |
| ggufvault/GameScaling-2B-S3-GGUF (K-quants) | 2,39B | no disponible | texto + imagen/video | Apache 2.0 | GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 |

La diferencia clave frente a los K-quants estandar del mismo autor es el algoritmo de cuantizacion: IQ4_XS con iMatrix en lugar de Q4_K_M, que ofrece un tamano ligeramente menor y proteccion de tensores criticos a costa de cierta perdida adicional de precision en tareas sensibles al redondeo.

## Limitaciones y advertencias

- Solo soporta ingles; las instrucciones o system prompts en castellano pueden degradar el comportamiento.
- La cuantizacion IQ4_XS introduce perdida de precision frente al modelo base en fp16/bf16, especialmente en tool calling complejo y razonamiento multi-paso.
- El modelo esta especializado en dominios de juego y control encarnado; su rendimiento fuera de esos contextos (documentos largos, programacion avanzada, matematicas complejas) no esta garantizado.
- Riesgo de alucinacion en tool calls: el modelo puede inventar nombres de herramientas o argumentos JSON invalidos, por lo que conviene validar las llamadas en produccion.
- La longitud de contexto no esta declarada explicitamente, lo que dificulta dimensionar historiales largos o frame buffers de observacion.
- El chat template Jinja2 contiene comentarios en chino en su cabecera; es un detalle a revisar si se integra en pipelines que inspeccionan plantillas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no documentadas en esta ficha; conviene consultar la model card de THUSI-Lab/GameScaling-2B-S3.
- No se han publicado mediciones de latencia ni de rendimiento por accion; en aplicaciones en tiempo real (juegos) es necesario medir el coste por frame antes de desplegar.
- El modelo tiene muy pocas descargas y cero likes en el momento de redactar la ficha; conviene validar su calidad en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GameScaling-2B-S3-i1-GGUF
- Modelo base: https://huggingface.co/THUSI-Lab/GameScaling-2B-S3
- Linaje Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- K-quants estandar del mismo autor: https://huggingface.co/ggufvault/GameScaling-2B-S3-GGUF
- Repositorio del proyecto GameScaling: https://github.com/THUSI-Lab/GameScaling
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
