# loom-fun/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen-Qwen4-35B-A3B-loom es un paquete de despliegue distribuido por el usuario loom-fun que empaqueta el checkpoint GGUF sin modificar Qwen4-35B-A3B (cuantizacion Q4_K_M) en el formato nativo de Loom (`.loom` y un fichero `model.json`). No se trata por tanto de un modelo entrenado desde cero, sino de una conversión de formato y un preset de servicio optimizado para GPUs AMD: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, segun indica el nombre, e incluye vision (pipeline image-text-to-text) y un cabezal MTP para decodificacion especulativa.

Su relevancia practica es doble. Por un lado, demuestra que un MoE de 35B puede servirse en hardware AMD de consumo profesional con velocidades de decodificacion cercanas a las de llama.cpp o superiores: el autor reporta 96 tok/s en prompt corto y 87,6 tok/s a 32k de contexto en Strix Halo, con mejoras de entre el 94 % y el 97 % frente al mejor llama.cpp. Por otro, valida el ecosistema Loom (hrx-loom, loom-serve, loom-skills) como alternativa de inferencia para ROCm, con decodificacion especulativa MTP integrada y una tasa de aceptacion de borradores del 68 % en un solo stream.

La ficha se centra en lo que la informacion disponible permite afirmar con rigor: el formato de despliegue, las cifras de rendimiento medidas y las instrucciones de servicio. Los detalles de entrenamiento, composicion del dataset y benchmarks academicos del modelo base no estan disponibles en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), segun el nombre del modelo; incluye cabezal MTP para decodificacion especulativa y soporte de vision (image-text-to-text) |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo, sufijo A3B) |
| Longitud de contexto | 1.048.576 tokens nativos; el paquete sirve hasta 262.144 tokens por peticion en R9700 |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); el autor menciona UD-Q4_K_XL en la comparativa con Gufo, pero el paquete distribuido es Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen4-35B-A3B-Q4_K_M.gguf) empaquetado en formato Loom (.loom + model.json) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Lo unico deducible de la informacion disponible es la topologia MoE con 35B totales y 3B activos, la inclusion de un cabezal MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa, y la presencia de capacidades de vision por el pipeline image-text-to-text. No se detallan numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica relevante de este paquete es el motor de servicio. Loom ejecuta el GGUF con un preset propio que activa espera activa para completions de GPU (`completion_spin_ns=4294967295`), gestiona un presupuesto de memoria explicito (`--memory_bytes`) y, en la R9700, usa un pool de memoria elastico (`--pool_backing=elastic`) con slabs separados para estado y pesos. La decodificacion especulativa se controla mediante una compuerta que decide dinamicamente si redactar borradores; en la medicion a 4 streams la aceptacion fue del 65 %. En un solo stream, la profundidad de borrador es 2 en Loom, frente al valor por defecto de llama.cpp en `--spec-draft-n-max`.

## Capacidades

- Generacion de texto y razonamiento multi-turno, con contexto nativo de hasta 1.048.576 tokens (262.144 por peticion en el preset de R9700).
- Procesamiento de imagen y texto (image-text-to-text): el pipeline declarado en Hugging Face indica soporte de vision.
- Modo thinking opcional, controlable via `chat_template_kwargs` con `enable_thinking` en la API compatible con OpenAI de `loom-serve`.
- Decodificacion especulativa con MTP integrada en el motor, con aceptacion medida del 68 % en un stream y 65 % en cuatro streams.
- Servicio concurrente multi-stream (medido con 4 peticiones en paralelo).
- API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Integracion con Lemonade para descarga y ejecucion (`lemonade pull`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo AMD: con 262.144 tokens por peticion en la R9700 y 1M nativo, el modelo puede mantener conversaciones o analisis sobre documentos extensos sin truncar, usando el preset elastico de memoria del paquete.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, sirve para extraer y razonar sobre capturas, diagramas o paginas escaneadas en un flujo multimodal local, sin depender de APIs en la nube.
- Inferencia local en hardware de consumo profesional: en Strix Halo alcanza 96 tok/s de decodificacion en prompt corto, suficiente para asistentes interactivos en tiempo real sobre una APU con 83 GB de presupuesto de memoria asignado al servicio.
- Servicio multiusuario ligero: con 4 streams agregados a 201,2 tok/s en Strix Halo, puede atender a un equipo pequeno en tareas de resumen, clasificacion o generacion de codigo sin GPU de centro de datos.
- Evaluacion y prototipado de pipelines ROCm: el paquete incluye comandos reproducibles para `loom-fetch` y `loom-serve`, lo que permite montar un banco de pruebas de inferencia AMD y comparar con llama.cpp ROCm o Vulkan usando el mismo GGUF.
- Generacion de codigo asistida en local: con 3B parametros activos por token, el coste computacional por token es bajo y el modelo puede integrarse en editores o pipelines de CI para autocompletado y revision, manteniendo los datos en la maquina.
- Despliegue con decodificacion especulativa en produccion: la compuerta de drafting del motor decide automaticamente cuando redactar borradores, de modo que cargas variables (un usuario interactivo o cuatro en paralelo) se benefician sin reconfigurar el servicio.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Strix Halo (gfx1151) a 85 W, comparado con llama.cpp ROCm b1397 y Vulkan b12973 sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline | Margen vs Gufo (UD-Q4_K_XL) |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 96,0 | +94 % | 85 % | +15 % |
| Decode tok/s, contexto 2k | 96,3 | +97 % | 78 % | +24 % |
| Decode tok/s, contexto 32k | 87,6 | +97 % | 73 % | +8 % |
| Prefill tok/s, documento 1k | 2882,6 | +225 % | 38 % | +11 % |
| Prefill tok/s, documento 2k | 3037,4 | +213 % | 40 % | +8 % |
| Prefill tok/s, documento 8k | 3271,6 | +222 % | 45 % | +27 % |
| Prefill tok/s, documento 16k | 2980,6 | +212 % | 41 % | +6 % |
| Prefill tok/s, documento 32k | 2831,7 | +233 % | 39 % | +1 % |
| 4 streams, decode agregado tok/s | 201,2 | +73 % | 44 % | +51 % |
| Decodificacion especulativa, borradores aceptados | 68 % | n/a | n/a | n/a |

Metodologia declarada: medianas de 4 sesiones (6 en el caso de 4 streams), misma maquina y mismos prompts, Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajustes en ninguno de los dos motores. llama.cpp se midio el 2026-12-04 y el 2026-12-06; Loom el 2026-12-06, en jobs distintos del mismo tipo de runner. Un margen dentro de +-3 % se considera empate. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con presupuesto de servicio de 83 GB (`--memory_bytes=83000000000`), y AMD Radeon AI PRO R9700 (gfx1201, 32 GB) con 33,8 GB de presupuesto.
- VRAM estimada: el paquete no publica un desglose por cuantizacion; el checkpoint es Q4_K_M y el preset de R9700 cabe en 32 GB, mientras que Strix Halo usa memoria unificada con un presupuesto de 83 GB.
- Cabe en GPU de consumo: si, en la R9700 de 32 GB y en APUs Strix Halo; no se documenta soporte para RTX 4090 ni otras GPU NVIDIA en esta ficha.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, o Lemonade (`lemonade pull loom-fun/Qwen-Qwen4-35B-A3B-loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones para este paquete, aunque la comparativa usa llama.cpp con el GGUF base.
- Latencia y throughput: 96 tok/s de decodificacion y 2882-3271 tok/s de prefill en Strix Halo; 201,2 tok/s agregados con 4 streams. En R9700 no se publican cifras de rendimiento.
- Ajustes relevantes: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja), `--pool_backing=elastic`, `--state_slab_bytes=8mib` y `--weight_slab_bytes=64mib` en R9700.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode, Strix Halo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Qwen4-35B-A3B-loom (Loom) | 35B totales / 3B activos | 1.048.576 nativo; 262.144 por peticion en R9700 | 96,0 tok/s (corto), 87,6 tok/s (32k) | MIT | Hugging Face, Lemonade |
| Mismo GGUF en llama.cpp ROCm b1397 | 35B / 3B | no disponible en la ficha | ~49 tok/s (corto, inferido del margen +94 %) | MIT (del modelo base) | llama.cpp |
| Mismo GGUF en llama.cpp Vulkan b12973 | 35B / 3B | no disponible en la ficha | inferior al anterior segun el margen agregado | MIT (del modelo base) | llama.cpp |
| Gufo (UD-Q4_K_XL) | no disponible | no disponible | ~83 tok/s (corto, inferido del margen +15 %) | no disponible | no disponible |

La comparativa se limita a las variantes medidas por el autor sobre el mismo hardware; no hay datos para comparar contra otros modelos MoE de tamano similar servidos en otras plataformas.

## Limitaciones y advertencias

- Es un paquete de despliegue, no un modelo nuevo: cualquier limitacion del Qwen4-35B-A3B base (sesgos, alucinaciones, calidad en idiomas distintos del ingles o chino) se hereda sin cambios.
- Las cifras de rendimiento provienen del propio autor y de jobs de CI distintos para Loom y llama.cpp; no son una comparacion controlada en la misma ejecucion.
- La espera activa (`completion_spin_ns`) consume CPU mientras hay trabajo en GPU; en equipos con CPU limitada puede degradar otras cargas.
- El soporte esta restringido a dos GPUs AMD concretas (gfx1151 y gfx1201); no se documenta funcionamiento en NVIDIA, Apple Silicon ni otras GPU AMD.
- El contexto maximo por peticion en R9700 es 262.144 tokens, cuatro veces menor que el nativo de 1.048.576; planificar en consecuencia.
- No hay informacion sobre tool calling, idiomas soportados ni benchmarks academicos; no debe asumirse su disponibilidad en produccion sin verificacion previa.
- La licencia MIT del paquete no exime de verificar la licencia y condiciones del checkpoint base Qwen4-35B-A3B-GGUF antes de un uso comercial.
- El modo thinking viene desactivado por defecto en el ejemplo de peticion; hay que activarlo explicitamente si se necesita razonamiento extendido.
- Los resultados de busqueda web proporcionados no son relevantes (corresponden a la herramienta de grabacion de pantalla y a una marca de ropa); no aportan informacion adicional sobre el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun/Qwen-Qwen4-35B-A3B-loom
- Checkpoint GGUF base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del sistema Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia llama.cpp (2026-12-04): https://github.com/loom-fun/loom-skills/actions/runs/47272617823
- Ejecucion de referencia llama.cpp (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47603481343
- Ejecucion de referencia Loom (2026-12-06): https://github.com/loom-fun/loom-skills/actions/runs/47667508138/job/146138815522
