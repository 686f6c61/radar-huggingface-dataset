# loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom

## Resumen

`loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom` es un paquete de despliegue para el runtime Loom (ROCm/hrx-system) que empaqueta el checkpoint GGUF `Swift-Qwen4-35B-A3B-Uncensored-Heretic-UD-Q4_K_XL` (dos ficheros, numerados 00001-of-00002 y 00002-of-00002), derivado de una variante "uncensored" del modelo Qwen de 35B con arquitectura MoE de 3B de parametros activos. El paquete lo publica el usuario `loom-draft` y contiene los programas `.loom` y la tarjeta `model.json` generados con la herramienta `loom-port`, sin intervencion de un LLM en el proceso de generacion.

Su relevancia es acotada pero tecnica: no es un modelo nuevo, sino una distribucion optimizada para ejecutar el GGUF en GPU AMD Strix Halo mediante el runtime Loom, con una API compatible con OpenAI (`/v1/chat/completions`). El autor publica mediciones comparativas frente a llama.cpp ROCm en el mismo hardware, mostrando ventajas de decodificacion (hasta +14 % en contexto de 32k) pero una desventaja severa en prefill (hasta -78 %). El paquete se publica como borrador de runtime y requiere una version concreta de `loom-serve` compilada desde el commit `85a695125d` de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun el nombre del modelo base (Qwen, 35B-A3B); detalles internos no disponibles |
| Parametros totales | 35B (segun nomenclatura del checkpoint base) |
| Parametros activos | 3B (segun nomenclatura del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (limite configurado en el preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Modelo base | OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF |
| Concurrencia | 1 peticion simultanea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base mas alla de lo que indica su nombre: un transformer con mezcla de expertos (MoE) de 35B de parametros totales y 3B activos por token, de la familia Qwen. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El sufijo "Uncensored-Heretic" sugiere un ajuste fino orientado a eliminar filtros de contenido, pero no se aporta informacion sobre el proceso de entrenamiento ni sobre los datos utilizados.

La innovacion tecnica relevante de este paquete no esta en el modelo, sino en el runtime: Loom compila los kernels especificos para la GPU AMD Strix Halo y sirve el GGUF con un pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`). El autor indica que no se aplica decodificacion especulativa (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto). El paquete no incluye pruebas de correccion de kernels ni comparacion token a token frente a llama.cpp (las puertas `kernel_tests`, `golden` y `compare` figuran sin evidencia).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con soporte de documentos largos (hasta 32k medidos en benchmarks de prefill).
- Salida limitada a 4.096 tokens por peticion en el preset publicado.
- Tool calling: no determinado (figura como `?` en la tabla de caracteristicas del autor).
- Razonamiento / modo thinking: no determinado (el autor no confirma si el GGUF conserva etiquetas think).
- Reasoning effort: no determinado.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la admite.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Multilingue: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con GPU AMD Strix Halo: el paquete permite servir el modelo con `loom-serve` y consumirlo con cualquier cliente compatible con OpenAI, aprovechando los 40.960 tokens de contexto para conversaciones largas con historial extenso.
- Procesamiento de documentos largos en local: con 40.960 tokens de ventana se pueden analizar informes, contratos o articulos completos en una sola peticion, aunque el prefill es lento (en torno a 250 tok/s segun las mediciones del autor), por lo que es adecuado para analisis por lotes mas que para uso interactivo con documentos muy extensos.
- Generacion de texto sin filtros de contenido en entornos de investigacion: el ajuste "uncensored" del checkpoint base esta pensado para estudios sobre comportamiento de modelos, evaluacion de alineamiento o generacion creativa sin restricciones editoriales, siempre que se asuma la responsabilidad legal del uso.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo hardware, por lo que sirve como banco de pruebas para comparar motores de inferencia en GPUs AMD.
- Prototipado de APIs de chat autoalojadas: la compatibilidad con `/v1/chat/completions` permite integrar el modelo en pipelines existentes que ya hablan el protocolo de OpenAI, sin cambiar el codigo cliente.
- Experimentacion con cuantizacion UD-Q4_K_XL en MoE de 35B: permite medir en Strix Halo el compromiso entre calidad y velocidad de un MoE grande cuantizado a 4 bits, con cifras de decodificacion de 47,9 tok/s en prompt corto.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,9 | +10 % |
| Decode tok/s, contexto 2k | 47,1 | +10 % |
| Decode tok/s, contexto 32k | 46,9 | +14 % |
| Prefill tok/s, documento 1k | 252,3 | -75 % |
| Prefill tok/s, documento 2k | 253,6 | -76 % |
| Prefill tok/s, documento 8k | 250,9 | -78 % |
| Prefill tok/s, documento 16k | 256,8 | -77 % |
| Prefill tok/s, documento 32k | 256,7 | -76 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son exclusivamente de rendimiento del motor de inferencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un MoE de 35B en cuantizacion Q4_K_XL (dos ficheros GGUF), por lo que el peso en memoria ronda las decenas de GB, pero el autor no publica la cifra exacta.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun las mediciones en runners DevLab Dispatch X2-LA03-S03-D05.
- Soporte en GPU consumer: no disponible; el paquete esta orientado a ROCm y a Strix Halo, no se documenta compatibilidad con NVIDIA ni con GPUs AMD discretas.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`) y Lemonade (`lemonade pull loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom`). No se documenta soporte con vLLM, llama.cpp ni Ollama para este paquete concreto.
- Latencia y throughput: decodificacion de 47,9 tok/s en prompt corto y 46,9 tok/s en contexto de 32k; prefill en torno a 250-257 tok/s para documentos de 1k a 32k tokens, medido a 85 W.
- Aviso de runtime: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom + Qwen4-35B-A3B UD-Q4_K_XL) | 35B totales / 3B activos | 40.960 tokens | 47,9 tok/s decode, ~253 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime Loom (borrador) |
| Mismo GGUF en llama.cpp ROCm | 35B totales / 3B activos | 65.536 tokens (`-c 65536` en la comparativa) | ~43,5 tok/s decode, ~1.000 tok/s prefill (inferido de los margenes) | MIT (checkpoint) | llama.cpp ROCm b1412 |
| Qwen MoE de 30B-A3B de generaciones previas | 30B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| Modelos densos de ~30-35B en Q4 | 30-35B | variable | no disponible | variable | Hugging Face |

La comparativa se limita al mismo checkpoint servido por dos motores distintos, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. No se dispone de comparativas de calidad frente a otros modelos.

## Limitaciones y advertencias

- El paquete es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- No hay evidencia de correccion: las puertas `kernel_tests`, `golden` y `compare` figuran como fallidas o sin evidencia, por lo que no se ha verificado que las salidas coincidan con la referencia de llama.cpp.
- El prefill es entre un 75 % y un 78 % mas lento que llama.cpp ROCm, lo que penaliza el procesamiento de documentos largos y el uso interactivo con prompts extensos.
- Concurrencia limitada a una sola peticion simultanea y salida maxima de 4.096 tokens por peticion en el preset.
- Tool calling, razonamiento y muestreo figuran como "no determinado"; no se debe asumir su funcionamiento en produccion sin verificacion previa.
- La entrada de imagen no esta soportada en Loom aunque el modelo upstream si la admite.
- El ajuste "uncensored" del checkpoint base implica ausencia de filtros de contenido: riesgo de generar material inapropiado, sesgado o danino; el uso en produccion requiere moderacion externa.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del que cubra el modelo base.
- La licencia MIT del paquete cubre el empaquetado; las condiciones del checkpoint base y del modelo Qwen subyacente deben verificarse por separado antes de uso comercial.
- Las mediciones se realizaron en runners Strix Halo a 85 W; los resultados pueden variar en otro hardware o configuracion de energia.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom
- Checkpoint base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Herramienta de generacion loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de modelos): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 50623506189): https://github.com/loom-fun/loom-port/actions/runs/50623506189
