# infosave/NemoChonk-Flash-422B-A24B-Preview-cmf

## Resumen

NemoChonk-Flash-422B-A24B-Preview-cmf es una cuantización de tipo CMF del modelo multimodal de Mistral `NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario `infosave`. Se distribuye como ficheros únicos generados con la herramienta `cortiq`, un motor de inferencia escrito en Rust sin dependencias de Python, pensado para ejecutar modelos MoE de gran tamaño repartiendo capas densas y expertos entre GPU y RAM del sistema. El modelo base emplea la arquitectura `mistral_large5` (residual ancho, Gated Delta Product, atención dispersa DSA y un MoE latente con 512 expertos por capa) y un codificador de visión Pixtral.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 422 B parámetros totales y 24 B activos en hardware mucho más modesto que el requerido para los pesos originales. Con el fichero `q4tp-compact` (181,3 GiB en disco) el autor reporta 80,6 tok/s con CUDA sobre una RTX PRO 6000 Blackwell de 96 GB con 176 GB de RAM, y 63,5 tok/s sobre cuatro Tesla V100 de 32 GB con 184 GB de RAM, además de soporte de imágenes, tool calling y las APIs Chat Completions y Responses a través de `cortiq serve`.

Además, los ficheros "compact" eliminan los neurones muertos detectados en los pesos de Mistral (un 17 % de las columnas de `w2` son cero), lo que reduce el tamaño en un 15 % y mejora el decodificado en un 56 % en las V100. La licencia es la `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con `mistral_large5`: residual ancho, Gated Delta Product, atención dispersa DSA, MoE latente de 512 expertos por capa y codificador de visión Pixtral |
| Parametros totales | 422 B (modelo base) |
| Parametros activos | 24 B (modelo base) |
| Longitud de contexto | 524.288 tokens (medidos con `q4tp-compact` sobre 4× V100) |
| Tipos de cuantizacion | `q4tp` (expertos a 4 bits), `q2tp-v2` (`w1` de los expertos a 2 bits), variantes `compact` con neurones muertos eliminados; codificador de visión en F16 |
| Idiomas soportados | en, ru, zh (según tags y model card) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiqueta `other`) |
| Formato de pesos | CMF (ficheros únicos de `cortiq`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `mistral_large5` de Mistral, con un diseño MoE jerárquico: 422 B parámetros totales de los que se activan 24 B por token, con 512 expertos por capa en un esquema de MoE latente. La atención combinada usa Gated Delta Product junto con atención dispersa DSA, lo que permite atender secuencias del orden de cientos de miles de tokens sin coste cuadrático pleno. La capacidad multimodal se obtiene mediante el codificador Pixtral, distribuido como fichero separado en F16 (`*.vision.cmf`, 3,2 GiB).

Sobre el entrenamiento del modelo original no se proporcionan datos en la información disponible (número de tokens, composición del corpus, RLHF/DPO). Lo sí documentado es el proceso de cuantización: `infosave` genera ficheros CMF con `cortiq` y ofrece variantes `compact` que eliminan columnas nulas en `w2` (un 17 % de los neurones de los expertos), reduciendo el tamaño en un 15 % y aumentando el decodificado en un 56 % en cuatro V100. También publica un fichero `*.mtp.cmf` de 5,7 GiB con capas draft de Mistral (MTP) para decodificación especulativa.

## Capacidades

- Generación de texto multimodal (entrada de texto e imagen-salida de texto, `image-text-to-text`).
- Razonamiento y generación de código dentro de las capacidades generales del modelo base (no se detallan benchmarks).
- Tool calling y function calling, con soporte de las APIs Chat Completions y Responses a través de `cortiq serve`.
- Capacidad de agente y razonamiento multi-paso vía prompts y tool calls (no hay benchmarks específicos).
- Multilingüe en inglés, ruso y chino.
- Entrada de imágenes mediante el codificador Pixtral (servido como sidecar).
- Decodificación especulativa opcional con las capas MTP (`*.mtp.cmf`).
- Los ficheros `compact` omiten neurones muertos de los expertos sin pérdida reportada en las comprobaciones de respuestas del autor.

## Casos de uso

- Análisis de documentos largos: gracias a la ventana de 524.288 tokens, se pueden pasar contratos, informes o libros completos con sus tablas y gráficos en una sola petición, manteniendo la coherencia entre secciones.
- Atención al cliente multimodal con imágenes: el soporte Pixtral permite adjuntar capturas de errores, facturas o fotos de producto y obtener respuestas contextualizadas mediante las APIs Chat Completions/Responses de `cortiq serve`.
- Generación de código asistida en pipelines: con tool calling y contextos largos es viable integrar el modelo en un agente que lea el repositorio, ejecute herramientas y proponga parches en un flujo de CI/CD.
- Asistente documental multilingüe en inglés, ruso y chino: útil para organizaciones con contenido en estos tres idiomas que necesitan resumen, extracción y traducción dentro de un mismo motor.
- Investigación sobre cuantización MoE extrema: los ficheros `q2tp-v2` (`w1` a 2 bits) permiten estudiar la degradación de calidad con expertos comprimidos a bajo bit y su efecto en el throughput.
- Despliegue en infraestructuras con memoria limitada: con `q4tp-compact` (181,3 GiB) se logra ejecutar un 422 B activo-24 B en un nodo con una RTX PRO 6000 de 96 GB y 176 GB de RAM, o en un nodo con 4× V100 32 GB y 184 GB de RAM.
- Evaluación de decodificación especulativa: los sidecars `*.mtp.cmf` permiten comparar throughput con y sin draft layers en el mismo motor.
- Extracción estructurada sobre imágenes y tablas: la combinación de visión y tool calling permite convertir facturas o formularios en JSON validado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí constan mediciones de inferencia del autor con el fichero `q4tp-compact`:

| Entorno | Backend | Contexto | Throughput |
|---|---|---|---|
| RTX PRO 6000 Blackwell 96 GB + 176 GB RAM (cortiq 0.9.61) | CUDA | no indicado | 80,6 tok/s; 63,6 tok/s en preguntas nuevas |
| RTX PRO 6000 Blackwell 96 GB + 176 GB RAM (cortiq 0.9.61) | Vulkan | no indicado | 62,9 tok/s; 54,1 tok/s en preguntas nuevas |
| 4× Tesla V100-SXM2 32 GB + 184 GB RAM (cortiq 0.9.64) | CUDA | 524.288 | 63,5 tok/s en preguntas nuevas; primera palabra en 0,7 s; lectura de prompt a 1.100 tok/s |
| L4 de 24 GB (lectura desde disco) | CUDA | no indicado | menos de 1 tok/s |

## Requisitos de hardware

- Memoria combinada GPU + RAM: el autor indica que debe albergar el fichero (195 GB para `q4tp-compact`). Por debajo, los expertos se leen de disco en cada token y el rendimiento cae drásticamente (menos de 1 tok/s con una L4 de 24 GB).
- Configuraciones medidas: una RTX PRO 6000 Blackwell de 96 GB con 176 GB de RAM; cuatro Tesla V100-SXM2 de 32 GB con NVLink y 184 GB de RAM.
- Consumer GPU: no cabe en ninguna; con 24 GB de VRAM el cuello de botella es el ancho de banda de la RAM y del disco. En la configuración de´4× V100 se obtiene el mejor equilibrio documentado.
- Ciclo y disco: 205 GB en NVMe para el fichero compacto y los dos sidecars; la primera arranque lee todo desde disco.
- Procesador: relevante porque los expertos que no caben en las GPU se calculan en CPU; se aprovecha AVX-512 cuando está disponible.
- Librerías: `libcuda`, `libnvrtc` y `libcublas` de CUDA 12 o 13 para el backend CUDA; para Vulkan, un driver Vulkan.
- Motor: `cortiq` (Rust) en versión 0.9.59 o superior; 0.9.64 para las velocidades indicadas en cuatro tarjetas. No hay soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Backend: CUDA es más rápido en una sola tarjeta NVIDIA; Vulkan requiere una sola tarjeta y los binarios de release lo incluyen (AMD, Intel y DX12 no medidos).
- Latencia y throughput estimados: primera palabra en 0,7 s y lectura de prompt a 1.100 tok/s en la configuración de 4× V100 a 524.288 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| infosave/NemoChonk-Flash-422B-A24B-Preview-cmf | 422 B | 24 B | 524.288 | CMF (`q4tp`, `q2tp-v2`, `compact`) | mistral-5-ecosystem-open-weight-license | HF, motor `cortiq` |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422 B | 24 B | no disponible | pesos originales | mistral-5-ecosystem-open-weight-license | HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (vía `infosave/NemoChonk-Nano-...-cmf`) | 95 B | 7 B | no disponible | CMF (`q4tp` 48,8 GiB; `q2tp-v2` 36,8 GiB) | mistral-5-ecosystem-open-weight-license | HF, motor `cortiq` |

La diferencia clave entre las tres opciones es el formato y el motor: las dos de `infosave` son cuantizaciones CMF optimizadas para `cortiq`, mientras que las de Mistral son los pesos originales. No se dispone de comparativas de calidad frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- No hay benchmarks de calidad publicados para esta cuantización; las cifras disponibles son solo de rendimiento.
- La cuantización `q2tp-v2` (expertos a 2 bits) puede degradar la calidad; no hay mediciones publicadas sobre el efecto.
- Los ficheros `compact` eliminan neurones muertos según el análisis del autor; no se documenta validación independiente.
- La inferencia requiere `cortiq` (Rust) y su propio formato CMF; no es compatible con estándares de facto como GGUF o safetensors, lo que limita la interoperabilidad.
- El rendimiento depende críticamente de la memoria total GPU + RAM; por debajo del tamaño del fichero el throughput cae a menos de 1 tok/s.
- Los backends Vulkan, AMD, Intel y DX12 no han sido medidos.
- Idiomas declarados: en, ru, zh; el soporte de otros idiomas no se documenta.
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario leer sus términos antes de uso comercial o de redistribución.
- Riesgo de alucinación típico de modelos de este tamaño; no se han evaluado tasas concretas.
- Cuatro tarjetas V100 requieren NVLink para las cifras reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/infosave/NemoChonk-Flash-422B-A24B-Preview-cmf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelo relacionado (Nano): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/main/LICENSE.md
- Proyecto CMF: https://github.com/infosave2007/cmf
- Perfil del autor: https://huggingface.co/infosave
- Paquete Rust `cortiq-core`: https://crates.io/crates/cortiq-core
