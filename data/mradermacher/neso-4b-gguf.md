# mradermacher/Neso-4B-GGUF

## Resumen

Neso-4B es un modelo de lenguaje de 4.326 millones de parametros (4,3 B) desarrollado por molinx-ai y especializado en tareas de agente robotico y embodied AI. Esta ficha concreta corresponde a la cuantizacion en formato GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo esta disenado para interpretar instrucciones en lenguaje natural y traducirlas en acciones ejecutables por robots o agentes fisicos, un nicho en el que la mayoria de los modelos generalistas rinden por debajo de lo deseable.

La relevancia de esta publicacion radica en dos factores: por un lado, la especializacion en Robot-Use Agent, una categoria emergente que combina razonamiento, planificacion y generacion de comandos de bajo nivel; por otro, la disponibilidad de cuantizaciones estaticas en un rango amplio (desde Q2_K de 2,1 GB hasta f16 de 8,8 GB), lo que democratiza su despliegue en estaciones de trabajo con GPU consumer. El modelo base esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La cuantizacion la firma mradermacher, un conocido generador de quants de la comunidad, y se distribuye como un repositorio estatico sin versiones ponderadas por imatrix en el momento de la publicacion. El modelo soporta ingles y chino, y esta etiquetado como conversacional y compatible con endpoints estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformers; presumiblemente transformer decoder-only, sin confirmar) |
| Parametros totales | 4.326.350.848 (4,3 B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el tamano (4,3 B de parametros) y la libreria declarada (transformers), se trata con alta probabilidad de un transformer decoder-only, pero la model card no confirma ni el tipo de atencion, ni el numero de capas, ni la dimension oculta. Tampoco se especifican los datos de entrenamiento: numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruccion tuning. La unica informacion contextual es su orientacion a Robot-Use Agent y Embodied-AI, lo que sugiere un ajuste fino sobre trayectorias, instrucciones de manipulacion y posiblemente datos multimodales (la presencia de ficheros mmproj en el repo GGUF indica soporte de entrada visual, aunque no se detalla el codificador).

La innovacion tecnica destacable de esta publicacion no esta en el modelo en si, sino en el trabajo de cuantizacion: se ofrecen 12 variantes de pesos mas dos suplementos multimodales, con tamanos que van de 2,1 GB a 8,8 GB. Esto permite seleccionar el equilibrio entre calidad y huella de memoria segun el hardware. No se han publicado versiones con imatrix (ponderadas por importancia) en el momento de la publicacion, segun indica el propio autor del quant.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento orientado a tareas de agente robotico: interpretacion de instrucciones y traduccion a acciones.
- Soporte multimodal: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica capacidad de procesar entrada visual junto con texto.
- Compatibilidad con endpoints estandar de transformers y con el ecosistema GGUF (llama.cpp y derivados).
- Etiquetado como Robot-Use Agent y Embodied-AI, lo que sugiere entrenamiento para planificacion de acciones fisicas.
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido (thinking mode).
- Capacidades multilingues limitadas a en y zh; no se declara soporte de castellano.

## Casos de uso

- Planificacion de tareas roboticas: el modelo puede recibir una instruccion en lenguaje natural ("recoge el objeto rojo de la mesa") y descomponerla en pasos ejecutables por un agente fisico, gracias a su ajuste especifico en Robot-Use Agent.
- Investigacion en embodied AI: util como componente de razonamiento en pipelines de simulacion (por ejemplo, con entornos tipo Habitat o Isaac Sim) donde se necesita un modelo pequeno que quepa en la GPU junto al simulador.
- Prototipado de asistentes domesticos: al caber en GPU consumer en cuantizacion Q4_K_M (2,9 GB), permite desplegar un asistente local que interprete ordenes y las traduzca en comandos para dispositivos.
- Generacion de secuencias de acciones en robotica de manipulacion: integrable en un bucle percepccion-razonamiento-accion donde el modelo produce comandos de alto nivel a partir de descripciones textuales y, potencialmente, imagenes.
- Educacion e investigacion academica: su tamano reducido y licencia Apache 2.0 lo hacen adecuado para experimentos de laboratorio sin grandes presupuestos de computo.
- Despliegue en edge computing: las cuantizaciones Q2_K y Q3_K_S (2,1-2,2 GB) permiten ejecucion en dispositivos con recursos limitados, como mini-PCs o placas con GPU integrada, para tareas de agente en tiempo real.
- Evaluacion comparativa de cuantizaciones: el amplio abanico de quants permite estudiar el impacto de la cuantizacion en tareas de agente, un area con poca literatura empirica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,1 GB (Q2_K), 2,9 GB (Q4_K_M), 4,7 GB (Q8_0) y 8,8 GB (f16). Añadir entre 0,5 y 2 GB adicionales para el contexto KV y el suplemento mmproj si se usa vision.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para las variantes de mayor calidad. Para f16 se recomienda una GPU de 12 GB o mas.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 6 GB o mas para las cuantizaciones de calidad media; las variantes Q2_K y Q3_K_S caben incluso en GPUs integradas con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI (sujeto a soporte de la arquitectura concreta, no confirmado).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend. En una RTX 4090 con Q4_K_M es razonable esperar decenas de tokens por segundo, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables directos en la categoria Robot-Use Agent de 4 B en la documentacion proporcionada. Como referencia generica de tamano similar, se podria comparar con otros modelos de 3-4 B (por ejemplo, Qwen2.5-3B o Llama-3.2-3B), pero no se aportan datos de rendimiento de Neso-4B que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Neso-4B | 4,3 B | no disponible | Apache 2.0 | Robot-Use Agent, Embodied-AI |
| Alternativas de 3-4 B generalistas | 3-4 B | 8K-128K segun modelo | variable | Proposito general |
| Modelos roboticos especializados | variable | no disponible | variable | Robotica |

Los datos de las alternativas no se han verificado en el contexto de esta ficha; se indican solo como marco de referencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo; al entrenarse presumiblemente con datos en ingles y chino, es probable un sesgo cultural y linguistico hacia esas comunidades.
- Riesgo de alucinacion inherente a los modelos de 4 B: la capacidad de razonamiento es limitada y puede generar planes de accion incorrectos o fisicamente inviables.
- La ventana de contexto no esta documentada, lo que impide planificar tareas de larga duracion que requieran memoria extensa.
- Soporte limitado a ingles y chino; no se declara ni garantiza funcionamiento en castellano.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base (molinx-ai/Neso-4B) por si impone restricciones adicionales no reflejadas en el quant.
- El repositorio GGUF es estatico y no incluye quants ponderados por imatrix, lo que puede suponer una perdida de calidad en las cuantizaciones bajas (Q2_K, Q3_K_S) frente a alternativas ponderadas.
- La fecha de creacion del repositorio (2026-12-03) es futura respecto a la redaccion habitual de fichas; verificar la vigencia y procedencia de los datos antes de usarlo en produccion.
- El uso en robots reales conlleva riesgos de seguridad fisica; se recomienda validacion en simulacion y supervision humana.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Neso-4B-GGUF
- Modelo base: https://huggingface.co/molinx-ai/Neso-4B
- Pagina de descargas del autor: https://hf.tst.eu/model#Neso-4B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web del autor del quant: https://www.nethype.de/
