# 1bit-MONSTER/playable1-loom

## Resumen

Playable1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `playable/Playable1-GGUF`, concretamente la cuantizacion `Playable1-q4_k_m.gguf`. Lo publica el usuario 1bit-MONSTER y se genera con el flujo de trabajo loom-skills sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo" (GPU Radeon 8060S, gfx1151). No es un modelo nuevo: es un artefacto de empaquetado y servido que adapta un modelo base existente al motor Loom, parte del ecosistema HRX/ROCm.

El interes practico esta en el rendimiento medido frente a llama.cpp ROCm sobre el mismo GGUF y la misma maquina: mejoras de hasta +61 % en decodificacion a 32k de contexto y hasta +114 % en prefill de documentos de 16k tokens, con una utilizacion del 88-92 % del roofline de memoria en decodificacion. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta tool calling y permite 4 peticiones concurrentes con una ventana de 32.768 tokens por peticion.

La licencia es MIT y el modelo base es un GGUF de Playable1 en cuantizacion q4_k_m. El repositorio acumula 28 descargas y ningun like en el momento de la consulta, y la model card no documenta parametros, arquitectura ni idiomas del modelo subyacente, por lo que varios campos de esta ficha quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base empaquetado como GGUF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | q4_k_m (GGUF) en el checkpoint empaquetado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Playable1-q4_k_m.gguf`) empaquetado como paquete Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Tool calling | soportado (formato OpenAI `tools` / `tool_calls`) |
| Motor de inferencia | Loom (hrx-loom 0.3.0), backend AMDGPU via IREE |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El artefacto publicado no entrena ni modifica pesos: empaqueta el GGUF `Playable1-q4_k_m.gguf` de `playable/Playable1-GGUF` junto con programas Loom y una tarjeta de configuracion. La model card indica explicitamente que no hay cabecera MTP en el GGUF ni drafter disponible para este modelo exacto, de modo que la decodificacion especulativa no aplica.

El trabajo tecnico del paquete esta en el preset de servido para el hardware Strix Halo: pool de memoria fijado por adelantado (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un fallback POSIX cuando io_uring no esta disponible por limites de memlock. Las mediciones se realizaron con ese preset sin ajuste fino y comparadas contra llama.cpp ROCm con sus valores por defecto. No se documentan datos de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`).
- Servicio concurrente de hasta 4 peticiones simultaneas.
- Contexto de 32.768 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida de hasta 4.096 tokens por respuesta (limite del preset).
- Modo de razonamiento o thinking: no aplicable segun la model card.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Muestreo: estado no determinado en la model card.

## Casos de uso

- Servicio de chat sobre GPU integrada AMD: el paquete esta pensado para desplegar un endpoint compatible con OpenAI en equipos con Ryzen AI Max+ 395, sin GPU dedicada, usando Loom como motor. Encaja en prototipos y estaciones de trabajo locales.
- Procesamiento de documentos largos: con 32.768 tokens de contexto y un prefill de 1.598 tok/s en documentos de 16k, resulta viable resumir o extraer datos de informes extensos en una sola pasada.
- Asistentes con herramientas: el soporte de `tools` y `tool_calls` permite conectar el modelo a busqueda, calculo o APIs internas en flujos de agentes de varios pasos.
- Atencion al cliente automatizada: la ventana de 32k permite mantener conversaciones multi-turno con historial amplio, y las 4 peticiones concurrentes cubren cargas de trabajo pequenas o equipos internos.
- Generacion de codigo asistida en local: integrable en editores o pipelines mediante la API HTTP, con la ventaja de ejecutarse en hardware de consumo profesional sin depender de la nube.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y cifras frente a llama.cpp, por lo que sirve como referencia reproducible para medir Loom en gfx1151.
- Despliegue en entornos con restricciones de licencia: la licencia MIT del paquete facilita su incorporacion en productos comerciales, sujeta a la licencia del modelo base.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-03 en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones. Valores en tokens por segundo; margen calculado como (Loom / mejor llama.cpp - 1) x 100.

| Metrica | llama.cpp | Loom | Margen | Roofline | Loom % roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 46,1 | 47,7 | +3 % | 52,2 | 91 % |
| Decode, contexto 2k | 36,4 | 44,9 | +23 % | 50,8 | 88 % |
| Decode, contexto 32k | 20,9 | 33,6 | +61 % | 36,7 | 92 % |
| Prefill, documento 1k | 1161,7 | 1921,7 | +65 % | 3305,3 | 58 % |
| Prefill, documento 2k | 1126,6 | 1994,1 | +77 % | 3256,0 | 61 % |
| Prefill, documento 8k | 1018,6 | 1818,9 | +79 % | 2988,5 | 61 % |
| Prefill, documento 16k | 747,7 | 1598,1 | +114 % | 2693,4 | 59 % |
| Prefill, documento 32k | 561,4 | 1140,8 | +103 % | 2249,3 | 51 % |
| 4 streams, decode agregado | 142,4 | 178,9 | +26 % | 206,2 | 87 % |
| Decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

Notas metodologicas de la model card: los valores son la mediana de una sola sesion; la carga de la maquina era alta (load average 2,96 al inicio y 4,12 al final sobre 32 nucleos), por lo que las cifras se presentan como suelo y no como medicion en maquina en reposo. El roofline se calcula con 228 GB/s y 44 TFLOP/s sostenidos a 85 W. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" con GPU integrada Radeon 8060S (gfx1151). El paquete esta generado y validado en esa plataforma.
- VRAM estimada: no disponible. El modelo base es q4_k_m, pero no se publica el numero de parametros, por lo que no se puede calcular el peso en memoria.
- GPU recomendadas: AMDGPU con soporte ROCm; el preset apunta a gfx1151. No se documenta compatibilidad con NVIDIA ni con GPU de consumo tipo RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que corre en una GPU integrada de un APU de gama alta; no hay datos para otras GPU.
- Despliegue: `hrx-loom[hf]==0.3.0` instalado con pipx, `loom-fetch` para materializar el paquete y `loom-serve` para servir. En hosts con memlock de 8 MiB hay que lanzar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup` o elevar `ulimit -l`.
- Throughput medido: 47,7 tok/s en decodificacion con prompt corto y 178,9 tok/s agregados con 4 streams en la maquina de referencia.
- Latencia: no disponible de forma explicita; puede inferirse a partir del throughput de prefill y decode.

## Comparativa con modelos similares

La comparacion natural es entre motores de inferencia sobre el mismo GGUF, no entre modelos, ya que el paquete no introduce un modelo nuevo.

| Criterio | Playable1-loom (Loom) | Playable1 GGUF en llama.cpp ROCm | Playable1 GGUF en llama.cpp Vulkan |
|---|---|---|---|
| Modelo base | playable/Playable1-GGUF q4_k_m | mismo | mismo |
| Contexto por peticion | 32.768 tokens | configurable (no registrado) | configurable (no registrado) |
| Decode, contexto 32k | 33,6 tok/s | 20,9 tok/s | no medido |
| Prefill, documento 16k | 1598,1 tok/s | 747,7 tok/s | no medido |
| 4 streams, decode agregado | 178,9 tok/s | 142,4 tok/s | no medido |
| Tool calling | si, formato OpenAI | depende del servidor | depende del servidor |
| Licencia | MIT (paquete) | la del modelo base | la del modelo base |
| Disponibilidad | Hugging Face, 28 descargas | Hugging Face (repo base) | llama.cpp |

No se dispone de datos para comparar con otros modelos de la misma categoria, porque se desconoce el tamano y la arquitectura del modelo base.

## Limitaciones y advertencias

- La model card no documenta parametros, arquitectura, idiomas ni datos de entrenamiento del modelo base; evaluar su calidad requiere consultar el repositorio `playable/Playable1-GGUF`.
- Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `consistency`) figuran como "sin evidencia": no se ha verificado que la salida coincida token a token con la referencia de llama.cpp.
- Las mediciones de rendimiento provienen de una sola sesion, en una maquina con carga elevada y con los valores por defecto de llama.cpp sin ajuste; no son comparaciones en condiciones controladas.
- El backend de llama.cpp usado (ROCm o Vulkan) y sus argumentos de servidor no quedaron registrados, lo que limita la reproducibilidad exacta.
- No hay decodificacion especulativa ni modo de razonamiento; el limite de salida es de 4.096 tokens por respuesta.
- El estado del muestreo figura como no determinado.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- La licencia MIT cubre el paquete, pero el uso comercial del modelo subyacente depende de la licencia de `playable/Playable1-GGUF`, que no se detalla aqui.
- El despliegue en hosts estandar requiere ajustes de memlock o lanzar bajo systemd-run; sin ellos, loom-serve puede fallar al iniciar.
- El soporte esta centrado en gfx1151; no se garantiza funcionamiento en otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/playable1-loom
- Modelo base: https://huggingface.co/playable/Playable1-GGUF
- Repositorio del sistema HRX/ROCm: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
