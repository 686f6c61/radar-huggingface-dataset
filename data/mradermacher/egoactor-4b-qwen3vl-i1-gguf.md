# mradermacher/EgoActor-4b-Qwen3VL-i1-GGUF

## Resumen

EgoActor-4b-Qwen3VL-i1-GGUF es la version cuantizada en formato GGUF, generada por mradermacher mediante cuantizacion con imatrix, del modelo BAAI-Agents/EgoActor-4b-Qwen3VL. Se trata de un modelo multimodal de 4.022.468.096 parametros (~4B) orientado a IA encarnada (embodied AI), planificacion de acciones, agentes y comprension espacial, construido sobre la familia Qwen3-VL. Su proposito es servir como cerebro de agentes que deben interpretar observaciones visuales y planificar acciones en entornos fisicos o simulados.

La relevancia de esta publicacion reside en que permite ejecutar un modelo multimodal de 4B en hardware de consumo gracias a la cuantizacion GGUF (desde ~1,2 GB en IQ1_S hasta ~3,4 GB en Q6_K), con licencia Apache 2.0 y soporte en llama.cpp/Ollama. El repositorio incluye 27 variantes de cuantizacion con distintos equilibrios de tamano y calidad, mas el archivo imatrix para generar cuantizaciones propias. La ficha se centra en la version cuantizada; los detalles de entrenamiento y arquitectura del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3-VL); detalles no disponibles |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, IQ4_NL, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); pesos originales del base model no disponibles en este repo |
| Tamano del repo | 48,0 GB (todas las variantes) |
| Vision | Si (modelo vision; archivos mmproj en el repo estatico) |
| Cuantizador | mradermacher (cuantizacion i1 con imatrix) |

## Arquitectura y entrenamiento

El modelo base es BAAI-Agents/EgoActor-4b-Qwen3VL, un modelo multimodal de ~4B parametros derivado de la familia Qwen3-VL, con etiquetas que indican especializacion en embodied AI, action planning, ai-agent y spatial understanding. La informacion proporcionada no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion), los datos de entrenamiento (numero de tokens, composicion, si hubo RLHF o DPO) ni innovaciones tecnicas concretas del base model.

La contribucion de este repositorio es la cuantizacion: mradermacher aplica cuantizacion GGUF con imatrix (version i1, output_tensor_quantised: 1, convert_type: hf), lo que produce variantes desde IQ1_S (~1,2 GB) hasta Q6_K (~3,4 GB). Al ser un modelo de vision, los archivos mmproj necesarios para el procesamiento de imagenes se alojan en el repositorio estatico hermano (mradermacher/EgoActor-4b-Qwen3VL-GGUF). El repositorio tambien incluye un archivo imatrix de 0,1 GB para que terceros puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto conversacional en ingles (tag conversational).
- Comprension visual: procesamiento de imagenes mediante archivos mmproj (modelo vision).
- Planificacion de acciones (action planning) para agentes.
- Comprension espacial (spatial understanding) orientada a entornos encarnados.
- Razonamiento multi-paso para agentes (ai-agent).
- Integracion con endpoints compatibles (endpoints_compatible).
- Ejecucion en llama.cpp y derivados (Ollama, etc.) gracias al formato GGUF.
- Soporte de cuantizacion extrema (IQ1/IQ2) para entornos con memoria muy limitada.
- No se documentan capacidades de tool calling, function calling, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Robotica movil y navegacion: el modelo puede recibir capturas de camara y planificar acciones de navegacion en interiores, aprovechando su especializacion en comprension espacial y planificacion de acciones para generar secuencias de movimiento de bajo nivel o instrucciones de alto nivel.
- Agentes autonomos en simulacion: en entornos como simuladores de robotica o videojuegos, EgoActor puede actuar como planificador que observa el estado visual y decide la siguiente accion, ejecutandose en una GPU de consumo gracias a las cuantizaciones Q4_K_M (~2,6 GB).
- Asistentes de escritorio con vision: integrado en Ollama o llama.cpp, el modelo puede analizar capturas de pantalla y responder preguntas sobre la interfaz, util para automatizacion de tareas de escritorio en equipos sin GPU dedicada.
- Prototipado rapido de pipelines de embodied AI: investigadores pueden validar ideas de planificacion visual-accion con un modelo de 4B en una RTX 3060 o incluso en CPU, antes de escalar a modelos mayores.
- Analisis de imagenes en edge computing: con cuantizaciones IQ3_S (~2,0 GB) o Q4_K_S (~2,5 GB), el modelo cabe en dispositivos con 4-8 GB de VRAM o en mini-PC con memoria unificada, para tareas de inspeccion visual y descripcion de escenas.
- Educacion e investigacion en agentes: por su licencia Apache 2.0 y tamano reducido, es adecuado para cursos y trabajos academicos sobre agentes multimodales, permitiendo experimentar con planificacion de acciones sin infraestructura de datacenter.
- Generacion de descripciones espaciales para accesibilidad: el modelo puede describir la disposicion de objetos en una escena capturada por camara, apoyando aplicaciones de asistencia visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni mmproj): ~1,2 GB (IQ1_S) a ~3,4 GB (Q6_K); ~2,5-2,6 GB para Q4_K_S/Q4_K_M, la opcion recomendada.
- Con contexto largo y procesamiento de imagenes, anadir aproximadamente 1-2 GB adicionales de VRAM para KV cache y el proyector multimodal (mmproj).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) ejecuta comodamente Q4_K_M; GPUs de 4 GB (GTX 1650) pueden usar IQ3_S o Q3_K_M; GPUs de datacenter (A100, H100) no son necesarias pero funcionan.
- Cabe en GPU consumer: si, desde GPUs de 4 GB con cuantizaciones bajas hasta 8 GB con cuantizaciones altas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el repo base (transformers) permite usar el modelo sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: para inferencia multimodal hay que descargar tambien los archivos mmproj del repositorio estatico mradermacher/EgoActor-4b-Qwen3VL-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoActor-4b-Qwen3VL-i1-GGUF | ~4B | No disponible | Si | Apache 2.0 | GGUF (este repo) y base en HF |
| EgoActor-4b-Qwen3VL (base) | ~4B | No disponible | Si | Apache 2.0 | Pesos originales en BAAI-Agents |
| EgoActor-4b-Qwen3VL-GGUF (estatico) | ~4B | No disponible | Si | Apache 2.0 | GGUF estatico de mradermacher |
| Qwen3-VL (familia base) | Variable | No disponible | Si | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada; la comparativa se limita a variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo de 4B, puede producir descripciones visuales o planes de accion incorrectos, especialmente en cuantizaciones muy bajas (IQ1, IQ2, Q2_K).
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base es de BAAI-Agents y conviene verificar su model card para condiciones adicionales.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 y Q2_K estan marcadas por el autor como de calidad baja o "para desesperados"; para produccion se recomienda Q4_K_M o superior. Las cuantizaciones i1 con imatrix pueden diferir de las estaticas en calidad.
- El modelo es de vision: sin los archivos mmproj del repo estatico no puede procesar imagenes.
- La cuantizacion puede introducir degradacion en tareas de planificacion de acciones sensible a precision; validar en el dominio concreto antes de desplegar.
- No hay informacion sobre rendimiento en benchmarks, por lo que no se puede garantizar su competitividad frente a alternativas.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/EgoActor-4b-Qwen3VL-i1-GGUF
- Modelo base: https://huggingface.co/BAAI-Agents/EgoActor-4b-Qwen3VL
- Repositorio GGUF estatico (incluye mmproj): https://huggingface.co/mradermacher/EgoActor-4b-Qwen3VL-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#EgoActor-4b-Qwen3VL-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
