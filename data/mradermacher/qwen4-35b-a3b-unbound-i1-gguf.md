# mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-i1-GGUF es la version cuantizada en formato GGUF del modelo nokeepai/Qwen4-35B-A3B-Unbound, una variante afinada del Qwen4 de 35.000 millones de parametros totales con arquitectura MoE (Mixture of Experts) y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El trabajo de cuantizacion lo firma mradermacher, que publica tanto cuantizaciones estaticas como cuantizaciones con imatrix (calibracion ponderada de importancia), estas ultimas en este repositorio.

El modelo base pertenece a la familia Qwen4 de Alibaba y esta adaptado por nokeepai como variante "Unbound": sin censura, orientada a escritura creativa, roleplay, tool calling y programacion, con soporte de modo de razonamiento (etiquetas think) y capacidades multimodales (vision) segun las etiquetas del repositorio. La cuantizacion permite ejecutar un modelo MoE de 56.376.690.560 parametros en el tensor de pesos (metadato del Hub) en hardware de consumo mediante llama.cpp, Ollama o LM Studio, con opciones desde 20,8 GB (IQ1_S) hasta 52,0 GB (Q6_K).

Por su licencia Apache 2.0, su naturaleza abierta y su rango de cuantizaciones, es relevante para desarrolladores que quieren desplegar un modelo MoE grande en local con tool calling, generacion de codigo y razonamiento, sin depender de APIs externas. El repositorio es grande (697,8 GB en total por incluir todas las variantes) y las descargas rondan las 12.431, lo que indica una adopcion moderada pero activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), variante Qwen4, multimodal (vision) |
| Parametros totales | 56.376.690.560 (metadato del Hub); el nombre comercial indica 35B totales, no disponible la discrepancia exacta |
| Parametros activos | ~3.000 millones (sufijo A3B), no disponible el detalle por capa |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue segun la model card; no disponible la lista cerrada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), heredera de la familia Qwen4 de Alibaba. El nombre indica 35B de parametros totales y 3B activos, aunque el metadato del Hub reporta 56.376.690.560 parametros en los tensores de pesos; esta diferencia no se explica en la informacion disponible y conviene verificarla en el modelo base. La model card etiqueta el modelo como multimodal, con ficheros mmproj (proyector vision-lenguaje) ubicados en el repositorio estatico, lo que sugiere soporte de entrada de imagenes.

El modelo base fue adaptado por nokeepai como variante "Unbound", con enfasis en ausencia de censura, escritura creativa, roleplay y tool calling. No se dispone del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. El proceso de cuantizacion de mradermacher emplea cuantizacion con imatrix (importance matrix), que calibra la perdida de precision segun la importancia de cada peso, y sigue el esquema i1 (version 2 de cuantizacion, tensores convertidos desde HF y vocabulario tipo HF). La model card menciona decodificacion con etiquetas think, es decir, modo de razonamiento explicito.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo de pensamiento explicito (etiquetas think).
- Generacion de codigo y asistencia a la programacion (tag coding).
- Tool calling / function calling (tag tool-calling).
- Soporte de agentes y razonamiento multi-paso (implicito en tool-calling y thinking).
- Capacidades multilingues: ingles y chino, mas multilingue segun la model card.
- Escritura creativa y roleplay (tags creative-writing y roleplay).
- Variante "uncensored": menor rechazo a contenidos sensibles (tag uncensored).
- Capacidades multimodales (tag multimodal; ficheros mmproj en el repo estatico).
- Compatible con endpoints (tag endpoints_compatible) y con el pipeline de transformers.

## Casos de uso

- Asistente de programacion en local: el modelo soporta tool calling y generacion de codigo, por lo que puede integrarse en un IDE o en un pipeline de CI/CD para revisiones de codigo, generacion de tests y explicacion de errores sin enviar codigo a servicios externos.
- Agentes autonomos multi-paso: gracias al modo de razonamiento (etiquetas think) y al soporte de function calling, puede orquestar llamadas a herramientas (busqueda, ejecucion de comandos, APIs) en flujos de varios pasos.
- Atencion al cliente y chatbots multi-turno: la ventana de contexto no esta documentada, pero el modelo esta disenado para conversacion; conviene medir el contexto real antes de desplegar en produccion.
- Escritura creativa y generacion de contenido: la variante Unbound esta afinada para roleplay y escritura creativa, con menor tasa de rechazos, adecuada para generacion de ficcion, guiones o narrativa.
- Analisis de imagenes y documentos con vision: al disponer de proyector multimodal (mmproj), puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas.
- Despliegue en hardware de consumo: las cuantizaciones de 20,8-37 GB permiten ejecutar el modelo en una RTX 4090 (24 GB con IQ1/IQ2) o en un Mac con memoria unificada de 32-64 GB, util para prototipado y entornos sin GPU de datacenter.
- Traduccion y procesamiento bilingue ingles-chino: el soporte declarado de en y zh lo hace util para tareas de traduccion y atencion al cliente en esos idiomas.
- Generacion aumentada por recuperacion (RAG) local: combinado con una base vectorial, puede responder preguntas sobre documentacion interna con el modelo ejecutandose en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF): desde ~20,8 GB (i1-IQ1_S) hasta ~52,0 GB (i1-Q6_K); la opcion recomendada i1-Q4_K_M ocupa 37,0 GB y la i1-Q4_K_S 35,3 GB.
- GPU recomendadas: para cuantizaciones IQ1/IQ2 (20,8-25,0 GB), una RTX 4090 (24 GB) o RTX 3090 (24 GB) es el minimo practico; para Q4_K_M (37 GB) se necesita una A6000 (48 GB), A100 40/80 GB, H100 o dos GPU de 24 GB.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones IQ1_S a IQ2_M (20,8-25,0 GB) o en Mac con memoria unificada de 32 GB o mas; en GPUs de 16 GB no cabe ninguna cuantizacion de este modelo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors, pero las cuantizaciones GGUF requieren llama.cpp o derivados.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~3B parametros activos, el throughput en generacion deberia ser superior al de un denso de 35B, pero no hay mediciones publicadas en la informacion disponible.
- Nota: el repositorio completo ocupa 697,8 GB, pero solo es necesario descargar el fichero GGUF de la cuantizacion elegida (y el mmproj del repo estatico si se usa vision).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-i1-GGUF (este) | 35B totales / ~3B activos (56,4B en metadatos) | no disponible | Apache 2.0 | GGUF (i1) | Variante uncensored, multimodal, tool calling |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/Qwen4-35B-A3B-Unbound-GGUF (estatico) | 35B / ~3B activos | no disponible | Apache 2.0 | GGUF (estatico) | Mismas cuantizaciones sin imatrix; incluye mmproj |
| Qwen4-35B-A3B (oficial, si existe) | 35B / ~3B activos | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, modelos MoE de tamano similar) en parametros, contexto y rendimiento; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La variante "Unbound" esta afinada para reducir rechazos (uncensored); puede generar contenido sensible o inapropiado y requiere moderacion en produccion.
- Riesgo de alucinacion: no hay benchmarks publicados que cuantifiquen la fiabilidad; como todo LLM, puede inventar hechos, citas o codigo incorrecto.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo sin medirla empiricamente.
- Idiomas: solo se declaran ingles, chino y multilingue generico; el rendimiento en castellano no esta verificado.
- Discrepancia de parametros: el nombre indica 35B totales pero el metadato del Hub reporta 56,4B; conviene verificar el modelo base antes de dimensionar hardware.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K) degradan la calidad de forma notable; la model card desaconseja Q2_K_S ("very low quality") y recomienda IQ4_XS o superiores para uso real.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en la model card; revisar el repo de nokeepai.
- El repo completo ocupa 697,8 GB; descargar solo el fichero necesario para evitar problemas de espacio.
- Para vision hay que descargar tambien el fichero mmproj del repositorio estatico; sin el, el modelo funciona solo como texto.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
