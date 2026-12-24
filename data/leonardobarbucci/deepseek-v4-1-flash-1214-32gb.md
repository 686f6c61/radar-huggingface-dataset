# LeonardoBarbucci/DeepSeek-V4.1-Flash-1214-32GB

## Resumen

DeepSeek-V4.1-Flash-1214-32GB es un kit de inferencia cuantizada y troceada del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario LeonardoBarbucci. No es un modelo nuevo: es un empaquetado experimental que permite ejecutar el modelo completo (40 capas y 384 expertos por capa, incluido el módulo Engram) en un Mac de 32 GB de RAM mediante streaming de expertos desde SSD. La idea es no podar nada y mantener en RAM solo los expertos "calientes", leyendo el resto del disco bajo demanda.

El kit sigue el formato Open Model Kit y separa los pesos en tres ficheros: `core.gguf` (atención, expertos compartidos, router y embeddings en Q6_K/Q5_K), `experts.bin` (expertos enrutados en IQ2_XXS/Q2_K) y `engram.int4.bin` (tablas Engram en Q4_0). El autor lo etiqueta explícitamente como material de investigación: funciona, pero es lento (5,8 tok/s medidos en un Mac mini M2 Pro con 32 GB) y solo se ha probado en una máquina.

Su relevancia radica en que demuestra una técnica viable para ejecutar modelos MoE de gran escala en hardware de consumo con memoria muy limitada, combinando streaming desde SSD, enrutamiento consciente de caché y predicción del router de la capa siguiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados y módulo Engram) |
| Parametros totales | 8.299.036.784 (metadatos del Hub; el modelo base completo es mayor, el kit no indica el total real) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (configuración medida; el modelo base puede soportar más, no disponible) |
| Tipos de cuantizacion | Q6_K, Q5_K (core), IQ2_XXS y Q2_K (expertos), Q4_0 (Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`core.gguf`) + binarios propios (`experts.bin`, `engram.int4.bin`, `engram_top500k.idx`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer de tipo Mixture of Experts con 40 capas y 384 expertos enrutados por capa, más expertos compartidos, router y un módulo Engram (tablas de memoria asociativa). El kit no reentrena ni modifica los pesos: los cuantiza y los reorganiza para permitir lecturas directas desde SSD con slots de tamaño fijo (9,95 MB por experto en `experts.bin`).

La innovación del kit está en el runtime, no en el modelo. Se implementan tres mecanismos: (1) streaming de expertos desde SSD a una caché en RAM con varias lecturas en vuelo simultáneas; (2) enrutamiento consciente de caché, que sustituye un experto frío por uno cacheado cuando la puntuación del router está dentro de un margen pequeño (nunca se reemplazan los dos primeros rangos), reduciendo a la mitad las lecturas de SSD a cambio de un coste medido de KL medio 0,019 y el mismo token top-1 en el 95,4% de las posiciones; y (3) predicción, ejecutando el router de la capa siguiente por adelantado para leer sus expertos fríos mientras se calcula la capa actual. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en modo solo texto; el codificador de visión y las cabezas draft MTP no están incluidos en el kit.
- Razonamiento y generación de código heredados del modelo base DeepSeek-V4.1-Flash-1214 (no se detallan capacidades específicas en la model card).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución en Apple Silicon con Metal mediante el fork `ds4` (rama `omk-32gb`).
- Caché de expertos configurable en RAM (20 GB en la medición, aproximadamente el 13% de los expertos).
- Precarga de las 500.000 filas de Engram más usadas al arrancar.

## Casos de uso

- Investigación sobre inferencia de MoE con memoria limitada: el kit sirve para estudiar el compromiso entre tamaño de caché de expertos, latencia y calidad (KL frente al enrutamiento sin modificar) en hardware de consumo.
- Prototipado local en Mac de 32 GB: permite probar el comportamiento de DeepSeek-V4.1-Flash-1214 sin GPU dedicada, aceptando un throughput bajo (5,8 tok/s) para experimentos puntuales.
- Evaluación de técnicas de streaming desde SSD: útil para medir el impacto de lecturas concurrentes y del enrutamiento consciente de caché en un SSD interno.
- Generación de texto offline en entornos sin conexión: al ejecutarse íntegramente en local, encaja en escenarios con requisitos de privacidad donde no se puede usar un servicio en la nube.
- Validación de cuantizaciones IQ2_XXS/Q2_K: permite comparar la calidad del formato de expertos del kit con las cifras publicadas por Unsloth para UD-IQ2_XXS.
- Banco de pruebas para desarrolladores de runtimes: el fork `ds4` y las variables de entorno (`DS4_OMK_EXPERTS`, `DS4_OMK_ENGRAM`, `DS4_V41_CACHE_ROUTE`) sirven como base para experimentar con políticas de caché y prefetch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del kit en la información disponible. El autor cita cifras de terceros (Unsloth, build 1017) para el mismo formato de cuantización de expertos: media de 86,63 en 6 benchmarks frente a 87,68 de Q8_K_XL, pero son números de los ficheros de Unsloth, no de este kit.

Mediciones propias del autor (Mac mini M2 Pro, 32 GB de RAM, SSD interno, decodificación greedy, contexto de 8K):

| Metrica | Valor |
|---|---|
| Velocidad de generación | 5,8 tok/s (200 tokens) |
| Caché de expertos en RAM | 20 GB (~13% de los expertos) |
| KL frente a enrutamiento sin caché (texto mixto de 1662 tokens) | 0,019 de media |
| Coincidencia de token top-1 | 95,4% |
| Velocidad inicial antes de ajustes | ~1 tok/s |

## Requisitos de hardware

- VRAM/RAM: 32 GB de RAM unificada en Apple Silicon; el autor recomienda cerrar otras aplicaciones y usar `DS4_V41_FULL_WORKING_SET=1` para que la GPU use casi toda la memoria.
- Almacenamiento: aproximadamente 275 GB de SSD libre para el kit completo (272,2 GB de repo).
- GPU recomendadas: Mac mini M2 Pro con 32 GB (única máquina probada). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamaño total del kit; el diseño está orientado a Apple Silicon con Metal.
- Opciones de despliegue: fork `ds4` rama `omk-32gb` (derivado de antirez/ds4). El `ds4` estándar no arranca en 32 GB. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,8 tok/s en decodificación greedy con 8K de contexto; el cuello de botella es la RAM, ya que con el 13% de expertos en caché la mayoría de tokens esperan al SSD.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoría. La model card solo menciona las cifras publicadas por Unsloth para su cuantización UD-IQ2_XXS del mismo modelo base:

| Modelo / formato | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-32GB (este kit) | 8.299.036.784 según metadatos del Hub; total real no disponible | 8192 (medido) | 5,8 tok/s en M2 Pro 32 GB; sin benchmarks propios | MIT | Hugging Face, 1395 descargas |
| DeepSeek-V4.1-Flash-1214 UD-IQ2_XXS (Unsloth) | no disponible | no disponible | media de 86,63 en 6 benchmarks (cifra de Unsloth) | MIT (heredada del base) | no disponible en la información proporcionada |
| DeepSeek-V4.1-Flash-1214 Q8_K_XL (Unsloth) | no disponible | no disponible | media de 87,68 en 6 benchmarks (cifra de Unsloth) | MIT (heredada del base) | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Material de investigación: el propio autor indica que funciona pero no es rápido y que solo se ha probado en una máquina.
- Solo texto: no incluye el codificador de visión ni las cabezas draft MTP del modelo base.
- Rendimiento bajo: 5,8 tok/s con 8K de contexto y el 13% de expertos en caché; la mayor parte del tiempo de token se pasa esperando lecturas de SSD.
- Coste de calidad del enrutamiento consciente de caché: KL medio de 0,019 y coincidencia top-1 del 95,4% frente al enrutamiento original; se puede desactivar con `DS4_V41_CACHE_ROUTE=off`.
- Requisitos de espacio: unos 275 GB de SSD libre; el repo ocupa 272,2 GB.
- Dependencia de un fork no oficial: requiere `ds4` rama `omk-32gb`; el `ds4` estándar no arranca en 32 GB.
- Memoria muy ajustada: hay que cerrar otras aplicaciones y la máquina debe dedicarse solo a la inferencia.
- Idiomas soportados, sesgos, riesgo de alucinación y comportamiento multilingüe: no disponible en la información proporcionada.
- Licencia MIT, igual que el modelo base y `ds4`, por lo que no hay restricciones conocidas para uso comercial, aunque el autor no ofrece garantías.
- Los metadatos del Hub indican 8.299.036.784 parámetros, cifra que no concuerda con el tamaño del kit (272,2 GB) ni con la descripción de 40 capas y 384 expertos; conviene tratarla con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/LeonardoBarbucci/DeepSeek-V4.1-Flash-1214-32GB
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork `ds4` rama `omk-32gb`: https://github.com/leoperleo/ds4/tree/omk-32gb
- Repositorio `ds4` original: https://github.com/antirez/ds4
