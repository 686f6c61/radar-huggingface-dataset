# Gabt123/ThinkingCap-Qwen4-35B-A3B-NVFP4-Ninfer-V3

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4-Ninfer-V3 es un artefacto de cuantización mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tuning del base Qwen/Qwen4-35B-A3B orientado a reducir el gasto de tokens en modo de razonamiento. La conversión la firma Gabt123 como trabajo comunitario, sin respaldo del autor original, y empaqueta el checkpoint en el formato propietario NInfer para su ejecución sobre GPU Blackwell (objetivo `rtx5090`, `sm_120a`).

El modelo base es un transformer MoE multimodal con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, arquitectura `Qwen4MoeForCausalLM`, con torre de visión y cabezas MTP/NextN. El artefacto aplica NVFP4 a los expertos enrutados (alrededor del 90 % de los parámetros de texto declarados, aunque solo la mitad de los bytes) y reparte el resto entre FP8 E4M3, BF16, FP32 y NF4 para la tabla PLE de n-gramas.

La relevancia del artefacto es de infraestructura más que de modelado: demuestra un pipeline de cuantización NVFP4 sobre Blackwell con decodificación especulativa DFlash2 integrada, contexto nativo de 1.048.576 tokens y un consumo de pesos de 20,5 GiB en el motor. No incluye benchmarks propios de calidad; las cifras de precisión y ahorro de tokens son del autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen4MoeForCausalLM`) con torre de visión, MTP/NextN y drafter DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (aproximado, segun nombre A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; 819.200 tokens máximos arrancados con `--kv-dtype k8v4` |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 (expertos compartidos, GDN, QSA), BF16 (routers, gates, proyecciones pequeñas), FP32 (a_log, dt_bias, normas), NF4 (tabla PLE), q4/q5/q6 g64 y q8 g32 (visión y drafter) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.ninfer` (versión 3), dividido en dos ficheros por superar 32 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas de texto, atención QSA (atención lineal) y capas GDN, además de una torre de visión con 333 tensores `model.visual.*`. Incluye 31 tensores `mtp.*` correspondientes a la cabeza de predicción multi-token NextN, que actúa como mecanismo de decodificación especulativa. El checkpoint original consta de 33 shards y 1.466 tensores.

El fine-tuning ThinkingCap del autor bottlecapai reduce el gasto de tokens de razonamiento: su model card reporta un −29 % de tokens de salida con una precisión media del 76,7 % frente al 77,9 % del base. Esta conversión no modifica pesos ni fusiona nada: toma el checkpoint completo y aplica cuantización aritmética. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO en la información proporcionada.

La innovación del artefacto es el contenedor mixto: NVFP4 con escalas E4M3 en bloques de 16 para los expertos enrutados (82 objetos), FP8 con escalas BF16 por fila para expertos compartidos y proyecciones de atención (336 objetos), BF16 para routers y gates (613 objetos), FP32 para parámetros sensibles (60 objetos), NF4 para la tabla PLE de 10,9 GiB (128 objetos) y cuantizaciones q4/q5/q6/q8 para visión y drafter (135 objetos). El informe de conversión cubre 1.354 tensores más 7 recursos embebidos (tokenizer, plantilla de chat, configuración de generación, controles de hash PLE y dos configuraciones de preprocesador de visión).

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de razonamiento reducido en tokens respecto al base.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`): la torre de visión se carga opcionalmente con `--vision`.
- Decodificación especulativa mediante drafter DFlash2, activable con `--spec dflash2 --draft-tokens 7`.
- Predicción multi-token NextN/MTP integrada en el checkpoint.
- Contexto muy largo: hasta 819.200 tokens arrancados en esta build con KV `k8v4`.
- Soporte de tool calling y razonamiento multi-paso: no confirmado en la información disponible; la model card indica que no se midió tool-eval.
- Capacidades multilingües limitadas a inglés y chino según los metadatos de idioma.

## Casos de uso

- Procesamiento de documentos largos: con 819.200 tokens de contexto arrancados, el modelo puede ingerir libros técnicos, expedientes completos o bases de código extensas en una sola pasada sin trocear, aprovechando la ventana nativa de 1.048.576 tokens.
- Análisis de imágenes con descripción textual: activando `--vision`, el artefacto resuelve tareas image-text-to-text como lectura de dígitos en capturas (validado en el smoke test: imagen con "4 2 7 1" devuelve "4271") o extracción de datos de documentos escaneados.
- Razonamiento con coste controlado de tokens: el fine-tuning ThinkingCap reduce un 29 % los tokens de salida con una pérdida de precisión de 1,2 puntos, adecuado para pipelines donde el coste por token generado es crítico.
- Despliegue en GPU Blackwell de consumo: con pesos de 20,5 GiB en el motor y PLE en disco, cabe en una RTX 5090 o RTX PRO 4500 de 32 GiB, lo que permite servir el modelo en estaciones de trabajo sin clúster.
- Servicio de inferencia de baja latencia: los 112,6 tok/s medidos en decodificación con DFlash2 lo hacen viable para asistentes interactivos con respuesta en tiempo casi real.
- Investigación en cuantización: el contenedor mixto con informe de conversión por tensor sirve como referencia para estudiar el impacto de NVFP4 en expertos enrutados frente a FP8 y BF16 en el resto de la red.
- Evaluación de decodificación especulativa: la integración de DFlash2 con 7 tokens de borrador y cabeza de propuesta optimizada permite medir aceleraciones reales sobre un MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que no se midieron perplejidad, deriva KLD, tool-eval ni tasa de rechazo. Las únicas cifras reproducibles son de infraestructura:

| Metrica | Valor |
|---|---|
| Tiempo de conversión (A16) | 249,0 s para 1.361 objetos en RTX PRO 4500 Blackwell (32 GiB) |
| Tiempo hasta `engine ready` | 29,4 s |
| Peso de pesos en motor | 20,5 GiB |
| PLE en disco | 10,9 GiB |
| Capacidad KV (`k8v4`) | ~853.333 tokens |
| Decodificación | 112,6 tok/s en generación de 339 tokens (prosa, temperatura 0,6) |
| Smoke test aritmético | `17*23` → `391` |
| Smoke test de visión | imagen "4 2 7 1" → "4271" |

Las cifras de precisión del modelo base (76,7 % de precisión media con −29 % de tokens frente a 77,9 % del base) son del autor original y no se han verificado en esta conversión.

## Requisitos de hardware

- VRAM estimada: 20,5 GiB de pesos en el motor más la capacidad KV configurada (7 GiB en la medición de referencia), lo que sitúa el consumo total en torno a 28-30 GiB con visión y especulación activas.
- GPU objetivo: Blackwell `sm_120a`, específicamente `rtx5090` y RTX PRO 4500 (32 GiB) según la model card.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GiB); no se garantiza en GPUs de 24 GiB por el margen de KV y PLE.
- La PLE puede ubicarse en disco con `--ple-placement disk`, que requiere `io_uring` y, en contenedores, `--security-opt seccomp=unconfined`.
- Opciones de despliegue: exclusivamente `ninfer-serve` (librería `ninfer`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput: 112,6 tok/s de decodificación medidos; no se reporta latencia de prefill ni throughput en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B (NVFP4 NInfer V3) | 35B totales, ~3B activos | 1.048.576 nativo; 819.200 arrancados | Apache-2.0 | `.ninfer`, solo `ninfer-serve` | Cuantización comunitaria, sin benchmarks de calidad propios |
| ThinkingCap-Qwen4-35B-A3B (AllowA4) | 35B totales, ~3B activos | Misma base | Apache-2.0 | `.ninfer`, rama `AllowA4` | Build calibrada W4A4, 34.205.691.908 B |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Apache-2.0 | safetensors (checkpoint original) | Modelo base del artefacto; reporta −29 % tokens |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | No disponible | Apache-2.0 | safetensors | Modelo fundacional del que deriva todo lo anterior |

No se dispone de datos de rendimiento comparado en la información proporcionada para contrastar estos modelos con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Conversión no oficial: la model card declara explícitamente que no está producida, respaldada ni verificada por bottlecapai; el uso es bajo responsabilidad del usuario.
- Sin filtrado de seguridad ni garantía de idoneidad; el autor advierte del riesgo de uso en producción sin evaluación previa.
- Calidad no medida: no hay perplejidad, deriva KLD ni evaluación de tool calling o tasa de rechazo en esta build.
- Riesgo de alucinación: inherente al modelo base; la reducción de tokens de razonamiento puede agravar errores en tareas que requieren cadenas de pensamiento largas.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otras lenguas.
- Dependencia de hardware: solo funciona en Blackwell `sm_120a`; no hay ruta de despliegue en GPUs anteriores ni en CPU.
- Dependencia de software: formato propietario `.ninfer` y motor `ninfer-serve`, lo que limita la portabilidad frente a safetensors o GGUF.
- La PLE requiere `io_uring` y `seccomp=unconfined` en contenedores, lo que puede chocar con políticas de seguridad corporativas.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y no cubre garantías sobre la cuantización.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/Gabt123/ThinkingCap-Qwen4-35B-A3B-NVFP4-Ninfer-V3
- Modelo base del fine-tuning: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del checkpoint base citada: `9273e6f8463052c255d8af74e48e11306859032c`
- Ficheros del artefacto: `thinkingcap_qwen4_35b_a3b_a16.ninfer`, `thinkingcap_qwen4_35b_a3b_a16.ninfer.part-0001`, `thinkingcap_qwen4_35b_a3b_a16.ninfer.conversion.json`, `artifact-manifest.json`, `conversion/a16.log`, `LICENSE`
