# millrace-ai/qwenpu-bonsai

## Resumen

Bonsai–QwenPU 27B es un checkpoint experimental publicado por millrace-ai que combina un modelo de lenguaje Bonsai-27B cuantizado en Q1_0 con un procesador RISC-V vectorial embebido dentro del propio archivo GGUF. El modelo base es prism-ml/Bonsai-27B-gguf, una arquitectura `qwen35` de 26.895.998.464 elementos tensoriales, anchura oculta 5.120 y 64 bloques de lenguaje, a la que se le anaden coeficientes de circuito disperso y snapshots de un "guest" (invitado) de 3 tokens de historias.

La propuesta tecnica es inusual: el decodificador parcheado ejecuta 23 subcapas activas del circuito como nodos GGML respaldados por CUDA dentro del forward pass del modelo de lenguaje. El checkpoint resultante pesa 3,825 GB y fue validado en una GTX 1080 (Pascal, `sm_61`) con 5.403 MiB de VRAM pico durante una ejecucion de 3 tokens. El guest stories260K produce la secuencia `Once upon a` a partir del prefijo fijo `Run<tool_call></tool_call>`.

Es relevante ahora porque demuestra un patron de co-diseno hardware-software dentro de un artefacto de modelo, pero tambien porque rompe la compatibilidad con el ecosistema estandar: requiere una build parcheada de Prism llama.cpp y es incompatible con llama.cpp stock, LM Studio y Ollama. No es un modelo de proposito general para produccion, sino una pieza de investigacion reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen35` con circuito RISC-V vectorial integrado en CUDA |
| Parametros totales | 26.917.758.976 elementos tensoriales (26.895.998.464 base + 21.760.512 de circuito y guest) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens declarados en la cabecera GGUF |
| Tipos de cuantizacion | Q1_0 (host de lenguaje) e int4 (pesos del guest stories260K) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (854 tensores) |

## Arquitectura y entrenamiento

El host de lenguaje es un transformer `qwen35` con 64 bloques, hidden width 5.120 y 17.408 filas de FFN por bloque, cuantizado a Q1_0. Sobre esa base, el exportador anade coeficientes de circuito disperso y snapshots nombrados del guest, incluyendo el estado inicial de programa y maquina y los pesos int4 del modelo stories260K. El exportador verifico igualdad byte a byte de los 851 tensores originales y de las entradas de metadatos del GGUF base.

El decodificador parcheado ejecuta 23 subcapas activas del circuito como nodos GGML personalizados con respaldo CUDA, agrupadas en 13 bloques por el emisor de capa estandar fijado. Las coordenadas retenidas del circuito contribuyen a la normalizacion residual del modelo de lenguaje, de modo que bytes tensoriales identicos pueden producir logits distintos. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO para el modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva sobre el host Bonsai-27B en Q1_0.
- Ejecucion de un programa RISC-V vectorial embebido dentro del forward pass CUDA del modelo.
- Generacion de historias a nivel de juguete mediante el guest stories260K (3 tokens validados: `Once upon a`).
- Soporte de etiquetas think y tool calling a nivel de formato de prompt (el prefijo de validacion usa `Run<tool_call></tool_call>`), aunque no hay evidencia de uso funcional de herramientas.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o thinking mode funcional: no disponible.

## Casos de uso

- Investigacion en co-diseno modelo-hardware: permite estudiar como un circuito RISC-V embebido interactua con la normalizacion residual de un transformer de 27B, usando el checkpoint y el validador como referencia reproducible.
- Reproduccion de resultados experimentales: el manifest y los ELFs permiten regenerar las trazas de referencia y verificar igualdad byte a byte del GGUF exportado.
- Docencia sobre formatos GGUF no estandar: sirve para ilustrar como se anaden tensores personalizados y nodos GGML a un checkpoint existente sin romper la integridad de los tensores originales.
- Pruebas de portabilidad CUDA en hardware antiguo: validado en GTX 1080 (`sm_61`), util para entornos con GPUs Pascal y presupuesto de VRAM reducido (5.403 MiB pico).
- Verificacion de cadenas de suministro de modelos: los hashes SHA-256 y el manifest permiten auditar procedencia de pesos y binarios.
- Desarrollo de runtimes alternativos: el checkpoint y las trazas sirven como banco de pruebas para implementar decodificadores compatibles con nodos GGML personalizados.
- Prototipado de agentes con tool calling: el prefijo `Run<tool_call></tool_call>` puede usarse para experimentar con formatos de invocacion, aunque sin garantias de calidad en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento son las validaciones de ejecucion del circuito:

| Prueba | Resultado en GTX 1080 |
|---|---|
| Hasta el primer producto matriz-vector | 3.252 tokens de traza coincidentes |
| 1 token stories260K | `Once`, 51.187 tokens de traza coincidentes |
| 3 tokens stories260K | `Once upon a`, 150.405 tokens de traza coincidentes, 618 tokens de traza/s en bucle nativo, 246,9 s de tiempo de sonda |
| Memoria, ejecucion de 3 tokens | 5.403 MiB VRAM pico muestreada (1.192 MiB de linea base), 4,80 GiB RSS pico del arbol de procesos |
| Estado del host | Cache y posicion de texto de Bonsai sin cambios durante el circuito |
| Mutacion de coeficiente | Salida `8` pasa a `0`; restaurar el coeficiente restaura la traza exacta |
| Comparacion con Bonsai original | IDs greedy coincidentes con diferencia absoluta maxima de logits de ~0,106 en reposo y ~0,107 tras el handoff |

## Requisitos de hardware

- VRAM estimada para inferencia: 5.403 MiB pico medidos en la ejecucion de 3 tokens sobre GTX 1080; el modelo original completo QwenPU requeria 40 GB para cargar modelo y procesador juntos, y la demo solo-procesador cabia en 24 GB.
- GPU recomendadas: GTX 1080 (Pascal, `sm_61`) es la plataforma validada; no hay datos para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, al menos en GTX 1080 con la build parcheada; no hay validacion en otras consumer.
- Opciones de despliegue: exclusivamente Prism llama.cpp parcheado para Windows CUDA (build v0.1.0). llama.cpp stock, LM Studio y Ollama son incompatibles con este formato.
- Latencia y throughput: 618 tokens de traza/s en bucle nativo y 246,9 s de tiempo de sonda para 3 tokens en GTX 1080; no se dispone de throughput de generacion de texto del host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| millrace-ai/qwenpu-bonsai | 26,9B elementos | 262.144 | Q1_0 + int4 guest | Apache 2.0 | GGUF en HF, requiere runtime parcheado |
| prism-ml/Bonsai-27B-gguf | 26,9B elementos | 262.144 | Q1_0 | no disponible | GGUF en HF, runtime estandar |
| millrace-ai/qwenpu-bonsai-27b-stock-prism | no disponible | no disponible | no disponible | no disponible | GGUF en HF, Prism sin modificar |
| Qwen3.5-4B UD-IQ2_M (mencionado) | ~4B | no disponible | IQ2_M | no disponible | GGUF en HF |

La comparativa de rendimiento frente a alternativas no esta disponible: no hay benchmarks publicados para ninguno de estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una build parcheada de Prism llama.cpp; llama.cpp stock, LM Studio y Ollama no pueden cargar este formato.
- La validacion funcional se limita a 3 tokens del guest stories260K; no hay evidencia de generacion de texto util a escala.
- El guest es un modelo de juguete (stories260K, int4) y no debe confundirse con las capacidades del host Bonsai-27B.
- Las coordenadas del circuito alteran la normalizacion residual, por lo que los logits difieren del Bonsai original (diferencias de ~0,106-0,107), lo que puede afectar a la reproducibilidad.
- No hay datos publicados de sesgos, tasas de alucinacion ni evaluacion multilingue.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero la dependencia de un runtime parcheado y la falta de benchmarks impiden recomendarlo para produccion.
- El checkpoint esta pensado para Windows CUDA; no hay validacion en Linux, ROCm ni otros backends.
- El manifest debe mantenerse junto al GGUF para ejecutar el validador; sin el, la verificacion de integridad no es posible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/millrace-ai/qwenpu-bonsai
- Modelo base: https://huggingface.co/prism-ml/Bonsai-27B-gguf
- GGUF base fijado: https://huggingface.co/prism-ml/Bonsai-27B-gguf/blob/f10afb355f104535e3e3e98cf7ab7795c72bd292/Bonsai-27B-Q1_0.gguf
- Model card stock Prism: https://huggingface.co/millrace-ai/qwenpu-bonsai-27b-stock-prism
- Release original en GitHub: https://github.com/tim-osterhus/qwenpu-bonsai/releases/tag/v0.1.0
- Guia de build y ejecucion en Windows: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/docs/REPRODUCE.md
- Identidad del runtime: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/results/forward/release-v0.1/runtime-identity.json
- Procedencia del guest: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/guests/README.md
- Informe de validacion de historias: https://github.com/tim-osterhus/qwenpu-bonsai/blob/v0.1.0/results/forward/release-v0.1/validation.json
- Verificacion en cuatro hosts: https://github.com/tim-osterhus/qwenpu-bonsai/blob/d1bdc3f10e405494ee59f0f05262d2f476ac1204/results/forward/standard-layer/evidence-snapshot.json
- Requisitos de hardware del QwenPU original: https://github.com/divagr18/QwenPU/blob/6e2767aaa59b69ea03300c0a5199d7b36debbe50/README.md
