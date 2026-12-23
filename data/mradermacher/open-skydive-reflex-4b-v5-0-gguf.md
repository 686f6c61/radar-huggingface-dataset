# mradermacher/Open-Skydive-Reflex-4B-v5.0-GGUF

## Resumen
Open-Skydive-Reflex-4B-v5.0-GGUF es la version cuantizada en formato GGUF del modelo Open-Skydive-Reflex-4B-v5.0, un modelo multimodal de 4.022 millones de parametros orientado a computer-use, gui-grounding y agentes de escritorio. El modelo base lo desarrolla zachreichert2000 y estas cuantizaciones las publica mradermacher, un cuantizador habitual de la comunidad, el 20 de diciembre de 2026.

El modelo parte de una arquitectura tipo Qwen3-VL y esta pensado para entender pantallas y entornos graficos: interpretar capturas, localizar elementos de interfaz y actuar sobre ellos en flujos de streaming. Se distribuye bajo licencia Apache 2.0 y con soporte multilingue, aunque la etiqueta de idioma de la model card solo declara ingles.

Es relevante ahora porque empaqueta un VLM de 4B en cuantizaciones de entre 1.8 GB (Q2_K) y 4.4 GB (Q8_0), con un fichero multimodal adicional mmproj, lo que permite ejecutar agentes visuales de escritorio en hardware de consumo mediante llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag qwen3-vl en la model card) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | no disponibles (la model card declara en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en transformers en el repo base) |

## Arquitectura y entrenamiento
La model card no documenta la arquitectura, los datos de entrenamiento ni el proceso de alineamiento del modelo base. Los tags publicados incluyen qwen3-vl, streaming-vlm y computer-use, lo que indica que el modelo se derive de o esta construido sobre Qwen3-VL, con adaptaciones orientadas a vision lingueistica en streaming y a la localizacion de elementos graficos (gui-grounding) para agentes de escritorio.

La contribucion de este repositorio es exclusivamente la cuantizacion: mradermacher convierte el checkpoint original en GGUF (convert_type: hf) mediante cuantizacion estatica de tensores (quantize_version 2, output_tensor_quantised 1), con cuantizaciones ponderadas o con imatrix disponibles en un repositorio hermano (Open-Skydive-Reflex-4B-v5.0-i1-GGUF). Se incluyen ficheros mmproj separados para el proyector multimodal, necesarios para cargar el componente de vision en llama.cpp.

## Capacidades
- Comprension de imagenes y capturas de pantalla (VLM multimodal con proyector mmproj).
- Gui-grounding: localizacion de elementos de interfaz en pantallas para accionar sobre ellos.
- Computer-use y control de escritorio: orientado a agentes que operan interfaces graficas.
- Procesamiento de vision en streaming (tag streaming-vlm).
- Generacion de texto conversacional (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling, agentes multi-paso, razonamiento o modo thinking: no documentado en la informacion disponible.
- Idiomas: solo se declara ingles en la model card; no hay datos de cobertura multilingue.

## Casos de uso
- Automatizacion de escritorio: un agente recibe capturas de pantalla periodicamente, el modelo localiza el boton o campo relevante y decide la siguiente accion. Es adecuado por su tarea especifica de gui-grounding y por caber en 2.6-3 GB en Q4_K_M.
- Testing automatizado de interfaces graficos: capturas de una aplicacion en ejecucion se envian al modelo para verificar que los controles esperados aparecen en pantalla y reportar regresiones visuales.
- Asistentes de accesibilidad: interpretar la pantalla actual y guiar a personas con dificultades visuales describiendo controles y dictando acciones concretas, ejecutandose en local con llama.cpp.
- RPA ligera en puestos de trabajo: sustituir scripts fragiles basados en coordenadas fijas por un modelo que localiza elementos por su descripcion, con la cuantizacion Q4_K_S como opcion rapida en CPU.
- Prototipado de agentes en portatiles: por su tamano de 4B y cuantizaciones de 1.8-3.0 GB, se puede iterar sobre flujos de computer-use sin GPU de datacenter (con mmproj Q8_0 de 0.6 GB adicional).
- Investigacion en vision-lingueistica en streaming: evaluar y ajustar modelos que consumen capturas de forma continua en entorno local, dados los tags streaming-vlm y desktop-agent.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (solo pesos, sin contar contexto): aproximadamente 2.2 GB en Q4_K_M, 2.0 GB en Q4_K_S, 1.8 GB en Q2_K, 3.0 GB en Q5_K_M, 4.4 GB en Q8_0, sumando 0.6-0.9 GB para el fichero mmproj si se usa el componente de vision.
- En consumer GPU cabe holgadamente: una RTX 3060 de 12 GB o una RTX 4060 Ti de 8 GB permiten Q8_0 mas mmproj y contexto moderado; una GPU de 6-8 GB es suficiente para Q4_K_M con vision.
- Tambien es viable en CPU (los cuantizados Q4_K_S/Q4_K_M estan marcados como "fast, recommended") y en Apple Silicon mediante Metal.
- Opciones de despliegue: llama.cpp con los ficheros GGUF y el mmproj correspondiente; Ollama a partir de GGUF; vLLM y TGI no soportan GGUF nativo y requeririan el checkpoint original en transformers del repo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de rendimiento | Licencia | Registro |
|---|---|---|---|---|---|
| Open-Skydive-Reflex-4B-v5.0 (este, GGUF) | 4.022.468.096 | no disponible | no publicados | Apache 2.0 | Comunidad (zachreichert2000, cuantizado por mradermacher) |
| Qwen3-VL (familia base, tag aplicado) | no disponible para el tamano 4B | no disponible | no disponible | licencia Qwen/Apache segun variante, no verificada | Alibaba/Qwen |
| Otros VLM de 3-4B (p. ej. PaliGemma, Florence-2) | no disponible | no disponible | no disponibles a partir de la informacion | no disponible | Comunidad/Google |

No hay datos suficientes en la informacion disponible para hacer una comparativa cuantitativa fiable con los modelos anteriores; solo se confirma la equivalencia de tamano (4B) y la orientacion especifica a computer-use frente a VLMs generalistas.

## Limitaciones y advertencias
- La model card no detalla arquitectura, datos de entrenamiento ni evaluaciones; no hay garantia empirica de calidad ni de que el modelo supere a un VLM generico de 4B.
- La cuantizacion reduce la precision, especialmente en Q2_K y en Q3_K_M, marcado por el cuantizador como "lower quality"; es aconsejable Q4_K_M o superior.
- El fichero mmproj es obligatorio para usar la parte multimodal; olvidar cargarlo desactiva la vision.
- Solo se declara soporte de ingles; el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion en tareas de agentes: no se aportan metricas de grounding que permitan calibrar la precision en deteccion de elementos de interfaz.
- Cambios de interfaz en las aplicaciones objetivo pueden degradar la localizacion; las versiones v5.0 implican que el modelo base ha tenido iteraciones anteriores y puede divergir de documentacion antigua.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar la licencia del repop base original en Hugging Face antes de distribuir.
- El repositorio ocupa 37.7 GB por incluir todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v5.0-GGUF
- Modelo base: https://huggingface.co/zachreichert2000/Open-Skydive-Reflex-4B-v5.0
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Open-Skydive-Reflex-4B-v5.0-i1-GGUF
- Pagina de descargas convenientes: https://hf.tst.eu/model#Open-Skydive-Reflex-4B-v5.0-GGUF
- FAQ de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
