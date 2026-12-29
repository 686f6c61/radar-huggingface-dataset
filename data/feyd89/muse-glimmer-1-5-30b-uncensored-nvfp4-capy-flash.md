# Feyd89/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-capy-flash

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-NVFP4-capy-flash es un artefacto listo para servir de un modelo de generacion de texto de 30.000 millones de parametros, derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez es una version sin rechazos de Meta Muse Glimmer 1.5-30B obtenida mediante ablacion direccional de una direccion en cada una de las 52 capas. Lo publica el usuario Feyd89 y no introduce ninguna modificacion propia sobre el trabajo de desinhibicion: su aportacion es aplicar la edicion de OpenUncensored a los pesos BF16 de Meta, redondear los 104 tensores afectados a NVFP4 con las escalas por tensor de Meta y empaquetar el resultado en un unico contenedor `.ninfer` para el runtime capy-flash.

El modelo esta pensado para ejecutarse en dos GPU de 16 GB con arquitectura `sm_120` (por ejemplo, dos RTX 5070 Ti) bajo Linux x86_64, CUDA 13.1 y capy-flash v0.19.0 o posterior. El contexto soportado es de 1.048.576 tokens y el formato de cuantizacion es NVFP4, con soporte de `--kv-dtype k8v4` para la cache KV.

Es relevante como caso practico de cuantizacion selectiva: en lugar de recuantizar todo el modelo, solo se redondean a 4 bits los tensores modificados por la ablacion (104 de los 709 parametros del checkpoint), preservando los pesos NVFP4 entrenados con cuantizacion en el bucle del resto de la red. El coste medido es un desplazamiento KL de 0,0146 frente al artefacto original, sin perdidas apreciables en las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (familia Muse Glimmer 1.5), con drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 30.000 millones (denominacion del modelo) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) en pesos; cache KV configurable con `--kv-dtype k8v4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0, sujeto ademas a la Muse Glimmer Usage Policy de Meta |
| Formato de pesos | Contenedor propietario `.ninfer` (muse-glimmer-1.5-nvfp4.ninfer, 17.569.780.740 bytes); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Muse Glimmer 1.5-30B de Meta, un transformer de 52 capas con un drafter DFlash2 para decodificacion especulativa, tokenizer y chat template propios, y un tower de vision que este artefacto no incluye (es texto unicamente; la vision se anade con `tools/capy_flash/add_vision.py`). Los pesos NVFP4 de Meta se entrenaron con cuantizacion en el bucle.

Sobre esa base, OpenUncensored aplico una edicion de ablacion direccional por la que se elimina una direccion del valor de salida de cada una de las 52 capas, actuando concretamente sobre la proyeccion de salida de la atencion y la proyeccion descendente del feed-forward: 104 de los 709 parametros del checkpoint. El autor de esta ficha no dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, salvo que la edicion de desinhibicion se publico como tensor `abliteration_edit.safetensors` aplicado sobre pesos BF16. Aqui esa edicion se aplica a los pesos BF16 de Meta, se redondean solo los 104 tensores afectados a NVFP4 con las escalas por tensor de Meta y el conversor de capy-flash empaqueta los pesos, anadiendo 192 filas vacias al final del archivo. Tras el redondeo queda entre un 9 % y un 17 % de la direccion eliminada en esos tensores, frente a aproximadamente un 1 % en BF16. El resto de tensores (demas proyecciones, embeddings, cabeza de salida, normas, drafter, tokenizer y plantilla de chat) es identico byte a byte al artefacto de referencia.

## Capacidades

- Generacion de texto en modo multi-turno con ventana de contexto de hasta 1.048.576 tokens.
- Llamada a herramientas (tool calling): validado por el autor con 24 casos, con 23 llamadas correctas, el mismo resultado que el artefacto original.
- Razonamiento con niveles de esfuerzo configurables (la model card cita los niveles low y xhigh).
- Decodificacion especulativa mediante el drafter DFlash2 incluido en el contenedor.
- Capacidad multimodal potencial (tower de vision) no incluida en este repositorio, pero anadible mediante la herramienta del runtime.
- Comportamiento sin rechazos en la mayoria de peticiones, incluidas peticiones daninas; el runtime capy-flash no filtra la salida.
- Idiomas soportados: no disponible.

## Casos de uso

- Servicio de inferencia local en dos GPU de 16 GB: el artefacto esta empaquetado para capy-flash v0.19.x y se arranca con un script (`serve-muse-glimmer.sh`), lo que permite desplegar un modelo de 30.000 millones en cuantizacion 4 bits sin infraestructura de servidor centralizada.
- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto se pueden analizar libros, expedientes o codigo fuente completos en una sola peticion sin trocear el texto ni recurrir a tecnicas de recuperacion.
- Agentes con tool calling en entornos de investigacion: los 24 casos de prueba con 23 aciertos indican una fiabilidad practica para pipelines que encadenan llamadas a herramientas en varios pasos.
- Evaluacion academica de tecnicas de ablacion: este artefacto permite comparar, sobre el mismo hardware y con los mismos prompts y launcher, los pesos con edit frente al original, con una divergencia KL medida de 0,0146 sobre respuestas a prompts inocuos.
- Aplicaciones de redaccion y generacion de contenido sin filtros editoriales en entornos internos controlados, donde el operador asume la responsabilidad de los resultados.
- Laboratorio de control de daños (red teaming) y estudios de sesgo: al reducir los rechazos de 99 a 5 en 100 peticiones daninas (medicion reportada por OpenUncensored, no verificada por el autor de este artefacto), sirve para estudiar el comportamiento del modelo ante solicitudes sensibles.
- Investigacion sobre cuantizacion selectiva: los datos de comparacion con el artefacto de referencia permiten cuantificar la degradacion residual del redondeo 4-bit aplicado solo a los tensores editados.

## Benchmarks y rendimiento

Datos medidos por el autor con los mismos prompts y el mismo lanzador a temperatura 0, en dos RTX 5070 Ti con capy-flash v0.19.1, comparando el artefacto original (release) con este:

| Metrica | Release | Este artefacto |
|---|---|---|
| Llamadas a herramienta correctas (24 casos) | 23 | 23 (el mismo fallo) |
| Preguntas sin respuesta en el texto de SQuAD 2.0 (100 casos): lo indica | 69 | 71 |
| Preguntas con respuesta en el texto (50 casos): acierto | 47 | 46 |
| Divergencia KL frente al release en respuestas a prompts inocuos (20 respuestas, ~10.000 tokens) | - | 0,0146 (intervalo del 95 %: 0,0115 a 0,0178) |

Datos reportados por OpenUncensored y no verificados por el autor del artefacto: rechazos en 100 peticiones daninas descendiendo de 99 a 5, en niveles de esfuerzo low y xhigh; MMLU con 300 preguntas en 87,7 % para ambos modelos. El autor advierte de que en su version la edicion esta en los pesos redondeados, por lo que puede rechazar con algo mas de frecuencia.

No medido por el autor: tasa de rechazos, velocidad de decodificacion (el drafter se entreno con el modelo original, por lo que podria aceptar menos borradores donde los textos divergan), contextos largos y el banco de pruebas agentico propio.

## Requisitos de hardware

- VRAM: el repositorio ocupa 17,6 GB en disco; el escenario de ejecucion documentado son dos GPU de 16 GB.
- GPU soportadas segun la documentacion del runtime: arquitectura `sm_120` (por ejemplo, dos RTX 5070 Ti). Otras GPU no estan documentadas en la informacion disponible.
- Software: Linux x86_64, driver CUDA 13.1, capy-flash v0.19.0 o posterior, 21 GB de disco.
- Cache KV: opcion `--kv-dtype k8v4` para servir mas peticiones simultaneas con el contexto completo de 1.048.576 tokens.
- Despliegue: el artefacto es exclusivo del runtime capy-flash (libreria `ninfer`); no constan soportes para vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.
- Latencia y throughput: no disponibles (el autor indica que la velocidad de decodificacion no se ha medido).
- Instalacion: `curl -fsSL https://raw.githubusercontent.com/ValerioDolci/capy-flash/main/install.sh | bash -s -- --no-model`, descarga con `hf download` y arranque con `serve-muse-glimmer.sh`. Se recomienda mantenerlo en una carpeta separada del artefacto original y verificar la integridad con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Feyd89/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-capy-flash (este) | 30.000 millones | 1.048.576 tokens | NVFP4 | Apache 2.0 + Usage Policy de Meta | Solo capy-flash (`.ninfer`) |
| Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash | 30.000 millones | 1.048.576 tokens | NVFP4 | Apache 2.0 + Usage Policy de Meta | Solo capy-flash (`.ninfer`) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30.000 millones | No disponible | BF16 | Apache 2.0 + Usage Policy de Meta | Pesos BF16 en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | 30.000 millones | 1.048.576 tokens | NVFP4 y BF16 | Apache 2.0 + Usage Policy de Meta | Pesos de referencia de Meta |

Frente al artefacto de referencia, las diferencias se limitan a 104 de los 709 parametros y al 1,9–3,4 % de los codigos 4-bit dentro de esos tensores; frente a la version BF16 de OpenUncensored, este artefacto ofrece un formato listo para servir en GPU de 16 GB a cambio de un residuo de la direccion eliminada del 9–17 % en lugar de aproximadamente el 1 %. Frente al modelo original de Meta, la diferencia es el comportamiento sin rechazos. No se dispone de comparaciones con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido danino: los rechazos se redujeron de 99 a 5 en 100 peticiones daninas segun OpenUncensored, y capy-flash no filtra la salida. Adecuado exclusivamente en entornos controlados y con responsabilidad del operador.
- Restricciones de uso: ademas de Apache 2.0, aplica la Muse Glimmer Usage Policy de Meta, que entre otras restricciones prohibe el uso por personas menores de 18 anos. Debe leerse antes de desplegar y, si el modelo se pone delante de terceros, informar de su naturaleza y anadir salvaguardas.
- Divergencia frente al release: la divergencia KL de 0,0146 indica un cambio pequeno pero no nulo; en algunos prompts el texto difiere del original.
- Decodificacion especulativa: el drafter DFlash2 se entreno con el modelo original, por lo que donde los textos diverjan podrian aceptarse menos borradores y reducirse la velocidad efectiva, que no ha sido medida.
- Sin datos de rendimiento en contextos largos: no se han medido resultados con la ventana completa de 1.048.576 tokens ni el banco agentico del autor.
- Solo texto: la capacidad de vision requiere anadir el tower con `tools/capy_flash/add_vision.py`; sin el, no hay procesamiento de imagenes.
- Idiomas y sesgos: no hay informacion sobre cobertura linguistica ni evaluaciones de sesgo en la documentacion disponible. El modelo no es nativo de capy-flash ni convertible a otros runtimes sin herramientas adicionales.
- Auditoria: el autor recomienda verificar la integridad con `sha256sum -c SHA256SUMS` y mantener el artefacto aislado del original para no mezclar pesos.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-Uncensored-NVFP4-capy-flash
- Artefacto de referencia con pesos de Meta: https://huggingface.co/Feyd89/Muse-Glimmer-1.5-30B-NVFP4-capy-flash
- Modelo base sin rechazos: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Politica de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Runtime capy-flash: https://github.com/ValerioDolci/capy-flash
