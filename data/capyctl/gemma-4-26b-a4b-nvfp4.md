# capyctl/Gemma-4-26B-A4B-NVFP4

## Resumen

Gemma-4-26B-A4B-NVFP4 es una cuantización del modelo multimodal `google/gemma-4-26B-A4B-it` realizada por el usuario capyctl mediante NVIDIA Model Optimizer 0.47.0. El modelo base es un transformer de mezcla de expertos (MoE) de Google orientado a tareas image-text-to-text, con una ventana de contexto declarada de 131.072 tokens. Esta versión cuantizada reduce el peso de los pesos de 18,782 GB (build de referencia de NVIDIA) a 17,875 GB y disminuye la estimación de lectura de pesos por token de 5,592 GB a 3,208 GB, manteniendo el embedding de entrada, el router, las normas y el codificador visual en BF16.

La receta de cuantización es selectiva: los expertos enrutados (11.520 matrices en 30 capas × 128 expertos × 3 proyecciones) se almacenan en NVFP4 W4A4 con grupo 16 y escalas de bloque buscadas; el MLP denso, la atención y la cabeza de salida no atada se guardan en FP8 E4M3 W8A8 por tensor. Esta elección surge de una ablación de familia que mide la concordancia de siguiente token codicioso frente a la referencia BF16: 97,397 % con expertos NVFP4 y MLP/atención en BF16, 96,455 % si se cuantiza también el MLP denso, 95,512 % si se cuantiza solo la atención y 97,151 % con FP8 en ambos. La build final almacenada mide 97,177 %.

El interés actual de esta ficha reside en que documenta con mediciones reproducibles el rendimiento de un modelo MoE multimodal de 15.125 millones de parámetros reales en un único dispositivo GB10, comparando motores (vLLM 0.32.0 y SGLang 0.5.22) y estrategias de decodificación especulativa (MTP de Google y DFlash). Es un artefacto de ingeniería de despliegue más que un modelo nuevo, y su valor está en las recetas, las notas de construcción y las matrices de benchmarks publicadas junto al checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 15.125.138.736 (pesos reales en safetensors); el nombre comercial indica 26B-A4B |
| Parametros activos | A4B segun el nombre del modelo base; no se detalla el reparto exacto en la informacion disponible |
| Longitud de contexto | 131.072 tokens (contexto declarado) |
| Tipos de cuantizacion | NVFP4 W4A4 grupo 16 (expertos enrutados); FP8 E4M3 W8A8 por tensor (MLP denso, atencion, cabeza de salida); BF16 (embedding, router, normas, escalares de capa, vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tag 8-bit; compatible con endpoints) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 30 capas y 128 expertos por capa, del que se cuantizan las tres proyecciones de cada experto (11.520 matrices en total). La atención, el MLP denso y la cabeza de salida se mantienen en FP8, y la cabeza de salida está desatada (`tie_word_embeddings=false`), lo que anade pesos almacenados pero reduce a la mitad la lectura de pesos de la cabeza frente a una lectura BF16. El codificador visual y el embedding de entrada permanecen en BF16, de modo que el pipeline image-text-to-text conserva precision en la parte de vision.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base en la informacion proporcionada. La innovacion tecnica documentada es la propia receta de cuantizacion: busqueda de escalas de bloque para los expertos NVFP4, escalas FP32 escalares y escalas de entrada estaticas calibradas para las proyecciones FP8, y una declaracion de metadatos de KV cache en FP8 sin tensores de escala K/V calibrados para la atencion de texto. El autor justifica el layout con una ablacion de familia que compara variantes BF16, NVFP4 y FP8 midiendo concordancia de siguiente token codicioso, y advierte que la coincidencia exacta de redaccion codiciosa no es una prueba de ausencia de perdida, porque las salidas sin drafter cambian con la forma de ejecucion y, en vLLM, entre procesos.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el pipeline `image-text-to-text` y el tag `conversational`.
- Entrada de imagen y texto: el modelo base es multimodal y el codificador visual se conserva en BF16.
- Razonamiento y matematicas: la receta reporta 244/250 en GSM8K con el conjunto de 250 preguntas de test fijado.
- Tool calling / function calling: la receta reporta 30/30 en casos automaticos de llamada a funciones a traves del parser Gemma4.
- Soporte de decodificacion especulativa con MTP de Google (profundidad 3) y DFlash (anchura 8) en los motores evaluados.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en un unico dispositivo GB10: la receta vLLM 0.32.0 con MTP profundidad 3 alcanza 79,56 tokens/s en un flujo y 302,29 tokens/s agregados en 8 flujos, lo que permite servir un modelo MoE de 15,1 mil millones de parametros reales en hardware de clase workstation.
- Asistente conversacional con imagenes: al conservar el codificador visual en BF16 y una ventana de 131.072 tokens, el modelo puede gestionar conversaciones multi-turno que intercalan capturas, diagramas o documentos escaneados con texto largo.
- Automatizacion de agentes con herramientas: los 30/30 en casos de function calling con el parser Gemma4 lo hacen adecuado para orquestacion de tareas que requieren llamadas a APIs externas en pipelines de agentes.
- Razonamiento matematico asistido: el 244/250 en GSM8K con limite de 2.048 tokens de salida permite usar el modelo para resolucion de problemas aritmeticos en entornos de evaluacion o tutoria automatizada.
- Procesamiento de documentos largos con TTFT medido: con 24.000 tokens de entrada, el tiempo hasta el primer token es de 7,277 s en un flujo y 18,857 s en cuatro flujos con vLLM + MTP3, lo que hace viable el analisis de contratos o informes extensos con latencia acotada.
- Servicio de codigo con decodificacion especulativa: la receta NVIDIA oficial (vLLM, MTP profundidad 4) sobre SPEED-Bench coding es la referencia de comparacion del autor, de modo que el checkpoint puede sustituir a la build de NVIDIA en esa receta sin cambiar nada mas.
- Investigacion de cuantizacion: las notas de construccion con hashes SHA-256 y la ablacion de familia permiten reproducir la comparacion entre layouts NVFP4/FP8/BF16 para estudiar el impacto de la cuantizacion selectiva en modelos MoE.

## Benchmarks y rendimiento

Mediciones del autor en un unico GB10 con CapyCTL 0.1.12, TP1, `temperature: 0`, EOS normal, hasta 512 tokens de salida, tres rondas tras un calentamiento. Un flujo es decodificacion por peticion tras el primer token; 8 flujos es el total de tokens de completado dividido por el tiempo de pared de la ronda. TTFT de prompt largo medido a exactamente 24.000 tokens de entrada.

| Checkpoint y receta | 1 flujo, tokens/s | 8 flujos, tokens/s totales | TTFT 24k, 1 / 4 flujos | GSM8K | Tools |
|---|---:|---:|---|---|
| Este checkpoint, vLLM 0.32.0 + MTP de Google profundidad 3 | 79,56 | 302,29 | 7,277 / 18,857 s | 244/250 | 30/30 |
| Este checkpoint, SGLang 0.5.22 + DFlash anchura 8 | 72,04 | 254,05 | 5,348 / 13,836 s | 244/250 | 30/30 |
| Este checkpoint, SGLang + MTP de Google profundidad 3 | 62,24 | 278,11 | 5,227 / 13,760 s | 242/250 | 30/30 |
| Este checkpoint, vLLM, sin drafters | 58,53 | 216,26 | 6,540 / 16,373 s | 244/250 | 30/30 |
| Este checkpoint, SGLang, sin drafters | 56,99 | 210,78 | 5,414 / 13,402 s | 244/250 | 30/30 |
| Build NVFP4 de NVIDIA en SGLang 0.5.22 con sus ajustes de servicio a 131k, sin drafter | 29,47 | 167,67 | 5,738 / 14,221 s | 243/250 | 30/30 |
| NVFP4 de NVIDIA, vLLM, sin drafters | 29,73 | 164,89 | 7,129 / 17,779 s | 244/250 | 30/30 |
| NVFP4 de Unsloth, vLLM, sin drafters | 45,74 | 202,29 | 6,602 / 16,463 s | 244/250 | 30/30 |

Barrido completo de los ficheros de despliegue entregados (cinco rondas por concurrencia, tres por objetivo de contexto; prompts de objetivo 32k entre 32.300 y 32.451 tokens reales):

| Receta entregada | 1 flujo, tokens/s de decodificacion | 8 flujos, tokens/s agregados | TTFT objetivo 32k | Listo en frio / en caliente |
|---|---:|---:|---:|---|
| vLLM MTP3 | 76,36 | 297,10 | 13,118 s | 261,79 / 184,99 s |
| SGLang DFlash8 | 71,69 | 255,15 | 7,836 s | 148,99 / 120,67 s |

El autor senala que el mejor resultado vLLM MTP3 es 2,7 veces la decodificacion de un flujo de la referencia y 1,8 veces su throughput a ocho flujos, aunque los ajustes de motor y drafter difieren. Una respuesta de GSM8K equivale a 0,4 puntos porcentuales y los resultados no establecen una ventaja de precision. La comparacion bajo recetas de otros publicadores (receta oficial DGX Spark de NVIDIA con vLLM y MTP profundidad 4 sobre SPEED-Bench coding) queda truncada en la informacion disponible en el valor 81 para el checkpoint propio.

## Requisitos de hardware

- VRAM estimada: el payload de tensores es de 17,875 GB en decimal; a ello hay que sumar activaciones, trafico de KV cache, buffers temporales y estado de capas no incluido en la estimacion de lectura de pesos. No es una cifra de VRAM total medida.
- GPU recomendadas: el autor mide exclusivamente en un GB10 (DGX Spark). No hay datos de A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el formato NVFP4 requiere soporte de cuantizacion de 4 bits con escalas de bloque y FP8, disponible en arquitecturas recientes de NVIDIA, pero no se documenta en la ficha.
- Opciones de despliegue: vLLM 0.32.0 y SGLang 0.5.22, ambos con decodificacion especulativa MTP de Google (profundidad 3) o DFlash (anchura 8); CapyCTL 0.1.12 como capa de servicio en las mediciones. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 79,56 tokens/s en un flujo y 302,29 tokens/s agregados en ocho flujos con vLLM + MTP3; 76,36 y 297,10 tokens/s con los ficheros de despliegue entregados. TTFT de 13,118 s con prompts de aproximadamente 32k tokens en vLLM MTP3 y 7,836 s en SGLang DFlash8. Tiempo de arranque listo en frio de 261,79 s (vLLM) y 148,99 s (SGLang).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Throughput 8 flujos (GB10) |
|---|---|---|---|---|---|
| capyctl/Gemma-4-26B-A4B-NVFP4 | 15,125 mil millones (pesos reales) | 131.072 | NVFP4 expertos + FP8 denso/atencion/cabeza | Apache 2.0 | 302,29 tokens/s (vLLM MTP3) |
| Build NVFP4 de NVIDIA (referencia `a19cfe00`) | mismo base | 131.072 | NVFP4 expertos, resto BF16 | Apache 2.0 (heredada del base) | 167,67 tokens/s (SGLang) / 164,89 (vLLM) |
| NVFP4 de Unsloth | mismo base | no disponible | NVFP4 | Apache 2.0 (heredada del base) | 202,29 tokens/s (vLLM) |

Las tres variantes comparten el modelo base `google/gemma-4-26B-A4B-it` y la licencia Apache 2.0; la diferencia esta en el layout de cuantizacion y en los ficheros de despliegue. El checkpoint de capyctl reporta mayor throughput que las otras dos builds en las recetas medidas por el autor, con la salvedad de que los ajustes de motor y drafter no son identicos entre filas.

## Limitaciones y advertencias

- Las cifras de rendimiento son comparaciones de recetas, no aceleraciones atribuibles solo al checkpoint; los ajustes de motor y drafter difieren entre filas.
- La concordancia de siguiente token codicioso frente a BF16 es del 97,177 % en la build final, lo que implica divergencias respecto al modelo original en aproximadamente 3 de cada 100 tokens.
- La coincidencia exacta de redaccion codiciosa no se considera una prueba de ausencia de perdida: las salidas sin drafter cambian con la forma de ejecucion y, en vLLM, entre procesos.
- Una respuesta de GSM8K equivale a 0,4 puntos porcentuales; los resultados no demuestran una ventaja de precision frente a otras builds.
- La estimacion de lectura de pesos por token (3,208 GB) excluye activaciones, trafico de KV, buffers temporales y reutilizacion de cache o lote; no es un modelo completo de trafico del motor ni un ancho de banda medido.
- La KV cache declara metadatos FP8 pero no incluye tensores de escala K/V calibrados para la atencion de texto.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base en la informacion proporcionada.
- Las mediciones se limitan a un unico dispositivo GB10; no hay datos de otras GPUs ni de despliegues multi-GPU.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones de uso comercial de Gemma-4 en la ficha oficial de Google antes de produccion.
- El repositorio tiene 73 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/capyctl/Gemma-4-26B-A4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Notas de construccion y hashes SHA-256: https://github.com/edurdias/capyctl-recipes/blob/main/vllm/gemma-4-26b-a4b-capyctl-nvfp4-gb10/convert/NOTES.md
- Ablacion de familia (resumen de resultados): https://github.com/edurdias/capyctl-recipes/blob/main/comparisons/gemma-4-26b-a4b-nvfp4-builds-gb10/tensors/ablation/results/summary.md
- Matriz final de benchmarks: https://github.com/edurdias/capyctl-recipes/blob/main/comparisons/gemma-4-26b-a4b-nvfp4-builds-gb10/bench/final-matrix.json
- Repositorio CapyCTL: https://github.com/edurdias/capyctl
