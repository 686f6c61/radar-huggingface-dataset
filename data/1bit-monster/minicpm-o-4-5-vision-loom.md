# 1bit-MONSTER/minicpm-o-4.5-vision-loom

## Resumen

MiniCPM-o-4.5-vision-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `MiniCPM-o-4_5-Q4_K_M.gguf` de OpenBMB. No es un modelo nuevo ni un afinado: es un artefacto de empaquetado que permite servir el modelo MiniCPM-o-4.5 en GPUs AMD mediante el runtime Loom (IREE), con un servidor compatible con la API de OpenAI. El trabajo se realizó sobre una máquina AMD Ryzen AI Max+ 395 "Strix Halo" (iGPU Radeon 8060S, gfx1151) usando el flujo `loom-skills`.

El interés del paquete es la comparativa de rendimiento que incluye frente a llama.cpp con backend ROCm sobre el mismo GGUF y la misma máquina: mejoras de hasta +87 % en prefill de documentos largos y de +6 a +21 % en decodificación según la longitud de contexto, con una utilización del 88-95 % del techo roofline en decodificación. El modelo subyacente es un modelo multimodal de OpenBMB con capacidades de visión, audio y razonamiento, aunque la implementación Loom solo expone texto en este paquete.

La ficha describe el paquete tal como se publica: licencia MIT, cuantización Q4_K_M, contexto de 40.960 tokens por petición y 4 peticiones concurrentes. Los datos de arquitectura y entrenamiento del modelo original no se detallan en la información disponible y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base MiniCPM-o-4.5); el paquete Loom solo expone la ruta de texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (IREE) sobre ROCm, dispositivo `amdgpu://` |
| Hardware de referencia | AMD Ryzen AI Max+ 395, Radeon 8060S (gfx1151), 228 GB/s, 44 TFLOP/s sostenidos a 85 W |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura ni el entrenamiento del modelo base. Lo que sí documenta es la ruta de ejecución: el GGUF `MiniCPM-o-4_5-Q4_K_M.gguf` se sirve a través de Loom, un runtime basado en IREE que compila el grafo a kernels para el backend AMD (gfx1151). El paquete incluye un preset con pool de memoria de respaldo fijo (`--pool_backing=fixed`) y una opción de espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) que consume CPU mientras hay trabajo en vuelo; todas las mediciones de rendimiento de la model card usan esa configuración.

No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter para este modelo exacto, por lo que ambas filas de drafting aparecen como no aplicables. El modo de razonamiento (thinking) está activado por defecto y se puede desactivar con `chat_template_kwargs: {"enable_thinking": false}`. La model card no documenta número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno vía API compatible con OpenAI.
- Razonamiento con modo thinking activado por defecto y desactivable por petición.
- Tool calling estilo OpenAI (`tools` y `tool_calls`).
- Procesamiento de prompts largos: hasta 40.960 tokens por petición, con prefill medido hasta 32k tokens.
- Concurrencia de 4 peticiones simultáneas.
- Capacidades multilingües: no documentadas en la información disponible.
- Visión: el modelo original la soporta, pero Loom no la expone en este paquete (imagen de entrada no soportada).
- Audio de entrada y salida: el modelo original lo soporta, pero Loom no lo expone en este paquete.
- Decodificación especulativa: no disponible.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD: el paquete permite levantar un servidor compatible con OpenAI en una iGPU Strix Halo sin GPU discreta, con 45 tok/s de decodificación en prompts cortos según la medición del autor.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 1.516 tok/s en documentos de 1k tokens (1.093 tok/s a 16k), es adecuado para resumir o extraer información de contratos, informes o expedientes en una sola pasada.
- Agentes con tool calling: la API expone `tools` y `tool_calls` estilo OpenAI, lo que permite integrarlo en frameworks de agentes que ya hablan ese protocolo sin adaptadores adicionales.
- Razonamiento multi-paso en local: el modo thinking permite tareas de análisis encadenado; para tareas simples se desactiva y se reduce la latencia.
- Servicio de inferencia para un equipo pequeño: con 4 peticiones concurrentes y 167,6 tok/s agregados en decodificación de 4 flujos, cubre cargas de trabajo de un grupo reducido en una sola máquina.
- Evaluación y benchmarking de runtimes: el paquete incluye una comparativa reproducible frente a llama.cpp ROCm sobre el mismo GGUF, útil para equipos que comparan motores de inferencia en hardware AMD.
- Prototipado de aplicaciones sobre ROCm: al instalarse con `pipx install "hrx-loom[hf]==0.3.0"` y descargarse con `loom-fetch`, sirve para validar pipelines que luego se migrarán a otro backend.

## Benchmarks y rendimiento

Mediciones del autor sobre AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04, comparando Loom frente a llama.cpp ROCm con el mismo GGUF y la misma sesión. Valores en tokens por segundo.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 42,4 | 45,0 | +6 % | 48,8 | 92 % |
| Decode, contexto 2k | 33,9 | 41,0 | +21 % | 45,9 | 89 % |
| Decode, contexto 32k | 22,4 | 23,1 | +3 % | 24,3 | 95 % |
| Prefill, documento 1k | 921,7 | 1.516,2 | +65 % | 3.087,5 | 49 % |
| Prefill, documento 2k | 837,4 | 1.539,6 | +84 % | 3.024,6 | 51 % |
| Prefill, documento 8k | 774,9 | 1.332,7 | +72 % | 2.695,2 | 49 % |
| Prefill, documento 16k | 586,1 | 1.093,6 | +87 % | 2.353,6 | 46 % |
| Prefill, documento 32k | 472,3 | 794,7 | +68 % | 1.877,5 | 42 % |
| 4 flujos, decode agregado | 132,9 | 167,6 | +26 % | 189,7 | 88 % |
| Decodificacion especulativa | n/a | n/a | n/a | n/a | n/a |

Advertencias metodológicas declaradas por el autor: una sola sesión por valor (mediana de 1), carga de la máquina de 2,83 a 4,41 de media en 32 núcleos durante la medición, argumentos del servidor llama.cpp ROCm no registrados y build de llama.cpp no documentado. Los márgenes dentro de ±3 % se consideran empate. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el GGUF Q4_K_M se sirve en una iGPU con memoria unificada (Strix Halo), por lo que el requisito real depende del tamaño del checkpoint, que no se detalla.
- GPU de referencia: AMD Radeon 8060S (gfx1151) integrada en Ryzen AI Max+ 395; el paquete está orientado a ese hardware.
- GPU recomendadas: cualquier GPU AMD soportada por el backend ROCm/IREE de Loom; no se documentan otras.
- GPU de consumo: el paquete está pensado para iGPU Strix Halo, no para GPUs discretas de consumo tipo RTX 4090 (el runtime es ROCm, no CUDA).
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch` para descargar el paquete y `loom-serve` para servirlo; en hosts con memlock de 8 MiB hay que lanzar con `systemd-run --user --pty --same-dir -p SystemCallFilter=~io_uring_setup -p SystemCallErrorNumber=ENOSYS loom-serve ...` o elevar `ulimit -l`.
- Alternativas de despliegue: llama.cpp ROCm sobre el mismo GGUF (usado como referencia en la comparativa).
- Latencia y throughput: 45 tok/s de decodificación en prompt corto, 23,1 tok/s a 32k de contexto, 1.516 tok/s de prefill en 1k y 794,7 tok/s en 32k; 167,6 tok/s agregados con 4 flujos, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM-o-4.5-vision-loom (este paquete) | no disponible | 40.960 | Loom + GGUF Q4_K_M | MIT | Solo texto en Loom; 45 tok/s decode, 1.516 tok/s prefill en Strix Halo |
| MiniCPM-o-4.5 GGUF (OpenBMB) | no disponible | no disponible | GGUF | MIT | Checkpoint base sin empaquetar; incluye visión y audio en su runtime original |
| llama.cpp ROCm + mismo GGUF | no disponible | no disponible | GGUF | MIT (runtime) | Misma máquina: 42,4 tok/s decode, 921,7 tok/s prefill en 1k |

No se dispone de datos de benchmarks del modelo base que permitan compararlo con otros modelos de la misma categoría en tareas de razonamiento o código. La comparativa disponible es exclusivamente de motores de inferencia sobre el mismo checkpoint.

## Limitaciones y advertencias

- El paquete no expone visión ni audio aunque el modelo base los soporte; cualquier caso de uso multimodal requiere otro runtime.
- No hay evidencia de corrección: las puertas `kernel_tests`, `golden` y `compare` aparecen como "no evidence" en la model card, por lo que no se ha verificado que la salida coincida token a token con la referencia de llama.cpp.
- Las mediciones de rendimiento provienen de una sola sesión con la máquina cargada (load average de hasta 4,41 en 32 núcleos); el propio autor las describe como un suelo y no como cifras de máquina en reposo.
- El build de llama.cpp ROCm y sus argumentos de servidor no se registraron, lo que limita la reproducibilidad de la comparativa.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación del modelo base en la información disponible.
- Licencia MIT, sin restricciones conocidas para uso comercial; conviene verificar la licencia del checkpoint base de OpenBMB antes de producción.
- Dependencia de un runtime poco extendido (Loom/IREE) y de una versión concreta (`hrx-loom[hf]==0.3.0`); el ecosistema y la compatibilidad pueden cambiar.
- En hosts con memlock bajo es necesario un lanzamiento especial o elevar `ulimit -l`, lo que añade fricción operativa.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/minicpm-o-4.5-vision-loom
- Checkpoint base: https://huggingface.co/OpenBMB/MiniCPM-o-4_5-gguf
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
