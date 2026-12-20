# eschatialabs/Deem-4B-GGUF

## Resumen

Deem-4B-GGUF es la version cuantizada en formato GGUF de Deem-4B, un modelo de lenguaje pequeno (4.205.751.296 parametros) disenado especificamente para tareas de clasificacion de texto y toma de decisiones ("decision model") en ingles. Lo desarrolla Eschatia Labs, un laboratorio de investigacion en IA open source independiente y sin animo de lucro, y la cuantizacion la firma Mert Kaya dentro del proyecto JevAlt, que agrupa modelos de decision para ingles (Deem-4B), turco (Karar-4B) y aleman (Wahler-4B).

El modelo resuelve un problema muy concreto: elegir una opcion entre una lista corta de acciones etiquetadas (enrutado de tickets, etiquetado, triaje) en una sola pasada y sobre CPU, sin necesidad de GPU. Frente a un LLM generativo generalista, Deem-4B expone probabilidades calibradas por opcion, lo que permite fijar umbrales de confianza y automatizar decisiones de forma determinista. Es relevante ahora porque encaja en el auge de la IA local y "on-device": con Q4_K_M ocupa 2,71 GB en disco y 3,04 GB de RAM pico a 4k de contexto, y se integra con llama.cpp, Ollama y LM Studio, ademas de servir como modelo de decision del agente local localdive.

La ficha se centra en la variante GGUF; el modelo base de precision completa es mertkayacs/Deem-4B, con el que se compara en los controles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de lenguaje tipo transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4k (contexto usado en las mediciones de RAM; no se especifica el maximo oficial) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (con imatrix) |
| Idiomas soportados | en, tr, de (el modelo Deem-4B esta orientado a ingles; Karar-4B y Wahler-4B cubren turco y aleman) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 10,3 GB |
| Tarea (pipeline) | text-classification |
| Modelo base | mertkayacs/Deem-4B |
| Dataset de entrenamiento | mertkayacs/jevalt-data |
| Fecha de creacion / actualizacion | 2026-10-01 / 2026-12-19 |
| Descargas en el Hub | 3.825 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer (numero de capas, dimensiones, atencion, etc.), ni el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es que el modelo se entrena sobre el dataset jevalt-data y que su proposito es la clasificacion y la seleccion de opciones, no la generacion libre de texto.

La innovacion tecnica destacable no esta en la arquitectura sino en el modo de uso: el servidor JevAlt lee las probabilidades del siguiente token a traves de llama-cpp-python y aplica un fichero `calibration.json` para devolver decisiones calibradas por opcion. El modelo se evalua con decisiones de validacion retenidas del pipeline de entrenamiento, y la precision del modelo en precision completa se compara con el modelo Kev-4B. Las cuantizaciones se validan midiendo la "concordancia de opcion seleccionada" frente al modelo de precision completa y la "brecha maxima de probabilidad", con 62 decisiones de validacion por cuantizacion.

## Capacidades

- Clasificacion de texto y seleccion de una opcion entre una lista corta de acciones etiquetadas (choice / decision).
- Enrutado y triaje de tickets de soporte, etiquetado y categorizacion.
- Salida con probabilidades calibradas por opcion (via servidor JevAlt), apta para umbrales de confianza.
- Modo de razonamiento opcional (`reasoning: on/off`) y opcion de abstencion (`abstain: true`).
- Inferencia en CPU con llama.cpp, Ollama y LM Studio.
- Integracion como modelo de decision en el agente local localdive (alternativa local a OpenAI Skydive).
- Multilingue limitado: ingles como idioma principal; turco y aleman cubiertos por modelos hermanos (Karar-4B y Wahler-4B).
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio ni tool calling generico.

## Casos de uso

- Enrutado de tickets de soporte: dado un mensaje de cliente y cuatro categorias (Billing, Technical support, Sales, Account), el modelo devuelve la etiqueta con su probabilidad (el ejemplo de la model card asigna 0,9477 a Billing). Es adecuado porque la salida calibrada permite fijar un umbral y escalar a un humano los casos dudosos.
- Triaje de correo y formularios: clasificacion en una sola pasada sobre CPU de mensajes entrantes en categorias predefinidas, con coste de inferencia minimo (3,04 GB de RAM pico en Q4_K_M a 4k de contexto).
- Etiquetado de datos a escala: asignacion de etiquetas a grandes volumenes de texto en ingles sin GPU, usando Q8_0 si se requiere maxima fidelidad (100% de concordancia de opcion seleccionada frente a precision completa en la muestra de 62 decisiones).
- Agente local con acciones discretas: como modelo de decision de localdive, el modelo recibe en cada paso una lista corta de acciones etiquetadas y elige la siguiente en una sola pasada, lo que simplifica el bucle del agente frente a un LLM generativo.
- Clasificacion on-device en portatiles y equipos sin GPU: con Q4_K_M (2,71 GB de archivo, 3,04 GB de RAM pico) cabe en un portatil modesto; el despliegue se hace con `ollama run mertkayacs/deem-4b` o via llama.cpp.
- Filtrado y priorizacion en pipelines de datos: separar documentos o consultas por categoria antes de pasarlos a un modelo mayor, reduciendo el coste total del pipeline.
- Automatizacion de decisiones con umbral de confianza: al disponer de probabilidades por opcion y de la opcion de abstencion, se pueden automatizar solo los casos con confianza alta y derivar el resto.

## Benchmarks y rendimiento

Los datos publicados son controles de cuantizacion y una comparacion en precision completa, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Precision Deem-4B (precision completa) | 94,7% |
| Precision Kev-4B (precision completa) | 84,7% |
| Concordancia Q4_K_M con precision completa | 95,2% |
| Concordancia Q5_K_M con precision completa | 100,0% |
| Concordancia Q8_0 con precision completa | 100,0% |
| Brecha maxima de probabilidad Q4_K_M / Q5_K_M / Q8_0 | 0,1463 / 0,1397 / 0,0236 |
| Segundos por peticion Q4_K_M / Q5_K_M / Q8_0 | 7,33 / 12,89 / 8,36 |
| RAM pico Q4_K_M / Q5_K_M / Q8_0 | 3,04 GB / 3,39 GB / 4,77 GB |

Las mediciones de RAM y velocidad se hicieron en un proceso nuevo sobre una maquina de Hugging Face de 8 vCPU, 4 hilos, contexto de 4k, sin mmap y con repacking activado. La concordancia de opcion seleccionada se mide sobre 62 decisiones de validacion por cuantizacion y es un control de cuantizacion, no una puntuacion de benchmark.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 3,04 GB de RAM pico con Q4_K_M a 4k de contexto; 3,39 GB con Q5_K_M; 4,77 GB con Q8_0.
- GPU recomendadas: no se requiere GPU; el modelo esta pensado para CPU. No se publican recomendaciones de GPU especificas.
- Cabe en GPU de consumo: si, cualquier GPU con al menos ~5 GB de memoria libre para Q8_0, o ~3,5 GB para Q4_K_M; no se documentan pruebas en modelos concretos como RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run mertkayacs/deem-4b`), LM Studio, Docker Hub (`mertkayacs/deem-4b`) y el servidor JevAlt (`jevalt serve --model mertkayacs/Deem-4B-GGUF --file Deem-4B-Q4_K_M.gguf`), que expone `http://127.0.0.1:8000/v1/systemone`.
- Latencia estimada: 7,33 s por peticion con Q4_K_M, 8,36 s con Q8_0 y 12,89 s con Q5_K_M, medidos en 8 vCPU con 4 hilos y contexto de 4k. No se publica throughput.
- Nota: los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado; para la API Jev y decisiones calibradas hay que usar el servidor JevAlt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B-GGUF (este) | 4,2B | 4k (usado en mediciones) | 94,7% precision en precision completa; 95,2% concordancia Q4_K_M | Apache-2.0 | HF, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| Deem-4B (precision completa) | 4,2B | no disponible | 94,7% precision | Apache-2.0 | HF |
| Kev-4B | no disponible | no disponible | 84,7% precision en precision completa | no disponible | no disponible |
| Karar-4B / Wahler-4B | no disponible | no disponible | no disponible | no disponible | modelo hermano para turco / aleman |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos hermanos ni de Kev-4B en la informacion proporcionada, por lo que no se puede hacer una comparativa mas alla de la precision reportada.

## Limitaciones y advertencias

- El modelo esta orientado a decisiones y clasificacion, no a generacion libre; los endpoints de chat de llama.cpp, Ollama y LM Studio devuelven texto generado, no decisiones calibradas.
- La calibracion debe reajustarse sobre datos propios antes de fijar umbrales (`calibration.json`).
- Casos de fallo documentados: instrucciones insertadas ("planted instructions"), texto largo irrelevante y aritmetica de fechas.
- La autorizacion debe mantenerse fuera del modelo; no se debe delegar la seguridad en el modelo.
- Riesgo de alucinacion en generacion libre: no se documenta una evaluacion especifica de alucinacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Idioma: el modelo Deem-4B esta orientado al ingles; para turco y aleman hay que usar Karar-4B y Wahler-4B respectivamente.
- La concordancia de cuantizacion se midio sobre una muestra pequena (62 decisiones) y mas precision no garantiza mayor concordancia en esa muestra.
- Licencia Apache-2.0: permite uso comercial, pero no se documenta ninguna restriccion adicional ni garantia.
- El proyecto lo mantiene un laboratorio independiente sin animo de lucro; no se documenta soporte empresarial.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Modelo base en precision completa: https://huggingface.co/eschatialabs/Deem-4B
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- localdive (agente local): https://github.com/EschatiaLabs/localdive
- Web de localdive: https://localdive.info
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/deem-4b/
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B-GGUF
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- Play Emberwick: https://emberwick.mertkayacs.com
- Informe de exportacion: https://huggingface.co/eschatialabs/Deem-4B-GGUF/blob/main/export-report.json
- Contacto de patrocinio: founders@eschatialabs.com
