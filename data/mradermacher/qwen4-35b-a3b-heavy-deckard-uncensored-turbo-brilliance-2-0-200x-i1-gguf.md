# mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF

## Resumen

Este repositorio contiene cuantizaciones GGUF del modelo Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x, un fine-tune de tipo Mixture of Experts derivado de la familia Qwen4. El modelo original lo desarrolla DavidAU y esta version ha sido cuantizada por mradermacher utilizando tecnicas de imatrix para preservar la calidad en tamanos reducidos. Se trata de un modelo "abliterated" y "uncensored", lo que significa que se ha eliminado o reducido el comportamiento de rechazo ante ciertas peticiones, orientandolo a usos creativos, roleplay y generacion sin filtros.

El modelo emplea una arquitectura MoE con 35B parametros totales y aproximadamente 3B parametros activos por token (segun la nomenclatura A3B), lo que lo hace relativamente eficiente en inferencia pese a su tamano total. Los metadatos del Hub indican 56.376.690.560 parametros de pesos completos, cifra que supera la denominacion comercial y que conviene tener en cuenta para el calculo de VRAM. La model card anuncia un sistema de "54 modos instruct", "54 modos de razonamiento bajo, alto y Xhigh", ademas de "AI Constructs" (15 normales, 5 superiores y 21 de tipo AGI) orientados a tareas como brainstorming, docencia, agentes y programacion.

Es relevante ahora porque combina un MoE de gran contexto con capacidades multimodales (la model card lo describe como modelo de vision) y una orientacion explicita a la ausencia de censura, algo demandado en comunidades de escritura creativa, roleplay e investigacion sobre alineamiento. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones eticas del fine-tune sin censura deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (metadatos Hub); denominacion comercial 35B |
| Parametros activos | aproximadamente 3B (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K (25,7 GB); lista de quants previstos: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix incluido); repo de 54,1 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de la familia Qwen4 con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El fine-tune de DavidAU anade sobre esa base un conjunto de "modos" y "constructs" descritos en la model card: 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, junto con constructs especializados (Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder y variantes AGI). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion la realiza mradermacher con tecnicas de imatrix (importance matrix), que ponderan los pesos segun su relevancia para minimizar la perdida de calidad en cuantizaciones agresivas. El repositorio incluye el fichero imatrix para que otros puedan generar sus propias cuantizaciones. La model card indica que se trata de un modelo de vision, por lo que los ficheros mmproj, si existen, se alojan en el repositorio estatico complementario. El modelo declara compatibilidad con endpoints y soporte de tool calling y agentes, aunque no se aportan detalles tecnicos sobre la implementacion de esas capacidades.

## Capacidades

- Generacion de texto conversacional y de tipo instruct en 16 idiomas.
- Razonamiento en varios niveles: modos low, high y Xhigh segun la model card.
- Modos especializados de "constructs": brainstorming, docencia universal, agentes, programacion y variantes AGI.
- Escritura creativa, ficcion, narrativa de todos los generos y roleplay.
- Capacidades de vision (el autor lo describe como modelo de vision; los ficheros mmproj estarian en el repo estatico).
- Soporte declarado de tool calling / function calling y de harness para agentes.
- Comportamiento "uncensored" y "abliterated": reduccion deliberada de rechazos.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Escritura creativa y ficcion sin restricciones: el fine-tune abliterated permite generar narrativa de generos adultos o controvertidos sin los rechazos tipicos de modelos alineados, adecuado para autores que necesitan explorar temas sensibles.
- Roleplay y personajes persistentes: los 54 modos instruct y los constructs permiten definir personalidades y estilos, con contexto multi-turno si la ventana lo permite (longitud no confirmada).
- Brainstorming de producto y negocio: el construct Brainstorm Business AI esta disenado para generar ideas y planes en entornos empresariales, aprovechando el modo de razonamiento alto.
- Asistencia a docencia y explicaciones: el Universal Teacher AI Construct apunta a generar material educativo y explicaciones adaptadas a distintos niveles.
- Generacion de codigo asistida: el Coder AI Construct y el soporte declarado de tool calling permiten integrar el modelo en flujos de autocompletado o revision de codigo, aunque sin benchmarks publicados que confirmen su calidad.
- Agentes multi-paso: el Agent AI Construct y la compatibilidad con harness sugieren uso en pipelines de agentes con llamadas a herramientas, si bien la eficiencia del MoE (3B activos) reduce el coste por token frente a modelos densos.
- Investigacion sobre alineamiento y censura: util para estudiar como el proceso de abliteration afecta al comportamiento del modelo, comparando respuestas con la version base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion i1-Q2_K ocupa 25,7 GB, por lo que requiere al menos 26-28 GB de VRAM para cargar en GPU, o bien ejecucion parcial en CPU con llama.cpp.
- Cuantizaciones mayores (Q4_K_M, Q5_K_M, Q6_K) no tienen tamano publicado en la informacion disponible, pero por la proporcion tipica se situarian entre 35 y 50 GB.
- GPU recomendadas: A100 40/80 GB, H100, o varias RTX 4090 (24 GB) en configuracion multi-GPU para las cuantizaciones mayores; la i1-Q2_K podria caber en una unica GPU de 32 GB o en dos de 16 GB.
- En GPU de consumo: una RTX 4090 de 24 GB no basta para la i1-Q2_K completa; seria necesario offload parcial a RAM o usar cuantizaciones aun mas agresivas (IQ1_S, IQ2_XXS) no publicadas en este repo.
- Despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; vLLM y TGI requeririan los pesos originales en safetensors, no incluidos aqui.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B fine-tune) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Uncensored, multimodal, 16 idiomas |
| Modelo base DavidAU Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Sin cuantizar, referencia del fine-tune |
| Qwen4-35B-A3B original (familia Qwen) | 35B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo alineado, sin abliteration |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": puede generar contenido ofensivo, ilegal o danino sin rechazo; no apto para despliegues publicos sin moderacion adicional.
- Riesgo elevado de alucinacion, especialmente en modos de razonamiento alto y constructs AGI, sin benchmarks que lo cuantifiquen.
- La longitud de contexto no esta confirmada; no asumir ventanas largas sin verificacion.
- La denominacion comercial 35B no coincide con los 56,4B parametros reales de los metadatos, lo que complica el calculo de recursos.
- La model card es promocional y enumera capacidades (54 modos, constructs, vision) sin documentacion tecnica que las respalde.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir normativas locales o terminos de servicio de plataformas.
- El repositorio solo incluye GGUF; para fine-tuning o uso con vLLM/TGI hay que acudir al modelo base en safetensors.
- Creado y actualizado en diciembre de 2026 con 0 descargas y 1 like: madurez y validacion por la comunidad practicamente nulas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-GGUF
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
