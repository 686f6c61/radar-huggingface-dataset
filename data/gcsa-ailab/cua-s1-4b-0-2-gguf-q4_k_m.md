# GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M

## Resumen

cua-s1-4b-0.2-GGUF-Q4_K_M es una cuantizacion en formato GGUF (Q4_K_M) del modelo multimodal cua-s1-4b-0.2, un modelo de vision-lenguaje orientado a computer use (interaccion con interfaces graficas mediante capturas de pantalla). Lo publica GCSA-AiLab a partir del modelo base cua-ai/cua-s1-4b-0.2, que a su vez deriva de Qwen/Qwen3.5-4B mediante la fusion de un LoRA multimodal de Cua-S1 sobre el modelo Qwen3.5-4B.

El modelo resuelve el problema de dotar a un LLM de 4.200 millones de parametros de capacidad para interpretar capturas de pantalla y actuar como agente de escritorio: localizar elementos de interfaz, comprender el estado de una aplicacion y decidir la siguiente accion. Su relevancia practica reside en que el repositorio distribuye pesos cuantizados a Q4_K_M con un proyector de vision F16 separado (mmproj), lo que permite ejecutar un modelo vision-lenguaje de 4B en hardware de consumo.

La ficha se centra en el artefacto GGUF publicado. El repositorio ocupa 3,4 GB y la descarga indicada en la model card es de aproximadamente 3,179 GiB, repartida entre el archivo de modelo cuantizado y el proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Qwen3.5-4B con LoRA multimodal fusionado |
| Parametros totales | 4.205.751.296 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos del modelo); F16 para el proyector de vision (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo principal y proyector de vision en archivos separados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.200 millones de parametros, sobre el que se ha fusionado un adaptador LoRA multimodal de Cua-S1 (cua-ai/cua-s1-4b-0.2). El resultado es un modelo image-text-to-text con capacidad de vision, distribuido aqui en GGUF Q4_K_M junto con un proyector de vision en F16 (mmproj-cua-s1-4b-0.2-multimodal-F16.gguf). El proyector es imprescindible para el procesamiento de imagenes: sin el, el modelo no puede recibir capturas de pantalla.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La informacion disponible se limita a la relacion de modelos (Qwen3.5-4B como base, cua-s1-4b-0.2 como modelo intermedio con LoRA fusionado) y a la cuantizacion Q4_K_M aplicada para reducir el peso a aproximadamente 3,179 GiB.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en los metadatos).
- Comprension de imagenes y texto (pipeline image-text-to-text): interpretacion de capturas de pantalla.
- Computer use: el modelo esta especializado en tareas de interaccion con interfaces graficas, segun las etiquetas computer-use y vision-language.
- Razonamiento multimodal orientado a agentes de escritorio (inferido de la especializacion en computer use; no se documentan detalles de modo thinking).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub figura como no disponible).
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatizacion de tareas de escritorio: el modelo recibe una captura de pantalla y genera la siguiente accion (clic, escritura, navegacion) en un bucle de agente; su especializacion en computer use y su tamano de 4B lo hacen adecuado para ejecucion local en estaciones de trabajo.
- Agentes de navegacion web: interpretar el estado de una pagina renderizada y decidir el siguiente paso en flujos multi-paso, con el proyector de vision procesando las capturas.
- Pruebas de interfaz asistidas por IA: analizar capturas de una aplicacion para detectar elementos visuales y verificar estados esperados en pipelines de QA.
- Asistentes de soporte tecnico con capturas: el usuario envia una imagen de su pantalla y el modelo describe el problema o sugiere acciones concretas, gracias a la entrada image-text-to-text.
- Automatizacion de RPA en entornos con restricciones de privacidad: al ejecutarse en local en formato GGUF Q4_K_M, las capturas de pantalla no salen del equipo, lo que encaja en entornos con datos sensibles.
- Prototipado de agentes multimodales en hardware de consumo: el formato GGUF y el proyector F16 permiten probar flujos de computer use en portatiles con GPU de gama media sin infraestructura de servidor.
- Extraccion de informacion de capturas de aplicaciones: leer valores, etiquetas y estados de una interfaz para alimentar procesos de monitorizacion o registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de modelo Q4_K_M ocupa aproximadamente 3,179 GiB en disco (junto con el proyector F16); la VRAM necesaria sera del orden de 3-4 GB para los pesos, mas el espacio de contexto y el proyector, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del artefacto, es plausible su ejecucion en GPU de consumo con 6-8 GB de VRAM, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: previsiblemente si, en tarjetas con al menos 6-8 GB de VRAM, segun el tamano del archivo cuantizado; sin confirmacion del autor.
- Opciones de despliegue: la model card menciona oMLX como cliente de descarga y ejecucion; tambien es compatible con backends GGUF que soporten Qwen3.5 vision (por ejemplo, llama.cpp), siempre que carguen el proyector mmproj F16. No se documentan vLLM, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cua-s1-4b-0.2-GGUF-Q4_K_M (este) | 4.205.751.296 | no disponible | Vision-lenguaje para computer use | Apache-2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B (aproximado, segun nombre) | no disponible | LLM base multimodal | no disponible | Hugging Face |
| cua-ai/cua-s1-4b-0.2 (modelo intermedio) | no disponible | no disponible | Vision-lenguaje para computer use | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo de vision-lenguaje de 4B orientado a computer use, la precision en la localizacion de elementos de interfaz debe validarse en cada caso de uso.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card exige conservar los avisos de licencia, copyright y atribucion al redistribuir, y respetar los terminos de los modelos upstream (Qwen3.5-4B y cua-s1-4b-0.2).
- El proyector de vision (mmproj F16) es obligatorio para entrada de imagenes; sin el, el modelo no procesa capturas de pantalla.
- La model card advierte de que una descarga correcta no garantiza que el backend (oMLX u otro) pueda ejecutar el modelo; es necesario un backend compatible con Qwen3.5 vision.
- El tamano en disco no incluye la memoria en tiempo de ejecucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo intermedio cua-ai/cua-s1-4b-0.2: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Repositorio Cua-S1 (GitHub): https://github.com/trycua/cua/tree/main/libs/cua-s1
- Guia original (GGUF-MLX): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/README.md
- Archivos fuente (commit 8126d80c): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/tree/8126d80c5b8870a788955afd229ea1758c3afc7d
- Provenance: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/8126d80c5b8870a788955afd229ea1758c3afc7d/provenance.json
- Licencia Apache-2.0: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-Q4_K_M/blob/main/docs/en.md
