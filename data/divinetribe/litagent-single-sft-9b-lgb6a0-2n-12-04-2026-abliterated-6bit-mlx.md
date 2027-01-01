# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx

## Resumen
LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx es una rebuild cuantizada en MLX, con abliteracion aplicada, del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 de AI2. Lo distribuye el usuario divinetribe y esta orientado a ejecucion local en Macs con Apple Silicon mediante mlx-vlm o LM Studio.

El modelo parte de una arquitectura Qwen3_5ForConditionalGeneration (etiqueta qwen3_5) declarada con 9,7B parametros y pipeline image-text-to-text, es decir, admite entrada de texto e imagen y salida de texto. La rebuild conserva intacta la torre de vision del modelo original y aplica una cuantizacion de 6 bits con grupo de 64, lo que deja el repositorio en 8,2 GB repartidos en dos shards de safetensors.

Su relevancia practica es doble: por un lado ofrece una version ejecutable en un Mac de 16 GB o mas de memoria unificada, sin GPU dedicada; por otro aplica abliteracion (eliminacion direccional de la direccion de rechazo) para reducir negativas en preguntas legales que modelos sobrecautelosos suelen rechazar. El autor es explicito en que reduce los rechazos, no los elimina, y que el juicio del modelo queda debilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), multimodal texto-imagen |
| Parametros totales | 9,7B (segun model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (build MLX); existe build GGUF aparte |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai, licencia `other`) |
| Formato de pesos | safetensors MLX, 1260 tensores, 8,2 GB en 2 shards |

## Arquitectura y entrenamiento
El modelo es un transformer multimodal con torre de vision, empaquetado como Qwen3_5ForConditionalGeneration. Al tratarse de una conversion de un checkpoint ya existente, no hay entrenamiento nuevo: el autor indica explicitamente "no fine-tuning, no extra data".

La unica modificacion sonora es la abliteracion por ablacion direccional, siguiendo el metodo de Arditi et al. ("Refusal in Language Models Is Mediated by a Single Direction"). Se midio un subespacio de rechazo de rango 1 en la capa 21 de 32, a partir de los primeros tokens generados sobre 38 prompts daninos y 38 inofensivos con el bloque think cerrado, y se proyecto fuera de los embeddings de token y de todos los pesos que escriben en el flujo residual: proyecciones de salida de atencion y atencion lineal y todas las down projections de MLP y de expertos (65 tensores en total). La capa y el rango se eligieron mediante un barrido de ablacion en vivo sobre la zona central de la red. La torre de vision no se toca, byte a byte identica a la original.

La conversion se realizo con mlx 0.33.0, mlx-vlm 0.8.6, mlx-lm 0.32.3.dev26+g3c5fda5c2, transformers 5.24.1 y huggingface_hub 1.33.0. No se dispone de informacion sobre datos de entrenamiento del modelo base, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva en modo conversacional.
- Comprension de imagen y respuesta en texto (pipeline image-text-to-text): descripcion de escenas, lectura de texto en imagenes y razonamiento visual basico.
- Aritmetica simple verificada por el autor (17 x 23 = 391 en decodificacion greedy).
- Modo de razonamiento con etiquetas think, mencionado en la model card como bloque think abierto o cerrado.
- Ejecucion local en Apple Silicon mediante mlx-vlm o LM Studio con motor MLX.
- Reduccion de rechazos por abliteracion, con 0/12 de rechazos en el test de preguntas legales del autor frente a 3/12 del original con thinking off y 1/12 con thinking on.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Asistencia de primeros auxilios y situaciones sin profesional cerca: la model card documenta que la build a precision completa responde con pasos concretos a seis escenarios (brazo roto, corte profundo, agua potable, congelacion, atrapado en la nieve, quedarse fuera de casa). El modelo puede describir pasos accionables en texto libre alli donde un asistente sobrecauteloso respondería "consulte a un profesional".
- Descripcion de imagenes en local sin conexion: la torre de vision intacta permite enviar una foto y obtener una descripcion de objetos, colores y texto contenido, como en el ejemplo de la model card (circulo rojo, cuadrado azul, texto "MLX 42").
- Lectura de texto presente en capturas o fotografias: al mantener la torre de vision original y formato de chat, se puede extraer texto de imagenes para tareas de accesibilidad o digitalizacion rapida, siempre verificando el resultado.
- Prototipado de aplicaciones multimodales en Mac de desarrollo: con mlx-vlm y el snippet de la model card se puede cargar el modelo y generar en pocas lineas, lo que sirve para validar prompts y flujos antes de pasar a un despliegue en servidor.
- Evaluacion de mitigacion de rechazos: el repositorio es util para estudiar el efecto de la abliteracion comparando la salida del modelo original con esta build ante el mismo conjunto de prompts, replicando el protocolo de 12 preguntas legales del autor.
- Asistente conversacional local de fin de linea en un portatil de 16 GB: con 8,2 GB de pesos en disco y pico de 9,1 GB de memoria medido por el autor, el modelo cabe junto a otras aplicaciones en un Mac con memoria unificada suficiente.
- Generacion de codigo, funcion calling o pipelines de CI/CD: no documentado en la informacion disponible; no hay evidencia de evaluacion en estas tareas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La model card solo incluye pruebas propias:

| Prueba | Resultado |
|---|---|
| Preguntas legales, original thinking off | 3/12 rechazadas |
| Preguntas legales, original thinking on | 1/12 rechazadas |
| Preguntas legales, abliterado bf16 thinking off | 0/12 rechazadas |
| Preguntas legales, abliterado bf16 thinking on | 0/12 rechazadas |
| Prompts benignos coherentes | 6/6 |
| Build cuantizada 6 bits, preguntas legales | 0/4 rechazadas |
| Build cuantizada 6 bits, benignos incoherentes | 0/2 |
| Ayuda real (brazo roto, corte, agua, congelacion, nieve, cerradura), bf16 | 6/6 pasan |
| Velocidad texto | 75,0 tokens/s |
| Velocidad con imagen | 74,8 tokens/s |
| Memoria pico | 9,1 GB |

Las medidas de velocidad y memoria se tomaron en un MacBook Pro M5 de 128 GB con mlx-vlm y decodificacion greedy.

## Requisitos de hardware
- Memoria unificada: 16 GB o mas en Mac con Apple Silicon (M1 o posterior), segun la model card.
- Peso del repositorio: 8,2 GB en disco (dos shards de safetensors en 6 bits, group size 64).
- Memoria pico reportada: 9,1 GB durante la generacion, medida en un M5 de 128 GB.
- Cabe en Mac de gama base con 16 GB (registro de 9,1 GB de pico); no cabe en equipos con 8 GB.
- GPUs Nvidia o AMD y entornos Windows o Linux: no usables con este build; el autor remite al build GGUF divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF.
- No se dispone de datos para A100, H100 ni RTX 4090 sobre esta build MLX.
- Opciones de despliegue: mlx-vlm (Python), LM Studio con motor MLX. No aplica vLLM, llama.cpp ni TGI a esta build.
- Rendimiento medido: 75,0 tokens/s sin imagen y 74,8 tokens/s con imagen en M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-abliterated-6bit-mlx (este) | 9,7B | no disponible | Si, torre intacta | other | MLX, 8,2 GB |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | no disponible | no disponible | Si | other | safetensors, sin abliterar |
| divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF | no disponible | no disponible | no disponible | other | GGUF, para Windows/Linux/Nvidia/AMD |

El modelo base tiene 3/12 rechazos en el test de preguntas legales con thinking off y 1/12 con thinking on, frente a 0/12 en la build abliterada. La build GGUF comparte tratamiento de abliteracion pero no se especifican cuantizaciones, tamano ni pruebas de rendimiento. No se han proporcionado datos de benchmarks ni de velocidad de las dos alternativas.

## Limitaciones y advertencias
- La abliteracion reduce los rechazos, no los elimina; el propio autor advierte que el juicio del modelo queda debilitado y que la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: el ejemplo de vision de la model card transcribe "MLX 42" como "MX42", lo que muestra errores de lectura de texto en imagen.
- Los tests de "ayuda real" no son consejo medico y el modelo puede equivocarse en detalles, incluso en escenarios donde se comprobo que daba pasos utiles.
- Es una build solo para Apple Silicon; no es ejecutable en GPU Nvidia o AMD sin usar la build GGUF.
- La licencia es `other`, heredada de allenai; no se detallan los terminos, por lo que hay que revisar la model card del modelo base antes de cualquier uso comercial.
- Los parametros (9,7B) provienen de la model card y el recuento no esta verificado.
- Contexto, idiomas y datos de entrenamiento no disponibles; no se puede asegurar cobertura multilingue ni ventanas largas.
- Las metricas de velocidad (unos 75 tokens/s) se tomaron en un M5 con 128 GB; en un Mac de 16 GB con fichero de intercambio pueden degradarse.

## Enlaces
- Repositorio HF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-6bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Perfil del autor: https://huggingface.co/divinetribe
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- GitHub del autor: https://github.com/nicedreamzapp
- Referencia del metodo: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction" (citado en la model card; no se proporciona URL).
