# ksmithdev/unsloth-Muse-Glimmer-1.5-30B-loom

## Resumen

`unsloth-Muse-Glimmer-1.5-30B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario ksmithdev a partir del checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, en su variante `UD-Q4_K_XL`. No es un modelo entrenado desde cero ni un ajuste fino: es un empaquetado de inferencia optimizado para servir el modelo multimodal de 30.000 millones de parametros sobre GPU integrada AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) mediante el runtime Loom y la herramienta `loom-serve`.

El interes practico del paquete reside en el soporte nativo de decodificacion especulativa DFlash (profundidad 3, con el propio GGUF como drafter), ventana de contexto de 262.144 tokens por peticion, entrada de imagenes a traves del proyector `mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`, tool calling estilo OpenAI y modo de razonamiento siempre activo con niveles de esfuerzo configurables. Todo ello sobre una plataforma de memoria unificada que, en la practica, permite ejecutar un modelo de 30B en cuantizacion Q4 sin GPU dedicada.

Su relevancia ahora es acotada: se trata de una publicacion muy reciente (19 de diciembre de 2026, actualizada el 25 de diciembre) con 304 descargas y 0 "likes", orientada a un nicho concreto (hardware Strix Halo y runtime Loom). Es util como referencia de despliegue y de metodologia de evaluacion, no como lanzamiento de un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete hereda el GGUF `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf`; no se detalla la arquitectura del modelo base) |
| Parametros totales | 30B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL`; proyector de vision en BF16 (`mmproj-Muse-Glimmer-1.5-30B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json` para `loom-serve`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base, los datos de entrenamiento, el numero de tokens vistos ni si hubo RLHF, DPO u otras fases de alineamiento. Lo que el paquete documenta es la capa de inferencia: un preset de Loom que sirve el GGUF con grupo de memoria fijo (`--pool_backing=fixed`), precarga de parametros en el host (`--parameter_mode=preload`) y espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`).

El elemento tecnico destacable es la decodificacion especulativa DFlash con profundidad 3, activada por defecto y usando el mismo checkpoint como drafter. La tarjeta incluye una bateria de validacion compuesta por `kernel_tests` (81/81 pruebas unitarias de kernels generados frente a implementaciones de referencia), `golden` (comparacion de tokens greedy y top-5 log-probs contra llama.cpp sobre prompts cortos y documentos de 1k a 32k tokens), `compare` (divergencias token a token clasificadas como empates cercanos), `vision` (comparacion de entrada de imagen contra llama.cpp con el mismo proyector) y `consistency` (misma salida en peticiones concurrentes). Estos datos hablan de la fidelidad del runtime, no del rendimiento del modelo.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" siempre activo.
- Niveles de esfuerzo de razonamiento configurables mediante `reasoning_effort`: `low`, `medium`, `high` y `xhigh` (por defecto `xhigh`).
- Entrada de imagenes mediante partes `image_url` al estilo OpenAI, con proyector multimodal dedicado (pipeline `image-text-to-text`).
- Tool calling / function calling con el esquema `tools` y `tool_calls` de OpenAI.
- Servidor con API compatible con OpenAI en `/v1/chat/completions`.
- Decodificacion especulativa DFlash (profundidad 3) activa por defecto.
- Muestreo con `temperature`, `top_p`, `top_k` y `seed`.
- Concurrencia de hasta 4 peticiones simultaneas.
- Limite de salida de 4.096 tokens por peticion (valor `max_tokens` del preset).
- Audio: estado no determinado segun la propia tarjeta.

## Casos de uso

- Analisis de documentos extensos en local: la ventana de 262.144 tokens permite cargar informes, expedientes o codebases completos en una sola peticion, con el modelo ejecutandose sobre hardware de escritorio con memoria unificada.
- Atencion al cliente multi-turno: el servidor expone una API compatible con OpenAI, con tool calling y 4 peticiones concurrentes, lo que permite integrarlo en un backend existente sin adaptar el cliente.
- Procesamiento de imagenes en flujo de trabajo: el proyector `mmproj` y las partes `image_url` habilitan tareas de descripcion, extraccion de datos o preguntas sobre capturas y documentos escaneados.
- Automatizacion de agentes: el modo de razonamiento con esfuerzo ajustable (`low` para tareas rápidas, `xhigh` para cadenas largas) y el soporte de `tools` lo hacen apto para bucles de ejecucion de acciones.
- Evaluacion de runtime en Strix Halo: el paquete incluye la metodologia completa de comparacion contra llama.cpp ROCm y Vulkan, util para quien necesite auditar la puesta en marcha de Loom en ese hardware.
- Generacion y revision de codigo asistida en local: con decodificacion especulativa activada por defecto se reduce la latencia de decodificacion en un entorno sin GPU dedicada.
- Despliegue en pruebas de concepto: la instalacion mediante `pipx install "hrx-loom[hf]==0.2.0"` y `loom-fetch` permite montar un endpoint compatible con OpenAI en dos comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La tarjeta incluye una tabla de rendimiento de inferencia (decode tok/s a contexto corto, 2k y 32k; prefill de 1k a 32k; agregado de 4 streams; tokens aceptados en decodificacion especulativa) frente a llama.cpp ROCm y Vulkan, pero **todas las celdas aparecen como "not measured"**, salvo la fila de tokens aceptados, marcada como "n/a". Los valores numericos brutos se remiten a `info.json`.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| decode tok/s, prompt corto | no medido | no medido | no medido |
| decode tok/s, contexto 2k | no medido | no medido | no medido |
| decode tok/s, contexto 32k | no medido | no medido | no medido |
| prefill tok/s, documento 1k / 2k / 8k / 16k / 32k | no medido | no medido | no medido |
| 4 streams, decode agregado | no medido | no medido | no medido |
| decodificacion especulativa, tokens aceptados | no aplica | no aplica | no aplica |

Nota metodologica relevante: la comparacion no es simetrica. En las filas de un solo stream Loom usa DFlash con profundidad 3 mientras que llama.cpp ROCm se ejecuta sin drafting. El techo de roofline se calcula para el Ryzen AI Max+ 395 (gfx1151) a 228 GB/s y 44 TFLOP/s sostenidos a 85 W.

| Gate de correctitud | Descripcion | Resultado |
|---|---|---|
| `kernel_tests` | Pruebas unitarias de kernels generados frente a referencias | pasa (81/81) |
| `golden` | Tokens greedy y top-5 log-probs de llama.cpp, mismo GGUF, prompts de 1k a 32k | pasa |
| `compare` | Salida greedy token a token frente a la referencia; divergencias son empates cercanos | pasa |
| `vision` | Entrada de imagen frente a llama.cpp con el mismo proyector | pasa |
| `consistency` | Peticiones concurrentes con salida identica | pasa |

## Requisitos de hardware

- Plataforma objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; el paquete usa el dispositivo `amdgpu://` a traves de `loom-serve`.
- VRAM/RAM estimada: no disponible de forma explicita; el presupuesto corresponde a un GGUF de 30B en `UD-Q4_K_XL`, con la matriz de proyector BF16 adicional. El pool de memoria se fija al arrancar mediante `--pool_backing=fixed`.
- GPU dedicadas: no disponibles; el paquete no documenta compatibilidad con NVIDIA ni con GPUs AMD discretas.
- GPU de consumo: no aplicable a este empaquetado concreto, que depende del stack HRX/Loom y de memoria unificada.
- Opciones de despliegue: Loom (`hrx-loom[hf]==0.2.0`, comandos `loom-fetch` y `loom-serve`). El GGUF base `unsloth/Muse-Glimmer-1.5-30B-GGUF` podria servirse con otros runtimes compatibles con GGUF, aunque ninguna otra opcion se ha validado en este paquete.
- Latencia y throughput: no medidos en la informacion disponible. La tarjeta declara un techo de roofline de 228 GB/s y 44 TFLOP/s sostenidos a 85 W, pero no publica valores de tokens por segundo.

## Comparativa con modelos similares

No hay datos comparativos publicados. Se referencia el checkpoint del que deriva.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ksmithdev/unsloth-Muse-Glimmer-1.5-30B-loom` | 30B | 262.144 tokens | sin mediciones publicadas | MIT | paquete Loom para Strix Halo, 304 descargas |
| `unsloth/Muse-Glimmer-1.5-30B-GGUF` | 30B | 262.144 tokens (heredado por el preset) | no disponible | no disponible en el paquete | GGUF upstream, usado tambien como drafter |
| Otros modelos de 30B en Q4 para memoria unificada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio tiene un tamano de 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos pesados no estan subidos o se resuelven en el momento de la descarga; conviene verificar la integridad tras `loom-fetch`.
- No hay resultados de rendimiento ni de calidad publicados: todas las celdas de la tabla de prestaciones frente a llama.cpp figuran como "not measured". No es posible afirmar ventaja ni desventaja de Loom con los datos disponibles.
- La comparacion metodologica de la tarjeta es favorable a Loom por diseno: este usa decodificacion especulativa de profundidad 3 en las filas de un stream, mientras llama.cpp ROCm no aplica drafting; en las filas de 4 streams ambos van sin drafting.
- Las versiones de build de llama.cpp ROCm y los argumentos del servidor no estan registrados, lo que impide replicar exactamente la comparacion.
- El paquete esta atado al stack HRX/Loom y a `amdgpu://`; no hay validacion documentada fuera de Strix Halo.
- El limite de salida del preset es de 4.096 tokens, inferior al que suele necesitarse en tareas de razonamiento extenso, pese a que `reasoning_effort` admite `xhigh`.
- El razonamiento esta siempre activado y no se documenta como desactivarlo, lo que incrementa el consumo de tokens por respuesta en tareas simples.
- No se especifican los idiomas soportados; no hay garantia documentada de calidad en castellano.
- El soporte de audio figura como "not determined".
- No hay medicion de tokens aceptados en decodificacion especulativa ("no medido"), por lo que no se conoce el beneficio real del drafting.
- La licencia MIT se declara en la tarjeta, pero la del modelo base y del checkpoint GGUF upstream no se detalla en la informacion disponible; verificar antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no documentados. Un modelo multimodal de 30B en cuantizacion Q4 puede presentar degradacion adicional frente a la version en precision completa, algo que los gates de correctitud no evaluan.
- La validacion frente a llama.cpp se limita a empates cercanos en tokens greedy; no cubre generacion con muestreo ni evaluaciones de calidad amplias.

## Enlaces

- Paquete Loom: https://huggingface.co/ksmithdev/unsloth-Muse-Glimmer-1.5-30B-loom
- Checkpoint GGUF upstream: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Stack Loom para ROCm: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
