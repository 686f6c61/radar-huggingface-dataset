# mradermacher/Styx-2B-i1-GGUF

## Resumen

Styx-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo Styx-2B, desarrollado por rrchat y cuantizado por mradermacher mediante el metodo imatrix (i1). Se trata de un modelo de lenguaje de 2.516.756.480 parametros (aproximadamente 2,52 mil millones) orientado a casos de uso en el borde (edge), baja latencia y despliegue ligero, con capacidades destacadas de agentes, uso de herramientas (tool calling), function calling y protocolo MCP (Model Context Protocol). La arquitectura subyacente se asocia, segun las etiquetas de la model card, con la familia MiniCPM5-2B.

El modelo es bilingue (ingles y ruso) y esta disenado para escenarios donde se requiere inferencia rapida en hardware modesto, como routers de agentes, asistentes conversacionales de baja latencia o componentes de sistemas multi-agente. Su licencia Apache 2.0 facilita el uso comercial y la integracion en productos propietarios.

Esta ficha se centra en la variante GGUF cuantizada, que ofrece un amplio abanico de niveles de cuantizacion (desde IQ1_S de 0,8 GB hasta Q6_K de 2,2 GB), permitiendo ejecutar el modelo en GPUs de consumo e incluso en CPU. El repositorio ocupa 30,2 GB en total debido a la gran cantidad de variantes incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (asociada a MiniCPM5-2B segun etiquetas; detalles no disponibles) |
| Parametros totales | 2.516.756.480 (~2,52 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en variante i1/imatrix) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible en safetensors en el modelo base rrchat/Styx-2B) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que asocian el modelo con la familia MiniCPM5-2B. Se trata, por tanto, de un transformer de aproximadamente 2,52 mil millones de parametros, sin indicios de que sea un modelo Mixture of Experts. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion.

La model card menciona el uso de Unsloth en el proceso (etiqueta "unsloth"), lo que sugiere que el ajuste fino o el entrenamiento se realizo con herramientas de Unsloth para optimizar memoria y velocidad. La cuantizacion de esta variante concreta se ha realizado mediante el metodo imatrix (i1), que utiliza una matriz de importancia para preservar mejor la calidad en niveles de cuantizacion bajos, especialmente en los rangos IQ. El repositorio incluye tambien el fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto y respuesta directa (direct-response) con instrucciones.
- Razonamiento conversacional multi-turno.
- Soporte de tool calling y function calling, orientado a agentes.
- Compatibilidad con MCP (Model Context Protocol) para integracion con herramientas externas.
- Capacidad de actuar como router en sistemas multi-agente.
- Generacion de codigo (etiqueta "code" en la model card).
- Capacidades bilingues: ingles y ruso.
- Optimizado para inferencia de baja latencia en entornos edge.
- Seguimiento de instrucciones (instruction-following) y uso conversacional.

## Casos de uso

- Router de agentes en produccion: el modelo puede clasificar y enrutar peticiones entrantes hacia agentes especializados gracias a su bajo coste de inferencia y su soporte de function calling, actuando como primera capa de un sistema multi-agente con latencia minima.
- Asistente conversacional en el borde: con cuantizaciones Q4_K_M (1,7 GB) o IQ4_XS (1,5 GB), el modelo cabe en GPUs de consumo y puede ejecutar conversaciones multi-turno en dispositivos locales o servidores modestos, ideal para asistentes de atencion al cliente con requisitos de privacidad.
- Integracion MCP en herramientas de desarrollo: al soportar el protocolo MCP, puede conectarse a servidores de herramientas (ficheros, APIs, bases de datos) en pipelines de automatizacion para desarrolladores.
- Generacion de codigo asistida en IDE: su etiqueta "code" y su baja latencia permiten usarlo como autocompletado o asistente de codigo local en entornos con recursos limitados, sin depender de APIs en la nube.
- Soporte bilingue ingles-ruso: adecuado para productos dirigidos a mercados rusohablantes o para traduccion y atencion al cliente en ambos idiomas, aprovechando su entrenamiento bilingue.
- Prototipado rapido de agentes en CPU: las cuantizaciones IQ2/IQ3 (0,9-1,3 GB) permiten ejecutar el modelo en CPU o en GPUs integradas para pruebas de concepto y desarrollo de flujos agente-herramienta antes de escalar a modelos mayores.
- Clasificacion y enrutamiento de consultas en sistemas RAG: su tamano reducido y su capacidad de seguir instrucciones lo hacen util como componente de filtrado o reescritura de consultas en pipelines de recuperacion aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,8 GB (IQ1_S) y 2,2 GB (Q6_K) solo para los pesos; anadir aproximadamente 0,5-1 GB adicionales para el contexto KV cache segun la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. El modelo esta claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), y tambien en Apple Silicon y CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. Para la version safetensors del modelo base, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (2,52 B) y las cuantizaciones bajas, se espera una latencia muy reducida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Styx-2B-i1-GGUF | ~2,52 B | No disponible | Apache 2.0 | GGUF | Bilingue en/ru, agentes, tool calling, MCP |
| Qwen2.5-3B-Instruct | ~3,1 B | 32K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | Multilingue amplio, sin soporte MCP nativo |
| Llama-3.2-3B-Instruct | ~3,2 B | 128K (segun documentacion publica del modelo) | Llama 3.2 Community License | safetensors, GGUF | Multilingue, requiere aceptar licencia |
| Phi-3.5-mini-instruct | ~3,8 B | 128K (segun documentacion publica del modelo) | MIT | safetensors, GGUF | Fuerte en razonamiento y codigo |

Nota: los datos de los modelos comparativos provienen de documentacion publica general y no de la informacion proporcionada en esta busqueda; se incluyen como referencia orientativa. Styx-2B destaca por su soporte explicito de MCP y su enfoque en agentes y baja latencia, mientras que los comparativos tienen contextos mas largos documentados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo bilingue en/ru, puede presentar sesgos culturales propios de los datos de entrenamiento en esos idiomas.
- Riesgo de alucinacion: presente como en cualquier modelo de 2,5 B; su tamano reducido limita la profundidad de razonamiento y aumenta el riesgo de respuestas incorrectas en tareas complejas.
- Limitaciones de contexto o idioma: solo se declaran ingles y ruso; no hay soporte documentado de espanol ni de otros idiomas. La longitud de contexto no esta disponible, lo que supone un riesgo para planificar despliegues con conversaciones largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene verificar la licencia del modelo base rrchat/Styx-2B y de MiniCPM5-2B por si hubiera condiciones adicionales.
- Caveats para produccion: las cuantizaciones por debajo de Q4 (especialmente IQ1/IQ2) degradan notablemente la calidad segun las notas del propio autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior. El modelo esta pensado para tareas ligeras de agente y conversacion, no para razonamiento complejo o contextos extensos.
- El repositorio ocupa 30,2 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (GGUF imatrix): https://huggingface.co/mradermacher/Styx-2B-i1-GGUF
- Repositorio Hugging Face (GGUF estatico): https://huggingface.co/mradermacher/Styx-2B-GGUF
- Modelo base: https://huggingface.co/rrchat/Styx-2B
- Pagina de descripcion del modelo cuantizado: https://hf.tst.eu/model#Styx-2B-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
