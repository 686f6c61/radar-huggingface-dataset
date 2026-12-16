# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K

## Resumen

cua-s1-4b-0.2-GGUF-Q6_K es una cuantizacion en formato GGUF (Q6_K) del modelo multimodal cua-s1-4b-0.2, un modelo de vision-lenguaje orientado a "computer use" (interaccion con interfaces graficas mediante capturas de pantalla). Lo publica GCSA-AiLab y deriva de Qwen/Qwen3.5-4B, sobre el que se ha fusionado un LoRA multimodal de Cua-S1 (cua-ai/cua-s1-4b-0.2). El repositorio contiene unicamente los pesos cuantizados y el proyector visual (mmproj en F16), con un total de aproximadamente 3,852 GiB de descarga.

El modelo resuelve la tarea de interpretar imagenes (capturas de pantalla de escritorio, ventanas, dialogos) y generar texto o acciones asociadas, con un pipeline declarado de image-text-to-text. Su relevancia practica radica en que permite ejecutar un modelo de computer use de ~4.200 millones de parametros en hardware de consumo mediante GGUF, sin necesidad de GPU de datacenter, aunque exige un backend compatible con la vision de Qwen3.5 y la carga del proyector F16.

La ficha se redacta a partir de los metadatos del Hub y de la model card; no hay informacion publicada sobre datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Qwen3.5-4B con LoRA multimodal fusionado; detalles internos no disponibles |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (GGUF); el proyector visual se distribuye en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal Q6_K + mmproj F16) |

## Arquitectura y entrenamiento

El modelo es una adaptacion multimodal de Qwen/Qwen3.5-4B. Segun la model card, GCSA-AiLab fusiono el LoRA multimodal de Cua-S1 (cua-ai/cua-s1-4b-0.2) dentro de los pesos base de Qwen3.5-4B, y posteriormente cuantizo el resultado a Q6_K en formato GGUF. El repositorio incluye dos ficheros: el modelo principal `cua-s1-4b-0.2-multimodal-Q6_K.gguf` y el proyector visual `mmproj-cua-s1-4b-0.2-multimodal-F16.gguf`, que debe cargarse junto al modelo para procesar imagenes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El tag `lora-merge` confirma el procedimiento de fusion del adaptador, y `base_model_relation: quantized` indica que este repositorio es una cuantizacion del modelo cua-ai/cua-s1-4b-0.2.

## Capacidades

- Generacion de texto e interpretacion de imagenes (pipeline image-text-to-text): el modelo acepta capturas de pantalla e imagenes como entrada junto con texto.
- Computer use: el tag `computer-use` y el origen Cua-S1 indican que esta orientado a tareas de interaccion con interfaces graficas (lectura de pantalla, identificacion de elementos, generacion de acciones).
- Conversacion multi-turno: el tag `conversational` sugiere soporte de dialogo; el alcance exacto no esta documentado.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante endpoints compatibles con la API de inferencia.
- Capacidades de codigo, matematicas, tool calling, agentes y modo de razonamiento: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo puede analizar capturas de pantalla de un escritorio y generar descripciones o acciones sobre ventanas y dialogos; es adecuado porque su proposito declarado es computer use y su tamano (~4,2B) permite ejecutarlo en local.
- Agentes de navegacion web: integrado en un bucle de agente que captura la pantalla del navegador y consulta al modelo para decidir el siguiente paso; el formato GGUF permite desplegarlo en estaciones de trabajo sin GPU de datacenter.
- Asistencia a usuarios mediante capturas: un asistente que recibe una captura de un error o de una interfaz y explica al usuario que ve o que debe hacer; el pipeline image-text-to-text cubre esta tarea directamente.
- Pruebas de regresion de interfaz asistidas por IA: el modelo puede revisar capturas de pantalla de una aplicacion y describir diferencias o estados inesperados en pipelines de QA.
- Prototipado de agentes de computer use en local: investigadores que quieran evaluar Cua-S1 en hardware de consumo pueden usar esta cuantizacion Q6_K sin depender de servicios en la nube.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con pesos Apache-2.0, es apto para escenarios donde las capturas de pantalla no pueden salir de la organizacion; requiere un backend compatible con la vision de Qwen3.5 y el proyector F16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal Q6_K ocupa aproximadamente 3,852 GiB en disco (modelo + proyector F16); la memoria en tiempo de ejecucion es superior y no esta cuantificada en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano (~4,2B en Q6_K), es razonable esperar que quepa en GPU de consumo con suficiente VRAM, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con >= 8 GB de VRAM, aunque no hay confirmacion en la model card.
- Opciones de despliegue: la model card menciona oMLX como backend de referencia y advierte de que se necesita un backend que soporte la vision de Qwen3.5 y cargue el proyector F16; no se enumeran otros backends (llama.cpp, Ollama, vLLM, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cua-s1-4b-0.2-GGUF-Q6_K (este) | 4.205.751.296 | No disponible | Apache-2.0 | GGUF Q6_K + mmproj F16 | Cuantizacion de Cua-S1 sobre Qwen3.5-4B, orientado a computer use |
| Qwen/Qwen3.5-4B | No disponible | No disponible | No disponible | No disponible | Modelo base; sin adaptacion multimodal de Cua-S1 |
| cua-ai/cua-s1-4b-0.2 | No disponible | No disponible | No disponible | No disponible | Modelo origen antes de la cuantizacion GGUF |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo de vision-lenguaje de ~4,2B, puede generar descripciones inexactas de capturas de pantalla, por lo que conviene validar sus salidas en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; el campo de idiomas del Hub esta vacio.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card exige conservar los avisos de licencia, copyright y atribucion al redistribuir, y respetar los terminos de los modelos y software upstream (Qwen3.5-4B, Cua-S1).
- Caveat de despliegue: el repositorio solo contiene la cuantizacion Q6_K; es obligatorio cargar el proyector `mmproj-cua-s1-4b-0.2-multimodal-F16.gguf` para entrada de imagen, y se necesita un backend que soporte la vision de Qwen3.5. La propia model card advierte de que una descarga correcta no garantiza que el backend pueda ejecutar el modelo.
- El tamano en disco excluye la memoria en tiempo de ejecucion; no hay datos de VRAM real necesaria.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo origen: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Repositorio Cua-S1: https://github.com/trycua/cua/tree/main/libs/cua-s1
- Guia original (GGUF-MLX): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/tree/8126d80c5b8870a788955afd229ea1758c3afc7d
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
- Licencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q6_K/blob/main/LICENSE
