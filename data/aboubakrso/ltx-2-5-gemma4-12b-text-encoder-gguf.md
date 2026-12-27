# AboubakrSO/ltx-2.5-gemma4-12b-text-encoder-GGUF

## Resumen

LTX 2.5 text encoder (Gemma 4 12B with projection) Q8_0 GGUF es una version cuantizada en formato GGUF del codificador de texto que acompana a Lightricks/LTX-2.5, un modelo de generacion de video texto-a-video e imagen-a-video con variantes destilada y dev de 22B. La cuantizacion la ha realizado Abou-Bakr Seddik Ouahabi a partir del fichero `text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors` (24,46 GB), reduciendolo a 15.044.346.720 bytes (unos 14,01 GiB) en Q8_0 para que LTX 2.5 pueda ejecutarse localmente en Macs con Apple Silicon sin cargar el fichero de precision completa.

El modelo combina el Gemma 4 de 12B que Lightricks usa como codificador de texto junto con sus capas de proyeccion; una copia estandar de Gemma 4 no sirve como sustituto, porque LTX 2.5 necesita esa proyeccion. Su funcion es la codificacion de prompts para LTX 2.5 en motores que leen codificadores de texto GGUF, concretamente stable-diffusion.cpp y herramientas construidas sobre el. El repo de metadatos del Hub informa de 13.115.791.408 parametros de pesos completos y un tamano total de 15,0 GB, con 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es practica: permite desplegar el pipeline de video de LTX 2.5 en hardware de consumo Apple con memoria unificada, usando pesos mapeados en memoria y kernels Metal propios, en lugar de depender de Python, PyTorch o ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto basado en Gemma 4 (12B) con capas de proyeccion propias de LTX 2.5; no disponible el detalle interno de la arquitectura |
| Parametros totales | 13.115.791.408 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica version publicada en este repo) |
| Idiomas soportados | no disponibles |
| Licencia | ltx-2-community-license (LTX-2 Community License); aplican tambien los Gemma Terms of Use |
| Formato de pesos | GGUF (fichero `gemma4-12b-with-proj-ltx-2.5-Q8_0.gguf`, 15.044.346.720 bytes, 14,01 GiB) |

## Arquitectura y entrenamiento

Se trata de un codificador de texto derivado de Gemma 4 en su variante de 12B, al que Lightricks anade capas de proyeccion para acondicionar los modelos de difusion de video LTX 2.5 en sus variantes de 22B destilada y dev. El paquete original en precision bf16 ocupa 24,46 GB en `text_encoders/gemma4-12b-with-proj-ltx-2.5-bf16.safetensors`. La unica transformacion aplicada en este repositorio es la cuantizacion a Q8_0 mediante el conversor de modelos de stable-diffusion.cpp; la model card indica explicitamente que no se ha modificado ningun otro aspecto de los pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas del codificador mas alla de la mencionada proyeccion. El autor si documenta la parte de ejecucion: los pesos GGUF se mapean en memoria (memory-mapped) para cargar en segundos y compartir memoria unificada con la GPU; la inferencia se ejecuta en GPU mediante Metal, sin Python, PyTorch ni ComfyUI; y el acondicionamiento del prompt puede aparcarse en disco descargando el codificador, liberando memoria para el transformer y el decodificador durante el muestreo. El motor, llamado Sarab Studio, se construye sobre stable-diffusion.cpp y ggml con kernels Metal propios, incluido el del decodificador VAE de video.

## Capacidades

- Codificacion de prompts para generacion de video texto-a-video e imagen-a-video con LTX 2.5 (variantes de 22B destilada y dev).
- Integracion con motores que consumen codificadores de texto en GGUF, en particular stable-diffusion.cpp y herramientas derivadas.
- Ejecucion nativa en Apple Silicon con aceleracion Metal, sin dependencias de Python ni PyTorch.
- Carga rapida mediante pesos mapeados en memoria y gestion de memoria unificada con la GPU.
- Posibilidad de aparcar el acondicionamiento del prompt en disco y descargar el codificador para liberar memoria durante el muestreo.
- Soporte de generacion de video con audio asociado en el pipeline completo (la model card reporta tiempos de decodificacion de sonido dentro de las ejecuciones medidas).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni modo de razonamiento extenso; el uso declarado es exclusivamente como codificador de texto de LTX 2.5.

## Casos de uso

- Generacion local de video en Mac con Apple Silicon: el modelo actua como codificador de prompts en un pipeline LTX 2.5 ejecutado con stable-diffusion.cpp y kernels Metal, evitando el fichero bf16 de 24,46 GB y permitiendo trabajar en equipos con memoria unificada limitada.
- Texto-a-video en modo destilado de 8 pasos: para prototipado rapido de clips de 768x448, 49 fotogramas y con sonido, donde el autor reporta un tiempo de codificacion de prompt de 11,7 s en un M3 Max y un total de 97 s por ejecucion.
- Imagen-a-video: el mismo codificador sirve para acondicionar el prompt en flujos que parten de una imagen, con tiempos de codificacion de prompt de unos 12 s en la configuracion medida.
- Generacion de mayor calidad con el modelo dev: para ejecuciones de 20 pasos con CFG 3, donde el codificador sigue representando una fraccion pequena del coste total (unos 12 s frente a 375 s de muestreo en la maquina de prueba).
- Integracion en herramientas de terceros basadas en stable-diffusion.cpp: cualquier interfaz o CLI que acepte codificadores GGUF puede cargar este fichero como sustituto del safetensors bf16 original sin cambios en los pesos.
- Despliegue con gestion agresiva de memoria: en equipos de 64 GB unificados, aparcar el acondicionamiento en disco y descargar el codificador libera memoria para el transformer de 22B y el decodificador VAE durante el muestreo.
- Evaluacion comparativa de calidad frente al codificador bf16: el autor menciona que la calidad se valoro a ojo sobre clips generados; sirve como referencia practica para quienes quieran validar Q8_0 frente a precision completa en sus propios prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta tiempos de ejecucion medidos en un MacBook Pro con Apple M3 Max (GPU de 40 nucleos, 64 GB), macOS, modo High Power y la GPU en exclusiva, con LTX 2.5 22B en Q8_0, resolucion 768x448, 49 fotogramas, con sonido y semilla 42:

| Ejecucion | Total | Codificacion de prompt (este fichero) | Muestreo | Decodificacion de video | Decodificacion de sonido |
|---|---|---|---|---|---|
| Destilado, 8 pasos, texto-a-video | 97 s | 11,7 s | 74 s (7-9 s por paso) | 8 s | 2,3 s |
| Destilado, 8 pasos, imagen-a-video | 97 s | unos 12 s | 75 s | 6-8 s | 2,3 s |
| Dev, 20 pasos, CFG 3, texto-a-video | 402 s | unos 12 s | 375 s (16-20 s por paso) | 6-8 s | 2,3 s |

Estos datos corresponden a ejecuciones individuales medidas en una sola maquina, no a medias. La calidad frente al codificador en precision completa se juzgo visualmente sobre los clips generados, sin medicion objetiva, y no se ha probado una version Q4.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q8_0 ocupa 14,01 GiB (15.044.346.720 bytes), frente a los 24,46 GB del safetensors bf16 de origen. Al mapearse en memoria y compartir memoria unificada, el coste en memoria es aproximadamente el tamano del fichero mas las activaciones del codificador, no disponibles.
- GPU recomendadas: Apple Silicon con GPU Metal. La configuracion de prueba del autor es un Apple M3 Max de 40 nucleos con 64 GB de memoria unificada. No se documentan requisitos ni resultados para GPU de NVIDIA, AMD o Intel.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente para el pipeline completo (LTX 2.5 22B en Q8_0 mas el decodificador VAE y sonido). No se especifica el minimo de memoria para un funcionamiento correcto, pero 64 GB es la configuracion verificada.
- Opciones de despliegue: stable-diffusion.cpp y herramientas construidas sobre el, ademas del motor Sarab Studio del autor (basado en stable-diffusion.cpp y ggml con kernels Metal propios). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el uso es como codificador de texto de un pipeline de difusion, no como modelo de chat.
- Latencia y throughput estimados: codificacion de prompt de 11,7 s a unos 12 s por ejecucion en la maquina de prueba. El pipeline completo, con LTX 2.5 22B en Q8_0, va de 97 s en destilado de 8 pasos a 402 s en dev de 20 pasos con CFG 3. El autor indica que el codificador carga en segundos gracias al mapeo en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| LTX 2.5 text encoder Gemma 4 12B (este repo, Q8_0) | 13.115.791.408 | no disponible | GGUF Q8_0 (14,01 GiB) | LTX-2 Community License + Gemma Terms | Publicado, 0 descargas |
| LTX 2.5 text encoder Gemma 4 12B with projection (bf16, Lightricks) | 13.115.791.408 (mismo recuento en el origen) | no disponible | safetensors bf16 (24,46 GB) | LTX-2 Community License + Gemma Terms | Base oficial del repositorio Lightricks/LTX-2.5 |
| Gemma 4 12B estandar | no disponible | no disponible | no disponible | Gemma Terms | No es un sustituto valido: carece de la proyeccion que necesita LTX 2.5 |
| Version Q4 del mismo codificador | no disponible | no disponible | GGUF Q4 | LTX-2 Community License + Gemma Terms | Mencionada por el autor como no probada y no publicada en este repo |

No se dispone de comparativas de rendimiento ni de benchmarks entre estas variantes; las diferencias documentadas se limitan al tamano del fichero y al hecho de que la bf16 es la referencia de precision completa.

## Limitaciones y advertencias

- El modelo no es un modelo de proposito general: solo sirve como codificador de texto del pipeline LTX 2.5 y no debe emplearse como modelo de chat o generacion de texto independiente.
- Una copia estandar de Gemma 4 no puede sustituirlo: LTX 2.5 requiere las capas de proyeccion incluidas en este encoder.
- Datos ausentes: no hay informacion sobre longitud de contexto, idiomas soportados, tipos de cuantizacion distintos de Q8_0, comportamiento de sesgos ni tasa de alucinacion.
- La cuantizacion puede introducir degradacion de calidad frente al bf16, pero el autor afirma haberla valorado solo visualmente sobre clips generados, sin medicion objetiva.
- Q4 no se ha probado; no hay evidencia publicada de su calidad ni de su estabilidad.
- Los tiempos reportados son ejecuciones unicas en un unico equipo (M3 Max de 40 nucleos, 64 GB, modo High Power, GPU en exclusiva) y no representan medias ni otras configuraciones.
- Restricciones de licencia: se aplica la LTX-2 Community License del repositorio de Lightricks y tambien los Gemma Terms of Use, por estar construido sobre Gemma. Ambas deben leerse antes de cualquier uso comercial.
- El modelo procede de un autor individual y presenta 0 descargas y 0 likes en el Hub, sin validacion de la comunidad; conviene verificar la integridad del fichero y la idoneidad de los pesos en produccion.
- El autor advierte de que el ecosistema de ejecucion es el suyo propio (Sarab Studio) o stable-diffusion.cpp; otros motores no estan documentados para este fichero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AboubakrSO/ltx-2.5-gemma4-12b-text-encoder-GGUF
- Modelo base Lightricks/LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Organizacion Lightricks en Hugging Face: https://huggingface.co/Lightricks
- Licencia LTX-2 Community License: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2_x
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- ggml: https://github.com/ggml-org/ggml
