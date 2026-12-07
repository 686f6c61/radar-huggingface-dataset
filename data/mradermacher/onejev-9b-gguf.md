# mradermacher/OneJev-9B-GGUF

## Resumen

OneJev-9B-GGUF es la distribucion en formato GGUF del modelo OmniJev/OneJev-9B, publicada por el cuantizador mradermacher. Se trata de un modelo de 8.953.803.264 parametros (aproximadamente 9B) orientado a la toma de decisiones calibrada, la interaccion con interfaces graficas (GUI agents) y el procesamiento multimodal con soporte de video. La model card lo etiqueta con terminos como "system-one", "decision-model", "calibration", "multimodal", "gui-agent", "video" y "flide", lo que sugiere un enfoque en razonamiento rapido e intuitivo (en contraposicion al razonamiento deliberativo de tipo system-two) aplicado a entornos visuales interactivos.

La relevancia de esta publicacion reside en que mradermacher ofrece hasta trece variantes de cuantizacion estatica (desde Q2_K de 3,9 GB hasta f16 de 18,0 GB), mas dos ficheros mmproj para el codificador multimodal, lo que permite desplegar un modelo multimodal de 9B en hardware de consumo. El repositorio ocupa 83,0 GB en total y acumula 2.567 descargas, con licencia Apache 2.0, lo que facilita su uso comercial.

No obstante, la informacion publicada es limitada: la model card del GGUF es fundamentalmente una ficha de cuantizacion y no detalla arquitectura interna, datos de entrenamiento ni resultados de benchmarks. La mayor parte de los datos tecnicos de esta ficha proceden de los metadatos disponibles y de la estructura de ficheros del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal con codificador visual y soporte de video, segun etiquetas de la model card) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base original en transformers/safetensors |

## Arquitectura y entrenamiento

La model card del repositorio GGUF no describe la arquitectura interna del modelo base. Las etiquetas indican que se trata de un modelo multimodal con capacidad de procesamiento de video y orientado a agentes de interfaz grafica, lo que implica la presencia de un codificador visual (empaquetado en los ficheros mmproj separados) acoplado a un modelo de lenguaje de aproximadamente 9B parametros. El termino "flide" aparece como etiqueta sin explicacion adicional en la informacion disponible.

Respecto al entrenamiento, solo se conoce el dataset referenciado: OmniJev/OneJev-Data. No se especifican el numero de tokens, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o calibracion supervisada, aunque las etiquetas "calibration" y "decision-model" sugieren un entrenamiento orientado a producir distribuciones de probabilidad bien calibradas en tareas de decision. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational" y pipeline de transformers).
- Procesamiento multimodal de imagenes mediante el codificador mmproj incluido en el repositorio.
- Comprension de video, segun la etiqueta "video" de la model card.
- Interaccion con interfaces graficas como agente (GUI agent): interpretacion de capturas de pantalla y toma de decisiones sobre acciones.
- Modelo de decision con calibracion: orientado a emitir juicios o elecciones con probabilidades calibradas.
- Enfoque "system-one": razonamiento rapido e intuitivo, presumiblemente sin cadenas de pensamiento largas.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso deliberativo.
- Capacidades multilingues limitadas al ingles segun el campo language de la model card.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede actuar como GUI agent interpretando capturas de pantalla y decidiendo la siguiente accion (clic, escritura, navegacion), lo que encaja con las etiquetas "gui-agent" y "multimodal" del repositorio.
- Analisis de video para monitorizacion: al soportar entrada de video, puede emplearse en la revision de grabaciones para detectar eventos o resumir contenido visual, desplegado en local con cuantizaciones Q4 o Q5.
- Sistemas de decision con umbrales calibrados: la orientacion a "calibration" permite usar sus probabilidades de salida en pipelines de clasificacion o enrutamiento donde la confianza del modelo debe ser fiable.
- Asistentes conversacionales en ingles desplegados en local: con la variante Q4_K_M (5,7 GB) cabe en GPUs de consumo y permite conversaciones multi-turno sin depender de la nube.
- Prototipado de agentes visuales en investigacion: la disponibilidad de cuantizaciones desde 3,9 GB facilita experimentar con agentes multimodales en estaciones de trabajo modestas antes de escalar a la version f16.
- Evaluacion de modelos system-one frente a system-two: util como base para estudios comparativos sobre razonamiento rapido versus deliberativo en tareas de decision, dado el etiquetado explicito del modelo.
- Despliegue en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutable con llama.cpp, permite procesar imagenes y video de caracter sensible sin salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto y codificador visual):
  - Q2_K: aproximadamente 4-5 GB.
  - Q4_K_S / Q4_K_M: aproximadamente 6-7 GB.
  - Q5_K_M: aproximadamente 7-8 GB.
  - Q6_K: aproximadamente 8-9 GB.
  - Q8_0: aproximadamente 10-11 GB.
  - f16: aproximadamente 18-20 GB.
  - Sumar entre 0,7 y 1,0 GB adicionales para el fichero mmproj si se usa la entrada visual.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para cuantizaciones Q4-Q6; RTX 4090 24 GB para Q8_0 o f16 con contexto amplio; A100 o H100 para despliegues concurrentes de alta capacidad.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 6-8 GB y Q4_K_M de forma holgada en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp y sus frontends (Ollama, LM Studio, llama-cpp-python) son la via natural para GGUF; la libreria declarada es transformers, por lo que el modelo base puede servirse con vLLM o TGI en formato safetensors si se dispone de mas VRAM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion suficiente sobre sus caracteristicas internas para establecer una comparativa rigurosa con alternativas. Como referencia estructural, se indica lo siguiente:

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| OneJev-9B (este) | aproximadamente 9B | no disponible | si (imagen y video) | Apache 2.0 | GGUF, safetensors |
| Alternativas de 7-9B multimodales | 7-9B | no disponible | variable | variable | variable |

No disponible para una comparacion cuantitativa con modelos concretos.

## Limitaciones y advertencias

- La model card del GGUF no documenta sesgos conocidos; al estar entrenado presumiblemente con datos en ingles, es probable un sesgo cultural y linguistico hacia ese idioma.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones publicadas de fidelidad ni de tasas de error.
- Soporte limitado al ingles segun el campo language; no se garantiza un comportamiento correcto en castellano.
- No se especifica la longitud de contexto, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base OmniJev/OneJev-9B debe verificarse por si impusiera terminos adicionales.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la fidelidad; para produccion se recomienda Q4_K_M o superior.
- Las cuantizaciones ponderadas con imatrix no estan disponibles segun el autor, por lo que las variantes IQ pueden no ofrecer la mejora habitual frente a las K-quants de tamano similar.
- El uso como GUI agent conlleva riesgos operativos: acciones erroneas sobre el sistema pueden tener consecuencias reales, por lo que requiere supervision y limites de seguridad.
- No hay informacion sobre el pipeline declarado ni sobre el rendimiento real en tareas de video, lo que dificulta estimar su viabilidad en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/OneJev-9B-GGUF
- Modelo base: https://huggingface.co/OmniJev/OneJev-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#OneJev-9B-GGUF
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del cuantizador: https://www.nethype.de/
