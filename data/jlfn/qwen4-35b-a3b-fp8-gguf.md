# Jlfn/Qwen4-35B-A3B-FP8-GGUF

## Resumen

Qwen4-35B-A3B-FP8-GGUF es una conversión a formato GGUF del checkpoint Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario Jlfn para su uso con llama.cpp. Se trata de una variante MoE (mixture of experts) de la familia Qwen4, con 35 000 millones de parámetros totales y 3 000 millones activos por token, más una capa MTP (multi-token prediction) integrada. La conversión preserva la cabeza MTP y mantiene la tabla PLE (20 500 millones de parámetros) en BF16 para no degradar la calidad, mientras que el resto de tensores FP8 se dequantizan y recuantizan a Q8_0.

El interés de esta publicación es práctico: ofrece un único fichero de 81,9 GB con 1054 tensores que puede cargarse en llama.cpp build b13005 o superior, con contexto nativo de 1 048 576 tokens y decodificación especulativa mediante MTP. El autor reporta mediciones reales sobre un DGX Spark (GB10, 121 GB de memoria unificada): 48-52 tokens/s de decodificación con draft 2 y 2000-2300 tokens/s de prefill a 1M de contexto.

Es relevante porque permite ejecutar un modelo de 35B con contexto de un millón de tokens en hardware de memoria unificada de gama alta, sin necesidad de GPUs con VRAM discreta masiva, y con licencia Apache-2.0 heredada del modelo base. La limitación principal es que esta conversión es solo texto: la torre de visión del checkpoint original no está incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con una capa MTP (nextn) integrada |
| Parametros totales | 35B (56 376 690 560 segun safetensors del repo, incluyendo tabla PLE) |
| Parametros activos | 3B |
| Longitud de contexto | 1 048 576 tokens (nativo) |
| Tipos de cuantizacion | Q8_0 para pesos principales; BF16 para tabla PLE; K/V en q8_0 o f16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (unico fichero, 1054 tensores, 81,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: 35 000 millones de parámetros totales de los que se activan 3 000 millones por token. Incluye una capa MTP (multi-token prediction, bloque nextn) que actúa como cabeza de decodificación especulativa y solo se carga con el flag `--spec-type draft-mtp` en llama.cpp; sin ese flag, el loader omite los tensores nextn. El checkpoint FP8 original usa escalas de bloque de 128x128, que llama.cpp no puede almacenar directamente, por lo que la conversión dequantiza a Q8_0 y recuantiza.

La tabla PLE (20 500 millones de parámetros, 38,15 GiB) se conserva en BF16 por ser la parte sensible a la calidad. El autor no detalla en la model card el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO; esa información corresponde al modelo base Qwen/Qwen4-35B-A3B-FP8 y no está incluida en la información disponible. La revisión del checkpoint convertido es 96ea0a85 (actualización de pesos MTP del 7/8 de diciembre).

## Capacidades

- Generación de texto conversacional y razonamiento de propósito general.
- Decodificación especulativa mediante MTP: aceptación de borradores de aproximadamente 70 % en código y 45 % en texto de razonamiento libre.
- Soporte de contexto largo: ventana nativa de 1 048 576 tokens, útil para documentos extensos y conversaciones multi-turno con historial grande.
- Compatibilidad con la API OpenAI (`/v1/models`, `/v1/chat/completions`) a través del servidor de llama.cpp.
- Capacidad multilingüe limitada a inglés y chino según los metadatos del modelo.
- Capacidad de visión: no incluida en este GGUF; requeriría exportar un mmproj desde el mismo checkpoint y pasarlo con `-mm`.
- Tool calling / function calling: no documentado explícitamente en la model card; no disponible como capacidad verificada.

## Casos de uso

- Procesamiento de documentos largos: con 1M de tokens de contexto, el modelo puede ingerir manuales técnicos, expedientes o bases de código completas en una sola pasada, y el prefill de 2000-2300 tokens/s permite rellenar un historial de 40K tokens en unos 18 segundos.
- Asistencia de código en local: la tasa de aceptación MTP del 70 % en código y la decodificación de 48-52 tokens/s lo hacen adecuado para autocompletado y revisión en un servidor propio con llama.cpp.
- Chat conversacional multi-turno con memoria larga: el prefix caching de llama.cpp reutiliza el contexto entre turnos, lo que abarata las respuestas de seguimiento en conversaciones con historial extenso.
- Despliegue en hardware de memoria unificada: encaja en equipos tipo DGX Spark (GB10, 121 GB) o estaciones con ~120 GB de memoria unificada, sin necesidad de GPUs con VRAM discreta masiva.
- Sustituto local de APIs en la nube: al exponer una API compatible con OpenAI, puede integrarse en pipelines existentes que ya usan `chat_completions` sin cambiar el código cliente.
- Investigación y evaluación de MoE: útil para estudiar el comportamiento de un MoE de 35B/3B activos con MTP y contexto de 1M en entornos controlados.
- Generación de texto en inglés y chino: para aplicaciones bilingües en esos dos idiomas, con la salvedad de que no hay soporte declarado para otros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta métricas de inferencia medidas en un DGX Spark (GB10, 121 GB de memoria unificada) con K/V q8_0 y contexto de 1 048 576:

| Metrica | Valor medido |
|---|---|
| Decodificacion (MTP draft 2) | 48-52 tokens/s |
| Aceptacion de borradores MTP (codigo) | 74 de 105 (~70 %) |
| Aceptacion de borradores MTP (razonamiento libre) | ~45 % |
| Prefill | 2000-2300 tokens/s |
| Tiempo de carga del modelo (NVMe) | 58 s |
| Memoria en uso a 1M contexto | ~107 GB de 121 GB |
| Memoria libre restante | ~13 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~107 GB en uso a 1M de contexto con K/V q8_0; con K/V f16 a 1M sube a ~117 GB y deja solo 1-4 GB libres, lo que arriesga la expulsión de páginas de pesos mapeadas con mmap.
- Hardware recomendado: equipo tipo GB10 con ~120 GB de memoria unificada (DGX Spark). A 768K de contexto con f16 quedan ~6 GB libres.
- GPU discretas: no se documenta su uso en GPUs con VRAM discreta; el tamaño del fichero (81,9 GB) exige agregar VRAM de varias GPUs o memoria unificada.
- Cabe en GPU de consumo: no, salvo configuraciones multi-GPU con al menos ~82 GB de VRAM agregada solo para los pesos, más margen para K/V.
- Opciones de despliegue: llama.cpp build b13005 o superior (probado en b13104, arm64 CUDA 13.5); el repo incluye `start.sh` como lanzador y `convert.sh` para reconstruir el GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 48-52 tokens/s de decodificación y 2000-2300 tokens/s de prefill en el hardware medido; el autor indica que draft 2 fue más rápido que draft 3 en una línea de expertos en CPU, y que draft 3 merece probarse.
- Disco: ~82 GB libres para el fichero del modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia cualitativa, esta conversión se posiciona frente a otras variantes GGUF del mismo modelo base (Qwen/Qwen4-35B-A3B-FP8) y frente a otros MoE de tamaño similar, pero no se aportan cifras de rendimiento de esos modelos.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-GGUF (esta ficha) | 35B totales / 3B activos | 1 048 576 | Apache-2.0 | GGUF Q8_0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo texto: la torre de visión del checkpoint original no está incluida en este GGUF; para visión hay que exportar un mmproj aparte.
- Idiomas limitados a inglés y chino según los metadatos; no hay soporte declarado para castellano.
- El GGUF es Q8_0, no FP8: la recuantización puede introducir una ligera pérdida de calidad respecto al checkpoint original, aunque la tabla PLE se conserva en BF16.
- Requiere llama.cpp b13005 o superior y transformers 5.x para la conversión; versiones anteriores fallan al cargar el tokenizer o al procesar las escalas de bloque 128x128.
- La capa MTP solo se activa con `--spec-type draft-mtp`; sin ese flag se omiten los tensores nextn y se pierde la decodificación especulativa.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos generativos; conviene validar salidas en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones de Qwen/Qwen4-35B-A3B-FP8.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (diciembre de 2026) sin validación comunitaria.
- A 1M de contexto con K/V f16 el margen de memoria es muy ajustado (1-4 GB), lo que puede degradar el rendimiento por expulsión de páginas de pesos.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Jlfn/Qwen4-35B-A3B-FP8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revisión 96ea0a85)
- llama.cpp releases (build b13104): https://github.com/ggml-org/llama.cpp/releases/download/b13104/llama-b13104-bin-ubuntu-cuda-13.5-arm64.tar.gz
- llama.cpp repositorio: https://github.com/ggml-org/llama.cpp
