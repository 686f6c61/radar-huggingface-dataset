# gringo1980/gemma4-creative-26b

## Resumen

Gemma4 Creative 26B es un paquete de configuracion para Ollama publicado por el usuario gringo1980, no un modelo con pesos propios. Se construye sobre `google/gemma-4-26B-A4B-it` (un modelo instruct de Google DeepMind con arquitectura MoE, 26B parametros totales y aproximadamente 4B activos, segun el sufijo A4B del identificador) y sobre su version abliterated empaquetada por Huihui AI. El paquete aporta un Modelfile verificado, un system prompt creativo persistente de 5.271 caracteres y documentacion de instalacion y uso.

El proposito del modelo es actuar como especialista en generacion de prompts para herramientas externas de imagen y video: convierte una idea breve en un prompt de 200-350 palabras en tres parrafos (sujeto, entorno, luz y camara), en un prompt cinematografico de text-to-video o image-to-video, en un prompt reconstruido a partir de una imagen de referencia (vision de un solo fotograma) o en un bloque de etiquetas y negative prompt para ComfyUI. No renderiza imagenes ni videos por si mismo.

Es relevante porque demuestra un patron de distribucion limpio (configuracion sin pesos, atribucion completa en tres capas y verificacion de equivalencia del Modelfile) y porque documenta mediciones de hardware reales sobre una RTX 3090 Ti. Su principal advertencia es que hereda sin cambios la abliteracion del modelo intermedio, es decir, la eliminacion deliberada del alineamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (heredada de Gemma 4; el paquete no la modifica) |
| Parametros totales | 26B (heredados del modelo base) |
| Parametros activos | ~4B (inferido del sufijo A4B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | Configurable via `num_ctx`; valor recomendado y medido: 8192 |
| Tipos de cuantizacion | No disponible (los GGUF los aporta el paquete upstream de Huihui AI; el pack no cuantiza nada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (verificada en metadatos upstream y en la capa de licencia del modelo Ollama) |
| Formato de pesos | Manifiesto Ollama con referencia por digest a los pesos upstream; el pack en Hugging Face no contiene pesos |

## Arquitectura y entrenamiento

El paquete no entrena, no hace fine-tuning ni cuantiza: solo configura prompt y parametros sobre el modelo abliterated de Huihui AI, que a su vez deriva del instruct de Google DeepMind. La cadena de procedencia es de tres capas: Gemma 4 26B-A4B-it de Google (Apache-2.0), abliteracion y empaquetado GGUF de Huihui AI, y la capa de configuracion de este repositorio. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), con 26B parametros totales y aproximadamente 4B activos por token, aunque la model card no detalla el numero de expertos ni la composicion del dataset de entrenamiento original.

La innovacion tecnica del pack es la verificacion de equivalencia: el Modelfile empaquetado se reconstruyo en servidor y se resolvio campo por campo (template, system, renderer, parser, licencia) contra la instalacion de referencia, con coincidencia exacta. El system prompt persistente define el reconocimiento automatico de intencion sin seleccion manual de modo y exige preservar literalmente cada requisito explicito del usuario. No se documentan datos de RLHF, DPO ni el volumen de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de prompts de imagen: produce prompts de 200-350 palabras en tres parrafos con detalle de sujeto, entorno y luz/camara, listos para pegar en herramientas externas.
- Generacion de prompts de video: prompts cinematograficos de text-to-video e image-to-video con movimiento de camara y ritmo de planos.
- Reconstruccion de prompts desde imagen de referencia: analiza una imagen adjunta (vision de un solo fotograma) y reconstruye un prompt que la describa.
- Edicion y refinado de prompts existentes: modifica un prompt preservando los elementos visuales que el usuario no quiere cambiar.
- Bloques para ComfyUI: genera tag blocks y negative prompts con la sintaxis esperada por ese entorno.
- Reconocimiento automatico de intencion: unifica los modos (imagen, video, referencia, edicion, ComfyUI) sin seleccion manual.
- Preservacion literal de requisitos: mantiene verbatim cada restriccion explicita del usuario.
- Soporte multimodal de entrada: vision de un unico fotograma; no hay comprension de movimiento en video.
- Idiomas: solo ingles.
- No dispone de tool calling, function calling ni modo de razonamiento extendido documentados en la informacion disponible.

## Casos de uso

- Generacion de prompts para Stable Diffusion o Flux: el modelo recibe una idea corta y devuelve un prompt estructurado en tres parrafos que se pega directamente en la interfaz de generacion, con detalle suficiente para reducir iteraciones de prueba y error.
- Produccion de video con IA: a partir de una descripcion de escena, genera un prompt con movimiento de camara y ritmo de planos adecuado para herramientas de text-to-video o image-to-video, manteniendo las restricciones de duracion o estilo que indique el usuario.
- Flujos de trabajo en ComfyUI: genera bloques de etiquetas y negative prompts compatibles con la sintaxis de ComfyUI, lo que permite integrar el modelo como nodo previo de generacion en pipelines automatizados.
- Reconstruccion de estilo a partir de referencias: dado un fotograma adjunto, el modelo produce un prompt que reproduce su composicion, iluminacion y paleta, util para mantener coherencia visual entre entregas de un mismo proyecto.
- Refinado iterativo de prompts en produccion: el modelo edita prompts existentes preservando los elementos que el usuario marca como intocables, lo que encaja en equipos que versionan prompts como artefactos y necesitan cambios controlados.
- Asistencia creativa en estudio de diseno: un disenador describe un concepto en una frase y obtiene variantes de prompt para explorar direcciones visuales antes de encargar renders, con respuestas de 200-300 palabras en 2-3 segundos segun las mediciones del autor.
- Despliegue local en estacion de trabajo: con una RTX 3090 Ti de 24 GiB se ejecuta con offload completo a GPU y residencia de unos 16,3 GiB a contexto 8192, lo que permite uso interactivo sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente `metrics: []` y no reclama metricas de calidad. Los unicos datos medidos son de rendimiento de inferencia en la maquina de referencia:

| Metrica | Valor medido |
|---|---|
| GPU de referencia | NVIDIA RTX 3090 Ti (24 GiB) |
| Offload | 100% a GPU |
| VRAM en residencia (contexto 8192) | ~16,3 GiB |
| VRAM total durante generacion con imagen adjunta | 18,6-18,8 GiB |
| Throughput | ~130-152 tokens/s |
| Tiempo por respuesta tipica (200-300 palabras) | ~2-3 s |
| VRAM tras descarga (`keep_alive: 0`) | ~0,6-0,7 GiB |
| Espacio en disco de pesos upstream | ~18 GiB |
| Tamano del pack de configuracion | < 200 KiB |

Las cifras proceden de 35 ejecuciones de aceptacion instrumentadas por el autor; no hay verificacion independiente.

## Requisitos de hardware

- VRAM estimada: unos 16,3 GiB en residencia a contexto 8192 con offload completo; 18,6-18,8 GiB durante generacion con imagen adjunta.
- GPU recomendadas: RTX 3090 Ti (maquina de referencia medida), y por capacidad de memoria comparable, RTX 4090 (24 GiB) o A100/H100 de 40-80 GiB.
- GPU de consumo: cabe en tarjetas de 24 GiB con offload completo; en GPUs mas pequenas funciona con offload parcial pero "mucho mas lento" segun la documentacion del autor. El requisito minimo indicado es una GPU NVIDIA con al menos 18 GiB de VRAM.
- Contexto: el recomendado es 8192; contextos mayores aumentan la cache KV de forma aproximadamente lineal y pueden exceder la VRAM de tarjetas de 24 GiB con offload completo.
- Despliegue: Ollama 0.4 o superior; integracion automatica con Open WebUI; uso por CLI y API documentado.
- Latencia y throughput: ~130-152 tokens/s y 2-3 s por respuesta tipica en la configuracion de referencia.
- Instalacion: `ollama pull huihui_ai/gemma-4-abliterated:26b`, `ollama create gemma4-creative-unified:26b -f Modelfile`, o directamente `ollama pull gringo1980/gemma4-creative:26b`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4 Creative 26B (este pack) | 26B totales / ~4B activos | 8192 recomendado, configurable | Prompts creativos para imagen y video sobre Ollama | Apache-2.0 | Hugging Face (config) y Ollama (manifiesto) |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | No disponible en la informacion | Modelo instruct generalista | Apache-2.0 | Hugging Face |
| huihui_ai/gemma-4-abliterated | 26B totales / ~4B activos | No disponible en la informacion | Version sin alineamiento de seguridad, empaquetada en GGUF | Apache-2.0 (heredada) | Ollama y coleccion en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes ni con alternativas de otros fabricantes; la informacion proporcionada no incluye esas mediciones.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al heredar el modelo base de Google y la abliteracion de Huihui AI, los sesgos del modelo original persisten sin mitigacion adicional.
- Alucinacion: el modelo puede inventar detalles visuales no presentes en la idea del usuario o en la imagen de referencia; no hay metricas de calidad que acoten este riesgo.
- Seguridad reducida: el modelo upstream esta abliterated, es decir, con el alineamiento de seguridad eliminado deliberadamente. Puede producir contenido objetable y no ofrece garantias al respecto; la model card remite a `docs/RESPONSIBLE_USE.md` antes de instalar o redistribuir.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Vision limitada: la comprension de video se reduce al analisis de un unico fotograma de referencia; no hay comprension de movimiento.
- Ambito funcional acotado: escribe prompts para herramientas externas, no genera imagenes ni videos.
- Contexto: el valor medido y recomendado es 8192; contextos mayores pueden agotar la VRAM en tarjetas de 24 GiB con offload completo.
- Licencia: Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado con un modelo sin alineamiento recae en el desplegador.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las mediciones de rendimiento no han sido verificadas de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gringo1980/gemma4-creative-26b
- Modelo en Ollama: https://ollama.com/gringo1980/gemma4-creative:26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion abliterated de Huihui AI: https://huggingface.co/collections/huihui-ai/gemma-4-abliterated
- Modelo abliterated en Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated
