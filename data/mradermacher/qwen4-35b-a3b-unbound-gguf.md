# mradermacher/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es la version cuantizada en formato GGUF del modelo nokeepai/Qwen4-35B-A3B-Unbound, un modelo de lenguaje de tipo MoE (mixture of experts) de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun la nomenclatura "35B-A3B". El trabajo de cuantizacion lo realiza mradermacher, un autor conocido en el ecosistema por publicar conversiones GGUF de modelos populares para su uso en llama.cpp, Ollama y otros motores locales.

El modelo base es una variante "Unbound" del Qwen4-35B-A3B, publicada por nokeep-labs con etiquetas que indican un ajuste orientado a eliminar restricciones de contenido ("uncensored") y a potenciar capacidades de tool calling, programacion, escritura creativa, roleplay, modo de razonamiento (etiquetas think) y multimodalidad. El repositorio GGUF incluye tambien ficheros mmproj (proyeccion multimodal), lo que confirma el soporte de entrada de imagenes.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con solo 3B parametros activos en hardware de consumo mediante cuantizaciones de 25 a 60 GB, ademas de la popularidad del repo (cerca de 11.000 descargas en dos semanas desde su creacion el 8 de diciembre de 2026). La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), segun las etiquetas qwen4_moe y moe; detalles internos (numero de expertos, top-k) no disponibles |
| Parametros totales | 35B nominales segun el nombre; los metadatos del Hub sobre los pesos completos del modelo base (o del checkpoint cuantizado) reportan 56.376.690.560 (56,4B) |
| Parametros activos | 3B (por la nomenclatura A3B); confirmacion oficial no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyeccion multimodal mmproj en Q8_0 y f16; disponibles tambien variantes imatrix/weighted en mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF |
| Idiomas soportados | ingles (en), chino (zh) y multilingue segun la model card; lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada; tambien etiqueta endpoints_compatible) |

## Arquitectura y entrenamiento

La model card solo declara que se trata de un modelo de arquitectura MoE de la familia Qwen4 (etiquetas qwen4, qwen4_moe, moe), con 35B parametros totales y 3B activos segun la nomenclatura. El repositorio es una cuantizacion estatica (quantize_version 2, convert_type hf) realizada con el tooling de mradermacher a partir de nokeepai/Qwen4-35B-A3B-Unbound; no se documenta numero de expertos, dimension del estado oculto, tipo de atencion (estandar o lineal) ni estrategias de decodificacion especulativa.

Tampoco hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de datos (codigo, matematicas, multilingue, multimodal) ni si se aplicaron tecnicas de post-entrenamiento como RLHF o DPO. Las etiquetas "unbound" y "uncensored" sugieren una fase de fine-tuning que reduce el rechazo de contenido, pero no se detalla el procedimiento. La presencia de ficheros mmproj (Q8_0, 0,7 GB; f16, 1,0 GB) indica un componente multimodal, presumiblemente un projector vision-lenguaje compatible con llama.cpp, aunque no se especifica el codificador visual.

## Capacidades

- Generacion de texto en conversaciones multi-turno (pipeline "conversational" en los tags).
- Programacion: la model card etiqueta el modelo como apto para coding.
- Tool calling y function calling como capacidad destacada.
- Modo de razonamiento con etiquetas think (tag "thinking").
- Escritura creativa y roleplay (tags creative-writing y roleplay).
- Capacidad multimodal (etiqueta multimodal; ficheros mmproj incluidos en el repo GGUF), presumiblemente vision.
- Multilingue con soporte declarado de ingles y chino.
- Variante "uncensored" con menor tendencia al rechazo de peticiones.
- Razonamiento multi-paso y uso como agente: plausible por las etiquetas de thinking y tool calling, sin documentacion detallada.

## Casos de uso

- Asistentes de programacion locales: con 3B parametros activos y cuantizacion Q4_K_M (36,7 GB), el modelo puede servir como asistente de codigo en un equipo con una o dos GPU de consumo de gama alta, integrrable en editores o pipelines de revision de codigo via API compatible con OpenAI.
- Agentes con tool calling en local: la etiqueta de tool calling permite enlazar el modelo con herramientas externas (busqueda, ejecucion de codigo, automatizacion) dentro de frameworks que consumen GGUF a traves de llama.cpp u Ollama, evitando costes de API.
- Chatbot multilingue es-ZH/EN: el soporte declarado de ingles y chino encaja en atencion al cliente o soporte tecnico para empresas con usuarios en ambos idiomas, desplegable en servidores propios.
- Escritura creativa y roleplay interactivo: el ajuste orientado a creative-writing y roleplay, junto con el caracter uncensored, lo hace adecuado para generadores de historias, juegos de texto o personajes conversacionales donde se requiere libertad de tono.
- Analisis de imagenes en local: los ficheros mmproj permiten cargar el modelo con capacidades de vision en llama.cpp (por ejemplo, descripcion de capturas de pantalla, extraccion de texto de fotos o QA visual) sin enviar datos a servicios en la nube.
- Razonamiento asistido con modo thinking: para tareas de analisis, planificacion o resolucion de problemas complejos, activando el modo think para que el modelo genere una cadena de razonamiento intermedia antes de la respuesta final.
- Prototipado e investigacion de MoE: con 35B totales y ~3B activos por token, es un punto de partida practico para estudiar dinamicas de enrutamiento de expertos o hacer fine-tuning ligero con LoRA sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamano del fichero mas overhead de contexto y KV cache): Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; IQ4_XS ~31,8 GB; Q4_K_S/Q4_K_M ~35-37 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB; anadir ~0,7-1,0 GB si se usa el mmproj multimodal.
- GPU recomendadas para cuantizaciones grandes (Q5-Q8): NVIDIA A100 80 GB, H100 80 GB o RTX 6000 Ada; para Q4_K_M, una RTX 4090 (24 GB) no basta para cargar el modelo completo en VRAM, pero si en combinacion con RAM del sistema (offload parcial).
- Cabe en consumer GPU: si, con descarga parcial de capas a RAM/CPU. Una RTX 4090 de 24 GB puede ejecutar cuantizaciones Q2_K o Q3 parcialmente en GPU; para Q4_K_M completo en GPU se requiere ~36-40 GB, es decir, dos RTX 4090 o una GPU workstation de 48 GB.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, koboldcpp) para GGUF; tambien servidores compatibles con endpoints (tag endpoints_compatible) y vLLM/TGI solo si se dispone de pesos en formato adecuado (no incluidos en este repo).
- Latencia y throughput estimados: no disponibles. Dado que solo se activan ~3B parametros por token, se espera un throughput sustancialmente mayor que en un modelo denso de 35B a igual cuantizacion, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-GGUF (este) | 35B / 3B | no disponible | Apache 2.0 | GGUF en HF, 11k descargas, ~22 cuantizaciones | Variante uncensored con multimodal y tool calling |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B / 3B (por nombrar) | no disponible | Apache 2.0 | Pesos originales en HF | Modelo base del que derivan estas cuantizaciones |
| Qwen4-35B-A3B (version oficial) | 35B / 3B (por nombrar) | no disponible | previsiblemente Apache 2.0 | no verificado | Referencia de la familia sin el ajuste Unbound |
| Otros GGUF MoE de ~30-40B | no disponible | no disponible | variadas | no disponible | No hay datos comparables en la informacion suministrada |

No se dispone de modelos comparables documentados con datos verificables en la informacion proporcionada; las filas de la comparativa fuera de este repositorio y su base son inferencias de nomenclatura no confirmadas.

## Limitaciones y advertencias

- El ajuste "uncensored/unbound" reduce los filtros de seguridad; en produccion puede generar contenido sensible o inapropiado y requiere moderacion externa.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados para medir fiabilidad.
- Longitud de contexto no declarada: no se pueden garantizar aplicaciones con ventanas largas.
- Idiomas declarados solo ingles, chino y "multilingue"; calidad en castellano no verificada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de un tercero (nokeepai) y las etiquetas "uncensored" pueden implicar responsabilidades de cumplimiento adicionales en entornos regulados.
- Tamanos de cuantizacion elevados (25-60 GB) y un repo de 413 GB: el almacenamiento y la descarga son un limite practico importante; las cuantizaciones Q2_K y Q3_K_S degradan la calidad (la propia card marca Q3_K_M como "lower quality").
- El modelo multimodal requiere cargar aparte el mmproj; no todos los backends GGUF soportan vision con arquitecturas MoE nuevas.
- Discrepancia de parametros: el nombre indica 35B pero los metadatos reportan 56,4B, lo que puede reflejar la inclusion de componentes multimodales o expertos; conviene verificar el consumo real de memoria.
- Higiene de datos: el repo tiene muy pocos "likes" (1) para 11k descargas; sin evaluaciones independientes, la calidad real es incierta.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cuantizaciones i1/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUFs (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
