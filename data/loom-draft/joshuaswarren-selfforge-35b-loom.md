# loom-draft/joshuaswarren-SelfForge-35B-loom

## Resumen

SelfForge-35B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el proyecto loom-port a partir del checkpoint GGUF sin modificar `joshuaswarren/SelfForge-35B` (fichero `SelfForge-35B-gen4-Q4_K_M.gguf`). No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de portabilidad que traduce un GGUF existente a un formato ejecutable por el runtime Loom sobre GPUs AMD (en concreto, aceleradores Strix Halo), con el objetivo de ofrecer una alternativa de inferencia al backend ROCm de llama.cpp.

El interés del paquete es de infraestructura más que de modelado: demuestra que un GGUF cuantizado en Q4_K_M puede servirse con una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`, con un rendimiento de decodificación declarado de 60,0 tok/s en prompt corto (un 11 % por encima del mejor llama.cpp medido) aunque con un prefill entre un 83 % y un 85 % más lento. El modelo subyacente tiene 35B de parámetros según su nombre, si bien la información disponible no detalla arquitectura, número exacto de parámetros activos ni composición del entrenamiento.

La relevancia actual es acotada y experimental: se trata de un runtime en estado de borrador (los programas se generaron contra una revisión concreta de ROCm/hrx-system y no los sirve todavía la versión publicada de hrx-loom 0.3.0 ni Lemonade), con 44 descargas y 0 likes en el momento de la consulta. Su utilidad principal es evaluar el rendimiento de Loom frente a llama.cpp en hardware AMD Strix Halo con un modelo de 35B cuantizado a Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura del modelo base; el identificador interno `Qwen4-35B-A3B` sugiere una arquitectura MoE, dato no confirmado) |
| Parametros totales | 35B (según el nombre del modelo; no se detalla en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (contexto de servicio declarado en la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom es un artefacto precompilado para ese checkpoint concreto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`SelfForge-35B-gen4-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` para el runtime Loom |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base `joshuaswarren/SelfForge-35B`, ni sus datos de entrenamiento, número de tokens, composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. El identificador que aparece en el ejemplo de petición (`Qwen/Qwen4-35B-A3B`) apunta a una posible arquitectura de mezcla de expertos con aproximadamente 3B de parámetros activos, pero se trata de una inferencia a partir de una cadena de texto y no de un dato confirmado en la documentación.

Lo que sí documenta el paquete es la capa de ejecución: loom-port (commit `85a695125d`) genera los programas Loom a partir del GGUF sin intervención de un LLM en el bucle, compilados contra ROCm/hrx-system (commit `cffb8e5e85`) con backports del propio loom-port. El runtime expone una API estilo OpenAI, soporta 40.960 tokens de contexto por petición, una única petición concurrente y un máximo de 4.096 tokens de salida fijado por el preset. En la medición publicada se usa espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de asignación fija (`--pool_backing=fixed`); no hay decodificación especulativa porque el GGUF no incluye cabeza MTP ni se ha publicado un drafter para este modelo exacto.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con rendimiento de decodificación prácticamente estable entre contexto corto (60,0 tok/s) y 32k tokens (58,2 tok/s).
- Soporte de tool calling: no determinado en la documentación del paquete.
- Modo de razonamiento o thinking: no determinado; el paquete no confirma soporte de etiquetas think ni de niveles de esfuerzo de razonamiento.
- Concurrencia: una sola petición simultánea.
- Límite de salida de 4.096 tokens por respuesta (preset `max_tokens`).
- Entrada de imagen: no soportada en Loom, aunque el modelo de origen sí la soporta según la propia tarjeta.
- Entrada y salida de audio: no aplicable.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Servicio de chat local en equipos con GPU AMD Strix Halo: el paquete se despliega con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite sustituir llama.cpp en un flujo ya existente sin cambiar el cliente.
- Evaluación comparativa de runtimes de inferencia: sirve como banco de pruebas reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, el mismo runner y los mismos prompts, tal como documenta la metodología publicada.
- Procesamiento de documentos largos de hasta 32k tokens: la decodificación apenas se degrada con la longitud de contexto (58,2 tok/s a 32k frente a 60,0 tok/s en prompt corto), lo que resulta adecuado para resúmenes y preguntas sobre documentos extensos, siempre que se acepte el coste de prefill (en torno a 165 tok/s).
- Integración en pipelines internos con límite de concurrencia: al soportar una única petición simultánea, encaja en herramientas de un solo usuario o en colas secuenciales, no en servicios de alta concurrencia.
- Experimentación con el ecosistema Loom: permite a desarrolladores validar el formato `.loom`, el flujo `loom-fetch` + `loom-serve` y la compatibilidad con Lemonade antes de que el runtime alcance una versión estable.
- Pruebas de portabilidad de GGUF cuantizados a Q4_K_M: útil para medir cómo se comporta un modelo de 35B cuantizado en memoria unificada de un acelerador Strix Halo a 85 W de límite de potencia.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, comparando Loom contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF:

| Metrica | Loom | Margen frente al mejor llama.cpp | Loom % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 60,0 | +11 % | no disponible |
| Decode tok/s, contexto 2k | 59,1 | no disponible | no disponible |
| Decode tok/s, contexto 32k | 58,2 | no disponible | no disponible |
| Prefill tok/s, documento 1k | 169,6 | -83 % | no disponible |
| Prefill tok/s, documento 2k | 168,7 | -84 % | no disponible |
| Prefill tok/s, documento 8k | 166,9 | -85 % | no disponible |
| Prefill tok/s, documento 16k | 165,7 | -85 % | no disponible |
| Prefill tok/s, documento 32k | 164,8 | -85 % | no disponible |
| 4 streams, decode agregado | no medido | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable | no disponible |

Notas de metodología: valores medianos de 3 sesiones (mediana de 4 muestras para decode_2k; una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %. El roofline no se calculó. Medición del 2026-12-20 en un runner X2-LA03-S04-D06 bajo Linux. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El checkpoint es un GGUF de 35B en Q4_K_M, por lo que el peso de los parámetros ronda los 20 GB, pero el paquete no publica el consumo de memoria del runtime.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validado en runners AMD DevLab Dispatch a 85 W de límite de potencia.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por el runtime Loom, que se compila contra ROCm/hrx-system y usa el esquema de dispositivo `amdgpu://`.
- Cabe en GPU de consumo: no hay datos para GPUs de consumo NVIDIA; en Strix Halo funciona sobre memoria unificada, no sobre VRAM dedicada.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/joshuaswarren-SelfForge-35B-loom`) y `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"`, más `loom-fetch` para descargar el preset. La versión publicada de hrx-loom 0.3.0 no sirve estos programas: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Latencia y throughput: 60,0 tok/s de decodificación en prompt corto y entre 164,8 y 169,6 tok/s de prefill según la longitud del documento, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B-loom (paquete Loom) | 35B (Q4_K_M) | 40.960 tokens | 60,0 tok/s decode; 164,8-169,6 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime en borrador |
| SelfForge-35B (GGUF original) | 35B (Q4_K_M) | no disponible | Referencia de comparación; ejecutable con llama.cpp ROCm | MIT (según el paquete derivado) | Hugging Face |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 35B (Q4_K_M) | 65.536 tokens configurados (`-c 65536`) | Decode hasta un 11 % inferior; prefill entre un 83 % y un 85 % superior | MIT | Ampliamente disponible |

La comparativa se limita al mismo modelo base y al mismo hardware, porque la información disponible no incluye otros modelos de la misma categoría. No hay datos de calidad (benchmarks académicos) que permitan comparar el modelo subyacente con alternativas de 35B.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d` y no los sirve la versión publicada de hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Solo AMD: el despliegue está atado a ROCm/hrx-system y al esquema `amdgpu://`; no hay soporte documentado para GPUs NVIDIA.
- Prefill muy lento en términos relativos: entre un 83 % y un 85 % por debajo del mejor llama.cpp medido, lo que penaliza cargas con prompts largos o alto volumen de entrada.
- Concurrencia limitada a una petición simultánea y salida máxima de 4.096 tokens, lo que restringe su uso en servicios multiusuario.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Entrada de imagen no soportada en Loom aunque el modelo de origen sí la soporta.
- Tool calling, modo de razonamiento y muestreo: no determinados en la documentación; no deben asumirse en producción.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta, por lo que no hay verificación publicada de que la salida coincida con la referencia de llama.cpp.
- Sesgos y riesgo de alucinación: no disponibles; la información no documenta evaluación de sesgos ni tasas de alucinación del modelo base.
- Idiomas soportados: no disponibles; no se puede garantizar un comportamiento multilingüe concreto.
- Licencia MIT: permite uso comercial, pero el artefacto depende de un runtime experimental y de un modelo base cuyos términos propios no se detallan en esta ficha.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/joshuaswarren-SelfForge-35B-loom
- Modelo base: https://huggingface.co/joshuaswarren/SelfForge-35B
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch run 50572534282): https://github.com/loom-fun/loom-port/actions/runs/50572534282
