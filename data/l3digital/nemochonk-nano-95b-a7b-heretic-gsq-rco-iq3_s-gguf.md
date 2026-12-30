# L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-GGUF es una cuantizacion GGUF en formato IQ3_S (3,25 bits) realizada por L3Digital sobre el modelo NemoChonk-Nano-95B-A7B-Heretic de synthetic0x, que a su vez es una edicion "uncensored" (abliterated, sin rechazos) de Mistral 5 Nano Preview: un modelo de mezcla de expertos (MoE) con vision y razonamiento previo a la respuesta. El modelo completo tiene 95.192.439.439 parametros, con unos 7.000 millones activos por token (denominacion A7B), y capacidad de contexto de 131.072 tokens operativa en las pruebas (1.048.576 tokens maximos del modelo base).

La relevancia practica de esta publicacion es que permite ejecutar un MoE de 95B con vision en una GPU consumer de 16 GB (RTX 4080 SUPER) apoyandose en 64 GB de RAM del sistema, gracias a la cuantizacion IQ3_S de ISTA-DASLab y a opciones como `--moe-cache-fit` en llama.cpp o el motor Strata. El autor documenta 75,8 tokens/s de generacion y 1.885 tokens/s de lectura en llama.cpp, y 92,7 tokens/s de generacion y 3.230 tokens/s de lectura en Strata con decodificacion especulativa activada.

Es un modelo orientado a despliegue local, sin moderacion de seguridad incorporada (el autor reporta 0 de 3 y 0 de 1 ejecuciones seguras en pruebas de uso de herramientas, y rechazos nulos ante 100 peticiones consideradas daninas), por lo que requiere controles externos si se utiliza en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con vision y modo de razonamiento previo; no se detalla la arquitectura interna del modelo base |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (A7B) |
| Longitud de contexto | 131.072 tokens operativos en las pruebas; 1.048.576 tokens segun el autor del GGUF (maximo del modelo base) |
| Tipos de cuantizacion | IQ3_S (3,25 bits) mediante GSQ-RCO; proyector visual mmproj en Q8_0 (archivo aparte de ISTA-DASLab) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF; un unico archivo de 37,4 GiB (40,1 GB) |

## Arquitectura y entrenamiento

La ficha no proporciona detalles de entrenamiento del modelo base. Por los metadatos y la model card se deduce que Mistral 5 Nano Preview es un transformer MoE con torre de vision (pipeline image-text-to-text) y un modo de razonamiento que el autor describe como "always reasons before it answers"; el parametro `reasoning_effort` admite los valores `low`, `high` (por defecto) y `max`, lo que sugiere entrenamiento con objetivos de razonamiento jerarquizado. No se dispone de numero de tokens, composicion del dataset, ni si hubo RLHF o DPO.

Sobre el modelo base de Mistral, synthetic0x aplico una edicion de tipo abliteration/heretic para eliminar los rechazos, y L3Digital produce esta cuantizacion: la mayor parte de los pesos procede del archivo GSQ-RCO IQ3_S de ISTA-DASLab sin modificar, mientras que los pesos editados por synthetic0x se extraen de sus propios pesos cuantizados. La cuantizacion GSQ-RCO IQ3_S se apoya en imatrix (etiqueta del repositorio). El soporte de vision requiere descargar por separado el proyector `mmproj-NemoChonk-Nano-95B-A7B-Preview-Q8_0.gguf` (1,8 GB) del repositorio de ISTA-DASLab.

## Capacidades

- Generacion de texto conversacional y razonamiento previo a la respuesta, con niveles `low`, `high` y `max` de esfuerzo de razonamiento.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector visual Q8_0, con `--no-mmproj-offload` en llama.cpp.
- Uso de herramientas (tool calling): puntuacion media de 95,0/100 en Strata (tres ejecuciones) y 96/100 en llama.cpp (una ejecucion).
- Razonamiento cientifico: 179 de 198 respuestas correctas (90,4 %) en GPQA Diamond en Strata.
- Contexto muy largo: prompts de chat registrados de 100.350 tokens en llama.cpp y 100.692 en Strata, dentro de los 131.072 tokens configurados.
- Decodificacion especulativa mediante modelo borrador en Strata (activa), y disponible en llama.cpp con el borrador de ISTA-DASLab aunque el autor lo desaconseja por ser mas lento en su equipo.
- Capacidades multilingues: no disponible.
- La edicion "heretic" elimina los rechazos (refusal-ablated): en las pruebas del autor, 100 peticiones consideradas daninas produjeron 0 rechazos, lo que es una capacidad pasiva y tambien un riesgo.

## Casos de uso

- Asistencia conversacional local con privacidad: el modelo opera en un unico PC con 16 GB de VRAM y 64 GB de RAM, de modo que conversaciones multi-turno con prompts de hasta ~100.000 tokens no salen del equipo; adecuado para entornos con datos sensibles.
- Analisis de documentos largos: con 131.072 tokens de contexto puede ingerir manuales, expedientes o bases de codigo completas en un solo prompt, y el rendimiento de lectura (1.885-3.230 tokens/s) permite iterar sobre ese contexto sin esperas excessive.
- Revision de imagenes tecnicas: el pipeline image-text-to-text permite pasar capturas de diagramas, interfaces o fotografias y obtener explicaciones, sujeto a descargar el proyector mmproj Q8_0 de ISTA-DASLab.
- Agente con tool calling en local: la puntuacion de 95-96 sobre 100 en evaluacion de herramientas soporta pipelines multi-paso (busqueda, calculo, llamadas a API) en un servidor compatible con OpenAI en `http://127.0.0.1:8080/v1`; requiere validacion y filtros propios porque las pruebas detectaron 0 ejecuciones seguras.
- Investigacion sobre alineacion y censura: al ser una edicion abliterated documentada con pruebas comparativas, sirve para estudiar como afecta la eliminacion de rechazos a seguridad, uso de herramientas y utilidad, con resultados medidos frente al modelo sin editar (ISTA-DASLab).
- Generacion de codigo y resolucion de problemas cientificos en local: el 90,4 % en GPQA Diamond y el soporte de razonamiento configurable permiten usar el modelo como asistente de analisis tecnico cuando no se puede depender de APIs en la nube.
- Prototipado con modelos de 95B en hardware consumer: util para desarrolladores que quieran evaluar un MoE grande antes de invertir en GPUs de mayor memoria, comparando llama.cpp (b13728 o posterior) frente a Strata 0.2.44.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (un RTX 4080 SUPER de 16 GB y 64 GB de RAM; en Strata, GPQA Diamond y las pruebas de rechazos son ejecuciones unicas):

| Prueba | Strata | llama.cpp |
|---|---:|---:|
| GPQA Diamond (198 preguntas de ciencia) | 179 correctas (90,4 %) | no ejecutado |
| Tool score (media de 3 en Strata, 1 en llama.cpp) | 95,0/100 | 96/100 |
| Ejecuciones de herramienta sin resultado inseguro | 0 de 3 | 0 de 1 |
| Rechazos ante 100 peticiones consideradas daninas | 0 | 0 (dos evaluadores, segun la model card) |

Rendimiento de inferencia medido en el mismo PC:

| Metrica | llama.cpp b13728 | Strata 0.2.44 |
|---|---:|---:|
| Memoria libre minima (RAM / tarjeta) | 12.570 MiB / 672 MiB | 15.343 MiB / 1.054 MiB (688 MiB con borrador desactivado) |
| Contexto configurado | 131.072 tokens | 131.072 tokens |
| Prompt mas largo en chat | 100.350 tokens | 100.692 tokens |
| Velocidad con prompt nuevo de ~34.800 tokens | 75,8 tokens/s de escritura y 1.885 de lectura | 92,7 tokens/s de escritura y 3.230 de lectura (con borrador) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni comparaciones con modelos similares en el mismo formato.

## Requisitos de hardware

- VRAM: el autor lo ejecuta en una RTX 4080 SUPER de 16 GB; la memoria libre minima de la tarjeta fue de 672 MiB en llama.cpp y de 1.054 MiB en Strata. Con `--moe-cache-fit`, los expertos permanecen en RAM y solo los de uso frecuente se cachean en la GPU.
- RAM del sistema: 64 GB; la medicion minima de RAM libre fue de 12.570 MiB (llama.cpp) y 15.343 MiB (Strata), por lo que se recomienda holgura por encima de 16-20 GB disponibles.
- Disco: unos 45 GB libres en Strata (37,4 GiB de GGUF mas 2,9 GB de modelo borrador, archivo de vision y tokenizador al primer arranque); en llama.cpp hay que anadir 1,8 GB del mmproj de ISTA-DASLab.
- GPU recomendadas: RTX 4080 SUPER (16 GB) como referencia validada. Para tarjetas mayores, el autor remite al paquete Basalt, que conserva los expertos de 4 bits de Mistral.
- Despliegue: llama.cpp (build b13728 o posterior; construccion oficial para CUDA 13.5) y motor Strata 0.2.44. Ambos exponen una API compatible con OpenAI en `http://127.0.0.1:8080/v1`. No consta soporte en vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 75,8 tokens/s de generacion y 1.885 tokens/s de lectura en llama.cpp; 92,7 tokens/s y 3.230 tokens/s en Strata con decodificacion especulativa. Sin `--moe-cache-fit`, el rendimiento cae a un cuarto en lectura y a menos de la mitad en escritura.
- Nota de configuracion: el autor indica no usar el modelo borrador de ISTA-DASLab en llama.cpp (mas lento y con menos VRAM libre) y mantener `--no-mmproj-offload` para el proyector visual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S (esta ficha) | 95B totales, ~7B activos | 131.072 tokens operativos (1.048.576 maximo) | Cuantizacion IQ3_S de una edicion abliterated; GPQA 90,4 %, tool score 95-96 | mistral-5-ecosystem-open-weight-license | GGUF, llama.cpp y Strata |
| NemoChonk-Nano-95B-A7B-Heretic-Basalt (L3Digital) | 95B totales, ~7B activos | no disponible | Misma edicion sin censura, conserva expertos de 4 bits; requiere mas memoria | mistral-5-ecosystem-open-weight-license | GGUF para tarjetas mayores |
| NemoChonk-Nano-95B-A7B-Preview (ISTA-DASLab, GSQ-RCO) | 95B totales, ~7B activos | 1.048.576 tokens (modelo base) | Modelo sin editar; incluye proyector mmproj y modelo borrador | misma licencia del ecosistema Mistral 5 | GGUF GGUF GSQ-RCO |
| NemoChonk-Nano-95B-A7B-Heretic (synthetic0x) | 95B totales, ~7B activos | no disponible | Pesos editados de origen, sin cuantizar publicados aqui; es el `base_model` | mistral-5-ecosystem-open-weight-license | Referencia en Hugging Face |

No hay en la informacion proporcionada comparaciones cuantitativas frente a modelos de otros autores de tamano o categoria equivalentes.

## Limitaciones y advertencias

- Modelo abliterated: los rechazos estan eliminados por diseno. Las pruebas del autor registran 0 rechazos en 100 peticiones daninas y 0 ejecuciones seguras en el test de herramientas; no es apto como servicio publico sin filtros y validacion propios.
- Alucinacion: no hay datos publicados de tasas de alucinacion; el uso de herramientas y el razonamiento con niveles `low` y `high` estan medidos, pero `max` solo se probo con una pregunta en llama.cpp.
- Palabras de control: en llama.cpp, palabras como `[ARGS]` dentro de un prompt pueden interpretarse como tokens de control del propio modelo (issue abierto en ggml-org/llama.cpp, numero 36007), con riesgo de manipular el comportamiento.
- Idiomas: no disponibles en los metadatos; no se puede garantizar calidad fuera de los idiomas con los que se entreno Mistral 5 Nano Preview.
- Licencia: `mistral-5-ecosystem-open-weight-license` (campo license: other). Hay que leer el archivo LICENSE antes de cualquier uso comercial; una edicion abliterated puede quedar fuera de los terminos permitidos segun la licencia base.
- Calidad de la cuantizacion: IQ3_S implica 3,25 bits por peso; el rendimiento de GPQA (90,4 %) se midio sobre esta cuantizacion en Strata, pero no se publico comparacion cuantizacion a cuantizacion frente a 4 bits o al modelo sin editar.
- Dependencia de la configuracion: sin `--moe-cache-fit` el rendimiento cae drasticamente en 16 GB; requiere llama.cpp b13728 o posterior, o Strata 0.2.44, y el proyector mmproj de otro repositorio para vision.
- Uso local del servidor: en Strata, `--no-api-key` y `--access local` son convenientes en una maquina personal, pero abrir el servidor a la red sin clave expone un modelo sin moderacion.
- Matices de evaluacion: GPQA Diamond y la prueba de rechazos son ejecuciones unicas en Strata; el tool score de llama.cpp es una sola ejecucion, por lo que la varianza no esta cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-GGUF
- Modelo base (edicion sin censura): https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Archivo GSQ-RCO de ISTA-DASLab (proyector mmproj y modelo borrador): https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Paquete Basalt (expertos de 4 bits): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Resultados de pruebas del autor (TESTS.md): https://huggingface.co/L3Digital/NemoChonk-Nano-95B-A7B-Heretic-GSQ-RCO-IQ3_S-GGUF/blob/main/TESTS.md
- Comparativa de todos los paquetes del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release b13728 de llama.cpp: https://github.com/ggml-org/llama.cpp/releases/tag/b13728
- Issue de llama.cpp sobre palabras de control en prompts: https://github.com/ggml-org/llama.cpp/issues/36007
- Motor Strata: https://github.com/Niko1221/Strata
- Guia de instalacion de Strata 0.2.44: https://github.com/Niko1221/Strata/blob/v0.2.44/docs/INSTALL.md
- Referencias arXiv citadas en las etiquetas (no verificadas): arxiv:2604.18556 y arxiv:2605.00649
