# johnlockejrr/Flint-v1.1-abliterated-loom

## Resumen

Flint-v1.1-abliterated-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint Flint-v1.1-abliterated en su variante Mix-22G, un modelo de lenguaje de tipo Mixture of Experts derivado de RecursiveSI/flint-v1.1. Lo publica el usuario johnlockejrr y su proposito no es definir un modelo nuevo, sino ofrecer una version ejecutable bajo el runtime hrx-loom sobre GPUs AMD, en concreto el acelerador integrado Radeon 8060S del Ryzen AI Max+ 395 (arquitectura Strix Halo, gfx1151).

El modelo base es un transformer MoE con 262.144 tokens de contexto nativo, capacidad de tool calling estilo OpenAI y modo de razonamiento siempre activo. La variante "abliterated" implica que se han eliminado o atenuado las direcciones de rechazo del modelo original, lo que cambia el comportamiento en prompts sensibles. El paquete requantiza dos tensores concretos (`blk.{2,3}.ffn_up_exps`) de IQ3_XXS a Q8_0 porque Loom todavia no dispone de decodificador IQ3_XXS.

Su relevancia es acotada pero especifica: demuestra el funcionamiento del ecosistema Loom sobre hardware AMD consumer de memoria unificada, con mediciones de rendimiento publicadas (81,4 tok/s de decodificacion en prompt corto) y un conjunto de puertas de correccion donde solo `kernel_tests` tiene evidencia registrada. Es un artefacto de infraestructura, no un modelo con benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; variante Mix-22G del checkpoint Flint-v1.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el sufijo "22G" sugiere ~22.000 millones, sin confirmacion en la informacion) |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | GGUF con mezcla de cuantizaciones; `blk.{2,3}.ffn_up_exps` en Q8_0, resto segun el checkpoint Mix-22G (IQ3_XXS en origen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado en formato Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Runtime | hrx-loom 0.3.0 (hrx-system `e2c41a7`) |
| Modalidad | Solo texto (sin mmproj) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza MoE y su identificacion como variante Mix-22G de Flint-v1.1. No se especifican el numero de expertos, la dimension oculta, el numero de capas ni la composicion del dataset de entrenamiento. Tampoco hay datos sobre si el modelo original paso por RLHF, DPO u otra fase de alineamiento; la etiqueta "abliterated" indica que esas capas de alineamiento fueron modificadas para reducir los rechazos.

La innovacion tecnica del paquete es de infraestructura, no de modelado: la requantizacion selectiva de dos tensores de expertos (`blk.{2,3}.ffn_up_exps`) de IQ3_XXS a Q8_0 para sortear la ausencia de decodificador IQ3_XXS en Loom, y la generacion de kernels especificos validados con 90 pruebas unitarias contra implementaciones de referencia. El paquete fija el pool de memoria por adelantado (`--pool_backing=fixed`) y usa espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), ajuste con el que se tomaron las mediciones de rendimiento. No hay decodificacion especulativa ni modo de esfuerzo de razonamiento configurable.

## Capacidades

- Generacion de texto conversacional con contexto de hasta 262.144 tokens por peticion.
- Tool calling estilo OpenAI: acepta el campo `tools` y devuelve `tool_calls`.
- Razonamiento con modo thinking siempre activo (etiquetas think internas, no desactivable en este preset).
- Servidor compatible con la API `/v1/chat/completions` de OpenAI en `127.0.0.1:8080`.
- Hasta 4 peticiones concurrentes con salida maxima de 4.096 tokens por peticion.
- Capacidades multilingues: no disponible.
- Vision: no soportada (paquete solo texto, sin proyector mmproj).
- Audio: estado no determinado segun la model card.
- Muestreo (temperatura, top_k, semilla): estado no determinado; la puerta de correccion correspondiente no tiene evidencia.

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el paquete esta dimensionado para el Ryzen AI Max+ 395 con memoria unificada, de modo que un equipo de sobremesa o portatil de gama alta puede servir un MoE de contexto largo sin GPU discreta.
- Asistente conversacional con documentos largos: con 262.144 tokens de contexto se puede cargar un corpus extenso (manuales, expedientes, bases de codigo) y mantener conversaciones multi-turno sobre el sin trocear.
- Agente con herramientas en local: el soporte de `tools` y `tool_calls` permite construir bucles de agente (consulta de APIs, ejecucion de comandos, recuperacion de datos) sobre el endpoint OpenAI-compatible, util para entornos con requisitos de privacidad que impiden usar APIs en la nube.
- Laboratorio de evaluacion de runtimes: sirve para comparar el rendimiento y la correccion de Loom frente a llama.cpp sobre el mismo GGUF, ya que la model card documenta la metodologia y las puertas de validacion.
- Prototipado de investigacion sobre modelos abliterated: permite estudiar el comportamiento de un modelo sin capas de rechazo en tareas de analisis de contenido sensible, siempre con revision humana.
- Servicio interno de baja concurrencia: con 4 peticiones concurrentes y 175,9 tok/s agregados en decodificacion, encaja en equipos pequenos de analistas o pipelines por lotes nocturnos, no en atencion al cliente de alto volumen.
- Generacion de codigo asistida en local: el contexto largo permite incluir repositorios completos en el prompt, aunque no hay benchmarks de codigo publicados que respalden la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye mediciones de rendimiento del runtime en hardware concreto:

| Metrica | Loom (tok/s) | Roofline (tok/s) | % del roofline |
|---|---|---|---|
| Decodificacion, prompt corto | 81,4 | 112,9 | 72 % |
| Decodificacion, contexto 2k | 75,3 | 107,8 | 70 % |
| Decodificacion, contexto 32k | 57,1 | 76,6 | 75 % |
| Prefill, documento 1k | 2.123,3 | 9.092,9 | 23 % |
| Prefill, documento 2k | 2.583,7 | 8.868,0 | 29 % |
| Prefill, documento 8k | 2.607,4 | 7.783,6 | 33 % |
| Prefill, documento 16k | 2.348,4 | 6.692,4 | 35 % |
| Prefill, documento 32k | 1.942,7 | 5.226,9 | 37 % |
| 4 flujos, decodificacion agregada | 175,9 | 431,7 | 41 % |

Metodologia: `perf.py` y `c4_steady.py`, thinking desactivado en la medicion, espera activa, sin drafting. Medido el 2026-12-03 en AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, hrx-loom 0.3.0. Roofline calculado con `loom-roofline` a 228 GB/s y 44 TFLOP/s sostenidos a 85 W.

## Requisitos de hardware

- VRAM/memoria: no se indica el tamano exacto del paquete; el preset esta dimensionado para la memoria unificada del Ryzen AI Max+ 395 (hasta 128 GB compartidos en las configuraciones habituales de ese SoC). El pool de memoria se reserva por adelantado con `--pool_backing=fixed`.
- GPU soportadas: disenado y medido para AMD Radeon 8060S (gfx1151, Strix Halo); la model card afirma que los ficheros del paquete son los mismos en cualquier GPU, pero no aporta mediciones en otras.
- GPU consumer: el objetivo es precisamente hardware consumer AMD con memoria unificada; no hay datos de funcionamiento en RTX 4090, A100 o H100, y el runtime Loom es especifico del ecosistema ROCm/AMD.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, descarga con `loom-fetch` y servicio con `loom-serve`; expone API OpenAI en el puerto 8080. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Latencia y throughput: decodificacion de 81,4 tok/s en prompt corto y 57,1 tok/s a 32k de contexto; prefill de 1.942 a 2.607 tok/s segun longitud del documento; 175,9 tok/s agregados con 4 flujos concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-loom (este) | MoE Mix-22G (activos no disponibles) | 262.144 | Apache 2.0 | Loom (AMD) | Paquete de despliegue, sin benchmarks de calidad |
| orcarouter/Flint-v1.1-abliterated-GGUF | MoE Mix-22G | 262.144 (heredado) | Apache 2.0 | llama.cpp y compatibles GGUF | Checkpoint GGUF de origen, sin requisito de Loom |
| RecursiveSI/flint-v1.1 | no disponible | no disponible | no disponible | segun formato publicado | Modelo base sin abliterar |
| johnlockejrr/Flint-v1.1-abliterated-GGUF | MoE Mix-22G | 262.144 (heredado) | Apache 2.0 | GGUF estandar | Companion "Loom-ready" del que deriva este paquete |

La comparacion con modelos de otros linajes (por ejemplo, MoE abiertos de tamano similar de otros autores) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, por lo que la calidad real del modelo no esta documentada.
- Puertas de correccion sin evidencia: de las once puertas de `loom-benchmark`, solo `kernel_tests` registra un resultado (90/90); `golden`, `compare`, `consistency`, `agent`, `sampling` y `logits` figuran como "no evidence". La fidelidad de la salida frente a llama.cpp no esta verificada.
- Modelo abliterated: la eliminacion de las direcciones de rechazo implica que el modelo puede producir contenido que el original bloquearia; requiere filtros externos y supervision humana en cualquier despliegue publico.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluaciones publicadas no puede acotarse.
- Cobertura idiomatica desconocida: no se declaran idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.
- Ambito de hardware muy restringido: las mediciones y el preset estan atados al Ryzen AI Max+ 395; no hay evidencia de funcionamiento correcto en otras GPU AMD ni en NVIDIA.
- Sin decodificacion especulativa ni control del esfuerzo de razonamiento; el modo thinking esta siempre activo, lo que incrementa tokens generados y latencia percibida.
- Salida limitada a 4.096 tokens y 4 peticiones concurrentes, insuficiente para servicios de alto volumen.
- La licencia Apache 2.0 del paquete no exime de verificar las condiciones del modelo base y del checkpoint abliterated de origen.
- Fecha de creacion en el repositorio (2026-12-03) y cero descargas: ecosistema muy reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Flint-v1.1-abliterated-loom
- Checkpoint companion Loom-ready: https://huggingface.co/johnlockejrr/Flint-v1.1-abliterated-GGUF
- GGUF abliterated de origen: https://huggingface.co/orcarouter/Flint-v1.1-abliterated-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Runtime hrx-loom: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
