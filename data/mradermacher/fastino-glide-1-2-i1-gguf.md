# mradermacher/Fastino-GLiDE-1.2-i1-GGUF

## Resumen

Fastino-GLiDE-1.2-i1-GGUF es una cuantizacion en formato GGUF del modelo Fastino-GLiDE-1.2, publicada por el usuario mradermacher en Hugging Face. El modelo original procede de XinyiYu/Fastino-GLiDE-1.2 y, segun las etiquetas del repositorio, se trata de un "decision-model" de caracter conversacional, lo que sugiere un uso orientado a la toma de decisiones o clasificacion dentro de flujos de dialogo. El repositorio contiene unicamente los pesos cuantizados, no el modelo base ni su model card original.

El modelo cuenta con aproximadamente 26.900 millones de parametros (26.895.998.464 segun los datos de safetensors), lo que lo situa en la categoria de modelos de gran tamano que requieren cuantizacion agresiva para su despliegue en hardware de consumo. El repositorio ocupa 23,9 GB e incluye un conjunto amplio de cuantizaciones (desde IQ1_S hasta Q6_K), generadas con el metodo de cuantizacion ponderada por imatrix.

La relevancia de esta ficha es limitada por la escasez de informacion: no se dispone de model card detallada, licencia, idiomas soportados ni resultados de benchmarks. Se trata, por tanto, de una publicacion de conveniencia para facilitar la inferencia local del modelo original, no de un modelo con documentacion tecnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (probablemente transformer, sin confirmar) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones ponderadas por imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo original en la documentacion proporcionada. El nombre y las etiquetas ("decision-model", "conversational") apuntan a un modelo ajustado para tareas de decision en contextos conversacionales, pero no se confirma si emplea un transformer denso, una arquitectura MoE o un esquema hibrido. Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada es el proceso de cuantizacion: mradermacher ha generado las cuantizaciones utilizando pesos ponderados por imatrix (importance matrix), una tecnica que mejora la calidad de las cuantizaciones de baja precision al calibrar la importancia de cada tensor con datos representativos. El repositorio incluye una gama muy amplia de niveles de cuantizacion, desde IQ1_S (extremadamente agresiva) hasta Q6_K (proxima a la precision completa), lo que permite ajustar el equilibrio entre calidad y consumo de memoria.

## Capacidades

- Generacion de texto y respuesta conversacional, segun la etiqueta "conversational" del repositorio.
- Toma de decisiones (decision-model): probablemente orientado a clasificar, seleccionar o resolver opciones dentro de un flujo de dialogo, aunque no se detalla el mecanismo.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutamiento de decisiones en asistentes conversacionales: el modelo puede emplearse para decidir la siguiente accion en un dialogo (por ejemplo, escalar a un humano, consultar una herramienta o responder directamente), dado su caracter de decision-model.
- Clasificacion de intenciones en produccion: integrado en un pipeline de atencion al cliente para etiquetar la intencion del usuario antes de derivar a un subsistema especializado.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M o Q5_K_M permiten ejecutar el modelo en GPUs con 16-24 GB de VRAM mediante llama.cpp u Ollama, sin depender de la nube.
- Prototipado rapido de agentes conversacionales: la disponibilidad de multiples niveles de cuantizacion facilita experimentar con distintos compromisos de calidad y latencia antes de elegir una configuracion definitiva.
- Investigacion sobre cuantizacion: el repositorio sirve como banco de pruebas para comparar el impacto de cuantizaciones IQ1-IQ4 frente a Q4-Q6 en un modelo de ~27B parametros.
- Servicio de inferencia autogestionado: al ser compatible con endpoints, puede desplegarse en infraestructura propia con vLLM (si soporta el formato) o llama.cpp server para cargas de trabajo conversacionales internas.
- Evaluacion comparativa de modelos de decision: util para investigadores que necesiten contrastar el comportamiento de un decision-model de ~27B frente a alternativas mas pequenas en tareas de seleccion y clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para un modelo de ~27B parametros, las estimaciones orientativas son: IQ1_S/IQ2 (~7-9 GB), Q3_K_M (~13-14 GB), Q4_K_M (~16-17 GB), Q5_K_M (~19-20 GB), Q6_K (~22-23 GB). Estas cifras son aproximadas y no estan confirmadas en la documentacion.
- GPU recomendadas: para cuantizaciones Q4-Q6, una RTX 4090 (24 GB) o RTX 3090 (24 GB) resultan adecuadas; para cuantizaciones IQ1-IQ3, GPUs con 12-16 GB (RTX 4070 Ti, RTX 4080) pueden ser suficientes. Para precision completa o Q8, se requeririan A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: si, en las cuantizaciones bajas y medias (hasta Q4_K_M con 24 GB de VRAM).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que su uso requeriria conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa fiable. El modelo original (Fastino-GLiDE-1.2) no cuenta con datos publicos de rendimiento en la informacion proporcionada, y no se conocen alternativas directamente comparables de la misma categoria (decision-model conversacional de ~27B parametros). Se indica "no disponible".

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifica la licencia del modelo original ni de la cuantizacion, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia en el repositorio original (XinyiYu/Fastino-GLiDE-1.2) antes de cualquier uso en produccion.
- Falta de documentacion tecnica: no hay model card detallada, ni informacion sobre arquitectura, contexto, idiomas o entrenamiento, lo que dificulta evaluar su idoneidad para tareas concretas.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas, no es posible cuantificar su fiabilidad.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos especificos.
- Limitaciones de contexto e idioma: se desconocen la ventana de contexto y los idiomas soportados, por lo que no se recomienda asumir capacidades multilingues.
- Cuantizaciones agresivas: las variantes IQ1_S, IQ2_XXS e IQ2_XS pueden degradar notablemente la calidad; para uso en produccion se recomienda Q4_K_M o superior.
- Repositorio sin descargas ni likes: la publicacion es reciente y no cuenta con validacion de la comunidad, lo que anade incertidumbre sobre su calidad.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mradermacher/Fastino-GLiDE-1.2-i1-GGUF
- Modelo original: https://huggingface.co/XinyiYu/Fastino-GLiDE-1.2
- Perfil del autor de las cuantizaciones en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub del autor: https://github.com/mradermacher
