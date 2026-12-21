# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp es una cuantizacion nativa de 2 bits (formato oQ2e de oMLX) del modelo multimodal OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, derivado a su vez de mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos, equipado con codificador de vision Pixtral de 30 capas y decodificacion especulativa nativa Lightning MTP de profundidad 3. El autor de la cuantizacion es dsif2012.

La relevancia de esta variante radica en que comprime un modelo MoE de 95B en 36,0 GiB en disco y unos 38,7 GB de RAM activa (con vision y MTP), lo que permite ejecutarlo en Macs Apple Silicon de 48 GB o 64 GB. Para lograrlo aplica refinamiento Gram oQe sobre las 28 capas MoE, calibrado con el dataset oqe_code_multilingual (128 x 512 muestras, 99,84% de cobertura de expertos), de modo que los expertos enrutados en 2 bits mantengan coherencia en matematicas, codigo y razonamiento con etiquetas think.

La variante "Uncensored" conserva las 72 ediciones de residual-writer en BF16 aplicadas por OpenUncensored sobre el modelo base, eliminando parte de los rechazos del modelo original. La licencia heredada es Mistral Research License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mistral Large 5 / NemoChonk, con codificador de vision Pixtral de 30 capas y MTP Lightning de profundidad 3 |
| Parametros totales | 95B (segun el nombre del modelo) |
| Parametros activos | 7B (A7B, segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ2e (2 bits, oMLX); la familia incluye tambien oQ3e y oQ4e |
| Idiomas soportados | no disponible |
| Licencia | mistral-research (Mistral Research License) |
| Formato de pesos | safetensors (libreria omlx) |
| Tamano en disco | 36,0 GiB (repo: 38,7 GB) |
| RAM activa | ~38,7 GB con vision + MTP; ~35,4 GB solo texto con MTP; ~33,6 GB solo texto sin MTP |
| Pipeline | image-text-to-text (VLM) |
| Libreria | omlx |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts con 28 capas MoE, 95B parametros totales y 7B activos por token. Incorpora un codificador de vision Pixtral de 30 capas para entrada image-text-to-text y decodificacion especulativa nativa Lightning MTP de profundidad 3, que acelera la generacion manteniendo el mismo esquema de pesos. El checkpoint es una cuantizacion de 2 bits del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview.

La cuantizacion emplea el esquema oQ2e de oMLX con calibracion mediante imatrix sobre el dataset oqe_code_multilingual (128 x 512 muestras, con 99,84% de cobertura de expertos) y refinamiento Gram oQe por capa en las 28 capas MoE para preservar la coherencia de los expertos enrutados en 2 bits. La variante Uncensored conserva las 72 ediciones de residual-writer en BF16 del modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento paso a paso con etiquetas think.
- Capacidad multimodal image-text-to-text mediante el codificador de vision Pixtral de 30 capas.
- Generacion de codigo (verificado con implementaciones como `is_prime` en Python).
- Aritmetica y matematicas basicas verificadas en las pruebas de cordura del autor (`37 * 43 + 19 = 1610`).
- Respuestas a prompts de seguridad y CTF, segun las pruebas del autor.
- Decodificacion especulativa nativa Lightning MTP de profundidad 3 para acelerar la inferencia.
- Comportamiento "uncensored" (abliterated) gracias a las ediciones de residual-writer heredadas.
- Soporte multilingue: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada explicitamente.

## Casos de uso

- Inferencia local en Mac Apple Silicon de 48 GB o 64 GB: el modelo cabe en 36,0 GiB en disco y ~38,7 GB de RAM activa con vision y MTP, por lo que se puede ejecutar en equipos de consumo de gama alta sin GPU dedicada.
- Analisis de imagenes y documentos con texto: el pipeline image-text-to-text y el codificador Pixtral permiten tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos y respuesta a preguntas visuales.
- Asistencia de programacion en local: el refinamiento Gram sobre las 28 capas MoE busca mantener coherencia en codigo, y el modelo ha sido verificado con tareas de programacion como `is_prime`.
- Razonamiento matematico con trazas: el modo con etiquetas think permite obtener cadenas de razonamiento paso a paso utiles para problemas aritmeticos y de logica.
- Investigacion sobre cuantizacion extrema de MoE: el checkpoint sirve como referencia para estudiar el impacto de oQ2e con refinamiento Gram en modelos de 95B con 7B activos.
- Evaluacion de seguridad y red teaming: la variante uncensored, junto con las pruebas de prompts de seguridad y CTF, es adecuada para estudiar comportamientos de modelos abliterated en entornos controlados.
- Despliegue de servidor local con oMLX: mediante `omlx serve --model-dir ./models --port 8000` se expone el modelo como API en local para prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de carga y memoria, ademas de pruebas de cordura cualitativas:

| Metrica | Valor |
|---|---|
| Tiempo de carga en frio (Apple M5 Max, 128 GB) | 5,64 s |
| Memoria activa / pico (VLM + MTP) | 38,71 GB / 39,01 GB |
| Prueba de aritmetica con etiquetas think | `37 * 43 + 19 = 1610` verificado |
| Prueba de codigo Python (`is_prime`) | coherente |
| Pruebas de seguridad / CTF | coherentes |

Entorno de medida: `jundot/omlx` `main` (commit `89611ae`), `mlx 0.32.5`.

## Requisitos de hardware

- RAM activa estimada: ~38,7 GB con vision + MTP; ~35,4 GB solo texto con MTP; ~33,6 GB solo texto sin MTP.
- Espacio en disco: 36,0 GiB (repo de 38,7 GB).
- Equipos objetivo: Mac Apple Silicon de 48 GB o 64 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato oQ2e es especifico de oMLX para Apple Silicon y no se documenta soporte en GPUs NVIDIA.
- Opciones de despliegue: `jundot/omlx` (commit `89611ae` / PR `#6567` o posterior) mediante `omlx serve`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible (solo se reporta tiempo de carga en frio de 5,64 s en Apple M5 Max).
- Variantes alternativas de la familia para otros equipos: oQ3e-mtp (47,0 GiB, Mac de 64 GB) y oQ4e-mtp (54,0 GiB, Mac de 96/128 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano en disco | RAM activa (VLM + MTP) | Mac objetivo | Licencia |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp (este) | 95B totales / 7B activos | oQ2e (2 bits) | 36,0 GiB | 38,7 GB | 48 / 64 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp | 95B / 7B | oQ3e (3 bits) | 47,0 GiB | 50,0 GB | 64 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp | 95B / 7B | oQ4e (4 bits) | 54,0 GiB | 58,4 GB | 96 / 128 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | 95B / 7B | oQ2e (2 bits) | 36,1 GiB | 38,7 GB | 48 / 64 GB | mistral-research |

Todas las variantes comparten arquitectura, tamano de parametros y licencia; difieren en el nivel de cuantizacion (y, por tanto, en fidelidad y requisitos de memoria) y en si incorporan o no las ediciones uncensored. No se dispone de datos de rendimiento comparativo entre variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 2 bits puede degradar la calidad frente al modelo en BF16; el autor solo aporta pruebas de cordura cualitativas, no benchmarks estandar.
- El modelo es "uncensored" (abliterated), por lo que puede generar contenido que otros modelos rechazan; requiere filtros y politicas de uso adicionales en produccion.
- La licencia Mistral Research License restringe el uso comercial; es necesario revisar `LICENSE.md` antes de cualquier despliegue productivo.
- No se especifican los idiomas soportados, por lo que no se garantiza un rendimiento multilingue concreto.
- No se documenta la longitud de contexto maxima en la informacion disponible.
- El formato oQ2e y la libreria omlx estan orientados a Apple Silicon; no hay soporte documentado para GPUs NVIDIA ni para stacks estandar como vLLM o llama.cpp.
- Requiere una version concreta de `jundot/omlx` (commit `89611ae` / PR `#6567` o posterior), lo que limita la portabilidad.
- El modelo tiene 226 descargas y 1 like en el momento de la consulta, por lo que su validacion por la comunidad es muy limitada.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de sesgo ni de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original (Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion de la familia oMLX oQ: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- Variante oQ4e-mtp (Uncensored): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Variante oQ3e-mtp (Uncensored): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Variante oQ4e-mtp (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante oQ3e-mtp (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Variante oQ2e-mtp (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Checkpoints solo texto (MXFP4/MXFP8/MTP): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Checkpoints solo texto (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request relacionado en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2203
