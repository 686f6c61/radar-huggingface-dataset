# mbrown-uno/Qwen4-35B-A3B-MLX-4bit-mtp

## Resumen

Qwen4-35B-A3B-MLX-4bit-mtp es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario mbrown-uno (Unosquare) para su ejecucion en Apple Silicon. El modelo parte de los pesos ya cuantizados de Unsloth y anade la cabeza nativa de prediccion multi-token (MTP) procedente de la build oQ4e de mlx-community, de modo que el runtime omlx pueda aplicar decodificacion especulativa Lightning MTP. Es, por tanto, un artefacto de despliegue mas que un modelo entrenado desde cero: no se modifican los pesos del modelo base, solo se fusionan tensores y entradas de configuracion.

El modelo base es un MoE multimodal de Qwen con 55.964.571.376 parametros totales en safetensors, de los cuales aproximadamente 3.000 millones estan activos por token (designacion A3B). Acepta entrada de texto e imagen y declara una ventana de contexto de 1 millon de tokens. La cuantizacion emplea 4 bits con grupo de 64 para el grueso de los pesos, 8 bits para embeddings, atencion y hyper-connections, y mantiene la tabla n-gram de 12,8 GB en SSD mediante mmap.

La relevancia de esta publicacion es practica: permite ejecutar un MoE multimodal de gran contexto en un Mac con memoria unificada, con 22,5 GB de pesos cargados en memoria y velocidades de 107-159 tokens por segundo en un M5 Max de 128 GB. Incluye correcciones especificas para que el checkpoint cargue en omlx 0.8.5, que la version publicada por Unsloth no supera tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4), con cabeza MTP y tabla n-gram; pesos en formato MLX |
| Parametros totales | 55.964.571.376 |
| Parametros activos | Aproximadamente 3.000 millones (designacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (segun model card) |
| Tipos de cuantizacion | 4 bits g64 para el cuerpo; 8 bits en embeddings, atencion y hyper-connections; cabeza MTP con atencion y experto compartido en 8 bits, expertos enrutados en 4 bits, RMSNorm en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 35,4 GB |
| Entrada | Texto e imagen (pipeline image-text-to-text) |
| Runtime requerido | omlx >= 0.8.5 con Trust Remote Code |
| Memoria en ejecucion | 22,5 GB de pesos con tabla n-gram en SSD, mas KV cache |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal: incorpora una torre de vision y procesa texto e imagen. La variante aqui publicada no reentrena nada; toma los shards de `unsloth/Qwen4-35B-A3B-MLX-4bit` sin cambios byte a byte y les injerta la cabeza MTP del checkpoint `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` (76 tensores, 486 MB). La cabeza MTP anade prediccion multi-token para decodificacion especulativa: el modelo auxiliar propone varios tokens y el modelo principal los valida, aceptando entre el 65 % y el 84 % de los borradores.

La innovacion tecnica del artefacto esta en dos ajustes de compatibilidad. Primero, se anaden 80 entradas `block_inject_weight` a la configuracion de cuantizacion: mlx-lm guarda las 4 filas de inyeccion de cada bloque hyper-connection dentro de `input_mix_weight_down` (260 = 256 + 4 filas), y omlx 0.8.5 las separa al cargar pero no encontraba sus bits, construyendo una capa de 4 bits para datos de 8 bits y fallando con un error de forma. Segundo, las normas RMS de la cabeza MTP se reescriben en la convencion de mlx-lm (`1 + weight`) en F32, ya que el checkpoint donante almacena el peso plano y, sin esta conversion, todos los borradores de la cabeza se rechazan. Ademas, la tabla n-gram de 12,8 GB se lee desde SSD por mmap (`qwen4_ple_ssd_offload`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1 millon de tokens.
- Comprension de imagenes (pipeline image-text-to-text) mediante torre de vision.
- Decodificacion especulativa MTP con aceptacion del 65-84 % de tokens borrador y salida identica a la decodificacion greedy sin MTP.
- Razonamiento y generacion de codigo (validado con prompts de funciones Python en las pruebas de velocidad).
- Procesamiento de documentos largos y resumenes de logs (probado con prompts de resumen de logs).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en Mac: el modelo genera funciones Python a 159,4 tokens por segundo con MTP activo en un M5 Max, lo que permite integrarlo en editores y flujos de autocompletado sin conexion a la nube.
- Analisis de imagenes y texto combinados: al aceptar entrada image-text-to-text, sirve para transcribir capturas, describir diagramas o responder preguntas sobre documentos escaneados en local.
- Procesamiento de documentos de gran extension: con 1 millon de tokens de contexto, puede resumir o consultar manuales tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Resumen de logs y diagnostico de sistemas: las pruebas de la model card incluyen prompts de resumen de logs a 130,4 tokens por segundo con MTP, adecuado para pipelines de observabilidad en estaciones de trabajo Apple.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion y resultados de herramientas extensos sin truncar, aunque el soporte de tool calling no esta documentado.
- Desarrollo y evaluacion de tecnicas de decodificacion especulativa: el checkpoint sirve como banco de pruebas reproducible de MTP en omlx, con metricas de aceptacion y KLD publicadas frente a BF16.
- Inferencia privada en hardware de escritorio: al ejecutarse integramente en Apple Silicon con pesos de 22,5 GB en memoria, permite desplegar un MoE multimodal sin GPU dedicada ni envio de datos a terceros.

## Benchmarks y rendimiento

Divergencia KL frente a BF16 `Qwen/Qwen4-35B-A3B` en 65.472 posiciones (WikiText-2 raw, 64 ventanas de 1.024 tokens), con perplexity BF16 de 8,109:

| Build | KLD media | Mediana | p90 | p99 | Acuerdo top-1 | Perplexity vs BF16 |
|---|---|---|---|---|---|---|
| Este repo (pesos Unsloth) | 0,0553 | 0,0189 | 0,118 | 0,607 | 90,53 % | +0,21 % |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 0,0655 | 0,0236 | 0,138 | 0,731 | 89,88 % | +0,31 % |

Velocidad en M5 Max de 128 GB con omlx 0.8.5, decodificacion greedy, mediana de 3 ejecuciones, 245-400 tokens generados:

| Prompt | Este repo, MTP off | Este repo, MTP on | oQ4e, MTP off | oQ4e, MTP on |
|---|---|---|---|---|
| Codigo (funcion Python) | 110,4 | 159,4 | 109,6 | 143,4 |
| Prosa (~250 palabras) | 109,5 | 126,9 | 109,2 | 126,8 |
| Resumen de logs | 107,7 | 130,4 | 105,2 | 121,9 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: 22,5 GB de pesos cargados con la tabla n-gram en SSD, mas el KV cache; el repo ocupa 35,4 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada; las mediciones publicadas corresponden a un M5 Max de 128 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; no hay datos de despliegue en CUDA.
- Almacenamiento: se recomienda SSD interno, ya que la tabla n-gram de 12,8 GB se lee por mmap; desactivar `qwen4_ple_ssd_offload` la carga en RAM a cambio de mas memoria.
- Despliegue: runtime omlx >= 0.8.5 con Trust Remote Code activado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 107-159 tokens por segundo en M5 Max de 128 GB segun el tipo de prompt y MTP; latencia del primer token no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B MLX 4-bit + MTP) | 55,96 B totales, ~3 B activos | 1M | 4/8 bits MLX | Apache-2.0 | KLD media 0,0553; 159,4 tok/s en M5 Max con MTP |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | Mismo modelo base | 1M | 4 bits (oQ) | Apache-2.0 | KLD media 0,0655; 143,4 tok/s en M5 Max con MTP |
| unsloth/Qwen4-35B-A3B-MLX-4bit | Mismo modelo base | 1M | 4 bits g64 | Apache-2.0 | Sin cabeza MTP; falla al cargar en omlx 0.8.5 segun la model card |
| Qwen/Qwen4-35B-A3B (BF16) | 55,96 B totales, ~3 B activos | 1M | BF16 | Apache-2.0 | Referencia de calidad; perplexity 8,109 en WikiText-2 |

## Limitaciones y advertencias

- Artefacto de cuantizacion, no un modelo nuevo: hereda todos los sesgos y limitaciones del Qwen4-35B-A3B original, sobre los que no se aporta informacion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- La cuantizacion de 4 bits introduce una divergencia medible frente a BF16 (KLD media 0,0553, acuerdo top-1 del 90,53 %), aceptable para uso local pero no identica al modelo completo.
- Dependencia estricta de omlx >= 0.8.5 y de Trust Remote Code; otros runtimes MLX pueden no cargar el checkpoint por las entradas `block_inject_weight` y la convencion de normas de la cabeza MTP.
- Solo probado en Apple Silicon; no hay datos de funcionamiento en CUDA ni en GPUs dedicadas.
- La tabla n-gram en SSD exige almacenamiento interno y anade dependencia de E/S; en discos externos el rendimiento puede degradarse.
- Idiomas soportados, soporte de tool calling y modo thinking no estan documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos de Unsloth y mlx-community, todos declarados Apache-2.0.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mbrown-uno/Qwen4-35B-A3B-MLX-4bit-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos MLX de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit
- Checkpoint donante de la cabeza MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Runtime omlx: https://github.com/jundot/omlx
