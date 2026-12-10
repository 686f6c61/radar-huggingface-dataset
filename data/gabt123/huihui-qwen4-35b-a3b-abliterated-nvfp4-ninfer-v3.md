# Gabt123/Huihui-Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3 es un artefacto de pesos cuantizados publicado por Gabt123 para el motor de inferencia NInfer sobre GPUs Blackwell (arquitectura `sm_120a`, orientado a RTX 5090 y RTX PRO 4500). No es un modelo entrenado desde cero: empaqueta el checkpoint BF16 de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una variante del modelo Qwen4-35B-A3B de Alibaba con las capas 3 a 31 ablacionadas para eliminar rechazos, en un contenedor de precisión mixta que combina NVFP4, FP8, BF16, FP32 y NF4.

El modelo subyacente es un transformer MoE multimodal (texto e imagen) con 35.000 millones de parámetros totales y 3.000 millones activos, arquitectura `Qwen4MoeForCausalLM`, con atención híbrida que mezcla capas GDN (atención lineal) y QSA, más un bloque MTP/NextN para decodificación especulativa. La ventana de contexto nativa alcanza 1.048.576 tokens. El artefacto ocupa 34,2 GB en disco y deja los pesos en 20,5 GiB de VRAM, con la tabla PLE (n-gramas, 10,9 GiB) relegada a disco o RAM de host.

Su relevancia práctica es doble: permite ejecutar un MoE multimodal de 35B con contexto de un millón de tokens en una GPU de 32 GB de clase consumidor-profesional, y ofrece una variante sin rechazos para investigación sobre alineación y comportamiento. El rendimiento medido es de 134,7 tok/s de decodificación con decodificación especulativa DFlash2 (K=7) y 10.000 tok/s de prefill. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4MoeForCausalLM`), atención híbrida GDN + QSA, bloque MTP/NextN |
| Parámetros totales | 35.000 millones (aproximado, derivado del nombre) |
| Parámetros activos | 3.000 millones (aproximado, derivado del nombre) |
| Longitud de contexto | 1.048.576 tokens nativos; 786.432 verificados con KV fp8, 1.048.576 con KV k8v4 |
| Tipos de cuantización | NVFP4 (expertos enrutados), FP8 E4M3, BF16, FP32, NF4, q4/q5/q6 g64, q8 g32 |
| Idiomas soportados | Inglés y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.ninfer` (formato propietario de NInfer, versión 3), dividido en dos ficheros por superar los 32 GB |
| Tamaño del artefacto | 34.205.638.660 bytes (32 GB + 2,2 GB en la partición) |
| Pesos en VRAM | 20,5 GiB (incluye bloque NextN); tabla PLE 10,9 GiB en disco o RAM de host |
| Hardware objetivo | Blackwell `sm_120a` (RTX 5090, RTX PRO 4500), 32 GB de VRAM |
| Motor de inferencia | NInfer (`Neroued/ninfer`) en commit `dc60e8e9` o posterior |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas de texto. La atención no es uniforme: combina capas de atención lineal GDN (con proyecciones q/k/v/z/out) y capas de atención QSA (q/k/v/o), lo que reduce el coste de memoria del KV cache en contextos largos. Los expertos enrutados (gate/up y down en las 40 capas) concentran aproximadamente el 90 % de los parámetros de texto declarados, aunque solo cerca de la mitad de los bytes del artefacto, porque el resto de tensores se almacena en formatos más anchos. Incluye una torre visual (333 tensores `model.visual.*`) para entrada image-text-to-text y un bloque MTP/NextN con 31 tensores para decodificación especulativa.

El checkpoint de origen es una ablación de huihui-ai sobre Qwen4-35B-A3B, realizada con la herramienta remove-refusals-with-transformers. La model card del autor original declara que solo se ablacionaron las capas 3 a 31; el publicador de este artefacto lo verificó comparando deltas contra el BF16 upstream: la capa 0 y la capa 39 muestran delta 0,000 % y coseno 1,000000, mientras que las capas 3, 15 y 31 presentan deltas de entre 3,4 % y 3,8 % con cosenos superiores a 0,999. No se documenta en esta ficha el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen4-35B-A3B y no se incluyen en la información disponible.

La innovación técnica del artefacto es el contenedor de precisión mixta: NVFP4 con escalas E4M3 y bloques de 16 elementos para los expertos enrutados (82 objetos), FP8 E4M3 con escalas BF16 por fila para expertos compartidos y proyecciones de atención (336 objetos), BF16 para routers y proyecciones pequeñas (613 objetos), FP32 para `a_log`, `dt_bias` y vectores de normalización (60 objetos), NF4 para la tabla PLE (128 objetos) y cuantizaciones q4/q5/q6/q8 para la torre visual y el drafter DFlash2 (135 objetos). El contenedor tiene 1.361 objetos, de los cuales 1.354 son tensores y 7 son recursos embebidos (tokenizador, plantilla de chat, configuración de generación, controles de hash PLE y dos configuraciones de preprocesado visual).

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1.048.576 tokens.
- Comprensión de imágenes (pipeline image-text-to-text) mediante torre visual integrada; el smoke test del autor lee correctamente una imagen con los dígitos "4 2 7 1" y devuelve "4271".
- Razonamiento aritmético básico verificado en el smoke test (`17*23` → `391`).
- Decodificación especulativa con drafter DFlash2 y bloque MTP/NextN, con hasta 7 tokens de borrador por paso y cabeza de propuesta de vocabulario completo en Q4.
- Comportamiento sin rechazos (abliterated): el modelo no aplica las negativas entrenadas en las capas 3 a 31.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling y function calling: no confirmado en la información disponible; la model card indica explícitamente que la puntuación de tool-eval no se midió.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto y KV en k8v4, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin trocear, algo inviable en modelos de contexto corto.
- Procesamiento de documentación técnica con imágenes: la torre visual permite extraer información de diagramas, capturas de pantalla y figuras intercaladas en manuales, manteniendo el contexto textual completo de la página o del capítulo.
- Investigación sobre alineación y rechazos: la variante abliterated permite estudiar qué comportamientos persisten tras eliminar las capas de rechazo, comparando respuestas contra el modelo original con la misma semilla.
- Asistente de código en local sobre GPU de 32 GB: el MoE con 3.000 millones de parámetros activos mantiene un coste de cómputo por token bajo, adecuado para autocompletado y revisión en un puesto de trabajo con RTX 5090.
- Despliegue en estación de trabajo única: al caber en 32 GB con la tabla PLE en disco, permite servir un modelo multimodal de 35B sin clúster ni GPUs de centro de datos.
- Evaluación de cuantización NVFP4 en Blackwell: el artefacto sirve como banco de pruebas para medir la degradación de un MoE multimodal al cuantizar expertos a 4 bits con escalas E4M3.
- Transcripción y extracción estructurada de formularios escaneados: combinación de visión y contexto largo para procesar lotes de documentos con instrucciones persistentes en el prompt de sistema.

## Benchmarks y rendimiento

| Métrica | Resultado | Condiciones |
|---|---|---|
| Decodificación (tok/s) | 134,7 | Prompt de 8.149 tokens, 256 de salida, DFlash2 K=7, una petición, PLE en disco |
| Prefill (tok/s) | 10.000 | Mismas condiciones |
| TTFT | 0,82 s | Mismas condiciones |
| Tiempo de conversión | 251,2 s | RTX PRO 4500 Blackwell, 32 GiB |
| Arranque del motor | 24,8 s | `--max-context 786432 --kv-dtype fp8` |
| Arranque del motor | 26,1 s | `--max-context 1048576 --kv-dtype k8v4` |
| Capacidad KV | ~867.091 tokens | KV fp8, contexto 786.432 |
| Capacidad KV | ~1.100.145 tokens | KV k8v4, contexto 1.048.576, 9,01 GiB en dispositivo y 8,56 GiB en host |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que la puntuación de tool-eval y la tasa de rechazo no se midieron en este artefacto.

## Requisitos de hardware

- VRAM: 20,5 GiB para los pesos; el KV cache añade entre 9 y 17 GiB según la configuración de contexto y el tipo de KV. Con contexto máximo y k8v4 se midieron 9,01 GiB en dispositivo y 8,56 GiB en host.
- GPU objetivo: Blackwell con `sm_120a`. Verificado en RTX PRO 4500 (32 GiB); la model card apunta también a RTX 5090.
- Cabe en GPU de consumo de gama alta con 32 GB. No cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con la configuración documentada.
- La tabla PLE de 10,9 GiB puede residir en disco o en RAM de host, lo que reduce la presión sobre la VRAM.
- Despliegue: exclusivamente mediante NInfer (`ninfer-serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.ninfer` es propietario.
- En contenedores, el acceso a disco para la tabla PLE requiere `io_uring`, lo que exige `--security-opt seccomp=unconfined`.
- Throughput medido: 134,7 tok/s de decodificación y 10.000 tok/s de prefill en una sola petición con DFlash2 K=7. No se documentan mediciones con batching concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3 | 35B totales, 3B activos | 1.048.576 | Apache-2.0 | `.ninfer`, solo NInfer | Cuantización mixta NVFP4/FP8, multimodal, sin rechazos |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales, 3B activos | No disponible en la información | Apache-2.0 | Safetensors BF16 | Checkpoint de origen, 33 shards, 1.466 tensores |
| Qwen4-35B-A3B (upstream) | 35B totales, 3B activos | No disponible en la información | Apache-2.0 | Safetensors | Modelo original con rechazos entrenados |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, por lo que no es posible establecer diferencias de rendimiento más allá de las condiciones de despliegue.

## Limitaciones y advertencias

- La ablación solo afecta a las capas 3 a 31. Las capas 0 y 39 conservan su comportamiento original, de modo que el modelo puede seguir mostrando rechazos parciales.
- La eliminación de rechazos no elimina los sesgos del entrenamiento original ni garantiza respuestas seguras; no es apta para producción orientada al público sin filtros externos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad en este artefacto.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- El formato `.ninfer` ata el modelo al motor NInfer y a GPUs Blackwell `sm_120a`. No hay portabilidad a otros motores ni a GPUs Hopper o Ampere.
- La cuantización NVFP4 de los expertos y la NF4 de la tabla PLE introducen degradación no medida respecto al BF16 original; el autor no publica comparativa de perplejidad ni de calidad.
- El uso de KV k8v4 trunca los valores a 4 bits, lo que puede degradar la calidad en contextos muy largos.
- La licencia Apache-2.0 permite uso comercial, pero el publicador no ofrece garantías sobre el artefacto y la responsabilidad sobre el comportamiento sin rechazos recae en el desplegador.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-10) y el nombre del modelo base (Qwen4) no se corresponden con versiones públicamente verificables en la información disponible; conviene contrastar la procedencia antes de un despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Huihui-Qwen4-35B-A3B-abliterated-NVFP4-Ninfer-V3
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Motor NInfer: https://github.com/Neroued/ninfer
- Herramienta de ablación: https://github.com/Sumandora/remove-refusals-with-transformers
