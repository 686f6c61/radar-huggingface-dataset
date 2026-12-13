# alexpospekhov/EGM-4B-Apple-Silicon-MLX

## Resumen

EGM-4B-Apple-Silicon-MLX es una conversion cuantizada a 4 bits en formato MLX del modelo nvidia/EGM-4B, un modelo multimodal de 4.437.815.808 parametros orientado a visual grounding (localizacion de regiones descritas por lenguaje natural en imagenes). El modelo original lo desarrolla NVIDIA Research y parte de Qwen3-VL-4B-Thinking, afinado mediante GRPO (Group Relative Policy Optimization) para producir cajas delimitadoras en JSON normalizado (bbox_2d) a partir de expresiones referenciales. Esta version la publica el usuario alexpospekhov y su proposito es ejecutar el modelo en Apple Silicon sin dependencias de PyTorch ni CUDA.

La relevancia de esta ficha es practica: demuestra que un modelo de grounding con cadena de razonamiento puede correr en memoria unificada de un Mac. La cuantizacion reduce el peso de 9,0 GB en BF16 a 4,19 GB en safetensors de 4 bits (grupo de 64), con una divergencia KL media de 0,001629 frente al original y una paridad top-1 de 3/3 en las pruebas realizadas.

El modelo conserva la arquitectura y el encoder visual de Qwen3-VL, el chat template y los delimitadores de razonamiento (etiquetas think) del modelo base, de modo que la salida mantiene el mismo formato JSON de coordenadas. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-4B-Thinking: encoder visual + LLM con modo thinking) |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (group size 64); el modelo base se distribuye en BF16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 bits); sin ficheros pickle |

## Arquitectura y entrenamiento

El modelo base nvidia/EGM-4B es un Qwen3-VL-4B-Thinking afinado por NVIDIA Research mediante aprendizaje por refuerzo con GRPO para la tarea de referring-expression visual grounding: dada una imagen y una frase que describe una region, el modelo emite coordenadas de caja delimitadora en JSON normalizado (bbox_2d). Incorpora un encoder visual y un modo de razonamiento que genera tokens intermedios con etiquetas think antes de la respuesta final.

Esta version no reentrena el modelo: aplica cuantizacion de pesos a 4 bits con mlx_vlm.convert (group size 64) y mantiene intactas la configuracion del encoder visual, el chat template y los delimitadores de pensamiento. La validacion se hizo con un oraculo independiente en doble precision IEEE-754 (FP64): 455.808 logprobs comparados, coseno de 0,999718, SNR de 27,90 dB y KL por prompt de 0,00158, 0,00210 y 0,00121. Los pesos se distribuyen en safetensors y no requieren trust_remote_code.

## Capacidades

- Visual grounding por expresion referencial: localiza en la imagen la region descrita por una frase y devuelve coordenadas en JSON (bbox_2d).
- Razonamiento multimodal con cadena de pensamiento (etiquetas think) antes de emitir las coordenadas.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Salida estructurada en JSON normalizado, adecuada para postprocesado automatico.
- Capacidad de localizar multiples objetivos no solapados en una misma imagen (se documenta un caso con 4/4 objetivos localizados).
- Conversacional multi-turno segun el chat template heredado de Qwen3-VL.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso mas alla del modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.
- Multilingue: solo se declara ingles (en).

## Casos de uso

- Anotacion automatica de datasets de vision: dado un corpus de imagenes y descripciones textuales, el modelo genera cajas delimitadoras en JSON para preetiquetar datos de entrenamiento de detectores, reduciendo el trabajo manual de anotacion.
- Inspeccion tecnica de imagenes en campo: sobre fotografias de instalaciones (por ejemplo, una sala blanca), permite localizar elementos descritos por el operario y devolver coordenadas verificables, util en documentacion de mantenimiento.
- Asistentes de accesibilidad: un usuario describe un objeto o region de una imagen y el sistema devuelve su ubicacion exacta para resaltarla o describirla, aprovechando el modo thinking para desambiguar descripciones ambiguas.
- Automatizacion de tareas de interfaz grafica (GUI grounding): localizar botones, campos o elementos descritos en lenguaje natural dentro de capturas de pantalla para pipelines de automatizacion de escritorio.
- Prototipado en local sin GPU dedicada: desarrolladores con un Mac de 16 GB o mas de memoria unificada pueden evaluar un modelo de grounding sin CUDA ni PyTorch, usando mlx-vlm como runtime.
- Verificacion de contenido visual en pipelines de moderacion: comprobar si una region descrita (por ejemplo, un logotipo o un objeto concreto) aparece en una imagen y en que coordenadas, integrando la salida JSON en un servicio de revision.
- Investigacion en aprendizaje por refuerzo multimodal: servir como referencia cuantizada para comparar el comportamiento del modelo BF16 frente al de 4 bits en tareas de grounding con margenes de IoU estrictos.

## Benchmarks y rendimiento

Mediciones del autor en Apple M3 Max (GPU de 40 nucleos, 48 GB de memoria unificada, macOS 27.3 RC, MLX 0.32.5, mlx-vlm 0.8.4):

| Metrica | Valor medido | Notas |
|---|---:|---|
| Tamano en disco | 4,19 GB | safetensors 4 bits, sin pickle |
| Tiempo de carga | 1,83 s | 2,98x mas rapido que 5,45 s en BF16 |
| Velocidad de decodificacion | 30,0 a 40,0 tok/s | Con cadena de pensamiento activada |
| Memoria Metal maxima | 6,68 GB | 32 % menos que 9,77 GB en BF16 |
| KL media frente a BF16 | 0,001629 | 455.808 logprobs, top-1 3/3 |
| Coseno de logprobs | 0,999718 | SNR 27,90 dB |
| Grounding en imagen NASA KSC | 4/4 objetivos | 24,3 tok/s medios (rango 13,8 a 34,1 tok/s) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, RefCOCO IoU) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: el autor indica Macs con 16 GB o mas; el pico de memoria Metal medido es de 6,68 GB en un M3 Max.
- GPU recomendadas: Apple Silicon (M3 Max probado con GPU de 40 nucleos); no se documentan pruebas en A100, H100 ni RTX 4090 porque el formato MLX es especifico de Apple Silicon.
- Cabe en GPU de consumidor: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPU NVIDIA por el formato de pesos.
- Despliegue: mlx-vlm (comando python3 -m mlx_vlm.generate); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia: carga de 1,83 s; decodificacion de 30,0 a 40,0 tok/s en prompts cortos y 13,8 a 34,1 tok/s en consultas de grounding largas; latencia extremo a extremo de grounding de 5,61 a 10,96 s por la cadena de pensamiento.
- Integridad: el repositorio incluye SHA256SUMS para verificar las descargas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EGM-4B-Apple-Silicon-MLX (esta ficha) | 4.437.815.808 | no disponible | MLX 4 bits, safetensors | Apache 2.0 | Hugging Face, solo Apple Silicon |
| nvidia/EGM-4B (base) | 4.437.815.808 | no disponible | BF16, safetensors | Apache 2.0 | Hugging Face, requiere stack PyTorch/CUDA |
| Qwen/Qwen3-VL-4B-Thinking (modelo de partida) | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (IoU, precision de grounding) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cadena de pensamiento previa a las coordenadas eleva la latencia extremo a extremo de grounding a 5,61-10,96 s, pese a la velocidad de decodificacion.
- La cuantizacion a 4 bits esta pensada para Macs con memoria limitada; para evaluar margenes estrictos de IoU en RefCOCO el autor recomienda comparar con el BF16 original.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- El modelo esta especializado en visual grounding; no se documentan capacidades generales de texto, codigo o matematicas mas alla de las heredadas de Qwen3-VL.
- Riesgo de alucinacion de coordenadas en imagenes ambiguas o descripciones poco precisas: no se han publicado tasas de error en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar la atribucion a NVIDIA y a Qwen segun los terminos de la licencia.
- Dependencia de plataforma: los pesos MLX no son portables a CUDA ni a CPU generica sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversion reciente y poco validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/EGM-4B-Apple-Silicon-MLX
- Modelo base: https://huggingface.co/nvidia/EGM-4B
- Modelo de partida: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Repositorio de codigo y scripts: https://github.com/alexpospekhov/cosmos-egm-apple-silicon
- Coleccion en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-cosmos-and-egm-on-apple-silicon-6b1e414471bfb89b06eb88f0
