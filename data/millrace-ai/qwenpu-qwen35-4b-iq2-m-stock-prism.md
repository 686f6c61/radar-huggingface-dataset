# millrace-ai/qwenpu-qwen35-4b-iq2-m-stock-prism

## Resumen

`qwenpu-qwen35-4b-iq2-m-stock-prism` es un checkpoint de investigación publicado por millrace-ai (proyecto independiente de Tim Osterhus) que combina en un único archivo GGUF los pesos cuantizados del modelo lingüístico Qwen3.5-4B (variante UD-IQ2_M de Unsloth) con un procesador QwenPU RV32 y un circuito vectorial, pensado para ejecutarse mediante las interfaces MTP de la build de Windows Prism b12128.

El problema que aborda es el de empaquetar y ejecutar un sistema CPU (RISC-V RV32 con extensión vectorial) dentro del propio archivo de pesos, de modo que la inferencia del modelo ejecute código real en el circuito embebido. El autor cifra el objetivo en reducir de 40 GB de VRAM (modelo más procesador originales) a unos 8 GB, con mediciones reales sobre una GTX 1080.

Es relevante ahora por dos motivos: demuestra una vía práctica de integrar cómputo simbólico determinista en un LLM cuantizado de 4B sin salir del formato GGUF, y publica evidencia reproducible (traza de retiros, escrituras ordenadas, hashes y tiempos) para auditar la portabilidad del checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`qwen35`) con 32 bloques de lenguaje más 1 bloque MTP de QwenPU |
| Parámetros totales | 4.205.751.296 elementos de tensor en el GGUF base; 11.840.714.242 elementos de tensor combinados en 444 tensores (incluye relleno a cero y el circuito compilado) |
| Parámetros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | 262.144 tokens declarados en la cabecera del GGUF |
| Tipos de cuantización | UD-IQ2_M para el host de lenguaje; el circuito usa tipos mixtos, incluida una embedding PQ2_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo de 5.121.315.968 bytes, SHA-256 `d2f72c076264d28ec5e4a2d4d31a2834b8f32e09053a681b904b489c227ba519`) |

Datos adicionales de la cabecera: anchura oculta de 2.560, 36.352 filas de FFN por bloque.

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo nuevo: reempaqueta los pesos del GGUF base `Qwen3.5-4B-UD-IQ2_M` y conserva byte a byte los 426 extents originales de tensores. El exportador rellena con ceros las FFN del lenguaje de 9.216 a 36.352 filas para acomodar la anchura compartida del FFN y añade 18 tensores de circuito, con los mismos tipos validados en el checkpoint Bonsai 4B. El bloque MTP de QwenPU es el encargado de ejecutar el circuito RV32 y vectorial; el lanzador carga el guest y retransmite las acciones seleccionadas y las peticiones de caché a través de las API MTP existentes en Prism b12128.

Las innovaciones técnicas destacables son la cohabitación de tensor types mixtos en un solo GGUF (incluida la embedding de acción PQ2_0 del circuito), el uso de las interfaces de feedback MTP y caché de Prism, y la verificación determinista frente a referencias CPU. La validación publicada incluye: control de solo relleno que reproduce bit a bit logits, KV y estado recurrente en historias seriales y batcheadas de hasta 64 tokens; 316 retiros y 307 escrituras ordenadas coincidentes con la referencia CPU en fixtures escalares y vectoriales; y verificación completa de tres tokens con 37.080 retiros arquitectónicos y 55.375 escrituras ordenadas del guest original stories260K. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el proceso de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en el host de lenguaje Qwen3.5-4B, con etiquetas think propias de la familia Qwen.
- Ejecución de código real sobre un CPU RV32 con unidad vectorial embebido en el archivo GGUF.
- Soporte de ventanas de contexto grandes: la cabecera declara 262.144 tokens; la ventana acotada verificada alcanzó 55.720 celdas vivas dentro de un contexto guest F16 de 65.536 celdas.
- Interoperación con las API MTP y de caché de stock Windows Prism b12128, incluidos tensores de tipo mixto y la embedding PQ2_0.
- Capacidades conversacionales declaradas en los tags del repositorio.
- Multilingüismo: no disponible.
- Tool calling, function calling y uso de agentes: no disponibles en la información proporcionada.

## Casos de uso

- Emulación y simulación dentro del modelo: ejecutar imágenes RV32 (por ejemplo, stories260K) como parte del proceso de inferencia, útil para estudiar interacción entre cómputo simbólico y generación de lenguaje con trazabilidad de retiros y escrituras.
- Investigación reproducible en formatos de pesos: auditar cómo se coempaquetan circuitos y tensores de lenguaje en GGUF con hashes y extents congelados, útil para quienes diseñan formatos de publicación de modelos.
- Prototipado de aceleradores en hardware de consumo: validar circuitos vectoriales en una GTX 1080 con ~5,73 GiB de VRAM dedicada al proceso (7,29 GiB a nivel de dispositivo), un requisito acorde con GPUs consumer de gama media-alta.
- Docencia y formación en sistemas: explicar máquinas virtuales, juegos de instrucciones RISC-V y extensiones vectoriales mediante un artefacto ejecutable y cotejable contra referencias CPU.
- Pruebas de portabilidad de runtimes de inferencia: comprobar qué implementaciones soportan tipos mixtos (PQ2_0), API MTP y feedback de caché, como criterio de conformidad antes de dar soporte a checkpoints experimentales.
- Reproducción de benchmarks de interacción texto-código: usar las ventanas de 82.090 decodes en 518,78 segundos (158,2 decodes/s) o el bucle post-seed a 170,7 decodes/s como referencia de throughput para comparar variantes de lanzador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la información disponible. Sí existen mediciones de sistema del checkpoint:

| Medición | Resultado |
|---|---|
| Ventana de historia acotada (GTX 1080, Prism b12128) | 82.090 decodes del modelo en 518,78 s = 158,2 decodes/s |
| Bucle post-seed de la verificación de tres tokens | 170,7 decodes/s de media |
| Captura del guest (tres tokens, con setup y seeding) | 8 h 13 min 40 s |
| Pico de VRAM dedicada al proceso | 5,73 GiB (84 MiB de memoria GPU compartida) |
| Pico de VRAM a nivel de dispositivo | 7,29 GiB (6,72 GiB en la verificación completa) |
| Working set de RAM del proceso | 5,72 GiB |
| Verificación completa | 37.080 retiros arquitectónicos y 55.375 escrituras ordenadas coincidentes |
| Celdas vivas en ventana acotada | 55.720 en contexto guest F16 de 65.536 celdas |

## Requisitos de hardware

- VRAM estimada: el grueso de la inferencia cabe en ~5,7 GiB de VRAM dedicada al proceso, con ~7,3 GiB a nivel de dispositivo durante la captura de la ventana de historia; el autor indica que la portabilidad del checkpoint compacto se probó con 8 GB de GPU, frente a los 40 GB que requieren modelo y procesador originales juntos (la demo solo de procesador original cabía en 24 GB).
- GPU recomendadas: GTX 1080 (validada con Prism b12128, CUDA 12.4 y Windows); no se publican pruebas con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, con al menos ~8 GB de VRAM, según la validación del autor.
- Opciones de despliegue: exclusivamente la ruta validada de stock Windows Prism b12128 (dos archivos oficiales CUDA 12.4 x64 que deben extraerse en el mismo directorio de runtime, con sus DLL en la raíz); el lanzador comprueba hashes del GGUF, ELF, probe y DLL. No se documentan vLLM, llama.cpp genérico, Ollama ni TGI.
- Latencia y throughput: 158,2 decodes/s en la ventana de historia y 170,7 decodes/s en el bucle post-seed sobre GTX 1080; la captura completa de tres tokens exige 8 h 13 min 40 s incluyendo inicialización y seeding.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `millrace-ai/qwenpu-qwen35-4b-iq2-m-stock-prism` | 4,21B elementos en el GGUF base; 11,84B combinados | 262.144 tokens (cabecera) | Apache-2.0 | GGUF en Hugging Face; runtime Windows Prism b12128 | Añade circuito RV32/vectorial en el mismo archivo |
| `unsloth/Qwen3.5-4B-GGUF` (UD-IQ2_M) | ~4,2B | Según cabecera del GGUF base | Apache-2.0 (según el modelo base) | GGUF en Hugging Face | Modelo lingüístico puro, sin circuito MTP |
| `millrace-ai/qwenpu-bonsai-4b-stock-prism` | No disponible en la información proporcionada | No disponible | No disponible | GGUF en Hugging Face | Donante del circuito de 18 tensores y de la evidencia de ejecución completa |
| QwenPU original (procesador solo) | No disponible | No disponible | No disponible | Repositorio GitHub `divagr18/QwenPU` | Demo solo de procesador en 24 GB de GPU |

## Limitaciones y advertencias

- La validación en tiempo de ejecución es específica de Prism b12128 en Windows con CUDA 12.4; portar el checkpoint combinado exige soporte de tipos de tensor mixtos (PQ2_0), de las API de feedback MTP y de las API de caché.
- No es un modelo entrenado ni ajustado: no se documenta ningún proceso de RLHF/DPO, datos de entrenamiento ni evaluación de calidad lingüística o de razonamiento.
- La longitud de contexto declarada (262.144 tokens) corresponde a la cabecera; no hay evidencia publicada de evaluación en longitudes cercanas a ese límite, y la ventana verificada se limitó a 55.720 celdas vivas en un contexto guest de 65.536 celdas F16.
- El tamaño de 11,84B elementos que reporta el Hub incluye relleno a cero y el circuito compilado, por lo que no debe interpretarse como parámetros efectivos del modelo de lenguaje.
- Riesgo de alucinación, sesgos y comportamiento multilingüe: no evaluados en la información disponible.
- Los avisos sobre idiomas soportados están vacíos en los metadatos del repositorio, de modo que el soporte multilingüe no está garantizado para este artefacto.
- Las cifras de rendimiento proceden de un único entorno (GTX 1080, Prism b12128) y de ventanas acotadas; no hay datos de escalado a otras GPU ni de cargas de producción.
- Licencia Apache-2.0 declarada por el autor del empaquetado; conviene verificar la licencia del modelo base y de los componentes de Prism antes de uso comercial.
- El repositorio tiene 0 likes y 464 descargas, y su última actualización es del 30 de diciembre de 2026; es un checkpoint de investigación, no un artefacto con soporte estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/qwenpu-qwen35-4b-iq2-m-stock-prism
- GGUF base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- GGUF base fijado (UD-IQ2_M): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/blob/e87f176479d0855a907a41277aca2f8ee7a09523/Qwen3.5-4B-UD-IQ2_M.gguf
- Donante del circuito y evidencia: https://huggingface.co/millrace-ai/qwenpu-bonsai-4b-stock-prism
- Preprint v1 y artefactos reproducibles: https://research.millrace.ai/bonsai-qwenpu/
- Repositorio QwenPU original: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
- Traza fijada, handoff y evidencia de recursos: https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json
- Prism b12128 (Windows CUDA 12.4 x64): https://github.com/PrismML-Eng/llama.cpp/releases/download/prism-b12128-d7b2896/llama-prism-b12128-d7b2896-bin-win-cuda-12.4-x64.zip
- Sitio del autor: https://timosterhus.com/
