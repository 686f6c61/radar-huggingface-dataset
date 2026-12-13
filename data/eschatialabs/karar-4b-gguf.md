# eschatialabs/Karar-4B-GGUF

## Resumen

Karar-4B-GGUF es la distribucion cuantizada en formato GGUF de Karar-4B, un modelo de lenguaje pequeno de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por Eschatia Labs, un laboratorio de investigacion open source independiente y sin animo de lucro. El modelo esta especializado en clasificacion de texto y toma de decisiones sobre entradas en turco, y se distribuye bajo licencia Apache-2.0. Su proposito no es la generacion libre de texto, sino la seleccion calibrada de una opcion entre un conjunto de alternativas definidas por el usuario, un patron que el autor denomina "decision model".

La relevancia de esta publicacion radica en su enfoque en la inferencia local sobre CPU: el archivo Q4_K_M ocupa 2,71 GB y alcanza un pico de RAM de 3,03 GB con contexto de 4k, lo que permite ejecutarlo en maquinas sin GPU dedicada. El modelo base completo reporta un 96,8% de exactitud en decisiones turcas retenidas del pipeline de entrenamiento, frente al 87,1% de Kev-4B, un competidor de la misma familia. La version cuantizada Q5_K_M y Q8_0 mantiene un 100% de coincidencia con la opcion seleccionada por el modelo de precision completa en la muestra de validacion de 61 decisiones.

El proyecto se integra en el ecosistema JevAlt, que incluye un servidor propio (`jevalt serve`) capaz de leer las probabilidades del siguiente token a traves de llama-cpp-python y aplicar un archivo de calibracion (`calibration.json`). Los endpoints de chat convencionales de llama.cpp, Ollama y LM Studio devuelven texto generado, mientras que la API Jev proporciona decisiones calibradas. Todo el codigo y los pesos son abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 4k en las mediciones publicadas (maximo no disponible) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un transformer de aproximadamente 4,2 mil millones de parametros. El modelo se entreno sobre el dataset `mertkayacs/jevalt-data` y esta disenado para el paradigma de "decision": dada una entrada (por ejemplo, un ticket de soporte) y un conjunto de preguntas con opciones y criterios, el modelo produce una distribucion de probabilidad sobre las opciones. El servidor JevAlt lee las probabilidades del siguiente token mediante llama-cpp-python y aplica una calibracion externa almacenada en `calibration.json`, lo que separa la capacidad del modelo de la calibracion de umbrales, que debe reajustarse con datos propios.

El pipeline de cuantizacion emplea imatrix y genera tres builds verificados contra el modelo de precision completa sobre 61 decisiones de validacion por cuantizacion. Los archivos se cargan sin mmap y con repacking activado. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es el enfoque de calibracion post-hoc sobre probabilidades de token y la separacion entre generacion de texto (endpoints estandar) y decision calibrada (API Jev).

## Capacidades

- Clasificacion de texto y enrutamiento de decisiones en turco: selecciona una opcion entre alternativas definidas por el usuario con puntuaciones de probabilidad.
- Salida calibrada mediante la API Jev del servidor JevAlt, con aplicacion de `calibration.json`.
- Generacion de texto basica a traves de endpoints de chat estandar de llama.cpp, Ollama y LM Studio.
- Soporte de razonamiento opcional: el widget de ejemplo incluye un campo `reasoning` con valor `off`, lo que sugiere un modo de razonamiento conmutable (detalles no disponibles).
- Soporte de abstenccion: el widget incluye un campo `abstain` booleano, lo que indica la posibilidad de que el modelo decline decidir.
- Capacidades multilingues limitadas a turco e ingles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de categorias (Fatura, Teknik destek, Satis, Hesap) y devuelve la opcion mas probable con su puntuacion, como muestra el ejemplo del widget con 0,9135 de confianza para Fatura. Es adecuado porque la decision se ejecuta en CPU con 3,03 GB de RAM.
- Triaje de correo entrante en entornos con requisitos de privacidad: al ejecutarse en local y sin llamadas a la nube, permite clasificar mensajes en maquinas de oficina sin GPU dedicada.
- Etiquetado y clasificacion por lotes en turco: con Q8_0 y su 100% de coincidencia con el modelo completo, puede emplearse en pipelines de anotacion donde la fidelidad respecto al modelo original es critica.
- Moderacion y categorizacion de contenido: la posibilidad de abstenerse (`abstain`) permite derivar casos ambiguos a revision humana en lugar de forzar una etiqueta.
- Clasificacion de intenciones en asistentes conversacionales turcos: el modelo puede decidir la intencion del usuario entre un conjunto cerrado de acciones antes de invocar logica de negocio externa.
- Prototipado rapido de sistemas de decision: el servidor JevAlt expone una API compatible con OpenAI en `http://127.0.0.1:8000/v1/systemone`, lo que facilita integrar el modelo en aplicaciones existentes durante la fase de desarrollo.
- Investigacion sobre calibracion de modelos pequenos: el proyecto publica `export-report.json` con brechas de probabilidad, velocidad y RAM, util para estudiar el efecto de la cuantizacion en la calibracion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud de Karar-4B (precision completa) | 96,8% |
| Exactitud de Kev-4B (precision completa) | 87,1% |
| Coincidencia Q4_K_M con opcion seleccionada (61 decisiones) | 96,7% |
| Coincidencia Q5_K_M con opcion seleccionada (61 decisiones) | 100,0% |
| Coincidencia Q8_0 con opcion seleccionada (61 decisiones) | 100,0% |
| Brecha maxima de probabilidad Q4_K_M | 0,1430 |
| Brecha maxima de probabilidad Q5_K_M | 0,1154 |
| Brecha maxima de probabilidad Q8_0 | 0,0396 |
| Segundos por peticion Q4_K_M | 15,74 |
| Segundos por peticion Q5_K_M | 28,17 |
| Segundos por peticion Q8_0 | 18,56 |
| Pico de RAM Q4_K_M (4k contexto) | 3,03 GB |
| Pico de RAM Q5_K_M (4k contexto) | 3,39 GB |
| Pico de RAM Q8_0 (4k contexto) | 4,77 GB |

Las cifras de coincidencia se midieron sobre 61 decisiones de validacion por cuantizacion y constituyen una comprobacion de cuantizacion, no una puntuacion de benchmark. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: 3,03 GB de pico con Q4_K_M a 4k de contexto; 3,39 GB con Q5_K_M; 4,77 GB con Q8_0.
- El modelo esta disenado para ejecucion en CPU; no requiere GPU dedicada.
- GPU recomendadas: no disponibles en la informacion proporcionada, ya que las mediciones se realizaron en una maquina de 8 vCPU de Hugging Face con 4 hilos.
- Cabe en cualquier equipo consumer con al menos 4 GB de RAM libre para Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub (`mertkayacs/karar-4b`), ModelScope y Kaggle, ademas del servidor JevAlt (`jevalt serve`).
- Latencia medida: 15,74 s por peticion con Q4_K_M, 28,17 s con Q5_K_M y 18,56 s con Q8_0, en las condiciones indicadas (8 vCPU, 4 hilos, sin mmap, repacking activado). El throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (decisiones turcas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B (precision completa) | 4,2 B | 4k medido | 96,8% | Apache-2.0 | Hugging Face |
| Karar-4B-GGUF Q4_K_M | 4,2 B | 4k medido | 96,7% de coincidencia | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub |
| Kev-4B | 4 B (aproximado) | no disponible | 87,1% | no disponible | no disponible |

La informacion proporcionada solo permite comparar con Kev-4B, de la misma familia JevAlt. No se dispone de datos de otros modelos comparables de clasificacion en turco.

## Limitaciones y advertencias

- Las instrucciones plantadas (prompt injection), el texto largo irrelevante y la aritmetica de fechas siguen siendo casos de fallo documentados por el autor.
- La calibracion debe reajustarse con datos propios antes de fijar umbrales de decision; la calibracion publicada puede no transferirse a otros dominios.
- La autorizacion y las decisiones criticas deben mantenerse fuera del modelo.
- La muestra de validacion de cuantizacion es muy pequena (61 decisiones), por lo que las cifras de coincidencia tienen alta incertidumbre; el propio autor advierte que mas precision no garantiza mayor coincidencia en esa muestra.
- El soporte linguistico se limita a turco e ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- El modelo es de 4,2 B parametros y esta especializado en clasificacion; no debe esperarse de el un rendimiento de generacion de texto comparable a modelos de proposito general.
- Riesgo de alucinacion en generacion libre: los endpoints de chat estandar devuelven texto generado sin la calibracion de la API Jev.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Karar-4B-GGUF
- Modelo de precision completa: https://huggingface.co/eschatialabs/Karar-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/karar-4b/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Eschatia Labs: https://eschatialabs.com
- Autor: https://mertkayacs.com
- Informe de exportacion: https://huggingface.co/eschatialabs/Karar-4B-GGUF/blob/main/export-report.json
