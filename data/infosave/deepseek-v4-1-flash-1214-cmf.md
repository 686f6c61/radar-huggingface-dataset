# infosave/DeepSeek-V4.1-Flash-1214-cmf

## Resumen

DeepSeek-V4.1-Flash-1214-cmf es una versión cuantizada del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el usuario infosave en formato CMF (Cortiq Model Format) para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python. El modelo base es un Mixture-of-Experts (MoE) con 384 expertos enrutados más uno compartido, de los cuales se activan 6 por token, e incorpora una memoria de n-gramas denominada Engram. La variante CMF está pensada para ejecutarse íntegramente en GPU mediante CUDA o Vulkan, con un esquema de niveles (tiers) que coloca los expertos más usados en la tarjeta gráfica, los siguientes en RAM y el resto se leen del fichero.

El paquete destaca por ofrecer recortes específicos para programación: los ficheros `code-q2tp` (213,3 GB) y `code-q4tp` (211,6 GB) conservan únicamente 192 o 128 de los 384 expertos por capa, seleccionados según el perfil de enrutamiento de una mezcla de prompts de código, web, razonamiento, trazas de agentes y texto general. El modelo cubre la tarea image-text-to-text y declara soporte para inglés, chino y ruso.

Es relevante porque demuestra una vía práctica para ejecutar modelos MoE de centenares de miles de millones de parámetros en hardware de estación de trabajo (RTX PRO 6000 Blackwell de 96 GB con 176 GB de RAM) con rendimiento medido de 63,7 tok/s en decodificación con CUDA sobre una respuesta de código de 256 tokens, y porque el formato CMF y el motor cortiq evitan el stack Python habitual en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 384 expertos enrutados + 1 compartido, 6 activos por token, con memoria de n-gramas Engram |
| Parametros totales | no disponible (el recorte `code-q2tp` ocupa 213,3 GB en disco; el `q4tp` completo, 400,5 GB) |
| Parametros activos | 6 expertos de 384 por token (el número absoluto de parámetros activos no está disponible) |
| Longitud de contexto | 32 768 posiciones por defecto (`CMF_MAX_SEQ`), configurable mediante `CMF_DSV41_CTX` |
| Tipos de cuantizacion | q2tp-v2 y q4tp (esquemas propietarios del formato CMF); el modelo base también se distribuye en GPTQ según las etiquetas |
| Idiomas soportados | inglés (en), chino (zh), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | CMF (Cortiq Model Format), ficheros únicos con perfil de enrutamiento `.profile` y checksum `.sha256` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer MoE con 384 expertos enrutados y uno compartido, activando 6 expertos por token, e incluye una memoria de n-gramas llamada Engram cuyas tablas se leen en el host (104 GB en el caso medido). La cuantización CMF emplea dos esquemas: q2tp-v2, más agresivo en compresión (perplejidad 12,96 en wiki.test.raw y 4,25 en código), y q4tp, más cercano al modelo original (perplejidad 22,95 y 5,06 respectivamente). Los ficheros `code` recortan el número de expertos por capa (192 o 128 de 384) siguiendo el peso del router sobre una mezcla de prompts de código (35 %), páginas web (30 %), razonamiento (15 %), trazas de agentes (10 %) y texto general (10 %); el recorte de 192 expertos conserva el 87 % del peso de enrutamiento en código y el 73 % en texto general, mientras que el de 128 conserva el 74 % y el 55 %.

El motor cortiq implementa un esquema de niveles de memoria: los expertos más calientes según el perfil de enrutamiento se fijan en la VRAM, los siguientes residen en RAM y los restantes se leen del fichero en cada token. En la configuración medida con RTX PRO 6000 Blackwell (96 GB) y 176 GB de RAM, 98,8 GB de expertos quedan en la tarjeta (7 296 slots de 13,0 MB, 6 896 fijados) y 813 expertos en el nivel de RAM del host. También soporta decodificación especulativa mediante borradores DSpark (`CMF_DSV41_SPEC`), desactivada por defecto en tarjetas que no pueden retener todos los expertos. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso en inglés, chino y ruso.
- Generación de código en varios lenguajes: en la evaluación del autor se resolvieron 8 de 10 tareas comprobadas con `code-q2tp` (Python, Rust, SQL, JSON y corrección de errores) y 6 de 10 con `code-q4tp`.
- Procesamiento multimodal image-text-to-text (pipeline declarado en la model card).
- Memoria de n-gramas Engram para recuperación de contexto largo.
- Ejecución nativa en GPU mediante CUDA (NVIDIA) o Vulkan (NVIDIA, AMD, Intel) a través del motor cortiq, sin Python.
- Decodificación especulativa opcional con borradores DSpark.
- Perfilado de enrutamiento por experto para priorizar qué pesos residen en VRAM y cuáles en RAM.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Asistencia de programación en estación de trabajo: con `code-q2tp` y una RTX PRO 6000 Blackwell se obtienen 63,7 tok/s en respuestas de código de 256 tokens, suficiente para completado interactivo y generación de funciones completas (el ejemplo de la model card es `merge_intervals` en Python).
- Corrección de errores y migraciones de código: el recorte de expertos orientado a código conserva el 87 % del peso de enrutamiento en prompts de programación, lo que permite resolver tareas de depuración y transformación de SQL o JSON con 8 de 10 tareas acertadas en la evaluación del autor.
- Procesamiento de documentación técnica multilingüe: el modelo cubre inglés, chino y ruso, adecuado para extraer y resumir documentación o incidencias en esos tres idiomas, aunque el recorte de 128 expertos pierde calidad en idiomas distintos del inglés.
- Generación aumentada por recuperación (RAG) sobre corpus grandes: la memoria Engram y la ventana de 32 768 posiciones permiten mantener contexto extenso; las tablas Engram se leen en el host (104 GB en el caso medido), lo que exige RAM abundante.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite tareas de captioning y preguntas sobre imágenes, aunque no se detallan benchmarks de visión en la información disponible.
- Despliegue en servidor con `cortiq serve`: el autor midió entre 15,7 y 51,2 tok/s en diez tareas cortas con `code-q2tp`, un rango útil para servicios de generación de código de baja concurrencia.
- Evaluación comparativa de cuantizaciones: los ficheros q2tp y q4tp permiten medir el compromiso entre perplejidad (4,25 frente a 5,06 en código) y velocidad (63,7 frente a 60,7 tok/s) en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | `code-q2tp` | `code-q4tp` |
|---|---:|---:|
| Decodificacion, respuesta de codigo de 256 tokens (CUDA, tok/s) | 63,7 | 60,7 |
| Decodificacion con Vulkan (tok/s) | 28,3 | no disponible |
| Arranque con fichero en page cache (s) | 10,9 | 9,3 |
| Decodificacion via `cortiq serve`, 10 tareas cortas (tok/s) | 15,7-51,2 | 17-52 |
| Perplejidad wiki.test.raw | 12,96 | 22,95 |
| Perplejidad en codigo | 4,25 | 5,06 |
| Tareas resueltas de 10 | 8 | 6 |

Medido en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con 176 GB de RAM, decodificación greedy y una petición a la vez. Con una A100 de 40 GB y 83 GB de RAM, `code-q4tp` rinde 1,3 tok/s porque los expertos que no caben en tarjeta ni en RAM se leen del fichero en cada token. Los ficheros completos (`q2tp` de 309,7 GB y `q4tp` de 400,5 GB) no se ejecutaron en un solo equipo según el autor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el build medido con `code-q2tp` ocupa 98,8 GB de la tarjeta (95,2 GB de slots de expertos más 0,13 GB de cachés para 32 768 posiciones); con `CMF_GPU_VRAM_MB` se puede limitar y enviar el excedente a RAM.
- RAM del sistema: 176 GB en la configuración medida, de los cuales unos 10 GB forman el nivel de expertos en RAM y 104 GB corresponden a las tablas Engram en page cache.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) para el rendimiento medido; NVIDIA A100 (40 GB) funciona pero a 1,3 tok/s con `code-q4tp` y 83 GB de RAM; Vulkan permite NVIDIA, AMD e Intel con driver Vulkan.
- GPU de consumo: no cabe en tarjetas de consumo actuales por el tamaño de los ficheros (más de 200 GB) y la necesidad de RAM del host; no hay datos de ejecución en RTX 4090 u similares.
- Almacenamiento: 214 GB en NVMe por fichero de código; el primer arranque lee todo el fichero.
- Despliegue: motor cortiq (Rust) con `--features cuda` o binarios Vulkan; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: decodificación de 63,7 tok/s (CUDA) y 28,3 tok/s (Vulkan) en RTX PRO 6000; arranque de 9,3-10,9 s con el fichero en page cache; la decodificación especulativa `auto` dio 52,8 tok/s frente a 63,7 sin ella en una tarjeta que no retiene todos los expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-cmf (este) | MoE 384+1 expertos, 6 activos; ficheros de 211-400 GB | 32 768 | 63,7 tok/s en RTX PRO 6000; 8/10 tareas de codigo | MIT | Hugging Face, formato CMF para cortiq |
| DeepSeek-V4.1-Flash-1214 (base) | MoE 384+1 expertos, 6 activos | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a la versión cuantizada.

## Limitaciones y advertencias

- Los recortes `code` sacrifican cobertura de expertos: el de 128 expertos conserva solo el 55 % del peso de enrutamiento en texto general y falla en nombres copiados y en idiomas distintos del inglés, según el autor.
- Los ficheros completos (`q2tp` de 309,7 GB y `q4tp` de 400,5 GB) no se han probado en un solo equipo, por lo que su rendimiento real no está verificado.
- En hardware insuficiente el rendimiento se degrada drásticamente: 1,3 tok/s en A100 40 GB con 83 GB de RAM, porque los expertos ausentes se leen del fichero en cada token.
- La cuantización q2tp-v2 eleva la perplejidad en texto general a 12,96 frente a 22,95 de q4tp; el compromiso calidad/velocidad debe evaluarse por caso de uso.
- Solo se declaran tres idiomas (en, zh, ru); no hay datos de calidad en castellano.
- La decodificación especulativa DSpark está desactivada por defecto en tarjetas que no retienen todos los expertos y en la medición redujo el throughput (52,8 frente a 63,7 tok/s).
- El formato CMF y el motor cortiq son específicos del autor; no hay soporte documentado en ecosistemas estándar como transformers, vLLM o llama.cpp.
- Riesgo de alucinación y sesgos: no hay información disponible en la model card sobre evaluación de sesgos ni tasas de alucinación.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/DeepSeek-V4.1-Flash-1214-cmf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor cortiq: https://github.com/infosave2007/cmf
