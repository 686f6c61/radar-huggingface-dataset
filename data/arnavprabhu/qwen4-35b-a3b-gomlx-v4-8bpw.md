# arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-8bpw

## Resumen

Qwen4-35B-A3B-GoMLX-V4-8bpw es una cuantizacion de 8 bits por peso (8-bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario arnavprabhu mediante su motor de inferencia GoMLX. El checkpoint conserva tanto la torre de vision del VLM original como la cabeza especulativa MTP (multi-token prediction), y esta empaquetado en formato propietario `gomlx_sym_block_int` (W8S, grupo de 128, transformada de Hadamard FWHT-128 fusionada). El objetivo es ofrecer una version casi sin perdida del modelo base que pueda ejecutarse de forma eficiente sobre Apple Silicon con Metal 4 y aceleracion NAX.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 31.470.148.243 parametros totales segun los safetensors del repo, del cual solo un subconjunto (3B, segun el sufijo A3B) se activa por token. Resuelve tareas de generacion de texto, razonamiento y comprension de imagen y texto, y esta pensado para despliegues en hardware de consumo Apple de gama alta. La relevancia de esta ficha radica en que es una cuantizacion de 8 bits con perdida de calidad medida muy baja (KLD 0.0238, top-1 del 94.3 % frente al profesor BF16) y con un tamano en disco de 59.95 GB, inferior al de alternativas como Unsloth Q8_0 o oQ8h-mtp.

La licencia es Apache 2.0, heredada del modelo base, y el checkpoint se distribuye en safetensors dentro de un repo de 60.0 GB. Esta pensado especificamente para Mac con 96 GB de RAM o mas y chips M5/M6 con Metal 4 NAX, aunque la model card indica compatibilidad con la familia M1-M6. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de pesos optimizada para un runtime concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal image-text-to-text; el checkpoint conserva la torre de vision y la cabeza MTP |
| Parametros totales | 31.470.148.243 (segun safetensors del repo) |
| Parametros activos | 3B (indicado por el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8S (8 bits por peso, cuantizacion simetrica por bloques, GS=128, FWHT-128 fusionada, sin zero-point ni bias) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato `gomlx_sym_block_int` (requiere GoMLX para su carga) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 31.470 millones de parametros totales y aproximadamente 3.000 millones activos por token, con capacidad multimodal de entrada imagen-texto y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Esta ficha no entrena el modelo: aplica una cuantizacion post-entrenamiento de 8 bits por peso sobre los pesos del Qwen4-35B-A3B original, preservando la torre de vision y la cabeza MTP. La tecnica empleada es `gomlx_sym_block_int` (W8S), que agrupa los pesos en bloques de 128 elementos, aplica una transformada rapida de Walsh-Hadamard (FWHT-128) fusionada en registro y usa cuantizacion simetrica sin zero-point ni bias, lo que elimina la sobrecarga de metadatos por bloque.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, fases de RLHF o DPO) en la informacion proporcionada. La model card de esta cuantizacion no documenta el proceso de calibracion mas alla de indicar que se midio contra el profesor BF16 exacto sobre 2.040 tokens estrictamente reservados. La innovacion destacable del checkpoint es la combinacion de FWHT-128 fusionada con cuantizacion simetrica por bloques, que segun el autor reduce el KLD frente a GGUF Q8_0 (0.0238 frente a 0.0246) con un tamano ligeramente inferior (59.95 GB frente a 59.99 GB) y un prefill 1.42 veces mas rapido (1.767 frente a 1.247 tok/s).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y otros idiomas (etiqueta multilingual).
- Razonamiento y respuesta a preguntas sobre imagenes: el checkpoint conserva la torre de vision del VLM original (pipeline image-text-to-text).
- Decodificacion especulativa mediante la cabeza MTP preservada, que acelera la generacion al proponer varios tokens por paso.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Capacidades multilingues limitadas a los idiomas del modelo base (en, zh y otros no especificados).
- No se documenta soporte de audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede recibir capturas de pantalla, documentos escaneados o fotografias y responder preguntas sobre ellos, aprovechando la torre de vision preservada y los 96 GB de RAM recomendados para mantener el checkpoint completo en memoria unificada.
- Analisis de documentos tecnicos con imagenes: ingenieros pueden enviar diagramas, esquemas o tablas escaneadas y pedir explicaciones o resumenes, gracias a la combinacion de entrada image-text-to-text y generacion de texto del modelo base.
- Desarrollo de agentes autonomos en estaciones de trabajo Apple: la cabeza MTP y el soporte de tool calling permiten construir pipelines de razonamiento multi-paso que invocan funciones externas, con inferencia local sin depender de la nube.
- Prototipado de aplicaciones VLM en Apple Silicon: desarrolladores que quieran validar una app de vision-lenguaje antes de pasar a produccion pueden servir el modelo con `omlx serve`, que expone APIs compatibles con OpenAI y Anthropic en localhost:8000.
- Generacion de codigo asistida en local: el modelo base soporta generacion de codigo y el checkpoint permite ejecutarlo en un Mac de 96 GB o mas, util para entornos con requisitos de privacidad que impiden enviar codigo a APIs externas.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible para estudiar el efecto de la cuantizacion W8S con FWHT-128 frente a GGUF Q8_0 y MLX Q8, con metricas de KLD y top-1 publicadas sobre 2.040 tokens reservados.
- Atencion al cliente multilingue en ingles y chino: el soporte de ambos idiomas y la ventana de contexto del modelo base (no disponible) permiten gestionar conversaciones multi-turno, aunque el despliegue queda restringido a hardware Apple compatible.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se midieron en un Apple M5 Pro de 64 GB (GPU de 20 nucleos, Metal 4 NAX) contra el profesor BF16 exacto sobre 2.040 tokens estrictamente reservados. No son benchmarks estandar (MMLU, HumanEval, GSM8K) sino metricas de fidelidad de cuantizacion (KLD, top-1) y velocidad.

| Modelo | Tamano | KLD medio | KLD P99 | Top-1 | Prefill | Decode |
|---|---:|---:|---:|---:|---:|---:|
| GoMLX V4-8bpw (este) | 59.95 GB | 0.0238 (A16: 0.0225) | 0.210 | 94.3 % (A16: 94.8 %) | 1.767 tok/s | 47.1 tok/s |
| oQ8h-mtp | 61.07 GB | 0.0214 | 0.197 | 94.4 % | 1.622 tok/s | 54.6 tok/s |
| MLX Q8 (gs=64) | 61.21 GB | 0.0235 | 0.199 | 94.2 % | 1.488 tok/s | 49.6 tok/s |
| Unsloth Q8_0 (GGUF, solo texto) | 59.99 GB | 0.0246 | 0.233 | 94.0 % | 1.247 tok/s | 52.6 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 59.95 GB de pesos en disco; la model card recomienda 96 GB o mas de memoria unificada en Mac para cargar el modelo completo.
- GPU recomendadas: Apple Silicon M1 a M6, con rendimiento optimizado para M5 y M6 con Metal 4 NAX; las metricas publicadas se obtuvieron en un M5 Pro de 64 GB.
- No cabe en GPU de consumo NVIDIA (RTX 4090 con 24 GB) ni en Mac con menos de 96 GB de RAM unificada.
- Opciones de despliegue: el runtime propietario GoMLX (clonar el repositorio, `make install`, descargar con `huggingface-cli` y servir con `omlx serve`). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el formato `gomlx_sym_block_int` requiere el motor GoMLX.
- Latencia y throughput medidos: prefill de 1.767 tok/s y decode de 47.1 tok/s en un M5 Pro de 64 GB con Metal 4 NAX.
- El servidor `omlx serve` expone APIs compatibles con OpenAI y Anthropic en http://localhost:8000, con interfaz web en /admin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD / top-1) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GoMLX V4-8bpw (este) | 31.47B totales, 3B activos | no disponible | 0.0238 / 94.3 % | 59.95 GB | Apache 2.0 | Hugging Face, requiere GoMLX |
| oQ8h-mtp | mismo base | no disponible | 0.0214 / 94.4 % | 61.07 GB | Apache 2.0 (base) | Hugging Face, runtime oMLX |
| MLX Q8 (gs=64) | mismo base | no disponible | 0.0235 / 94.2 % | 61.21 GB | Apache 2.0 (base) | Hugging Face, runtime MLX |
| Unsloth Q8_0 (GGUF) | mismo base | no disponible | 0.0246 / 94.0 % | 59.99 GB | Apache 2.0 (base) | Hugging Face, runtime llama.cpp |

Las cuatro alternativas cuantizan el mismo modelo base Qwen4-35B-A3B, por lo que la comparacion relevante es de tamano, fidelidad y velocidad de inferencia, no de capacidades. El checkpoint GoMLX destaca por su prefill (1.767 tok/s, el mas alto del grupo de 8 bits) y por conservar vision y MTP, mientras que Unsloth Q8_0 es solo texto. oQ8h-mtp obtiene mejor KLD y mejor decode, a costa de 1.12 GB mas de disco.

## Limitaciones y advertencias

- El checkpoint solo es cargable con el motor GoMLX; no funciona con llama.cpp, Ollama, vLLM, TGI ni MLX estandar, lo que limita su portabilidad.
- Requiere hardware Apple Silicon con 96 GB o mas de RAM unificada; no es desplegable en GPUs NVIDIA ni en Mac de menor memoria.
- Los benchmarks publicados son metricas de fidelidad de cuantizacion (KLD, top-1) sobre 2.040 tokens reservados, no evaluaciones estandar de capacidad; no hay datos de MMLU, HumanEval o GSM8K.
- El modelo base puede presentar sesgos y alucinaciones no documentados en esta ficha; la cuantizacion a 8 bits introduce una perdida adicional medible (KLD 0.0238) que puede afectar a tareas sensibles a la precision.
- Idiomas soportados limitados a los del modelo base (en, zh y multilingual no especificado); el rendimiento en castellano no esta documentado.
- El autor del checkpoint (arnavprabhu) no es el desarrollador del modelo base; la licencia Apache 2.0 se hereda del modelo Qwen original, pero conviene verificar los terminos del modelo base para uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de las metricas publicadas.
- El proceso de calibracion de la cuantizacion no esta documentado en detalle; solo se indica que se midio contra el profesor BF16 sobre tokens reservados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificacion de cuantizacion SYM_BLOCK_INT: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Servidor upstream oMLX: https://github.com/jundot/omlx
- Variante GoMLX V4-2bpw: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-2bpw
- Variante GoMLX V4-4bpw: https://huggingface.co/arnavprabhu/Qwen4-35B-A3B-GoMLX-V4-4bpw
