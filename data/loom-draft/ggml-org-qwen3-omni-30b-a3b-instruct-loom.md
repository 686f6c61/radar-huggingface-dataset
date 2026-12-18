# loom-draft/ggml-org-Qwen3-Omni-30B-A3B-Instruct-loom

## Resumen

`loom-draft/ggml-org-Qwen3-Omni-30B-A3B-Instruct-loom` es un paquete de despliegue para AMD Loom (formato `.loom`: programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen3-Omni-30B-A3B-Instruct-Q4_K_M.gguf` de `ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF`. No es un modelo nuevo ni un fine-tune: es una conversión de formato orientada al runtime Loom sobre GPUs AMD, en concreto Strix Halo, generada con la herramienta `loom-port` sin intervención de un LLM en el proceso.

El modelo subyacente es Qwen3-Omni-30B-A3B-Instruct, un modelo multimodal de Qwen con arquitectura MoE de 30.000 millones de parámetros totales y 3.000 millones activos. La relevancia de este paquete es de infraestructura: permite servir ese checkpoint en el ecosistema ROCm/Loom con una API compatible con OpenAI (`/v1/chat/completions`) y ofrece métricas comparadas frente a llama.cpp ROCm en el mismo hardware.

Advertencia importante: el propio autor lo etiqueta como runtime en borrador. Los programas se generaron contra una revisión concreta de `hrx-system` y requieren compilar `loom-serve` desde el commit indicado; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos. Además, el repositorio ocupa 0.0 GB y no incluye los pesos, que se descargan del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base Qwen3-Omni-30B-A3B-Instruct); empaquetado como programas `.loom` + `model.json` |
| Parametros totales | 30B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (paquete Loom generado desde GGUF Q4_K_M); el repositorio no contiene los pesos |

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo base. Lo que sí documenta es el proceso de conversión: `loom-port` (commit `c78994a957`) genera los programas `.loom` a partir del GGUF `Qwen3-Omni-30B-A3B-Instruct-Q4_K_M.gguf` sin modificar el checkpoint, compilando contra `ROCm/hrx-system` en la revisión `4804a0259e` con backports de runtime propios. El generador funciona de forma automática, sin un LLM en el bucle.

El runtime Loom expone el modelo mediante un servidor con API estilo OpenAI, con un preset que fija contexto de 40.960 tokens, `max_tokens` de 4.096 y una sola petición concurrente. El paquete incluye un `info.json` con throughput bruto, techos de roofline y fuentes de medición. La decodificación especulativa no está disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto conversacional vía `/v1/chat/completions` con esquema compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición, con rendimiento medido hasta 32k.
- Concurrencia: 1 petición simultánea (el benchmark de 4 streams figura sin medir).
- Tool calling: no determinado en la documentación del paquete.
- Razonamiento / modo thinking: no determinado; el campo de esfuerzo de razonamiento figura como no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream sí las tiene.
- Muestreo: no determinado.
- Multilingüismo: no disponible en la información del paquete.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: desplegar el modelo con `loom-serve` y consumirlo desde una aplicación mediante la API compatible con OpenAI, aprovechando el preset de 40.960 tokens de contexto.
- Procesamiento de documentos largos en local: el benchmark de prefill muestra 1.322,7 tok/s con 8k tokens y 616,3 tok/s con 32k, lo que permite resumir o extraer información de documentos extensos sin salir del equipo.
- Evaluación comparativa de runtimes: el paquete sirve para medir Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo runner y los mismos prompts, con metodología documentada (mediana de 3 sesiones).
- Prototipado de asistentes conversacionales de un solo usuario: con concurrencia de 1 petición y salida máxima de 4.096 tokens, encaja en escenarios de escritorio o estación de trabajo individual.
- Integración en pipelines con Lemonade: el comando `lemonade pull` está documentado, aunque el aviso de runtime en borrador indica que las versiones publicadas de Lemonade todavía no pueden servir estos programas.
- Investigación sobre portabilidad de checkpoints GGUF a runtimes alternativos: el repositorio documenta el flujo completo (`loom-port`, `loom-fetch`, `loom-serve`) y las puertas de corrección previstas (`kernel_tests`, `golden`, `compare`, `kl`).

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1411` sobre el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 83,2 | +6 % |
| Decode tok/s, contexto 2k | 73,0 | +2 % |
| Decode tok/s, contexto 32k | 26,0 | -29 % |
| Prefill tok/s, documento 1k | 1.441,1 | -15 % |
| Prefill tok/s, documento 2k | 1.465,5 | -9 % |
| Prefill tok/s, documento 8k | 1.322,7 | -7 % |
| Prefill tok/s, documento 16k | 927,3 | -17 % |
| Prefill tok/s, documento 32k | 616,3 | -23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

Metodología: mediana de 3 sesiones por fila (mediana de 4 muestras para `decode_2k`; una muestra para el resto); Loom cronometrado por el cliente, llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medición del 2026-12-17 en runner X2-LA03-S03-D07, Linux, `loom-serve` del commit `c78994a957`. Un margen dentro de ±3 % se considera empate. Roofline no calculado.

Puertas de corrección: `kernel_tests`, `golden`, `compare` y `kl` figuran todas como «sin evidencia» en la documentación disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Strix Halo, medido en runners AMD DevLab Dispatch a 85 W de límite de potencia.
- VRAM estimada: no disponible de forma explícita; el checkpoint es un GGUF Q4_K_M de un modelo de 30B, y el paquete usa `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- GPU recomendadas: AMD Strix Halo (única plataforma documentada). No hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay confirmación de compatibilidad con GPUs de consumo; el runtime es específico de AMD vía ROCm/hrx-system.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`, aunque se recomienda compilar desde el commit de `loom-port`), `loom-fetch` para descarga, y Lemonade (`lemonade pull`) con la limitación de runtime en borrador.
- Latencia y throughput: 83,2 tok/s de decode en prompt corto y 73,0 tok/s a 2k de contexto; prefill de 1.441,1 tok/s con 1k y 616,3 tok/s con 32k.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU); `--pool_backing=fixed` fija el pool de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3-Omni-30B-A3B-Instruct, Loom) | 30B totales / 3B activos | 40.960 tokens (preset Loom) | MIT | `.loom`, runtime en borrador, repo de 0.0 GB sin pesos |
| `ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF` | 30B totales / 3B activos | no disponible | no disponible | GGUF (Q4_K_M y otras), mismo checkpoint de origen |
| llama.cpp ROCm `b1411` sirviendo el mismo GGUF | 30B totales / 3B activos | 65.536 tokens en la configuración del benchmark | no disponible | GGUF vía llama.cpp; referencia de rendimiento |

Datos de benchmarks de modelos comparables (MMLU, HumanEval, GSM8K): no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavía. Es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- El repositorio no contiene los pesos (tamaño 0.0 GB); hay que descargarlos del repositorio base `ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF`.
- Sin evidencia de corrección: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como «sin evidencia», por lo que no hay validación publicada frente a la referencia de llama.cpp.
- Capacidades multimodales no disponibles en Loom: imagen y audio no están soportadas, pese a que el modelo upstream sí las ofrece.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens por el preset.
- Rendimiento inferior a llama.cpp en contexto largo: -29 % en decode a 32k y entre -7 % y -23 % en prefill de 1k a 32k; solo gana en decode de prompt corto (+6 %) y a 2k (+2 %).
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Tool calling, razonamiento y muestreo figuran como «no determinado»; no deben asumirse en producción.
- El margen de medición es ±3 % (ruido del mismo runner) y los runners varían entre sesiones.
- Licencia MIT según los metadatos del paquete; no se detallan restricciones adicionales del modelo base en la información disponible.
- Sesgos y riesgo de alucinación del modelo base: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3-Omni-30B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50090633121
