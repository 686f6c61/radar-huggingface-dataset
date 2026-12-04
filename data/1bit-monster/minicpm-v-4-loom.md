# 1bit-MONSTER/minicpm-v-4-loom

## Resumen

MiniCPM-V-4 es un modelo multimodal (texto e imagen) desarrollado por OpenBMB, distribuido originalmente en formato GGUF. Este repositorio concreto, `1bit-MONSTER/minicpm-v-4-loom`, no contiene un modelo nuevo: es un paquete de despliegue para el runtime Loom sobre GPUs AMD, empaquetando el checkpoint GGUF sin modificar `ggml-model-Q4_K_M.gguf` de `OpenBMB/MiniCPM-V-4-gguf` junto con programas `.loom` y una tarjeta `model.json`.

El paquete se genero en una maquina AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) usando el flujo de trabajo loom-skills, y su objetivo es servir el modelo con el motor Loom a traves de una API compatible con OpenAI. Es relevante para quienes despliegan modelos en hardware AMD consumer o de gama alta integrada, ya que ofrece mediciones comparativas frente a llama.cpp ROCm en el mismo equipo.

La licencia declarada es MIT. El paquete limita algunas capacidades del modelo original: Loom no soporta entrada de imagen en esta configuracion, y no implementa tool calling ni modo de razonamiento. El contexto por peticion es de 32.768 tokens y soporta 4 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniCPM-V-4; el paquete es un runtime Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`ggml-model-Q4_K_M.gguf`), empaquetado como `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones |
| API | OpenAI-compatible `/v1/chat/completions` |
| Hardware de referencia | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), 228 GB/s, 44 TFLOP/s a 85 W |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni el entrenamiento del modelo base MiniCPM-V-4 en la informacion proporcionada. El paquete en si no entrena ni modifica pesos: parte del checkpoint GGUF oficial de OpenBMB y genera kernels y programas Loom especificos para la GPU de destino mediante el flujo loom-skills.

La innovacion tecnica del paquete reside en el motor de ejecucion: Loom sirve el GGUF con espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). Segun la model card, no se aplica decodificacion especulativa (no hay cabeza MTP en el GGUF ni drafter para este modelo). El paquete incluye puertas de correccion (kernel_tests, golden, compare, consistency, agent) que en la informacion disponible aparecen como "sin evidencia" en su mayoria.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI.
- Procesamiento de contexto largo: hasta 32.768 tokens por peticion (documentos de 16k medidos en prefill).
- Concurrencia de 4 peticiones simultaneas con salida agregada medida.
- Entrada de imagen: no soportada por Loom en este paquete (el modelo upstream si la tiene).
- Tool calling / function calling: no aplicable segun la model card.
- Razonamiento / thinking mode: no aplicable.
- Decodificacion especulativa: no aplicable.
- Audio: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat sobre GPU AMD integrada: el paquete permite levantar un endpoint `/v1/chat/completions` en un Ryzen AI Max+ 395 sin GPU dedicada, util para prototipos y entornos de desarrollo locales.
- Procesamiento de documentos largos: con 32k tokens de contexto y un prefill medido de 1.961,9 tok/s en documentos de 8k, es adecuado para resumir o extraer informacion de contratos, informes o articulos extensos en una sola peticion.
- Backend de aplicaciones compatibles con OpenAI: al exponer la misma interfaz, se puede sustituir un endpoint remoto por este servidor local cambiando solo la URL base, sin reescribir el cliente.
- Evaluacion de rendimiento en hardware AMD: las mediciones incluidas (decode y prefill frente a llama.cpp ROCm) sirven para comparar motores en Strix Halo antes de decidir un stack de inferencia.
- Atencion al cliente de baja concurrencia: con 4 peticiones concurrentes y 330,9 tok/s agregados en decode, cubre cargas pequenas de un equipo o departamento sin infraestructura cloud.
- Laboratorio de investigacion en inferencia: al estar empaquetado con kernels y puertas de correccion, permite estudiar el comportamiento de Loom frente a llama.cpp con el mismo GGUF y las mismas prompts.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT facilita su integracion en productos internos o comerciales, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

Mediciones de la model card en AMD Ryzen AI Max+ 395 (Radeon 8060S), mismas prompts y mismo GGUF, Loom frente a llama.cpp ROCm:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 87,4 | 93,5 | +7 % | 109,5 | 85 % |
| Decode tok/s, contexto 2k | 75,4 | 79,7 | +6 % | 106,1 | 75 % |
| Decode tok/s, contexto 32k | n/a | n/a | n/a | n/a | n/a |
| Prefill tok/s, documento 1k | 1.765,5 | 3.071,5 | +74 % | 6.516,5 | 47 % |
| Prefill tok/s, documento 2k | 1.229,5 | 2.725,1 | +122 % | 6.271,9 | 43 % |
| Prefill tok/s, documento 8k | 1.123,8 | 1.961,9 | +75 % | 5.119,0 | 38 % |
| Prefill tok/s, documento 16k | 801,8 | 1.583,6 | +98 % | 4.111,3 | 39 % |
| Prefill tok/s, documento 32k | n/a | n/a | n/a | n/a | n/a |
| 4 streams, decode agregado tok/s | 259,0 | 330,9 | +28 % | 431,7 | 77 % |

Notas metodologicas de la model card: los valores son la mediana de 1 sesion; Loom se cronometra desde el cliente y llama.cpp desde su servidor; sin barrido de ajuste en ninguno de los dos motores; las filas de 32k no son aplicables porque el documento supera el contexto nativo de 32.768 tokens. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada, 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.
- El paquete esta empaquetado especificamente para AMD Loom; no se documenta soporte para NVIDIA ni otras GPUs en la informacion disponible.
- VRAM estimada: no disponible (el modelo corre sobre memoria unificada en el equipo de referencia; el tamano del GGUF Q4_K_M no se detalla en la model card).
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para materializar el paquete y `loom-serve` para servir la API.
- Concurrencia maxima documentada: 4 peticiones.
- Throughput medido: 93,5 tok/s en decode con prompt corto y 3.071,5 tok/s de prefill con documento de 1k en el hardware de referencia.
- Cabe en GPU consumer: si, en el equipo AMD de referencia; no se confirma compatibilidad con otras GPUs consumer en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada de imagen | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM-V-4 (Loom, este paquete) | no disponible | 32.768 | No (en Loom) | No | MIT | Hugging Face |
| MiniCPM-V-4 (GGUF upstream, OpenBMB) | no disponible | no disponible | Si | no disponible | MIT | Hugging Face |
| llama.cpp ROCm (motor, mismo GGUF) | mismo modelo | mismo modelo | no disponible | no disponible | MIT | GitHub |

La comparativa relevante en la informacion disponible es de motor, no de modelo: Loom supera a llama.cpp ROCm en prefill (+74 % a +122 %) y en decode (+6 % a +7 %) con el mismo GGUF y el mismo equipo. No se dispone de datos de modelos alternativos de la misma categoria para comparar parametros o benchmarks de calidad.

## Limitaciones y advertencias

- El paquete no soporta entrada de imagen, aunque el modelo upstream MiniCPM-V-4 si la tiene; no debe usarse como sustituto multimodal completo.
- No implementa tool calling, modo de razonamiento ni decodificacion especulativa.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `consistency`, `agent`) aparecen como "sin evidencia" en la model card: no hay validacion publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Las mediciones son la mediana de una unica sesion y sin barrido de ajuste; la variabilidad entre ejecuciones puede alterar los margenes.
- El contexto de 32.768 tokens impide procesar documentos de 32k completos en una sola peticion segun la propia metodologia.
- Solo se documenta soporte para AMD Strix Halo (gfx1151); no hay evidencia de funcionamiento en otras GPUs.
- Riesgo de alucinacion y sesgos del modelo base: no cuantificados en la informacion disponible.
- Licencia MIT declarada para el paquete; conviene verificar las condiciones del modelo base OpenBMB/MiniCPM-V-4-gguf antes de uso comercial.
- El repositorio tiene 30 descargas y 0 likes, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/minicpm-v-4-loom
- Modelo base: https://huggingface.co/OpenBMB/MiniCPM-V-4-gguf
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
