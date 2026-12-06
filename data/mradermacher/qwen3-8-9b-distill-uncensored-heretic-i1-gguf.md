# mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF

## Resumen

Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF es una cuantizacion GGUF del modelo nurdich/Qwen3.8-9B-Distill-uncensored-heretic, publicada por mradermacher. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) derivado de la familia Qwen, con etiquetas que indican destilacion, razonamiento, function calling y ajuste fino supervisado (SFT). La model card del cuantizador lo describe como un modelo de vision, aunque los ficheros mmproj, si existen, se alojan en el repositorio estatico complementario.

El modelo base incorpora el sufijo "uncensored-heretic", lo que en la practica indica que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo original, orientandolo a generar contenido sin las restricciones habituales de rechazo. Esta cuantizacion emplea tecnicas imatrix (importancia matricial) para optimizar la calidad de los pesos cuantizados, con una bateria amplia de niveles que va desde IQ1_S (3,3 GB) hasta Q6_K y superiores.

Es relevante para desarrolladores que necesitan ejecutar un modelo de ~9B con capacidades de razonamiento y function calling en hardware de consumo, en escenarios donde el filtrado de contenido del modelo base resulte demasiado restrictivo. La licencia Apache 2.0 facilita su integracion comercial, aunque el caracter "uncensored" exige controles de seguridad propios en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8, segun etiquetas del modelo base); detalles de atencion no disponibles |
| Parametros totales | 9.197.093.888 (~9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, Q2_K, IQ2_M, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_M, IQ3_XS, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (cuantizacion i1/imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix adicional de 0,1 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del modelo: se identifica como derivado de "qwen3.5"/"qwen3.8" y se marca como modelo de vision en la model card del cuantizador. Las etiquetas indican destilacion (distillation), ajuste fino supervisado (sft), razonamiento (reasoning) y function-calling. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica documentada en esta ficha es la cuantizacion: mradermacher aplica cuantizacion ponderada con imatrix (importancia matricial calculada sobre el modelo base) para preservar la calidad en niveles bajos de bits. La model card incluye recomendaciones explicitas de eleccion de cuantizacion, como preferir IQ3_XXS sobre Q2_K, IQ3_S sobre Q3_K*, o IQ4_XS sobre IQ4_NL. No hay informacion sobre decodificacion especulativa ni tecnicas de atencion alternativa.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, segun las etiquetas reasoning y conversational.
- Function calling / tool calling, segun la etiqueta function-calling.
- Capacidades de vision, segun la afirmacion de la model card del cuantizador (ficheros mmproj en el repositorio estatico).
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible.
- Multilingue: limitado a ingles segun el campo language.
- Modo "uncensored": menor probabilidad de rechazo ante peticiones que el modelo base rechazaria; esto es una caracteristica de comportamiento, no una capacidad adicional verificada.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (5,9 GB) o IQ4_XS (5,4 GB) permiten ejecutar el modelo en GPUs de 8-12 GB de VRAM mediante llama.cpp u Ollama, con calidad cercana al original.
- Generacion de codigo asistida en IDE: el soporte de function calling y la ventana de contexto (no documentada) permiten integrarlo en asistentes que invocan herramientas de compilacion o busqueda, aunque requiere validacion por el caracter uncensored.
- Procesamiento de documentos con vision: si se descargan los ficheros mmproj del repositorio estatico, puede emplearse para extraccion de informacion de imagenes y capturas en pipelines internos.
- Investigacion sobre alineamiento y seguridad: sirve como contrapunto "heretic" frente al modelo original para estudiar como varia la tasa de rechazo y la calidad tras eliminar el alineamiento de seguridad.
- Prototipado de agentes con razonamiento: la etiqueta reasoning sugiere capacidad de cadenas de pensamiento; util para construir agentes multi-paso en entornos controlados donde el filtrado de contenido no sea requisito.
- Servicio de inferencia autogestionado: al ser GGUF con licencia Apache 2.0, puede desplegarse en infraestructura propia con llama.cpp server o vLLM (soporte GGUF parcial) para aplicaciones internas en ingles.
- Fine-tuning adicional: el formato GGUF no es ideal para reentrenamiento; para ello conviene partir del modelo base en safetensors, pero las cuantizaciones sirven para evaluacion rapida antes de invertir en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ1_S ~3,3 GB; IQ2_M ~4,1 GB; IQ3_M ~4,6 GB; IQ4_XS ~5,4 GB; Q4_K_M ~5,9 GB; Q5_K_M y Q6_K por encima (tamanos no listados en el extracto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070/4080, RTX 4090 para cuantizaciones medias y altas; A100/H100 solo necesarias para despliegue concurrente a gran escala.
- Cabe en GPU de consumo: si, desde 6-8 GB de VRAM con cuantizaciones IQ3/IQ4; las cuantizaciones IQ1/IQ2 caben en 4 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama.cpp server; vLLM con soporte GGUF limitado; TGI no soporta GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-uncensored-heretic (i1-GGUF) | ~9,2B | no disponible | Apache 2.0 | GGUF | Objeto de esta ficha; version uncensored con cuantizacion imatrix |
| nurdich/Qwen3.8-9B-Distill-uncensored-heretic | ~9,2B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar; misma funcionalidad, mayor requisito de VRAM |
| mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF | ~9,2B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo modelo, sin imatrix; alternativa si se busca maxima compatibilidad |
| Modelos Qwen de ~9B de la familia oficial | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar rendimiento |

## Limitaciones y advertencias

- El modelo base es "uncensored-heretic": se ha reducido el alineamiento de seguridad, por lo que puede generar contenido nocivo, ilegal o sesgado sin rechazo. No es apto para aplicaciones de cara al publico sin filtros propios.
- Solo soporta ingles segun el campo language; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo elevado de alucinacion: no hay benchmarks publicados que permitan estimar su fiabilidad en tareas factuales.
- La longitud de contexto no esta documentada; no debe asumirse una ventana larga sin verificacion empirica.
- La cuantizacion degrada la calidad, especialmente en IQ1 e IQ2; la propia model card desaconseja Q2_K_S ("very low quality") y sugiere alternativas superiores en cada tamano.
- El soporte de vision depende de ficheros mmproj alojados en otro repositorio; su existencia y calidad no estan confirmadas en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el desarrollador asume la responsabilidad legal y etica del contenido generado por un modelo sin alineamiento.
- El repositorio ocupa 115,6 GB por la multiplicidad de cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF
- Modelo base: https://huggingface.co/nurdich/Qwen3.8-9B-Distill-uncensored-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Qwen3.8-9B-Distill-uncensored-heretic-i1-GGUF/resolve/main/Qwen3.8-9B-Distill-uncensored-heretic.imatrix.gguf
