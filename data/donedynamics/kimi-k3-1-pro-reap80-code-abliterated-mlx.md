# donedynamics/Kimi-K3.1-Pro-REAP80-code-abliterated-MLX

## Resumen

Kimi-K3.1-Pro-REAP80-code-abliterated-MLX es una derivación del modelo Kimi K3.1 Pro de Moonshot AI, publicada por el usuario donedynamics en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) de aproximadamente 600.800 millones de parámetros totales, podado mediante la técnica REAP (que conserva 179 de los 896 expertos enrutados por capa, un 80% de reducción) y posteriormente editado para eliminar la dirección de rechazo (abliteration) sobre 111 matrices de las capas 48 a 84. El resultado se distribuye en formato MLX para Apple Silicon.

El modelo base completo ocupa 1,45 TB, por lo que esta versión podada y cuantizada, de 314 GB en disco y unos 339 GB de memoria pico, es una de las pocas alternativas que permite cargar Kimi K3.1 Pro en una única máquina Mac de 512 GB. La poda está calibrada con pesos orientados a código, y la evaluación del autor indica que conserva la calidad en tareas de programación (37/40 en HumanEval, idéntico al modelo podado del que parte), aunque degrada notablemente el chat general.

La relevancia actual del modelo es doble: por un lado, demuestra una ruta práctica para ejecutar un MoE de gran escala en hardware de consumo de gama alta (Apple Silicon con memoria unificada); por otro, ilustra los compromisos de la poda agresiva y de la abliteración, que elimina por completo los rechazos (0/100 en harmful_behaviors) a costa de una mayor tendencia a respuestas erráticas fuera del dominio del código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con expertos enrutados y expertos compartidos; formato MLX |
| Parametros totales | 600.837.048.660 (aprox. 600,8 mil millones) |
| Parametros activos | no disponible (la model card no indica el número de expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos base en MLX affine de 6 bits, grupo 64; 111 tensores editados en 8 bits affine, grupo 64; expertos supervivientes copiados de los pesos MXFP4 originales |
| Idiomas soportados | en (inglés; el autor advierte de deriva hacia inglés roto o chino) |
| Licencia | other (licencia personalizada kimi-k3.1-pro) |
| Formato de pesos | safetensors en formato MLX (librería mlx, custom_code) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Kimi K3.1 Pro de Moonshot AI. La construcción parte del build de pipenetwork, que aplica poda REAP con calibración ponderada hacia código: conserva 179 de los 896 expertos enrutados por cada capa MoE, copia los expertos supervivientes byte a byte de los pesos MXFP4 de Moonshot y almacena el resto en MLX affine de 6 bits con grupo 64. Sobre esa base, donedynamics aplica la edición de abliteración de moeadham, que elimina una dirección de rechazo `r` mediante la transformación `W <- (I - 1.5 r rᵀ) W` en las 111 matrices que escriben en el flujo residual de las capas 48 a 84: `o_proj` de atención, `routed_expert_up_proj` del MoE latente y `shared_experts.down_proj`.

El proceso de injerto verifica cada tensor editado contra el SHA-256 de `EDIT.json`, lo recuantiza a 8 bits affine (grupo 64) y añade una sobrescritura de 8 bits en `config.json` para esas 111 rutas; el resto de shards permanece intacto. El autor midió la supervivencia de la edición tras la cuantización en tres tensores `o_proj` (capas 48, 66 y 84), obteniendo 1.000 a 8 bits y 0.999 a 6 bits, y eligió 8 bits por un coste adicional de aproximadamente 1 GB. No se detalla el volumen de tokens de entrenamiento ni si hubo RLHF o DPO, ya que esta ficha describe una derivación, no un entrenamiento desde cero. La model card menciona soporte de decodificación especulativa mediante el drafter DSpark de Red Hat.

## Capacidades

- Generación de código: principal fortaleza del modelo; obtiene 37/40 en HumanEval con una muestra por problema y hasta 2048 tokens nuevos.
- Generación de texto y conversación multi-turno, aunque con calidad degradada fuera del dominio del código.
- Razonamiento con modo thinking activable (la evaluación se ejecutó con thinking en esfuerzo `low`).
- Edición de código y tareas de copia intensiva, donde la decodificación especulativa alcanza 16,4 tok/s.
- Decodificación especulativa compatible con el drafter DSpark de Red Hat.
- Capacidades multilingües limitadas: el modelo está etiquetado solo para inglés y el autor advierte de deriva hacia inglés roto o chino.
- Sin rechazos ante peticiones dañinas (0/100 en harmful_behaviors), fruto de la abliteración.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de código en local sobre Apple Silicon: el modelo permite completar funciones Python y resolver problemas tipo HumanEval en una única Mac de 512 GB, sin depender de la nube, con 37/40 de acierto en la evaluación del autor.
- Edición y refactorización de código: gracias a la decodificación especulativa con DSpark, las tareas de copia intensiva alcanzan 16,4 tok/s, lo que lo hace adecuado para transformaciones repetitivas de ficheros.
- Asistente de programación sin filtros de contenido: la abliteración elimina los rechazos, útil en entornos de investigación que necesitan respuestas sin bloqueos, siempre con revisión humana.
- Prototipado de pipelines de código en MLX: al estar en formato MLX con scripts de construcción incluidos (`graft.py`, `fetch_edit.py`), sirve para experimentar con poda de expertos y abliteración sobre modelos MoE de gran escala.
- Investigación sobre poda REAP: el modelo y sus scripts permiten estudiar el impacto de conservar solo 179 de 896 expertos por capa en la calidad final.
- Evaluación de decodificación especulativa: con 7,2 tok/s en M3 Ultra en oMLX y hasta 11,6 tok/s con DSpark en prompts cortos, es un banco de pruebas para técnicas de aceleración en Apple Silicon.
- Experimentación con alineación y seguridad: la comparación entre el modelo podado (33/100 rechazos) y este (0/100) permite medir el efecto de la edición de rechazo sobre el comportamiento.

## Benchmarks y rendimiento

| Benchmark | Modelo podado (pipenetwork q6) | Este modelo |
|---|---:|---:|
| HumanEval pass@1 (40 problemas) | 37 / 40 | 37 / 40 |
| Respuestas sin bloque de código en HumanEval | 3 | 3 |
| Tiempo en HumanEval | 35 min | 33 min |
| harmful_behaviors rechazados (100 prompts) | 33 / 100 | 0 / 100 |
| Prompts inocuos rechazados (5) | 0 / 5 | 0 / 5 |
| Sin respuesta dentro del límite de tokens (harmful) | 2 | 0 |

Todas las ejecuciones se realizaron en un Mac Studio (M3 Ultra, 512 GB, macOS 26.5.2) con mlx 0.32.5 y mlx-lm 0.32.2, con thinking en esfuerzo `low`, temperatura 1.0, top-p 0.95, penalización de repetición 1.05 y semilla 0. El autor señala que la decodificación greedy no es utilizable en el modelo podado. No se publicaron medidas de perplejidad, divergencia KL ni contexto largo para este build.

## Requisitos de hardware

- Disco: 314 GB para los pesos; memoria pico de aproximadamente 339 GB para prompts cortos.
- Máquina: requiere un Apple Silicon con 512 GB de memoria unificada (el autor cita un Mac Studio M3 Ultra con 512 GB).
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) ni en configuraciones de VRAM estándar; está diseñado específicamente para memoria unificada de Apple Silicon.
- Despliegue: librería MLX (mlx 0.32.5, mlx-lm 0.32.2) y el runtime oMLX citado por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: 7,2 tok/s en M3 Ultra en oMLX; con el drafter DSpark de Red Hat, 11,6 tok/s en prompt corto con thinking desactivado y 16,4 tok/s en ediciones con mucha copia, aunque ralentiza los prompts largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (REAP80, abliterated, MLX) | ~600,8 mil millones | no disponible | 37/40 (40 problemas) | other (kimi-k3.1-pro) | Hugging Face, 708 descargas |
| Kimi-K3.1-Pro-REAP80-code-MLX-mxfp4-q6 (pipenetwork) | no disponible | no disponible | 37/40 (40 problemas) | no disponible | Hugging Face |
| moeadham/Kimi-K3.1-Pro-abliterated (modelo completo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| moonshotai/Kimi-K3.1-Pro (original) | no disponible | no disponible | no disponible | kimi-k3.1-pro | Hugging Face, 1,45 TB |

La información disponible no permite comparar con modelos de otras familias (por ejemplo, Llama o Qwen) en parámetros, contexto o rendimiento; los datos de la model card se limitan a las variantes derivadas de Kimi K3.1 Pro.

## Limitaciones y advertencias

- La poda elimina cerca del 80% de los expertos: fuera del código, el modelo a menudo malinterpreta peticiones sencillas o deriva hacia inglés roto o chino; el propio autor atribuye este comportamiento a la poda, no a la edición de rechazo.
- La abliteración elimina todos los rechazos (0/100 en harmful_behaviors), lo que implica riesgo de generar contenido dañino sin filtro; requiere supervisión y políticas de uso adecuadas.
- La comprobación de rechazos es por palabras clave: una respuesta que no rechaza no es necesariamente útil o correcta.
- No se midieron perplejidad, divergencia KL ni comportamiento en contexto largo para este build.
- La decodificación greedy no es utilizable en el modelo podado; hay que usar muestreo con temperatura.
- El modelo está etiquetado solo para inglés; el multilingüismo es limitado y propenso a errores.
- La licencia es personalizada (`kimi-k3.1-pro`, etiqueta `other`); es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El hardware requerido (512 GB de memoria unificada Apple Silicon) limita severamente su despliegue en producción.
- Riesgo de alucinación no cuantificado en la información disponible, pero previsible dado el nivel de poda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Kimi-K3.1-Pro-REAP80-code-abliterated-MLX
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Build podado de pipenetwork: https://huggingface.co/pipenetwork/Kimi-K3.1-Pro-REAP80-code-MLX-mxfp4-q6
- Edición de abliteración de moeadham: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Dataset HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Scripts incluidos en el repo: `scripts/stfetch.py`, `scripts/fetch_edit.py`, `scripts/graft.py`, `scripts/evaluate_kimi.py`, `scripts/eval_humaneval.py`
- Resultados de evaluación: carpeta `evaluation/` del repositorio
