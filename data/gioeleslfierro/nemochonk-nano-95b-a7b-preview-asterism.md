# gioeleslfierro/nemochonk-nano-95b-a7b-preview-asterism

## Resumen

NemoChonk Nano 95B A7B Preview para Asterism es una conversion de terceros, solo texto, del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview` publicada por el usuario `gioeleslfierro`. El artefacto redistribuido es un unico fichero GGUF cuantizado de 56.091.547.712 bytes (56,1 GB) destinado al runtime nativo Asterism, que mapea los expertos desde el GGUF mediante el worker `nemochonk-nano-95b-a7b-preview`.

El modelo base es un transformer de mezcla de expertos (MoE) con 98.492.739.727 parametros totales segun los metadatos del Hub, y la nomenclatura "A7B" indica aproximadamente 7.000 millones de parametros activos por token. No se incluye codificador de vision: el autor recorta el modelo a texto. La relevancia de esta publicacion es de disponibilidad: permite ejecutar un MoE de casi 100.000 millones de parametros en CPU Linux x86-64 con unos 64 GiB de RAM y 60 GB de disco libre, sin GPU.

La ficha se limita a lo verificable en los metadatos y la model card. No hay informacion sobre longitud de contexto, composicion de datos, evaluacion ni idiomas; esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE); el autor menciona ademas router, proyecciones latentes, controles recurrentes e indexer Q/K |
| Parametros totales | 98.492.739.727 (98,5 B, metadatos del Hub) |
| Parametros activos | ~7 B segun la nomenclatura "A7B" (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 con escalas en los pesos de expertos enrutados; routers en F32; embeddings, proyecciones latentes, controles recurrentes e indexer Q/K en F16; proyecciones densas y de salida en Q8_0 |
| Idiomas soportados | no disponible (el modelo es solo texto) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other", fichero LICENSE.md) |
| Formato de pesos | GGUF (fichero unico `nemochonk-nano-95b-a7b-preview-mxfp4-q8.gguf`, 56.091.547.712 bytes; repo total 56,1 GB) |

## Arquitectura y entrenamiento

La model card describe una conversion de terceros para Asterism de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La conversion cambia el almacenamiento de pesos y la cuantizacion, e incluye la capa de prediccion multi-token presente en el modelo base. No se incluye codificador de vision.

El reparto de precision es heterogeneo por componente: los expertos enrutados conservan pesos y escalas MXFP4; los routers usan F32; embeddings, proyecciones latentes, controles recurrentes e indexer Q/K usan F16; las proyecciones densas y de salida usan Q8_0. El worker nativo de Asterism (`asterism-nano`) se encarga de mapear los expertos desde el GGUF. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF o DPO, ni sobre innovaciones tecnicas del modelo base mas alla de la mencion de prediccion multi-token y de componentes latentes/recurrentes.

## Capacidades

- Generacion de texto en modo conversacional (`conversational` en los tags del Hub, pipeline `text-generation`).
- Ajuste de esfuerzo de razonamiento mediante el flag `--effort low` y, presumiblemente, otros niveles exponidos por el CLI `asterism run` (solo `low` se documenta en la model card).
- Prediccion multi-token incluida en la conversion, lo que afecta el pipeline de decodificacion nativo.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Vision: no incluida (modelo solo texto).
- Audio: no disponible.

## Casos de uso

- Inferencia en servidores sin GPU: el modelo esta pensado para ejecutarse en CPU Linux x86-64 con ~64 GiB de RAM y 60 GB de disco, lo que lo hace adecuado para maquinas con gran memoria y sin acelerador, usando el worker nativo de Asterism.
- Despliegue en entornos air-gapped: el formato es un unico GGUF verificable con SHA256SUMS, descargable con `hf download` y copiable a redes aisladas sin dependencias de CDN de pesos.
- Experimentacion con MoE de gran tamano a bajo coste de acelerador: permite estudiar el comportamiento de un MoE de 98,5 B totales / ~7 B activos en hardware commodity, con la contrapartida de latencias CPU.
- Prototipado de asistentes conversacionales en local: el pipeline es text-generation y los tags incluyen `conversational`; el modo `--effort low` acota el coste de razonamiento en pruebas interactivas.
- Base para re-cuantizaciones y conversiones de formato: al estar los componentes con precision conocida por tipo, resulta un punto de partida para derivar otros GGUF o convertir a otros formatos en proyectos de investigacion.
- Documentacion y analisis de repositorios de texto en local: util cuando el requisito es no enviar datos a servicios externos, con el aviso de licencia que se detalla mas abajo.
- Evaluacion comparativa de runtimes: el repositorio permite medir el rendimiento de Asterism frente a otros runtimes de GGUF en un modelo de ~56 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: aproximadamente 64 GiB (indicacion de la model card para el worker nativo de Asterism).
- Disco: 60 GB libres; el GGUF ocupa 56.091.547.712 bytes.
- CPU: plataforma Linux x86-64; el worker es nativo de CPU, no se menciona soporte GPU en la model card.
- GPU recomendadas: no aplica segun la model card; no se documenta ruta GPU.
- Ejecucion en GPU de consumo: no soportada/documentada en esta conversion.
- Opciones de despliegue: Asterism con el worker `nemochonk-nano-95b-a7b-preview` (binario `asterism-inferenz` en el catalogo actualizado). Valores de vLLM, llama.cpp, Ollama o TGI: no disponibles para este artefacto: es un GGUF especifico de Asterism y la model card no garantiza compatibilidad con otros runtimes.
- Latencia y throughput: no disponibles; no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gioeleslfierro/nemochonk-nano-95b-a7b-preview-asterism (este) | 98,5 B totales / ~7 B activos | no disponible | sin benchmarks publicados | Mistral 5 Ecosystem Open-Weight License | GGUF para Asterism, 56,1 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (modelo base) | 98,5 B totales / ~7 B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Pesos originales en el Hub; incluye codificador de vision |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restringida: la licencia Mistral 5 Ecosystem Open-Weight incluye condiciones comerciales que hay que leer en LICENSE.md antes de cualquier uso en produccion; al redistribuir hay que mantener la licencia original junto al modelo. La atribucion requerida indica "2026 - Mistral".
- Recorte de capacidades: es una conversion solo texto; cualquier uso que requiera vision fallara porque no se incluye codificador de vision.
- Compatibilidad de runtime: el GGUF se describe como especifico para Asterism con un worker nativo; no se acredita que sea cargable en llama.cpp, Ollama, vLLM u otros.
- Requisitos altos de memoria: ~64 GiB de RAM y 60 GB de disco, muy por encima de una estacion de trabajo habitual.
- Rendimiento no verificado: no hay benchmarks, mediciones de latencia ni evaluaciones de calidad en la informacion disponible.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor; no hay informacion sobre filtrado de datos.
- Contexto e idiomas: sin datos publicados de longitud de contexto maxima ni de idiomas soportados; conviene asumir comportamiento desconocido.
- Procedencia: es una conversion no oficial de terceros, con 0 descargas y 0 likes en el momento de la consulta y creada el 2026-12-31, por lo que no existe validacion comunitaria; verificar la integridad con SHA256SUMS.
- Modelo en estado "Preview": el propio nombre indica que no es una version final.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gioeleslfierro/nemochonk-nano-95b-a7b-preview-asterism
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (revision enlazada: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/001e8a39c5a0559a4da5683056bcc5547f0a2a18)
- Proyecto Asterism: https://github.com/gslf/asterism
- Licencia: https://huggingface.co/gioeleslfierro/nemochonk-nano-95b-a7b-preview-asterism/blob/main/LICENSE.md
- Sumas de verificacion: https://huggingface.co/gioeleslfierro/nemochonk-nano-95b-a7b-preview-asterism/blob/main/SHA256SUMS
- Paper, blog y demo: no disponibles en la informacion proporcionada.
