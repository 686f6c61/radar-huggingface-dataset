# geoffsym/Blackfrost-Research_NemoChonk-Nano-95B-A7B-Preview-Derisked-basalt

## Resumen

Blackfrost-Research_NemoChonk-Nano-95B-A7B-Preview-Derisked-basalt es un empaquetado en formato Basalt del modelo Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked, un fine-tune de mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo es un Mixture of Experts (MoE) multimodal de tipo image-text-to-text con 95B de parametros totales y 7B activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 7B pese a su capacidad total.

El pack lo publica el usuario geoffsym siguiendo la receta de jesdga/Mistral-5-Nano-Basalt: expertos enrutados en MXFP4 empaquetados bit-exact desde el checkpoint, proyecciones densas, de atencion y cabeza de salida en MXFP8, torre de vision Pixtral en BF16 y un drafter MTP nativo para decodificacion especulativa. Requiere Basalt 0.9.0 o superior sobre NVIDIA Blackwell (sm_120).

Su relevancia practica reside en que comprime un MoE de 95B a un unico fichero de 55,15 GiB con cuantizacion mixta y decodificacion especulativa integrada, alcanzando 54,9 tokens/s de decodificacion con 131.072 tokens de contexto sobre una GPU consumer de 16 GB (RTX 5060 Ti) y 64 GB de RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con torre de vision Pixtral y drafter MTP nativo |
| Parametros totales | 95B (segun nomenclatura del modelo) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio de referencia) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit-exact), MXFP8 (proyecciones densas, atencion y cabeza de salida), BF16 (torre de vision Pixtral) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en Hugging Face) |
| Formato de pesos | Basalt pack (.basalt), 55,15 GiB (59.214.119.887 bytes) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 95B parametros totales con 7B activos por token. La variante "Derisked" es un fine-tune de Blackfrost-Research sobre mistralai/NemoChonk-Nano-95B-A7B-Preview. Este pack no modifica los pesos de forma apreciable: el proceso de conversion de Basalt empaqueta los expertos enrutados en MXFP4 de forma bit-exact desde el checkpoint original, convierte las proyecciones densas, de atencion y la cabeza de salida a MXFP8 y mantiene la torre de vision Pixtral en BF16. Incluye ademas un drafter MTP (multi-token prediction) nativo que habilita decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el fine-tune empleo RLHF o DPO. La innovacion tecnica destacable del pack es la cuantizacion mixta por tipo de capa combinada con decodificacion especulativa MTP: en la medicion publicada, el drafter alcanza un 54,8% de aceptacion, lo que explica una velocidad de decodificacion de 54,9 tokens/s con 131.072 tokens de contexto. El motor Basalt exige GPU NVIDIA Blackwell (sm_120) y la version 0.9.0 o superior.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 95B con 7B activos.
- Procesamiento multimodal image-text-to-text mediante torre de vision Pixtral (soporta modo `--vision dynamic`).
- Contexto largo de hasta 131.072 tokens con cache KV en FP8.
- Decodificacion especulativa nativa mediante drafter MTP integrado.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: con 131.072 tokens de contexto y torre de vision Pixtral, el modelo puede procesar informes, contratos o articulos largos acompanados de figuras y tablas en una sola pasada, sin trocear el contenido.
- Asistente de codigo sobre repositorios completos: el contexto de 128K permite cargar varios ficheros y mantener coherencia entre ellos; la velocidad de 54,9 tokens/s en GPU consumer lo hace viable para iteracion interactiva.
- Despliegue en estacion de trabajo con GPU de 16 GB: el pack ocupa 13,18 GiB de VRAM con 131K de contexto y KV FP8, por lo que cabe en una RTX 5060 Ti 16 GB apoyandose en 64 GB de RAM del sistema, un escenario habitual en equipos de desarrollo.
- Procesamiento batch de imagenes y texto en servidor: el prefill de 1125,1 tokens/s medido a profundidad de 16.384 tokens permite digerir entradas largas con rapidez antes de generar la respuesta.
- Evaluacion comparativa de fine-tunes: al ser un pack bit-exact de los expertos, sirve para medir el efecto del fine-tune Derisked frente al modelo original sin introducir ruido de cuantizacion en los expertos.
- Prototipado de aplicaciones multimodales con decodificacion especulativa: el drafter MTP nativo y el 54,8% de aceptacion permiten estudiar el impacto de la decodificacion especulativa en latencia dentro de un motor Basalt.
- Inferencia con contexto muy largo en tareas de resumen y extraccion: la combinacion de KV FP8 y 128K de contexto reduce el coste de memoria frente a cache en BF16, facilitando resumenes de libros o expedientes completos.

## Benchmarks y rendimiento

Medicion publicada en la model card sobre RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt 0.10.0.253.ge77f16cd9:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del drafter | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 131.072 | fp8 | 16.384 | 1125,1 | 54,9 | 54,8% | 13,18 | 47,34 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,18 GiB para inferencia con 131.072 tokens de contexto, cache KV en FP8 y `--vision dynamic`, segun la medicion del autor.
- RAM del sistema: 47,34 GiB en la configuracion medida, sobre un equipo con 64 GB DDR4.
- GPU recomendadas: NVIDIA Blackwell (sm_120) es requisito del motor Basalt 0.9.0+; la medicion se realizo en una RTX 5060 Ti 16 GB. No se documentan resultados en A100, H100 ni otras arquitecturas.
- Cabe en GPU consumer: si, en RTX 5060 Ti 16 GB con el pack de 55,15 GiB descargado y apoyandose en RAM del sistema.
- Opciones de despliegue: Basalt (`basalt-inference serve`), con flags `--max-context 131072`, `--kv fp8`, `--vision dynamic` y `--vram-reserve-mib 1024`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1125,1 tokens/s a profundidad de 16.384 y decodificacion de 54,9 tokens/s con 131.072 tokens de contexto y KV FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blackfrost-Research_NemoChonk-Nano-95B-A7B-Preview-Derisked-basalt (este pack) | 95B totales / 7B activos | 131.072 | 1125,1 t/s prefill, 54,9 t/s decode (RTX 5060 Ti 16 GB) | mistral-5-ecosystem-open-weight-license | Hugging Face, formato Basalt |
| Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint base de este pack) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face (modelo original) |
| jesdga/Mistral-5-Nano-Basalt | no disponible | no disponible | no disponible | no disponible | Hugging Face, formato Basalt (misma receta) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requisito de hardware restrictivo: el motor Basalt exige NVIDIA Blackwell (sm_120) y la version 0.9.0 o superior; no funciona en generaciones anteriores de GPU.
- Dependencia de un motor no estandar: el formato .basalt no es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible, lo que limita su integracion en infraestructuras existentes.
- El modelo es una version "Preview" y un fine-tune "Derisked" de terceros sobre el checkpoint de Mistral; no hay benchmarks de calidad publicados que respalden su rendimiento en tareas concretas.
- La cuantizacion MXFP4 de los expertos enrutados y MXFP8 de las capas densas introduce perdida de precision frente al checkpoint original, aunque los expertos se empaqueten bit-exact desde el checkpoint ya cuantizado.
- Riesgo de alucinacion: no disponible (no se documenta evaluacion de fidelidad).
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: la mistral-5-ecosystem-open-weight-license es una licencia "other" con terminos propios que deben revisarse en LICENSE.md antes de cualquier uso comercial.
- El pack ocupa 55,15 GiB en disco y requiere unos 47 GiB de RAM del sistema en la configuracion medida, lo que exige equipos con al menos 64 GB de memoria.
- La aceptacion del drafter MTP es del 54,8%; la ganancia de la decodificacion especulativa dependera del dominio y de la longitud de las respuestas.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/Blackfrost-Research_NemoChonk-Nano-95B-A7B-Preview-Derisked-basalt
- Modelo base (fine-tune Derisked): https://huggingface.co/Blackfrost-Research/NemoChonk-Nano-95B-A7B-Preview-Derisked
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack de referencia con la misma receta: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Mistral 5 Nano: https://github.com/jesdga95/basalt/blob/main/docs/models/mistral5.md
- Licencia: https://huggingface.co/geoffsym/Blackfrost-Research_NemoChonk-Nano-95B-A7B-Preview-Derisked-basalt/blob/main/LICENSE.md
