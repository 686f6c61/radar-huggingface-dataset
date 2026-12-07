# haruuuuu-1256/aoi-gemma-4-E4B-it-OpenVINO-NF4

## Resumen

aoi-gemma-4-E4B-it-OpenVINO-NF4 es una cuantizacion del modelo aoi-gemma-4-E4B-it, un ajuste fino de caracter (roleplay) en japones construido sobre la familia Gemma 4 con variante E4B, es decir, una configuracion eficiente de aproximadamente 4.000 millones de parametros efectivos con capacidad multimodal de entrada imagen-texto. El autor del artefacto es el usuario haruuuuu-1256, que publica esta version optimizada para inferencia en hardware Intel mediante OpenVINO y el toolkit de cuantizacion NNCF.

El objetivo del artefacto no es mejorar la calidad del modelo base, sino hacerlo ejecutable en la NPU de Intel (a partir de Lunar Lake, Core Ultra 200V) con un peso total de 6,38 GB, o de 4,77 GB en la variante reducida. Para ello aplica cuantizacion NF4 por canal y simetrica al modelo de lenguaje, INT8 a las capas de embedding y al codificador de imagen, y deja la capa de salida en INT8.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional multimodal con personalidad fija en equipos de consumo con NPU Intel, sin GPU dedicada y con un consumo contenido. La ficha se centra en el artefacto cuantizado; los detalles del personaje y del ajuste fino remiten al repositorio del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Gemma 4, variante E4B; pesos exportados a OpenVINO IR |
| Parametros totales | no disponible (variante E4B, aproximadamente 4.000 millones efectivos segun nomenclatura de la familia) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 por canal, simetrica, todas las capas del modelo de lenguaje; INT8 en capa de salida, embeddings (de palabra y por capa) y codificador de imagen; variante `small/` con embeddings en INT4 asimetrico por grupos de 64 elementos |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (exportado con optimum-intel 2.2.0, OpenVINO 2026.4.1, NNCF 3.4.0) |
| Tamano del repositorio | 19,1 GB; artefacto principal 6,38 GB; variante `small/` 4,77 GB |
| Pipeline | image-text-to-text |
| Libreria | openvino (openvino_genai) |
| Hardware objetivo | NPU Intel Lunar Lake (Core Ultra 200V) o posterior; tambien CPU y GPU |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion, no un entrenamiento nuevo. El modelo base aoi-gemma-4-E4B-it es un ajuste fino de caracter sobre una variante E4B de la familia Gemma 4, con capacidad de procesar imagenes y texto y con un pipeline declarado image-text-to-text. La model card del artefacto no detalla la composicion del dataset de ajuste, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al repositorio del modelo base y no esta disponible en la informacion proporcionada.

La innovacion tecnica del artefacto reside en la receta de cuantizacion. El modelo de lenguaje se comprime a NF4 por canal y simetrico en todas las capas, lo que reduce drasticamente el peso manteniendo la fidelidad numerica por canal; la capa de salida se mantiene en INT8 para preservar la distribucion logitica; los embeddings y el codificador visual se cuantizan a INT8. La exportacion se realizo con `optimum-cli export openvino --task image-text-to-text --weight-format nf4 --sym --group-size -1 --ratio 1.0`. La variante `small/` lleva los embeddings a INT4 asimetrico con granularidad de 64 elementos, aunque el autor advierte que no ha verificado su funcionamiento en NPU con esa configuracion.

## Capacidades

- Generacion de texto conversacional en japones con una personalidad de personaje fija (roleplay).
- Entrada multimodal imagen-texto: acepta imagenes junto al prompt y genera respuesta textual.
- Conversacion multi-turno con plantilla de chat propia del modelo base.
- Capacidad de razonamiento y codigo heredada del modelo Gemma subyacente, no evaluada especificamente en esta cuantizacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Modo de pensamiento (etiquetas think): existe en la plantilla, pero el autor recomienda explicitamente no usarlo; el valor por defecto esta desactivado.
- Capacidades multilingues: limitadas al japones segun los metadatos del modelo.

## Casos de uso

- Roleplay y compania conversacional en local: el modelo mantiene una personalidad de personaje estable, con 0/160 roturas de personaje en la evaluacion del autor sobre 10 preguntas propensas a la deriva repetidas 16 veces a temperatura 0,7. Adecuado para aplicaciones de chat de personaje en escritorio.
- Asistente conversacional en japones sobre equipos con NPU Intel: al ejecutarse en Lunar Lake o posterior con 6,38 GB de peso, permite desplegar un chatbot local sin GPU dedicada y con bajo consumo.
- Descripcion y dialogo sobre imagenes: el pipeline image-text-to-text permite adjuntar una fotografia y mantener una conversacion sobre ella, util para aplicaciones de accesibilidad o catalogacion asistida.
- Prototipado de experiencias de personaje en dispositivos de borde: la variante `small/` de 4,77 GB reduce el espacio en disco y facilita su empaquetado en equipos con almacenamiento limitado.
- Integracion en aplicaciones de escritorio con openvino_genai: la API `VLMPipeline` permite seleccionar dispositivo (`NPU`, `CPU` o `GPU`) en tiempo de ejecucion, lo que simplifica el despliegue en flotas heterogeneas de PCs Intel.
- Evaluacion de cuantizacion NF4 en NPU: el artefacto sirve como referencia practica para medir la viabilidad de NF4 en aceleradores Intel y comparar la variante INT8/INT4 de embeddings frente a la configuracion principal.
- Base para ajustes de personaje en japones: al estar liberado bajo Apache-2.0, puede reutilizarse como punto de partida para nuevos personajes o dominios conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta una evaluacion de estabilidad de personaje en CPU:

| Metrica | Configuracion | Resultado |
|---|---|---|
| Roturas de personaje | 10 preguntas propensas x 16 repeticiones, temperatura 0,7, version principal | 0/160 |
| Roturas de personaje | 10 preguntas propensas x 16 repeticiones, temperatura 0,7, variante `small/` | 0/160 |

No se proporcionan datos de latencia, throughput ni comparacion con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 6,38 GB para el artefacto principal y 4,77 GB para la variante `small/`; en NPU y CPU se emplea memoria del sistema.
- NPU compatible: Intel Lunar Lake (Core Ultra 200V) o posterior para ejecutar NF4 en NPU; en NPU anteriores es necesario usar CPU o GPU.
- Verificacion del autor: funcionamiento confirmado en Core Ultra 5 228V con NixOS 26.11 (Unstable).
- GPU: no se especifican modelos recomendados; la API permite `CPU`, `GPU` y `NPU` sin requisitos publicados.
- Cabe en equipos de consumo con NPU Intel Lunar Lake o posterior; tambien puede ejecutarse en CPU y GPU integrada.
- Opciones de despliegue: openvino_genai (`VLMPipeline`), con seleccion de dispositivo en tiempo de ejecucion; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el formato es OpenVINO IR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| aoi-gemma-4-E4B-it-OpenVINO-NF4 | no disponible (E4B) | no disponible | ja | Apache-2.0 | OpenVINO IR (NF4/INT8) | Cuantizado para NPU Intel, 6,38 GB |
| aoi-gemma-4-E4B-it | no disponible (E4B) | no disponible | ja | Apache-2.0 | safetensors (presumiblemente) | Modelo base sin cuantizar; referencia de calidad |
| Gemma 4 E4B (familia) | aproximadamente 4.000 millones efectivos | no disponible | multilingue | licencia Gemma | safetensors, GGUF | Modelo generalista sin ajuste de personaje |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en japones: los metadatos solo declaran `ja`, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Es un ajuste de personaje (roleplay): puede producir respuestas fuera de tono profesional o inadecuadas para entornos corporativos sin filtrado adicional.
- Riesgo de alucinacion inherente a modelos de aproximadamente 4.000 millones de parametros; no se han publicado evaluaciones de factualidad.
- El modo de pensamiento (etiquetas think) no debe activarse segun el autor; hacerlo puede degradar la coherencia del personaje.
- La cuantizacion NF4 puede introducir degradacion respecto al modelo base; el autor solo reporta estabilidad de personaje, no calidad general.
- La variante `small/` con embeddings INT4 no ha sido verificada en NPU; su funcionamiento en ese acelerador es incierto.
- Requiere NPU Intel Lunar Lake o posterior para NF4 en NPU; en hardware anterior hay que recurrir a CPU o GPU.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base puede arrastrar terminos adicionales de la familia Gemma que conviene revisar antes de produccion.
- Repositorio con muy baja adopcion (64 descargas, 0 likes) y sin validacion externa; tratar como experimental.
- No se documentan soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines automatizados que dependan de esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruuuuu-1256/aoi-gemma-4-E4B-it-OpenVINO-NF4
- Modelo base: https://huggingface.co/haruuuuu-1256/aoi-gemma-4-E4B-it
- OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- NNCF: https://github.com/openvinotoolkit/nncf
- optimum-intel: https://github.com/huggingface/optimum-intel
