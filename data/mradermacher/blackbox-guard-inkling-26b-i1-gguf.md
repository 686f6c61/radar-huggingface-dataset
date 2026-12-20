# mradermacher/BLACKBOX-Guard-Inkling-26B-i1-GGUF

## Resumen

BLACKBOX-Guard-Inkling-26B-i1-GGUF es la version cuantizada en formato GGUF, generada con la herramienta de mradermacher, del modelo base blackboxai-org/BLACKBOX-Guard-Inkling-26B, un modelo de 26.070.385.152 parametros orientado a ciberseguridad, seguridad de agentes, guardrails, auditoria de trayectorias y deteccion de prompt injection. La model card lo etiqueta como un modelo de arquitectura "looped moe" (MoE con bucles) y lo describe como un modelo de vision, aunque la informacion disponible no detalla ni el numero de parametros activos ni la configuracion exacta de la mezcla de expertos.

La relevancia de este repositorio radica en que ofrece cuantizaciones imatrix (i1) en un rango muy amplio de precisiones, desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), lo que permite desplegar un modelo de 26.000 millones de parametros en hardware de consumo mediante llama.cpp u Ollama. El modelo base se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente al idioma ingles.

La informacion publicada no incluye detalles sobre la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha se limita a los datos verificables presentes en los metadatos del Hub y en la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (segun etiquetas de la model card; configuracion interna no disponible) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; tambien existe repositorio de cuantizaciones estaticas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); repo de 311,6 GB con todos los ficheros |

## Arquitectura y entrenamiento

La model card identifica el modelo base como "looped moe", es decir, una mezcla de expertos con mecanismo de bucle, pero no se proporciona informacion sobre el numero de expertos, la top-k de enrutamiento, la dimension del modelo ni el numero de capas. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares.

La model card del cuantizador indica que se trata de un modelo de vision y que los ficheros mmproj, si existen, se encuentran en el repositorio de cuantizaciones estaticas (mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF). Las cuantizaciones i1 se han generado con un fichero imatrix (0,2 GB) incluido en el repositorio, lo que sugiere un proceso de cuantizacion guiado por importancia de pesos. No hay informacion adicional sobre innovaciones tecnicas en la informacion disponible.

## Capacidades

- Guardrails y filtrado de seguridad: el modelo esta etiquetado para ciberseguridad y agent-safety, lo que indica uso previsto como barrera de seguridad en pipelines de agentes.
- Auditoria de trayectorias: la etiqueta "trajectory-auditing" sugiere la capacidad de revisar secuencias de acciones de agentes para detectar comportamientos anomalos o maliciosos.
- Deteccion de prompt injection: etiqueta explicita "prompt-injection", orientada a identificar intentos de inyeccion de instrucciones en entradas no confiables.
- Capacidad multimodal: la model card del cuantizador lo describe como modelo de vision, con ficheros mmproj en el repositorio estatico; no se detalla el tipo de entrada visual soportada.
- Conversacional: la etiqueta "conversational" indica soporte para interacciones multi-turno, aunque no se especifica el formato de chat.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: la etiqueta "trajectory-auditing" apunta a uso en entornos de agentes, pero no se documentan capacidades explicitas de planificacion o multi-step reasoning.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Guardrail de entrada en agentes LLM: el modelo puede actuar como clasificador previo que examine las peticiones del usuario antes de que lleguen al agente principal, detectando patrones de prompt injection gracias a su etiqueta especifica y a su entrenamiento orientado a seguridad.
- Auditoria de trayectorias en sistemas agenticos: en un pipeline donde un agente ejecuta acciones encadenadas, BLACKBOX-Guard-Inkling puede revisar la secuencia completa de pasos y senalar desviaciones, accesos no autorizados o llamadas a herramientas fuera de politica.
- Moderacion de contenido en aplicaciones de ciberseguridad: puede integrarse como capa de validacion en plataformas de analisis de malware o SOC, filtrando entradas y salidas que contengan instrucciones maliciosas.
- Evaluacion de seguridad en pipelines de CI/CD: puede ejecutarse en tests automatizados que simulan ataques de inyeccion contra el propio sistema y verificar que el guardrail los detecta antes de desplegar.
- Analisis de registros y trazas de agentes: con el formato conversacional, puede procesar transcripciones de sesiones y resumir o etiquetar incidentes de seguridad para revision humana.
- Despliegue en entornos con GPU de consumo: gracias a las cuantizaciones i1 desde 8,7 GB (IQ1_S) hasta 17,6 GB (Q4_K_M, recomendada por el cuantizador), es viable ejecutarlo en una RTX 4090 o en equipos con 24 GB de VRAM para tareas de filtrado en tiempo real.
- Investigacion en seguridad de LLM: el repositorio permite reproducir experimentos de deteccion de prompt injection y comparar el comportamiento entre niveles de cuantizacion (por ejemplo, IQ3_S frente a Q4_K_M) para medir la degradacion de la capacidad de deteccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, mas overhead de contexto y KV cache): aproximadamente 9-11 GB para IQ1/IQ2, 12-14 GB para IQ3/Q3, 15-18 GB para IQ4/Q4_K_M, 19-21 GB para Q5, y 24-26 GB para Q6_K.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para los mismos niveles; A100 40/80 GB y H100 para precisiones altas y contextos largos; GPUs de 12-16 GB (RTX 4080, RTX 4070 Ti) para IQ3_S o IQ4_XS con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M (17,6 GB) o Q5_K_M (20,0 GB); en GPUs de 12 GB con cuantizaciones IQ2/IQ3 y contexto limitado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, y servidores compatibles con la API de OpenAI mediante llama.cpp server; el repositorio incluye la etiqueta endpoints_compatible. Para el modelo base en transformers se usaria el repositorio original.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion sobre modelos comparables en la misma categoria (guardrails de seguridad para agentes) dentro de la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BLACKBOX-Guard-Inkling-26B-i1-GGUF | 26,07 B | no disponible | Apache 2.0 | GGUF i1 | Cuantizacion de guardrail de seguridad; solo ingles |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al estar entrenado solo en ingles, el comportamiento en otros idiomas no esta garantizado y puede degradarse.
- Riesgo de alucinacion: no se han publicado evaluaciones; en tareas de guardrail, un falso negativo (no detectar una inyeccion) tiene impacto directo en seguridad, por lo que se recomienda validacion con conjuntos de prueba propios.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue es inexistente segun los metadatos (solo en).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; el cuantizador no anade restricciones adicionales conocidas.
- Caveats para produccion: las cuantizaciones de muy baja precision (IQ1_S, IQ1_M, Q2_K_S) estan marcadas por el propio cuantizador como "for the desperate" o "very low quality"; para guardrails en produccion se recomienda Q4_K_M o superior. La model card indica que es un modelo de vision y que los ficheros mmproj estan en el repositorio estatico, por lo que el uso multimodal requiere descargar ficheros adicionales. No hay informacion sobre el formato de prompt de chat ni sobre el tokenizador.
- El repositorio tiene un tamano de 311,6 GB por incluir todas las cuantizaciones; en la practica debe descargarse solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/BLACKBOX-Guard-Inkling-26B-GGUF
- Modelo base: https://huggingface.co/blackboxai-org/BLACKBOX-Guard-Inkling-26B
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#BLACKBOX-Guard-Inkling-26B-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f8
