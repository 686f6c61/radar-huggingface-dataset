# eschatialabs/Karar-4B-GGUF

## Resumen

Karar-4B-GGUF es la version cuantizada en formato GGUF de Karar-4B, un modelo de lenguaje pequeno de 4.205.751.296 parametros (~4,2 B) desarrollado por Eschatia Labs (con cuantizacion atribuida a mertkayacs) y disenado especificamente como modelo de decision y clasificacion de texto en turco. No es un modelo conversacional generico: su proposito es recibir un texto junto con una lista de opciones etiquetadas y seleccionar la mas adecuada en un unico paso, devolviendo probabilidades calibradas sobre cada opcion. Forma parte de la familia JevAlt, que incluye variantes por idioma (Deem-4B para ingles, Karar-4B para turco, Wahler-4B para aleman).

La relevancia de esta publicacion reside en su enfoque de despliegue local en CPU: con la cuantizacion Q4_K_M el archivo ocupa 2,71 GB y el pico de RAM medido es de 3,03 GB con contexto de 4k, lo que permite ejecutar el modelo en equipos sin GPU dedicada. El modelo se distribuye bajo licencia Apache-2.0 y esta integrado con llama.cpp, Ollama, LM Studio, Docker Hub, ModelScope y Kaggle, ademas de un servidor propio (JevAlt) que expone una API compatible con el formato de decisiones y aplica un fichero de calibracion.

El autor reporta una precision del 96,8% para el modelo en precision completa sobre decisiones turcas retenidas del pipeline de entrenamiento, frente al 87,1% de Kev-4B. La cuantizacion Q4_K_M mantiene la misma opcion seleccionada en el 96,7% de 61 decisiones de validacion respecto al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de 4,2 B; detalles de capas y atencion no publicados) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4k en las mediciones publicadas (contexto maximo nativo no disponible) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors en eschatialabs/Karar-4B |
| Modelo base | mertkayacs/Karar-4B |
| Pipeline | text-classification |
| Dataset de entrenamiento | mertkayacs/jevalt-data |
| Tamano del repo | 10,3 GB |
| Descargas | 3.053 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (numero de capas, tipo de atencion, dimensiones de embeddings) ni el numero exacto de tokens de entrenamiento. Se trata de un modelo de 4,2 B parametros entrenado por Eschatia Labs sobre el dataset jevalt-data, orientado a tareas de decision con opciones etiquetadas. El pipeline declarado en el Hub es text-classification, y el modelo se presenta como "decision model" con capacidades de calibracion.

El aspecto tecnico mas destacable no es la arquitectura del modelo en si, sino el flujo de inferencia: el servidor JevAlt lee las probabilidades del siguiente token a traves de llama-cpp-python y aplica un fichero `calibration.json` para producir decisiones calibradas. El modelo recibe una entrada estructurada en JSON con el texto a clasificar, las preguntas y los criterios de cada opcion, y devuelve la opcion seleccionada junto con su distribucion de probabilidad. El autor recomienda reajustar la calibracion sobre datos propios antes de fijar umbrales en produccion. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto y toma de decisiones entre opciones etiquetadas en un unico paso (single pass).
- Enrutamiento (routing), etiquetado (tagging) y triaje (triage) de tickets y solicitudes en turco.
- Salida con probabilidades calibradas por opcion, adecuada para fijar umbrales y automatizar derivaciones.
- Modo de razonamiento opcional controlado por el campo `reasoning` de la peticion (valores como `off`).
- Mecanismo de absteccion (`abstain`) para declinar la decision cuando la confianza es insuficiente.
- Soporte de entrada estructurada en JSON con preguntas, tipo de respuesta (`choice`) y criterios por opcion.
- Capacidades multilingues limitadas a turco e ingles.
- Integracion con el ecosistema llama.cpp (Ollama, LM Studio, Docker Hub) y con el servidor JevAlt para la API de decisiones.
- No se documentan capacidades de generacion libre extensa, codigo, matematicas, vision, audio ni tool calling generico.

## Casos de uso

- Triaje de tickets de soporte en turco: el modelo recibe el texto del ticket y una lista de equipos (Facturacion, Soporte tecnico, Ventas, Cuenta) y devuelve la opcion mas probable con su probabilidad. El ejemplo de la model card muestra una factura por doble cobro clasificada como "Fatura" con score 0,9135.
- Enrutamiento de correos y solicitudes entrantes: con la salida calibrada se pueden fijar umbrales para derivar automaticamente a un departamento o escalar a revision humana cuando la probabilidad maxima no supera el umbral.
- Etiquetado de contenido a escala en corpus turcos: clasificacion por categorias predefinidas en pipelines batch ejecutados en CPU, aprovechando el bajo consumo de RAM (3,03 GB en Q4_K_M).
- Motor de decision en agentes locales: integrado en localdive (alternativa local y open source a OpenAI Skydive), el modelo elige la siguiente accion de una lista etiquetada en cada paso del bucle del agente.
- Moderacion y filtrado preliminar: clasificacion de mensajes en categorias de riesgo o tematicas antes de pasarlos a un modelo mayor, reduciendo coste computacional.
- Despliegue en dispositivos sin GPU: atencion al cliente o backoffice en entornos con CPU unicamente, usando Ollama (`ollama run mertkayacs/karar-4b`) o llama.cpp directamente.
- Clasificacion con absteccion en entornos regulados: cuando el modelo no alcanza confianza suficiente, el campo `abstain` permite derivar el caso a un humano en lugar de forzar una decision.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en precision completa (decisiones turcas retenidas) | 96,8% |
| Precision de Kev-4B (comparativa del autor) | 87,1% |
| Acuerdo de opcion seleccionada Q4_K_M vs full-precision | 96,7% (61 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q5_K_M vs full-precision | 100,0% (61 decisiones de validacion) |
| Acuerdo de opcion seleccionada Q8_0 vs full-precision | 100,0% (61 decisiones de validacion) |
| Brecha maxima de probabilidad Q4_K_M | 0,1430 |
| Brecha maxima de probabilidad Q5_K_M | 0,1154 |
| Brecha maxima de probabilidad Q8_0 | 0,0396 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a evaluaciones propias del autor sobre decisiones del pipeline de entrenamiento y a comprobaciones de cuantizacion, no a benchmarks academicos.

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M ocupa 2,71 GB en disco y 3,03 GB de pico de RAM con contexto de 4k; Q5_K_M ocupa 3,08 GB y 3,39 GB de pico; Q8_0 ocupa 4,48 GB y 4,77 GB de pico. Las mediciones se realizaron en una maquina de Hugging Face con 8 vCPU, 4 hilos, sin mmap y con repacking activado.
- GPU recomendadas: no disponible; el modelo esta disenado para ejecucion en CPU.
- Cabe en GPU consumer: si, cualquier GPU con al menos 4 GB de VRAM puede alojar la version Q4_K_M, aunque el caso de uso previsto es CPU.
- Opciones de despliegue: llama.cpp, Ollama (`mertkayacs/karar-4b`), LM Studio, Docker Hub (`mertkayacs/karar-4b`), ModelScope, Kaggle y el servidor JevAlt (`jevalt serve --model mertkayacs/Karar-4B-GGUF --file Karar-4B-Q4_K_M.gguf`).
- Latencia: 15,74 s por peticion con Q4_K_M, 28,17 s con Q5_K_M y 18,56 s con Q8_0, medidos en el entorno de 8 vCPU y 4 hilos citado. El throughput no esta disponible.
- Nota de despliegue: los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado; para la API de decisiones calibradas es necesario usar el servidor JevAlt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B-GGUF | ~4,2 B | 4k (medido) | Decision/clasificacion en turco, calibrado | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Deem-4B | no disponible | no disponible | Decision en ingles (familia JevAlt) | no disponible | referenciado en la model card |
| Wahler-4B | no disponible | no disponible | Decision en aleman (familia JevAlt) | no disponible | referenciado en la model card |
| Kev-4B | no disponible | no disponible | Decision; 87,1% de precision frente al 96,8% de Karar-4B | no disponible | referenciado en la model card |

No se dispone de datos de parametros, contexto ni licencia de las variantes comparadas mas alla de lo indicado. Como alternativas genericas de clasificacion en turco no se han encontrado referencias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para decisiones entre opciones etiquetadas, no para generacion libre de texto; usarlo como chatbot generico produce resultados fuera de su proposito.
- La calibracion debe reajustarse sobre datos propios antes de fijar umbrales de produccion; la calibracion por defecto puede no transferirse a dominios distintos.
- La model card advierte de problemas con instrucciones plantadas (prompt injection), texto largo irrelevante y aritmetica de fechas; la frase queda truncada en la informacion disponible, pero las tres categorias estan explicitamente senaladas como debilidades.
- Cobertura linguistica limitada a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- El contexto medido es de 4k tokens; textos mas largos pueden degradar la calidad de la decision.
- La evaluacion de cuantizacion se basa en solo 61 decisiones de validacion por cuantizacion, una muestra pequena; el propio autor senala que mas precision no garantiza mayor acuerdo en muestras tan reducidas.
- Riesgo de alucinacion no evaluado en la informacion disponible; al tratarse de un clasificador con opciones cerradas, el riesgo se manifiesta como seleccion incorrecta de opcion mas que como texto inventado.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan garantias ni evaluaciones independientes del rendimiento.
- Las latencias publicadas (15-28 s por peticion) corresponden a un entorno CPU de 8 vCPU y 4 hilos; no son representativas de despliegues con GPU.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Modelo en precision completa: https://huggingface.co/eschatialabs/Karar-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/karar-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Informe de exportacion: https://huggingface.co/eschatialabs/Karar-4B-GGUF/blob/main/export-report.json
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive (repositorio): https://github.com/EschatiaLabs/localdive
- localdive (sitio): https://localdive.mertkayacs.com
- Play Emberwick: https://emberwick.mertkayacs.com
