# mertkayacs/Karar-4B-GGUF

## Resumen

Karar-4B-GGUF es la version cuantizada en formato GGUF de Karar-4B, un modelo de lenguaje pequeno (4.205.751.296 parametros) desarrollado por Eschatia Labs, un laboratorio de investigacion en IA de codigo abierto sin animo de lucro, y publicado en Hugging Face por el usuario mertkayacs. El modelo esta disenado especificamente para tareas de clasificacion de texto y toma de decisiones en turco, con soporte secundario de ingles, y esta optimizado para ejecucion local en CPU mediante llama.cpp.

A diferencia de un LLM conversacional generico, Karar-4B funciona como un "modelo de decision": recibe un texto y un conjunto de opciones etiquetadas con criterios, y selecciona la opcion mas adecuada en una sola pasada, devolviendo probabilidades calibradas. Esta pensado para integrarse en sistemas de enrutamiento, etiquetado y triaje (por ejemplo, asignar tickets de soporte a un equipo), y forma parte del ecosistema JevAlt, que incluye modelos equivalentes para ingles (Deem-4B) y aleman (Wahler-4B). Su relevancia actual radica en que ofrece una alternativa ligera y de codigo abierto (licencia Apache-2.0) que puede ejecutarse en hardware de consumo sin GPU, con un pico de RAM de 3,03 GB en la cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Karar-4B; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las pruebas de cuantizacion se realizaron con contexto de 4k) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Karar-4B (no se especifica si es un transformer denso, MoE u otra variante). Los metadatos del Hub indican que los pesos completos tienen 4.205.751.296 parametros y que la version GGUF se cuantizo a partir de mertkayacs/Karar-4B, con relacion `quantized` respecto al modelo base. El pipeline declarado es `text-classification` y la libreria es `gguf`, lo que confirma que el modelo esta empaquetado para inferencia con llama.cpp.

El entrenamiento se asocia al dataset mertkayacs/jevalt-data (tambien referenciado como eschatiaLabs/jevalt-data) y el proyecto JevAlt incluye un conjunto de evaluacion (eschatiaLabs/jevalt-bench). La model card no proporciona el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO. Como innovacion tecnica destacable, el ecosistema JevAlt incorpora un servidor que lee las probabilidades de decision del siguiente token a traves de llama-cpp-python y aplica un fichero `calibration.json` para producir decisiones calibradas; las cuantizaciones se generaron con imatrix y se validaron midiendo la concordancia de opcion seleccionada frente al modelo en precision completa.

## Capacidades

- Clasificacion de texto y toma de decisiones entre opciones etiquetadas con criterios (por ejemplo, asignar un ticket a un equipo).
- Enrutamiento y triaje en turco, con soporte secundario de ingles.
- Generacion de texto conversacional basica (los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado).
- Salida de probabilidades calibradas por opcion cuando se usa el servidor JevAlt.
- Modo de razonamiento desactivable (`reasoning: off` en los ejemplos de la model card) y opcion de abstencion (`abstain`).
- Integracion con el ecosistema localdive como modelo de decision para seleccionar acciones etiquetadas en un solo paso.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una lista de equipos con criterios (Facturacion, Soporte tecnico, Ventas, Cuenta) y devuelve la opcion mas probable con su puntuacion; el ejemplo de la model card muestra una asignacion a "Fatura" con 0,913536 de confianza. Es adecuado porque el modelo esta entrenado especificamente para decisiones de este tipo en turco.
- Triaje de correo o formularios de contacto: clasificar mensajes entrantes por categoria antes de que los procese un humano o un sistema downstream, ejecutandose en CPU sin GPU.
- Etiquetado de datos a escala: usar el modelo para asignar etiquetas a grandes volumenes de texto turco en pipelines de anotacion, aprovechando su bajo consumo de RAM (3,03 GB en Q4_K_M).
- Automatizacion de decisiones en agentes locales: integrar Karar-4B como el "modelo de decision" de localdive, donde en cada paso elige la siguiente accion de una lista corta etiquetada en una sola pasada.
- Clasificacion en dispositivos sin GPU: despliegue en portatiles, servidores modestos o entornos edge mediante Ollama (`ollama run mertkayacs/karar-4b`) o llama.cpp, donde un modelo de 4B cuantizado a Q4_K_M cabe en unos 3 GB de RAM.
- Filtrado y moderacion de contenido en turco: categorizar textos en clases predefinidas (por ejemplo, tipos de incidencia o niveles de prioridad) con umbrales ajustados tras recalibrar con datos propios.
- Sistemas de soporte multilingue turco-ingles: usar el modelo para decidir la accion o el departamento cuando el texto puede estar en cualquiera de los dos idiomas soportados.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision de Karar-4B en precision completa | 96,8% | Sobre decisiones turcas held-out del pipeline de entrenamiento |
| Precision de Kev-4B (modelo comparable del proyecto) | 87,1% | Misma evaluacion, precision completa |
| Concordancia de opcion seleccionada Q4_K_M vs precision completa | 96,7% | 61 decisiones de validacion; brecha maxima de probabilidad 0,1430 |
| Concordancia de opcion seleccionada Q5_K_M vs precision completa | 100,0% | 61 decisiones de validacion; brecha maxima 0,1154 |
| Concordancia de opcion seleccionada Q8_0 vs precision completa | 100,0% | 61 decisiones de validacion; brecha maxima 0,0396 |

La model card advierte que la concordancia de opcion seleccionada es una comprobacion de cuantizacion, no una puntuacion de benchmark, y que mas precision no garantiza mayor concordancia en una muestra tan pequena. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M 2,71 GB de fichero y 3,03 GB de pico de RAM con contexto de 4k; Q5_K_M 3,08 GB de fichero y 3,39 GB de pico; Q8_0 4,48 GB de fichero y 4,77 GB de pico.
- Las mediciones de RAM se realizaron en una maquina de Hugging Face con 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU, por lo que no se especifican GPU.
- Cabe en GPU de consumo: no se indica, pero por tamano (2,71-4,48 GB) cabria en GPUs con 6-8 GB de VRAM; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/karar-4b`), LM Studio, Docker Hub (imagen `mertkayacs/karar-4b`), ModelScope, Kaggle y el servidor JevAlt (`jevalt serve --model mertkayacs/Karar-4B-GGUF --file Karar-4B-Q4_K_M.gguf`).
- Latencia y throughput: segundos por peticion medidos en el entorno de 8 vCPU: 15,74 s (Q4_K_M), 28,17 s (Q5_K_M) y 18,56 s (Q8_0).
- Para la API Jev y decisiones calibradas es necesario usar el servidor JevAlt; los endpoints de chat de llama.cpp, Ollama y LM Studio solo devuelven texto generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Karar-4B-GGUF (este modelo) | 4,2B | no disponible (pruebas a 4k) | 96,8% en decisiones turcas (precision completa); 96,7% concordancia Q4_K_M | Apache-2.0 | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Deem-4B | no disponible (familia 4B) | no disponible | no disponible | no disponible | mencionado en la model card como equivalente para ingles |
| Wahler-4B | no disponible (familia 4B) | no disponible | no disponible | no disponible | mencionado en la model card como equivalente para aleman |
| Kev-4B | no disponible | no disponible | 87,1% en decisiones turcas (precision completa) | no disponible | mencionado en la model card como comparacion |

Los modelos Deem-4B, Wahler-4B y Kev-4B pertenecen al mismo proyecto JevAlt y son las alternativas mas directas por tarea e idioma. No se dispone de datos detallados de parametros, contexto ni licencia de estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado a turco; el soporte de ingles es secundario y no se documenta su calidad.
- La model card advierte de que las instrucciones plantadas (prompt injection), el texto largo irrelevante y la aritmetica de fechas son puntos debiles (la frase queda cortada en la informacion disponible, pero se mencionan explicitamente como limites).
- Es necesario recalibrar el modelo con datos propios antes de fijar umbrales de decision; la calibracion por defecto puede no ajustarse a dominios distintos.
- La concordancia de cuantizacion se midio sobre solo 61 decisiones de validacion, una muestra pequena que limita la fiabilidad de las cifras.
- La precision del 96,8% corresponde al modelo en precision completa; en GGUF la concordancia con esa referencia es del 96,7% (Q4_K_M) y del 100% (Q5_K_M y Q8_0) en la muestra evaluada.
- Para obtener decisiones calibradas y la API Jev hay que usar el servidor JevAlt; los endpoints de chat estandar devuelven texto generado, no decisiones calibradas.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia; la licencia Apache-2.0 permite uso comercial.
- No hay informacion sobre la longitud de contexto maxima soportada ni sobre el rendimiento en tareas generativas generales.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mertkayacs/Karar-4B-GGUF
- Modelo base en precision completa: https://huggingface.co/eschatialabs/Karar-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/karar-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/karar-4b
- LM Studio: https://lmstudio.ai/mertkayaai/karar-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/karar-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Karar-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive (repositorio): https://github.com/EschatiaLabs/localdive
- localdive (sitio): https://localdive.mertkayacs.com
- Emberwick (demo): https://emberwick.mertkayacs.com
- Informe de exportacion: https://huggingface.co/eschatialabs/Karar-4B-GGUF/blob/main/export-report.json
