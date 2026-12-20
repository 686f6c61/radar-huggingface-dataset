# 1of2/NemoChonk-Nano-95B-A7B-Uncensored-slip

## Resumen

NemoChonk Nano 95B A7B Uncensored (Slipstream `.slip` v2) es un paquete de distribucion del modelo multimodal NemoChonk Nano 95B A7B Uncensored, publicado por el usuario 1of2 y construido sobre la modificacion de OpenUncensored del modelo NemoChonk Nano de Mistral. El paquete integra el modelo de lenguaje, el codificador de vision, el tokenizador, los pesos de prediccion multi-token y el drafter DFlash2 de TensorFold, todo empaquetado en un formato propietario `.slip` (v2) disenado para ejecucion en Apple Silicon mediante Metal.

Se trata de una arquitectura Mixture of Experts (MoE) con 95B parametros totales y 7B parametros activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 7B manteniendo la capacidad de representacion de un modelo de 95B. La modificacion de OpenUncensored altera el comportamiento de rechazo (refusal) del modelo original, lo que lo hace relevante para aplicaciones donde se requiere baja tasa de negativas, pero exige evaluacion cuidadosa antes de desplegar en produccion.

El paquete ocupa 62.6 GB en el repositorio y se distribuye con cuantizacion `mxfp4-mxfp8`, con un requisito recomendado de al menos 96 GiB de RAM. Su licencia es la Mistral 5 Ecosystem Open-Weight License, con condiciones comerciales especificas en la seccion 2 y excepciones en la seccion 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal (lenguaje + vision) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `mxfp4-mxfp8` (expertos MXFP4, proyecciones MXFP8) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | `.slip` v2 (Slipstream), con manifiesto JSON y SHA-256 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 95B parametros totales y 7B activos, combinando un modelo de lenguaje con un codificador de vision para tareas de imagen-texto-a-texto. El paquete incluye ademas pesos de prediccion multi-token (multi-token prediction) y un drafter DFlash2 de TensorFold, lo que sugiere soporte para decodificacion especulativa o generacion acelerada de multiples tokens por paso. La cuantizacion `mxfp4-mxfp8` empaqueta los pesos de expertos en MXFP4 y las proyecciones en MXFP8 conservando sus escalas de bloque originales, mientras que otras tensiones mantienen mayor precision segun lo requiera el runtime.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La modificacion de OpenUncensored cambia el comportamiento de rechazo respecto al modelo base de Mistral, pero no se detalla la metodologia de ese ajuste. El formato `.slip` v2 esta orientado a ejecucion en Apple Silicon con Metal, lo que condiciona el despliegue a builds de Slipstream compatibles con esta familia de modelos.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 95B con 7B activos.
- Procesamiento multimodal imagen-texto-a-texto (pipeline `image-text-to-text`), con codificador de vision incluido.
- Prediccion multi-token y decodificacion acelerada mediante el drafter DFlash2.
- Comportamiento de rechazo reducido (uncensored) respecto al modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con texto y generar descripciones o extracciones estructuradas, aprovechando el codificador de vision integrado y la capacidad de 95B parametros.
- Asistentes de analisis visual en Apple Silicon: al ejecutarse mediante Slipstream sobre Metal, es adecuado para estaciones de trabajo Mac con 96 GiB o mas de RAM donde se quiera inferencia local sin GPU dedicada.
- Generacion de codigo y texto tecnico: con 7B parametros activos, el coste por token es bajo para un modelo de su escala, lo que lo hace viable en tareas de generacion de codigo y documentacion tecnica en entornos locales.
- Aplicaciones con requisitos de baja tasa de rechazo: la modificacion uncensored reduce las negativas del modelo base, util en dominios creativos, analisis de contenido sensible o investigacion donde el filtrado excesivo es un problema.
- Evaluacion e investigacion de arquitecturas MoE multimodales: el paquete incluye pesos de prediccion multi-token y un drafter DFlash2, lo que lo convierte en un banco de pruebas para tecnicas de decodificacion especulativa.
- Despliegue en pipelines de imagen-texto-a-texto: el pipeline declarado permite integrarlo en flujos de captioning, VQA o generacion condicionada por imagen, siempre que el runtime Slipstream este disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM recomendada: al menos 96 GiB segun la model card, con 58.29 GiB de cuantizacion en disco, 44.62 GiB de expertos enrutados, 8.20 GiB de GPU fija y 0.00 GiB de PLE en streaming.
- Tamano del repositorio: 62.6 GB.
- GPU recomendadas: no disponible; el paquete esta orientado a Apple Silicon con Metal, no a GPUs NVIDIA.
- Cabe en GPU consumer: no disponible; el requisito de 96 GiB de RAM supera la VRAM de GPUs consumer habituales.
- Opciones de despliegue: Slipstream (comando `slipstream pull` y `slipstream --model`), o descarga manual con Hugging Face CLI (`hf download`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B A7B Uncensored (Slipstream `.slip` v2) | 95B totales / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato `.slip` |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible | Hugging Face |
| TensorFold/NemoChonk-Nano-95B-A7B-DFlash2 | 95B totales / 7B activos | no disponible | no disponible | Hugging Face |

El paquete Slipstream se diferencia de sus checkpoints de origen por el formato de distribucion `.slip` v2, la cuantizacion `mxfp4-mxfp8` y la integracion del drafter DFlash2 en un unico paquete. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La modificacion uncensored altera el comportamiento de rechazo; los autores recomiendan evaluar las salidas antes del despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Longitud de contexto e idiomas soportados: no disponibles, lo que impide planificar tareas de contexto largo o multilingues.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License incluye condiciones comerciales en la seccion 2 y excepciones en la seccion 3; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- El formato `.slip` requiere un build de Slipstream compatible con esta familia de modelos; no es un formato estandar como safetensors o GGUF.
- El requisito de 96 GiB de RAM limita el despliegue a estaciones de trabajo de gama alta o servidores.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/1of2/NemoChonk-Nano-95B-A7B-Uncensored-slip
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Checkpoint base (commit): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/a9a8737274d631c15ac299a433ce5ef3253b661c
- Drafter DFlash2: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Drafter DFlash2 (commit): https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2/tree/58774b4a72a121a0ed1dfdb33de1504649b11a3f
- Licencia: LICENSE.md en el repositorio del modelo
- Manifiesto: manifest.json en el repositorio del modelo
