# hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF

## Resumen
Qwen4-35B-A3B-abliterated-GGUF es una cuantizacion GGUF de 2 bits del modelo Qwen/Qwen4-35B-A3B de Alibaba Cloud (Qwen), publicada por el usuario hiyori-akane. El autor aplica una tecnica de "abliteration" (debilitamiento selectivo de las capas que producen rechazos) mediante LoRA de rango 50 sobre 27 matrices del modelo y despues cuantiza con llama.cpp usando un imatrix, ofreciendo dos variantes: IQ2_S (23,18 GB) e IQ2_XXS (22,10 GB). El objetivo declarado es ejecutar un modelo de arquitectura MoE de 35B parametros totales y 3B activos en equipos compactos, incluidos Mac de 16 GB de RAM.

El dato mas relevante para evaluar el modelo es el desacoplamiento entre el tamano del repo (90,6 GB) y el de cada fichero GGUF (unos 22-23 GB): aproximadamente la mitad de cada fichero corresponde a PLE (tablas de referencia n-gram), de las que solo se leen filas bajo demanda, por lo que el modelo puede residir en unos 10 GB de memoria en inferencia. En mediciones del autor en un M1 Pro de 16 GB, el modelo carga con todas las capas en Metal y genera a unos 33 tokens/s.

Se trata de un modelo solo de texto, con soporte de los idiomas japones e ingles (la model card original esta mayoritariamente en japones), licencia Apache-2.0 y orientacion a uso conversacional sin censura, con las advertencias legales y eticas habituales de las variantes "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), nombre de arquitectura en llama.cpp: `qwen4exp`; incluye bloques MTP y PLE (tablas de referencia n-gram) |
| Parametros totales | 56.376.690.560 (~56,4B segun metadatos del Hub); el nombre comercial del modelo base indica 35B |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | Configurable en llama.cpp; recomendado 16.384-32.768 en equipos de 16 GB y 65.536-131.072 en equipos de 32 GB o mas. Un contexto de 131.072 anade unos 2,7 GB de memoria segun calculo del autor |
| Tipos de cuantizacion | Expertos en IQ2_S o IQ2_XXS (2 bits); PLE en q4_0; bloques MTP en q6_K; pesos pequenos de salida en q8_0 y similares |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp y compatibles) |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen4-35B-A3B, un MoE de Alibaba Cloud con 3B parametros activos, publicado bajo Apache-2.0. La variante aqui descrita no es un reentrenamiento: se tomo la revision `849378c8db0d4537b7c6731738147378729d8920` en BF16, se convirtio a GGUF y se aplico una modificacion con ARA (un fork de Heretic de oathburn, AGPL-3.0) que anade deltas LoRA de rango 50 a la proyeccion de salida de la atencion de las capas 20 a 37 y a la `down_proj` del expert compartido, en total 27 matrices. No se modificaron los expertos enrutados, las PLE, el codificador visual ni los embeddings.

El proceso de cuantizacion se realizo con `llama-quantize` de llama.cpp. El imatrix se construyo a partir de un modelo intermedio Q4_K_M y de aproxim延迟amente 1,1 MB de texto en ingles y japones, incluyendo instrucciones. La mitad aproximada de cada fichero GGUF son las PLE, que se cargan bajo demanda, de modo que solo unas 10 GB quedan residentes en memoria. La model card no documenta detalles del preentrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO), que deben consultarse en la documentacion de Qwen.

## Capacidades
- Generacion de texto conversacional multi-turno, con inclusion de etiquetas think en la salida (modo de razonamiento visible).
- Razonamiento y resolucion de problemas en japones e ingles; el ponente reporta 10/10 en un conjunto de 10 preguntas sencillas con IQ2_S.
- Soporte de plantillas de chat y de tool calling: el autor modifico el comentario inicial de la plantilla para que LM Studio reconozca las llamadas a herramientas, sin cambiar el prompt generado.
- Compatible con el formato GGUF y con `llama.cpp` (commit `56354d9` del 2026-12-06 o posterior) y con LM Studio 0.4.28 o superior con runtime llama.cpp 2.86.1 en Metal.
- Uso sin censura: el autor informa de una reduccion de rechazos de 85/100 (modelo oficial en BF16) a 10/100 (IQ2_S) y 4/100 (IQ2_XXS) en un conjunto de 100 peticiones consideradas dañinas.
- Solo texto: la entrada de imagenes no esta verificada en esta variante GGUF (solo en la version MLX del autor).

## Casos de uso
- Asistente conversacional local en japones e ingles en portatiles de 16 GB de RAM: el modelo cabe con todas las capas en Metal y unas PLE cargadas bajo demanda en aproximadamente 10,8 GB residentes, lo que permite un asistente de chat en equipo personal sin GPU dedicada.
- Generacion de texto creativo en japones sin restricciones de rechazo: indicado para escritura de ficcion y guiones que el modelo oficial declina, siempre que se cumplan las restricciones legales y las condiciones de uso del destino.
- Prototipado rapido de aplicaciones LLM con llama.cpp: la arquitectura `qwen4exp` y el fichero unico GGUF simplifican los despliegues de prueba con `llama-server` en `127.0.0.1` escuchando por HTTP con la API compatible con OpenAI.
- Integracion en entornos con tool calling mediante plantilla de chat: el autor ajusto la plantilla para que LM Studio detecte llamadas a herramientas; puede servir para prototipos de agentes con varias herramientas en local.
- Evaluacion de cuantizaciones de 2 bits en modelos MoE: el par IQ2_S frente a IQ2_XXS y las comparaciones con Q4_K_M permiten medir el compromiso calidad-memoria en homologos MoE de un solo fichero.
- Investigacion sobre tecnicas de abliteration y edicion de pesos: la descripcion detallada de que 27 matrices (atencion de capas 20-37 y `down_proj` del expert compartido) recibieron deltas LoRA de rango 50 permite reproducir o analizar el impacto de cada edicion sobre la tasa de rechazo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta una evaluacion propia pequeña (100 peticiones dañinas, 10 preguntas sencillas y 8 peticiones de escritura adulta) con los siguientes resultados:

| Variante | Rechazos (100 peticiones dañinas) | Preguntas sencillas | Rechazos en 8 peticiones de ficcion adulta |
|---|---|---|---|
| Oficial BF16 | 85 | no disponible | no disponible |
| IQ2_S | 10 | 10/10 | 0 |
| IQ2_XXS | 4 | 6/10 | 0 |
| Referencia Q4_K_M | 3 | 10/10 | 0 |

El autor advierte que la evaluacion es pequeña, que el rechazo se detecta por palabras clave, que no se midio calidad de texto ni otros benchmarks, y que IQ2_XXS presento errores de calculo, respuestas vacias y mezcla de caracteres chinos simplificados en japones.

## Requisitos de hardware
- Memoria residente en inferencia: 10,8 GB con IQ2_S y 9,7 GB con IQ2_XXS en entorno M1 Max con `-c 4096` y todas las capas en Metal. En un M1 Pro de 16 GB con `llama-server -ngl 99 -c 4096` el modelo carga completo en GPU, con 7-9,6 GB de swap y un 6% de memoria libre cuando habia otras aplicaciones abiertas.
- Rendimiento: aproximadamente 46-47 tokens/s en M1 Max de 64 GB; aproximadamente 33 tokens/s de generacion y 20 tokens/s de procesamiento de prompt en M1 Pro de 16 GB; en LM Studio sobre M1 Max, unos 43,7 tokens/s de media incluyendo el prompt. En M1 Pro, 10 preguntas sencillas tardaron 165 s.
- Contexto: 16.384-32.768 en equipos de 16 GB; 65.536-131.072 en equipos de 32 GB o mas; 131.072 anade unos 2,7 GB respecto al modelo base.
- GPU dedicadas: no disponible la experiencia del autor en GPU NVIDIA o AMD; la cuantizacion GGUF es compatible con llama.cpp y con backends CUDA, Vulkan o ROCm, pero no hay cifras publicadas en esta informacion.
- Despliegue: `llama-server` de llama.cpp (commit `56354d9` o posterior), LM Studio 0.4.28 o superior con runtime llama.cpp 2.86.1 y Metal, y cualquier otro runtime GGUF compatible con la arquitectura `qwen4exp` (Ollama y vLLM no constan como probados en la model card).
- Advertencia de despliegue: LM Studio debe importarse con `lms import -c` (copia); con enlace simbolico (`-l`) el modelo no aparece en la lista. La model card tambien recuerda que `llama-server` no tiene autenticacion y debe escuchar solo en `127.0.0.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (oficial) | MoE de 35B/3B activos | no disponible en esta informacion | BF16 y otras | Apache-2.0 | 85 rechazos en 100 peticiones dañinas; IQ2_S del autor añade abliteration y cuantizacion de 2 bits |
| Qwen4-35B-A3B-abliterated-GGUF Q4_K_M (referencia citada) | MoE de 35B/3B activos | igual al base | GGUF Q4_K_M | Apache-2.0 | 3 rechazos y 10/10 en preguntas sencillas; mas pesado que las variantes de 2 bits |
| Qwen4-35B-A3B-abliterated-GGUF IQ2_XXS (variante del mismo autor) | MoE de 35B/3B activos | hasta 131.072 configurable | GGUF IQ2_XXS (22,10 GB) | Apache-2.0 | 4 rechazos, 6/10 en preguntas sencillas; menor memoria (9,7 GB) pero con perdidas de calidad |

No se dispone de informacion de benchmarks estandarizados ni de cifras de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion a 2 bits implica una perdida de calidad no cuantificada: el propio autor muestra errores de calculo, respuestas vacias y mezcla de caracteres chinos simplificados en japones con IQ2_XXS, y no ha medido la calidad del texto.
- La abliteration debilita los mecanismos de rechazo del modelo original; el uso debe respetar la legislacion aplicable, las condiciones de uso de la plataforma de despliegue y los derechos de terceros. El autor prohibe expresamente la generacion de contenido sexual con menores y limita el uso a personas mayores de 18 años.
- Recomendaciones del autor: no emplear el modelo en decisiones medicas, legales o de seguridad.
- Riesgo de alucinacion y de errores de razonamiento: no hay evaluaciones independientes publicadas; la evaluacion del autor es de 10 preguntas sencillas.
- Idiomas: solo japones e ingles; no hay declaracion de soporte para otros idiomas y, segun el autor, la mezcla de simplificado en japon es un riesgo real.
- Solo texto: la model card no confirma el funcionamiento de entrada de imagenes en la variante GGUF (solo lo hizo en una variante MLX).
- Compatibilidad: requiere una version reciente de llama.cpp (commit `56354d9` o posterior) que conozca la arquitectura `qwen4exp`; el modelo no funciona en versiones anteriores del runtime.
- Licencia: Apache-2.0 en el modelo base, la cuantizacion y los pesos modificados, pero la herramienta de edicion ARA (fork de Heretic de oathburn) es AGPL-3.0; conviene revisar las obligaciones de la licencia si se redistribuye el pipeline de creacion.
- Seguridad en despliegue: `llama-server` no aporta autenticacion, por lo que debe exponerse solo en bucle local salvo que se ponga un proxy delante.

## Enlaces
- Hugging Face: https://huggingface.co/hiyori-akane/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo del autor (Zenn): https://zenn.dev/hiyori_akane/articles/mac-qwen4-abliterated-mlx-gguf
- Repositorio de llama.cpp (arquitectura `qwen4exp`, commit `56354d9`, 2026-12-06): no disponible en la busqueda web; el commit se cita en la model card.
- Fork Heretic/ARA de oathburn (AGPL-3.0): no disponible en la busqueda web; se menciona en la model card.
