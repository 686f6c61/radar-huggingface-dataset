# litert-community/Nemotron-3-Nano-4B

## Resumen

Nemotron-3-Nano-4B en formato LiteRT-LM es la conversion del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA a `.litertlm`, el formato de inferencia en dispositivo de Google LiteRT-LM. Lo publica la comunidad `litert-community` y esta pensado para ejecucion en edge (moviles, portatiles, equipos de escritorio) sin depender de GPU de centro de datos. Es, segun el autor de la conversion, la primera variante de Nemotron-3-Nano disponible en LiteRT.

El modelo emplea una arquitectura hibrida de tres tipos de capa: 21 capas Mamba2 de escaneo selectivo, 17 capas MLP y 4 capas de atencion con grouped-query attention (42 en total). Solo las 4 capas de atencion mantienen cache KV (presupuesto de 4096 tokens); las capas Mamba2 llevan un estado conv + SSM de tamano constante y las MLP no llevan estado. El resultado son 50 buffers de estado (42 de mamba y 8 de KV), de modo que el consumo de memoria crece muy poco con la longitud de contexto: es la caracteristica que lo hace viable en dispositivo.

La relevancia practica es doble: por un lado demuestra que un modelo de razonamiento de 4B con arquitectura hibrida Mamba2/atencion puede empaquetarse en un unico fichero int8 de 4,13 GB con tokenizador y plantilla de chat; por otro, publica mediciones reales de rendimiento en Apple M4 Max y Galaxy S26, incluyendo fallos conocidos del backend GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 21 capas Mamba2 (selective scan) + 17 capas MLP + 4 capas de atencion GQA |
| Parametros totales | 4B (modelo base NVIDIA-Nemotron-3-Nano-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (presupuesto de cache KV de las 4 capas de atencion) |
| Tipos de cuantizacion | int8 dinamico en lineales y embedding; convoluciones y scan en float; activaciones declaradas fp32 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | LiteRT-LM (`.litertlm`), fichero unico `Nemotron-3-Nano-4B_int8.litertlm` de 4,13 GB |
| Dimension oculta | 3136 |
| Cabezas de atencion | 40 query / 8 KV |
| Cabezas Mamba | 96 cabezas x 80 dim (estado 128, conv 4, 8 grupos) |
| Vocabulario | 131.072 tokens, embeddings no atados (untied) |
| Firma de ejecucion | 7 firmas exportadas: prefill 1024/256/64/16/4/1 y decode |

## Arquitectura y entrenamiento

La arquitectura es un stack hibrido de tres tipos de capa, no un transformer puro. Las 21 capas Mamba2 de escaneo selectivo mantienen un estado conv + SSM de tamano constante; las 17 capas MLP no mantienen estado; y solo las 4 capas de atencion con grouped-query attention (40 cabezas de consulta y 8 de clave/valor) conservan cache KV con un presupuesto de 4096 tokens. En total, 50 buffers de estado (42 de mamba y 8 de KV), lo que mantiene la memoria casi plana al crecer el contexto. La geometria es: dimension oculta 3136, 96 cabezas Mamba de 80 dimensiones con estado 128, convolucion 4 y 8 grupos, vocabulario de 131.072 tokens con embeddings no atados.

El modelo base es un modelo de razonamiento: la model card menciona etiquetas think y turnos en formato ChatML. Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no estan disponibles en la informacion proporcionada: esta ficha describe unicamente la conversion a LiteRT-LM, no el entrenamiento original de NVIDIA. La conversion preserva el tokenizador y la plantilla de chat del repositorio fuente; se actualizo la plantilla el 2026-09-21 para aceptar la forma de content-parts de la version 0.18 (la forma de cadena no cambia) y el 2026-10-13, sin modificar pesos, tokenizador ni metadatos del ejecutor. Los tokens de fin de turno son `<|im_end|>` (id 11) ademas del id 2 exportado. No se antepone BOS: el tokenizador fuente fija `add_bos_token: False` y la plantilla no renderiza BOS inicial, por lo que se descarta el `<s>` que el empaquetado anadiria; segun la model card, el modelo es robusto en ambos casos (7/8 con y sin el token), asi que se trata de una correccion de convencion.

## Capacidades

- Generacion de texto y razonamiento: modelo de razonamiento con etiquetas think; la model card describe turnos ChatML y modo de pensamiento.
- Aritmetica y hechos: en la comprobacion de 8 preguntas del autor, todos los items de aritmetica, factuales y de traduccion son correctos en CPU y GPU.
- Traduccion: verificada dentro de la comprobacion de 8 preguntas.
- Codigo: no disponible (no se documentan resultados de codigo).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible; el modelo es de razonamiento, pero no se documenta soporte de agentes.
- Multilingue: no disponible (idiomas no declarados).
- Inferencia en dispositivo: soporte de backend CPU y GPU (WebGPU) en LiteRT-LM; requiere litert-lm >= 0.15.
- Plantilla de chat y tokenizador embebidos en el fichero `.litertlm`.
- Siete firmas de prefill (1024/256/64/16/4/1) y decode para que el runtime elija chunks ajustados.

## Casos de uso

- Asistente de razonamiento en movil sin conexion: el fichero int8 de 4,13 GB corre en CPU de un Galaxy S26 con prefill de 52,9-64,0 tok/s y decode de 11,85-12,87 tok/s, con pico de 4726-4884 MiB. Sirve para consultas de aritmetica, hechos y traduccion en local sin enviar datos a la nube.
- Aplicaciones de escritorio en Apple Silicon: en un Mac Studio M4 Max el backend GPU con `--cache no` alcanza 803/792 tok/s de prefill, 83,3/82,4 tok/s de decode y TTFT de 0,33 s, suficiente para asistentes interactivos con respuestas de varios cientos de tokens.
- Razonamiento con contexto moderado en edge: la arquitectura hibrida mantiene 50 buffers de estado y solo 4096 tokens de cache KV, de modo que el uso de memoria no crece con el contexto; adecuado para tareas de varios pasos con prompts de hasta 4K tokens en dispositivos con memoria limitada.
- Traduccion y respuesta factual en dispositivos empotrados: la comprobacion de 8 preguntas del autor acierta todos los items factuales y de traduccion en CPU y GPU, lo que respalda su uso en utilidades de traduccion offline.
- Prototipado de pipelines LiteRT-LM: el fichero incluye tokenizador, plantilla de chat y siete firmas de prefill, lo que permite integrarlo en aplicaciones Android/desktop mediante la libreria `litert-lm` sin gestionar tokenizacion por separado.
- Evaluacion comparativa de arquitecturas hibridas: util para investigadores que quieran medir el coste real de Mamba2 + atencion dispersa frente a transformers puros en hardware de consumo, con cifras publicadas de prefill, decode y TTFT en dos backends.
- Generacion de respuestas largas en streaming: la model card recomienda `send_message_async` para respuestas largas (especialmente con razonamiento extenso), ya que `send_message` bloqueante falla con `DEADLINE_EXCEEDED` a los 10 minutos en litert-lm 0.18.x y 0.19.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta una comprobacion de 8 preguntas y mediciones de rendimiento:

| Prueba | Resultado |
|---|---|
| Comprobacion de 8 preguntas, CPU | 7/8 (falla la rima: responde "violets are purple" en lugar de "blue") |
| Comprobacion de 8 preguntas, GPU | 8/8 |
| Comprobacion de 8 preguntas, GPU con cache de grafo compilado | 0/8 (salida degenerada) |

Rendimiento medido con `litert-lm benchmark <file> -p 256 -d 256 --runs 3 --cache no`, litert-lm 0.16.0, Apple M4 Max (dos ejecuciones independientes):

| Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|
| GPU (`--cache no`) | 803 / 792 tok/s | 83,3 / 82,4 tok/s | 0,33 s |
| CPU | 99,6 / 113,3 tok/s | 22,7 / 22,5 tok/s | 2,64 / 2,30 s |

Rendimiento en Galaxy S26 (SM-S942Q, Qualcomm SM8850, Adreno), CPU, prompt de 211 tokens, dos ejecuciones en frio, litert_lm_advanced_main v0.16.0:

| Metrica | Valor |
|---|---|
| Prefill | 52,9-64,0 tok/s |
| Decode | 11,85-12,87 tok/s |
| Memoria pico | 4726-4884 MiB |
| Inicializacion del motor | 9,0-11,5 s |

Notas del autor sobre las mediciones: las repeticiones en GPU varian un ~1,4 %; el prefill en CPU tiene una dispersion del ~13 % porque la maquina no estaba ociosa durante las pruebas, por lo que esa columna debe leerse como orden de magnitud. Con la cache de grafo compilado el benchmark reporta un prefill en CPU mucho mas rapido porque no hace el mismo trabajo.

## Requisitos de hardware

- Tamano del fichero: 4,13 GB (`Nemotron-3-Nano-4B_int8.litertlm`); el repositorio completo ocupa 20,6 GB.
- Memoria pico medida en movil (Galaxy S26, CPU): 4726-4884 MiB.
- GPU de escritorio recomendada: Apple Silicon (medido en Mac Studio M4 Max); no se documentan mediciones en NVIDIA ni AMD.
- GPU de movil: el backend GPU falla en Galaxy S26 (SIGSEGV, codigo 139, durante la inicializacion de kernels OpenCL del delegado para prefill_1024 tras aceptar 2827 operaciones); no se ha probado ningun telefono con Mali.
- Cabe en GPU de consumo: si, en Apple Silicon; en moviles, solo por CPU segun lo medido.
- Despliegue: runtime LiteRT-LM (`litert-lm run`, `litert-lm benchmark`), version >= 0.15. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks (TTFT 0,33 s en GPU de M4 Max; 2,30-2,64 s en CPU de M4 Max; 4,06 s en CPU de Galaxy S26).
- Requisito operativo: en GPU hay que pasar `--cache no`; con la cache de grafo compilado habilitada, `litert-lm run --backend gpu` falla con errores de validacion WebGPU `Invalid BindGroup` y la comprobacion de 8 preguntas devuelve 0/8.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion documentada es contra el modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| litert-community/Nemotron-3-Nano-4B | 4B | 4096 tokens (cache KV) | LiteRT-LM int8, 4,13 GB | nvidia-nemotron-open-model-license | 83,3 tok/s decode en M4 Max GPU; 12,9 tok/s en Galaxy S26 CPU |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | 4B | no disponible | BF16 (safetensors, segun el repo base) | nvidia-nemotron-open-model-license | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Backend GPU roto con cache de grafo compilado: con la cache activada se producen errores `Invalid BindGroup` y salida degenerada (0/8); la causa raiz no se ha aislado. Usar `--cache no` en GPU.
- Backend GPU no funcional en Galaxy S26 (SIGSEGV al inicializar kernels OpenCL); en Android solo esta medido el camino CPU.
- Timeout de 10 minutos: en litert-lm 0.18.x y 0.19.0, `send_message` bloqueante falla con `DEADLINE_EXCEEDED` si sigue generando a los 10 minutos, y la generacion huerfana puede tumbar el proceso; usar `send_message_async` o reducir `max_output_tokens`.
- Ventana de contexto limitada a 4096 tokens para la cache KV de las 4 capas de atencion; no se documenta extension de contexto.
- Fiabilidad imperfecta: 7/8 en la comprobacion de 8 preguntas en CPU (falla una rima); no hay evaluaciones mas amplias publicadas, por lo que el riesgo de alucinacion en uso abierto no esta cuantificado.
- Idiomas no declarados: no se puede asumir cobertura multilingue mas alla de la traduccion observada en la comprobacion.
- Licencia `nvidia-nemotron-open-model-license` (categoria "other"): no es una licencia open source estandar; hay que revisar los terminos del enlace de NVIDIA antes de uso comercial.
- Mediciones de CPU con dispersion del ~13 % por carga de la maquina; no tomar esas cifras como valores precisos.
- La model card no documenta soporte de tool calling, agentes ni capacidades de vision o audio.
- Repositorio de 20,6 GB aunque el fichero de inferencia sea de 4,13 GB: prever espacio en disco.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Nano-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de compatibilidad edge: https://github.com/john-rocky/edge-compat/blob/main/cards/nemotron-3-nano-4b-int8/CARD.md
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
