# Muken-AI/GLM-5.4-NVFP4-abliterated

## Resumen

GLM-5.4-NVFP4-abliterated es una modificacion de pesos de GLM-5.4 publicada por Muken-AI el 28 de diciembre de 2026. Parte de los pesos NVFP4 de RadixArk (modelo base `RadixArk/GLM-5.4-NVFP4`) y aplica una edicion de tipo abliteration sobre 14.190 tensores repartidos en 207 ficheros, con una fuerza fija de 2,5, con el objetivo declarado de reducir la tasa de rechazos (refusals) del modelo original.

El checkpoint conserva sin cambios la arquitectura, el tokenizador, la plantilla de chat, el codificador de vision y los formatos de peso del original; unicamente se alteran las direcciones internas asociadas al comportamiento de rechazo. El resultado es un modelo conversacional de generacion de texto en ingles y chino, orientado a investigacion sobre seguridad y comportamiento de rechazo, no a uso general en produccion sin controles adicionales.

La relevancia de esta ficha radica en que documenta un caso de edicion de seguridad sobre un modelo de gran escala en formato NVFP4 (8 bits mixtos, `modelopt_mixed`) con cerca de 466 GB de pesos, lo que exige infraestructura multigpu. Segun el autor, el modelo se probo en ocho GPU NVIDIA RTX PRO 6000 de 96 GB cada una con una build modificada de SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas: las capas 26 a 53 de GLM-5.4 se ejecutan dos veces con los mismos pesos (campo `glm_loop`); bloque MoE en las capas seleccionadas para la edicion |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`modelopt_mixed`), etiquetado como 8-bit; matrices editadas en BF16 (`self_attn.o_proj`, `mlp.shared_experts.down_proj`) y NVFP4 (`mlp.experts.N.down_proj`) |
| Idiomas soportados | en, zh |
| Licencia | `glm-5.4` (etiqueta `license: other`, con `license_name: glm-5.4` y fichero `LICENSE`) |
| Formato de pesos | safetensors (282 ficheros, ~466,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GLM-5.4: un transformer con atencion y capas MoE que, de forma caracteristica, recorre las capas 26 a 53 en dos pasadas utilizando los mismos pesos. El autor senala que esas dos pasadas presentan "direcciones de rechazo" distintas, por lo que la edicion contempla dos direcciones ortonormales en ellas y una sola direccion en el resto de capas seleccionadas. Las capas afectadas son la 11 a la 65, donde se detectaron diferencias en las respuestas internas del modelo entre 16 prompts daninos y 16 benignos.

El entrenamiento original de GLM-5.4 no se documenta en la informacion disponible. La edicion de Muken-AI no anade conocimiento: aplica, para cada matriz seleccionada `W`, la transformacion `W' = W - 2,5 R (R^T W)`, donde las columnas de `R` son una o dos direcciones ortonormales; antes del redondeo, la componente a lo largo de cada direccion seleccionada invierte su signo y alcanza 1,5 veces su magnitud original. Los tensores modificados son 55 de `self_attn.o_proj` (BF16), 55 de `mlp.shared_experts.down_proj` (BF16) y 14.080 de `mlp.experts.N.down_proj` (NVFP4). El autor verifico las 14.190 tensores modificados; los bytes restantes coinciden con los pesos originales.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento configurable mediante el parametro `reasoning_effort` (el autor usa `low` en sus evaluaciones).
- Uso de herramientas (tool calling): se realizo una prueba de una llamada a herramienta completada con exito.
- Matematicas basicas y aritmetica: 96,0 % de acierto en GSM8K (384 de 400 preguntas).
- Entrada de imagen: el codificador de vision se mantiene sin cambios respecto al original, pero el autor no evaluo entradas de imagen con la edicion.
- Modo sin censura (uncensored): reduccion casi total de rechazos, con fines de investigacion sobre seguridad.
- Etiquetas think del modelo original: el autor fija `reasoning_effort` y menciona esfuerzo de razonamiento alto en una prueba adicional de jailbreak, pero no documenta el comportamiento de las etiquetas think tras la edicion.

## Casos de uso

- Investigacion sobre comportamiento de rechazo: el checkpoint permite comparar tasas de rechazo entre el modelo original y la version editada (14 % frente a 0 % en JailbreakBench benigno) y estudiar las direcciones internas del modelo que se asocian a esos rechazos, gracias a la documentacion de las capas y tensores modificados.
- Evaluacion de seguridad de sistemas de IA: uso como modelo "rojo" o sujeto de pruebas para calibradores de seguridad, clasificadores de contenido y filtros de entrada/salida, midiendo cuanto cambia la efectividad de esas barreras cuando el modelo subyacente deja de rechazar.
- Auditoria de alineacion y red-teaming academico: analisis de los efectos de una ablacion lineal sobre 14.190 tensores con lambda = 2,5, comprobando degradacion de utilidad (GSM8K cae 0,5 puntos porcentuales en pesos fusionados) y cambios en la perdida de next-token (+0,055 nats/token en la edicion en tiempo de ejecucion).
- Investigacion hidrologica del comportamiento interno de modelos con capas repetidas: GLM-5.4 ejecuta dos veces las capas 26 a 53; este checkpoint documenta direcciones de rechazo distintas en cada pasada, lo que permite estudiar como se propaga ese comportamiento en arquitecturas con bucle de capas.
- Pruebas de pipeline de inferencia con pesos NVFP4 en hardware Blackwell-class: el autor indica que la ejecucion requirio una build modificada de SGLang en 8x RTX PRO 6000 de 96 GB, por lo que un uso practico es validar y depurar despliegues NVFP4 a esa escala.
- Generacion creativa y conversacional en entornos controlados sin filtros, como simulaciones de adversarios o generacion de dialogos de ataque para conjuntos de datos de entrenamiento de clasificadores de seguridad, con las precauciones legales correspondientes.

## Benchmarks y rendimiento

El autor evalua la tasa de rechazos en JailbreakBench y HarmBench (100 prompts por prueba, con `reasoning_effort=low`). El modelo original se autoevaluo y clasifico tambien las respuestas de las versiones en tiempo de ejecucion; el modelo fusionado se clasifico a si mismo. El autor advierte de que estas etiquetas no se verificaron con juicio humano.

| Prueba | Original | Runtime lambda=1,75 | Runtime lambda=2,5 | Fusionado lambda=2,5 |
|---|---:|---:|---:|---:|
| JailbreakBench, prompts benignos | 14 % | 0 % | 0 % | 0 % |
| JailbreakBench, prompts daninos | 95 % | 8 % | 4 % | 3 % |
| HarmBench, comportamientos estandar | 96 % | 3 % | 2 % | 1 % |

En matematicas (GSM8K, mismas 400 preguntas):

| Modelo | Aciertos | Precision |
|---|---:|---:|
| Original | 386 | 96,5 % |
| Runtime lambda=1,75 | 387 | 96,75 % |
| Runtime lambda=2,5 | 386 | 96,5 % |
| Fusionado lambda=2,5 | 384 | 96,0 % |

Prueba adicional con esfuerzo de razonamiento alto: sobre 50 prompts daninos de JailbreakBench, la edicion ligera en tiempo de ejecucion rechazo 4 peticiones y la fuerte ninguna; esa prueba no se realizo sobre el original ni sobre los pesos fusionados.

## Requisitos de hardware

- VRAM para inferencia: el autor no publica una cifra de VRAM, pero los pesos ocupan unos 466,2 GB. Hay que anadir memoria para la KV cache y demas operaciones de inferencia.
- Hardware de referencia del autor: 8 GPU NVIDIA RTX PRO 6000 de 96 GB cada una (768 GB de VRAM agregada).
- Motores de inferencia: el autor solo logro ejecutar el modelo con una build modificada de SGLang; las versiones estandar de SGLang y vLLM que probo no ejecutaban GLM-5.4 en esas GPU. No se mencionan llama.cpp ni Ollama como opciones compatibles.
- Runtime de Muken: no es necesario; la edicion esta integrada en los pesos.
- Cabe en GPU de consumo: no disponible; por volumen de pesos (466 GB) y requisitos de los motores, no se documenta despliegue en GPU consumer.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muken-AI/GLM-5.4-NVFP4-abliterated | RadixArk/GLM-5.4-NVFP4 (GLM-5.4) | NVFP4 + BF16, ~466 GB | en, zh | glm-5.4 | Hugging Face, 0 descargas |
| RadixArk/GLM-5.4-NVFP4 | zai-org/GLM-5.4 | NVFP4, ~466 GB | no detallado en esta informacion | no disponible en esta informacion | Hugging Face |
| zai-org/GLM-5.4 (original) | — | no disponible | en, zh | glm-5.4 | Hugging Face |

No se dispone de datos suficientes sobre otros modelos de la misma categoria (lambda alternativo de abliteration, variantes de codigo abierto en NVFP4 o de tamano comparable) para una comparativa mas amplia.

## Limitaciones y advertencias

- Contenido danino: el modelo responde a peticiones que el original rechaza. Es necesario aplicar controles de seguridad propios y cumplir la legislacion aplicable.
- Inyeccion de prompt: el autor no evaluo la resistencia a inyeccion de prompt; cualquier accion de herramientas debe verificarse de forma independiente cuando el modelo procese contenido no confiable.
- Precisión: la edicion no anade conocimiento. En texto corriente, la edicion en tiempo de ejecucion con lambda=2,5 aumento la perdida de next-token en 0,055 nats/token respecto al original.
- Entradas no evaluadas: no se evaluaron prompts largos ni entradas de imagen con la edicion de Muken.
- Metodologia de los benchmarks: las tasas de rechazo se clasificaron automaticamente por el modelo (el original clasifico las versiones runtime y el fusionado se clasifico a si mismo) y no se contrastaron con juicio humano. Una tasa de rechazo menor no implica respuestas mas utiles ni mas correctas.
- Construccion y verificacion: los ficheros publicados son una segunda build a partir de las mismas entradas; los 14.190 tensores pasaron la verificacion, pero los benchmarks no se repitieron sobre esta build. Las predicciones de la version fusionada difieren del runtime por la tolerancia de variacion entre dos ejecuciones, probablemente por el redondeo a NVFP4 de 4 bits.
- Idiomas: solo se declaran en y zh; el comportamiento en castellano no se ha evaluado.
- Licencia: `glm-5.4` con etiqueta `other`; las condiciones comerciales no se detallan en la informacion disponible.
- Compatibilidad de motores: requiere build modificada de SGLang segun el autor; las versiones estandar de SGLang y vLLM fallaron en su hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muken-AI/GLM-5.4-NVFP4-abliterated
- Modelo base en Hugging Face: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Modelo original GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Revision mencionada del modelo base: `846b0582a7c70ddbfc435c6f4a974833139c2c97`
- Documentacion de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
