# mradermacher/Gleam-30B-Heretic-v2-pruned-GGUF

## Resumen

Gleam-30B-Heretic-v2-pruned-GGUF es la distribucion en formato GGUF del modelo base meepen/Gleam-30B-Heretic-v2-pruned, un modelo de lenguaje conversacional de aproximadamente 27.850 millones de parametros. El autor de esta version cuantizada es mradermacher, que publica estaticamente los pesos en multiples niveles de cuantizacion (de Q2_K a Q8_0) para facilitar su ejecucion en hardware de consumo y en entornos con memoria limitada.

El modelo base pertenece a la familia Gleam y lleva las etiquetas "heretic", "abliteration" y "decensored", lo que indica que ha sido sometido a un proceso de abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir las negativas del modelo a responder. Esta version esta ademas "pruned" (podada), lo que sugiere una reduccion de capas o expertos respecto al modelo original. Incorpora un modulo multimodal (mmproj), por lo que admite entrada de imagenes ademas de texto.

Es relevante ahora porque ofrece una alternativa de 30B con licencia Apache 2.0, capacidades multimodales y soporte declarado para seis idiomas (ingles, frances, italiano, japones, coreano y ruso), distribuida en cuantizaciones que caben en GPUs de consumo. La fecha de creacion del repositorio es el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (detalles no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo base en safetensors/transformers) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre y el tamano (27,85 B de parametros) se trata de un transformer denso, aunque no se confirma si incorpora componentes MoE, atencion lineal u otras innovaciones. El repositorio incluye un modulo mmproj (multi-modal projector), lo que confirma que el modelo base tiene capacidad de procesamiento de imagenes ademas de texto.

El modelo base ha pasado por un proceso de abliteracion, una tecnica que identifica y elimina la direccion de activacion asociada al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. Tambien ha sido podado ("pruned"), lo que implica la eliminacion de componentes (posiblemente capas o cabezas de atencion) respecto al modelo original. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes mediante el modulo mmproj incluido (capacidad multimodal).
- Razonamiento y respuesta a instrucciones en seis idiomas: ingles, frances, italiano, japones, coreano y ruso.
- Comportamiento "decensored": menor tendencia a rechazar peticiones gracias a la abliteracion.
- Compatibilidad con vLLM y con el ecosistema transformers (segun las etiquetas del repositorio).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (17,0 GB) y Q4_K_S (16,2 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, como la RTX 4090, mediante llama.cpp u Ollama, sin necesidad de infraestructura en la nube.
- Procesamiento de documentos con imagenes: gracias al modulo mmproj, el modelo puede recibir capturas, diagramas o paginas escaneadas junto con texto, lo que resulta util para extraccion de informacion y resumen de documentacion tecnica.
- Generacion de contenido creativo sin restricciones excesivas: la abliteracion reduce los rechazos, lo que lo hace adecuado para escritura de ficcion, guiones o narrativa que aborde temas sensibles sin bloqueos frecuentes.
- Atencion al cliente multilingue: el soporte declarado de seis idiomas permite construir asistentes conversacionales para mercados de Europa, Asia Oriental y Rusia con un unico modelo.
- Entornos con memoria muy limitada: la cuantizacion Q2_K (10,8 GB) permite ejecutar el modelo en GPUs de 12 GB o en configuraciones con memoria unificada, a costa de menor calidad.
- Investigacion sobre alineacion y seguridad: la version abliterada sirve como caso de estudio para comparar el comportamiento de un modelo con y sin la direccion de rechazo, evaluando sesgos y robustez frente a peticiones adversariales.
- Prototipado rapido con vLLM: la etiqueta de compatibilidad con vLLM permite servir el modelo en entornos de produccion con throughput alto cuando se dispone de GPUs de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~10,8 GB; Q3_K_S ~12,6 GB; Q3_K_M ~13,8 GB; Q3_K_L ~14,8 GB; IQ4_XS ~15,4 GB; Q4_K_S ~16,2 GB; Q4_K_M ~17,0 GB; Q5_K_S ~19,4 GB; Q5_K_M ~19,9 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. El modulo mmproj anade 2,2 GB (Q8_0) o 3,9 GB (f16) si se usa la capacidad multimodal.
- GPUs recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o una A100 40 GB; para Q8_0, una A100 80 GB o H100. Las cuantizaciones Q2_K y Q3_K_S caben en GPUs de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 (con Q4 o inferiores) y en GPUs de 12 GB con Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (segun etiqueta del repositorio), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gleam-30B-Heretic-v2-pruned (este) | ~27,85 B | no disponible | Apache 2.0 | GGUF, safetensors | Multimodal, abliterado, podado |
| Modelo base meepen/Gleam-30B-Heretic-v2-pruned | ~27,85 B | no disponible | Apache 2.0 | safetensors | Sin cuantizar, referencia del autor original |
| Versiones i1-GGUF del mismo modelo | ~27,85 B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas por imatrix, mayor calidad a igual tamano |
| Otros modelos abliterados de ~30B | no disponible | no disponible | variable | GGUF | No se dispone de datos comparativos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (mismo tamano o misma tarea) en terminos de rendimiento o benchmarks.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado, ofensivo o inseguro. No es recomendable su uso directo en produccion orientada al publico sin filtros adicionales.
- La poda ("pruned") puede degradar capacidades respecto al modelo original; no se documenta que componentes se eliminaron ni el impacto en calidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; no hay datos de evaluacion que lo cuantifiquen.
- No se especifica la longitud de contexto soportada, lo que impide garantizar su comportamiento en tareas de contexto largo.
- El soporte de tool calling, agentes y modo thinking no esta documentado; asumir su ausencia salvo verificacion empirica.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede acarrear riesgos reputacionales y de cumplimiento; conviene revisar las politicas de la organizacion.
- La fecha de creacion (diciembre de 2026) y la ausencia de likes y de benchmarks publicados sugieren un modelo poco validado por la comunidad.
- El repositorio ocupa 197,5 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo archivo es imprescindible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gleam-30B-Heretic-v2-pruned-GGUF
- Modelo base: https://huggingface.co/meepen/Gleam-30B-Heretic-v2-pruned
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Gleam-30B-Heretic-v2-pruned-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gleam-30B-Heretic-v2-pruned-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor: https://www.nethype.de/
