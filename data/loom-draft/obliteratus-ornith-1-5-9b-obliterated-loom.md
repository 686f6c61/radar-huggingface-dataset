# loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom

## Resumen

OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el proyecto loom-port a partir del checkpoint GGUF `Ornith-1.5-9B-OBLITERATED-Q4_K_M.gguf`, publicado por el usuario OBLITERATUS y redistribuido por loom-draft. No es un modelo entrenado desde cero: es un artefacto de portabilidad que traduce un GGUF existente a un runtime alternativo orientado a GPUs AMD, en concreto las APUs Strix Halo (arquitectura RDNA 3.5 con memoria unificada).

El interés del paquete es de infraestructura, no de modelado. El autor compara su runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) sobre el mismo GGUF y el mismo hardware, reportando mejoras de hasta un 58 % en prefill de documentos de 1k tokens y paridad en decodificación (39,7 tok/s en prompt corto, 32,4 tok/s con 32k de contexto). El modelo subyacente es un transformer de 9B parámetros con cuantización Q4_K_M, contexto configurado de 40.960 tokens por petición y una sola petición concurrente.

La relevancia actual es acotada pero real: el ecosistema de inferencia sobre GPUs AMD fuera de ROCm maduro (Strix Halo, Lemonade, hrx-loom) está en fase temprana, y este paquete documenta con metodología explícita el rendimiento de una alternativa. Advertencia importante: la propia tarjeta indica que el runtime es un borrador y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo sin recompilar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas, atencion y dimensiones no disponibles); empaquetado en runtime Loom |
| Parametros totales | 9B (segun el nombre del checkpoint; desglose no disponible) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); llama.cpp de referencia con `-c 65536` |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Ornith-1.5-9B-OBLITERATED-Q4_K_M.gguf`) empaquetado como programa Loom (`.loom` + `model.json`) |
| Tamano del repositorio | 0,0 GB reportado por Hugging Face (dato inconsistente con un checkpoint de 9B en Q4_K_M) |
| Modelo base | OBLITERATUS/Ornith-1.5-9B-OBLITERATED |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se detallan numero de capas, tipo de atencion (completa, GQA, sliding window), funcion de activacion ni dimensiones del estado oculto. Lo que si se conoce es el contenedor: el GGUF se compila a programas `.loom` mediante loom-port (commit `85a695125d`), construido contra ROCm/hrx-system (`cffb8e5e85`) con backports de runtime. El generador es unicamente el compilador de portabilidad, sin intervencion de un LLM en el bucle.

Tampoco hay datos sobre el entrenamiento del checkpoint original: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o ajuste por preferencias. El sufijo `OBLITERATED` del nombre sugiere alguna forma de abliteracion (eliminacion de direcciones de rechazo en los pesos), pero no hay documentacion en la informacion proporcionada que lo confirme ni que describa el procedimiento. El paquete no incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Tool calling: no determinado (la tarjeta marca `?`).
- Razonamiento / modo thinking: no determinado. Razonamiento por esfuerzo (`reasoning effort`): no aplica.
- Decodificacion especulativa: no aplica (sin cabeza MTP ni drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta segun la tarjeta.
- Entrada o salida de audio: no aplica.
- Muestreo: no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: el paquete se despliega con `lemonade pull` o `loom-fetch` + `loom-serve` y expone un endpoint OpenAI en `127.0.0.1:8080`, util para prototipos de asistente en una APU con memoria unificada sin GPU dedicada.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.628 tok/s en documentos de 1k y 1.049 tok/s en documentos de 32k, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o expedientes sin enviar datos a la nube.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye metodologia reproducible (mediana de 3 sesiones, mismos prompts, mismo runner DevLab) frente a llama.cpp ROCm, lo que lo convierte en un banco de pruebas para medir el estado de Loom en hardware AMD.
- Integracion en pipelines con cliente OpenAI: cualquier libreria que hable con la API de OpenAI (SDKs de Python, LangChain, etc.) puede apuntar a `http://127.0.0.1:8080/v1` sin cambios de codigo, siempre que no se requiera concurrencia ni tool calling.
- Generacion de texto a 4.096 tokens maximos por respuesta: adecuado para respuestas de chat, redaccion de correos, clasificacion y extraccion estructurada en tareas de una sola pasada.
- Pruebas de portabilidad de modelos a Loom: dado que el generador no usa un LLM en el bucle, el flujo sirve para validar que un GGUF arbitrario compila y ejecuta en el runtime, antes de invertir en optimizaciones.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-20 en runners AMD DevLab Dispatch Strix Halo (X2-LA03-S04-D02), Linux, limite de potencia de 85 W, hrx-loom `loom-serve` desde loom-port `85a695125d`. Comparativa frente a llama.cpp ROCm `llamacpp-rocm/b1412` con los mismos prompts y el mismo GGUF.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,7 | +1 % |
| Decode tok/s, contexto 2k | 38,9 | +0 % |
| Decode tok/s, contexto 32k | 32,4 | +0 % |
| Prefill tok/s, documento 1k | 1.628,0 | +58 % |
| Prefill tok/s, documento 2k | 1.644,6 | +53 % |
| Prefill tok/s, documento 8k | 1.552,0 | +43 % |
| Prefill tok/s, documento 16k | 1.378,8 | +32 % |
| Prefill tok/s, documento 32k | 1.049,2 | +10 % |
| 4 streams, decode agregado | No medido | — |
| Decodificacion especulativa, tokens aceptados | No aplica | — |

Metodologia declarada: mediana de 3 sesiones (cada sesion es la mediana de sus muestras; 4 muestras para `decode_2k`, una muestra para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; margen dentro de +-3 % se considera empate; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`. El techo roofline no se calculo.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: APU AMD Strix Halo con memoria unificada, ejecutado en runners DevLab Dispatch a 85 W. No hay datos de VRAM dedicada porque el modelo corre sobre memoria compartida de la APU.
- VRAM estimada: no disponible de forma explicita. Un checkpoint de 9B en Q4_K_M ocupa del orden de 5-6 GB de pesos, pero la informacion proporcionada no confirma el tamano real del GGUF ni el consumo del pool de Loom.
- GPU recomendadas: Strix Halo (unico hardware con mediciones). No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta orientado a AMD y depende de ROCm/hrx-system.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom`), o `hrx-loom[hf]==0.3.0` con `loom-fetch` + `loom-serve`. Para ejecutar este borrador es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: 39,7 tok/s de decode en prompt corto; 32,4 tok/s con 32k de contexto; prefill de 1.628 tok/s en 1k y 1.049 tok/s en 32k (Strix Halo, 85 W, espera activa).
- Nota de rendimiento: la espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; las cifras publicadas usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom | 9B | 40.960 tokens por peticion | 39,7 tok/s decode, 1.628 tok/s prefill (Strix Halo) | MIT | Paquete Loom borrador; requiere recompilar `loom-serve` |
| OBLITERATUS/Ornith-1.5-9B-OBLITERATED (GGUF original) | 9B | No disponible | Base de la comparativa; ejecutable en llama.cpp ROCm | MIT (heredada) | GGUF publico en Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF | 9B | 65.536 configurado en la prueba | Paridad en decode, hasta 58 % menos en prefill segun el autor | MIT | Runtime estable y ampliamente soportado |

No se dispone de datos de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tarjeta. No hay verificacion publicada de que los kernels generados coincidan con la implementacion de referencia ni de que la salida sea token a token igual a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea: no apto para servir a multiples usuarios sin encolar.
- Salida maxima de 4.096 tokens por peticion.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la soporta.
- Tool calling, razonamiento y muestreo sin determinar: no se puede asumir que funcionen en produccion.
- Idiomas soportados no documentados.
- El sufijo `OBLITERATED` sugiere pesos modificados para eliminar rechazos; no hay documentacion del procedimiento ni de sus efectos sobre la calidad o la seguridad del modelo.
- El tamano de repositorio reportado (0,0 GB) es inconsistente con un checkpoint de 9B en Q4_K_M; conviene verificar los archivos antes de descargar.
- Las mediciones de rendimiento provienen del propio autor, en un unico tipo de hardware (Strix Halo a 85 W) y con espera activa, que sesga el consumo de CPU.
- Licencia MIT declarada en el paquete; el modelo base tambien figura como MIT, pero no se detallan restricciones adicionales del checkpoint original.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Ornith-1.5-9B-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Ornith-1.5-9B-OBLITERATED
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50617410312
