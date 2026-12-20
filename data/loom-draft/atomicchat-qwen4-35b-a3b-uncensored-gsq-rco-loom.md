# loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom

## Resumen

AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-draft` a partir del checkpoint GGUF sin modificar `AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF`, en su variante cuantizada Q4_K_M (`Qwen4-35B-A3B-Uncensored-v6-Q4_K_M-GSQ.gguf`). El paquete se ha producido con la herramienta `loom-port` (solo el generador, sin LLM en el bucle) y está orientado a su ejecución sobre GPUs AMD Strix Halo mediante el runtime `hrx-loom`.

El modelo subyacente es un Qwen de la familia 4 con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos (denominación A3B), afinado para retirar los filtros de rechazo ("uncensored") y cuantizado a Q4_K_M con GSQ. La relevancia de esta publicación concreta no reside en el modelo en sí, sino en que demuestra el empaquetado y despliegue de un GGUF de ese tamaño en el ecosistema Loom sobre hardware AMD Strix Halo, con medidas de rendimiento comparadas frente a llama.cpp ROCm.

Se trata de una publicación de borrador ("draft runtime"): los programas se generaron contra una revisión concreta de `hrx-system` y requieren compilar `loom-serve` desde el mismo commit de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), familia Qwen4; detalles internos no disponibles |
| Parametros totales | 35B (según denominación 35B-A3B) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GSQ), según nombre del fichero GGUF de origen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como paquete Loom (`.loom` + `model.json`) |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF |
| Pipeline | no disponible |
| Descargas / likes | 226 / 0 |
| Creado / actualizado | 2026-12-17 / 2026-12-19 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo MoE de la familia Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamaño. El checkpoint ha sido afinado por AtomicChat para eliminar el comportamiento de rechazo ("uncensored") y posteriormente cuantizado a Q4_K_M con GSQ. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

El paquete Loom no modifica los pesos: reempaqueta el GGUF en programas `.loom` y una tarjeta `model.json` generados automáticamente por `loom-port` contra una revisión concreta de `hrx-system` (`cffb8e5e85`). El runtime `loom-serve` expone una API compatible con OpenAI (`/v1/chat/completions`) y permite ajustar parámetros como `completion_spin_ns` (espera activa de finalizaciones en GPU) y `pool_backing=fixed` (reserva fija del pool de memoria). No se ha publicado información sobre innovaciones técnicas adicionales como decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto, por lo que la decodificación especulativa figura como no aplicable.

## Capacidades

- Generación de texto en formato conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad de razonamiento y modo "thinking": no determinada en la model card ("not determined").
- Tool calling / function calling: no determinado.
- Uso de esfuerzo de razonamiento ("reasoning effort"): no determinado.
- Entrada de imagen: no determinada.
- Entrada y salida de audio: no determinada.
- Capacidades multilingües: no disponibles (idiomas no indicados).
- Concurrencia: 1 petición concurrente en el preset distribuido.
- Límite de contexto por petición: 40.960 tokens; máximo de tokens de salida: 4.096 (preset `max_tokens`).
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter publicado).

## Casos de uso

- Despliegue local en estaciones de trabajo AMD Strix Halo: el paquete está pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en placas con GPU integrada Strix Halo, ofreciendo una alternativa a llama.cpp ROCm con mejor rendimiento de decodificación (hasta +19 % en contexto largo según las medidas del autor).
- Asistente conversacional privado sin conexión: al ejecutarse en hardware local con licencia MIT y pesos cuantizados Q4_K_M, permite mantener conversaciones multi-turno de hasta 40.960 tokens de contexto sin enviar datos a servicios externos.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite resumir o extraer información de documentos extensos en una sola petición, aunque el prefill es notablemente más lento que en llama.cpp (ver benchmarks).
- Evaluación de runtimes alternativos: útil para desarrolladores que quieran medir y comparar el runtime Loom frente a llama.cpp ROCm/Vulkan sobre el mismo GGUF y las mismas prompts, con metodología reproducible (runners DevLab Dispatch).
- Integración en pipelines con API OpenAI: la exposición de `/v1/chat/completions` permite sustituir el endpoint por un servidor local compatible con clientes existentes, con un límite de 4.096 tokens de salida por petición.
- Experimentación con modelos "uncensored": para investigadores interesados en estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados y locales.
- Prototipado de agentes y flujos multi-paso: aunque el soporte de tool calling no está determinado, el formato conversacional y el contexto largo permiten probar cadenas de prompts encadenadas manualmente.

## Benchmarks y rendimiento

Medidas publicadas por el autor en runners AMD DevLab Dispatch Strix Halo a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismas prompts y mismos argumentos de servidor (`-ngl 99 -cram 0 -c 65536 -np 1`). Valores mediana de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 54,4 | +12 % |
| Decode tok/s, contexto 2k | 53,0 | +12 % |
| Decode tok/s, contexto 32k | 53,0 | +19 % |
| Prefill tok/s, documento 1k | 169,0 | -83 % |
| Prefill tok/s, documento 2k | 168,4 | -84 % |
| Prefill tok/s, documento 8k | 167,1 | -85 % |
| Prefill tok/s, documento 16k | 166,5 | -85 % |
| Prefill tok/s, documento 32k | 165,7 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Notas metodológicas: Loom se sirve con espera activa (`completion_spin_ns=4294967295`); llama.cpp se mide en su servidor y Loom en el cliente; un margen dentro de ±3 % se considera empate; los runners varían entre sesiones; la roofline no se ha calculado. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF Q4_K_M de 35B ocupa aproximadamente 20-22 GB de pesos, a lo que se suma el pool de memoria del runtime (reservado de forma fija con `--pool_backing=fixed`).
- GPU objetivo: AMD Strix Halo (GPU integrada en APU con memoria unificada), validada en runners DevLab Dispatch a 85 W.
- GPU recomendadas: no se indican otras; el paquete está orientado específicamente a `amdgpu://` en Strix Halo.
- Compatibilidad con GPU de consumo: no confirmada; el requisito de memoria unificada de Strix Halo sugiere que GPUs de consumo con 24 GB o menos podrían no ser suficientes para el contexto completo de 40.960 tokens.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `85a695125d` de `loom-port`), Lemonade (`lemonade pull`), y descarga de pesos con `loom-fetch`. llama.cpp ROCm/Vulkan se usa como referencia comparativa, no como runtime del paquete.
- Latencia y throughput: decode de 53-54,4 tok/s y prefill de 165,7-169 tok/s según las medidas del autor en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea en el preset distribuido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom | 35B totales / 3B activos | 40.960 tokens (preset Loom) | MIT | Hugging Face, paquete Loom | Runtime Loom sobre AMD Strix Halo; decode +12-19 % vs llama.cpp, prefill -83-85 % |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | no disponible | Hugging Face, GGUF | Checkpoint base sin empaquetar; ejecutable con llama.cpp y otros runtimes GGUF |
| Qwen4-35B-A3B (modelo original de Qwen) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo de referencia de la familia sin el afinado "uncensored"; datos no confirmados en la información disponible |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento cognitivo frente a alternativas; la comparativa se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de `hrx-system` (`cffb8e5e85`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Correctitud sin evidencia: las puertas de verificación `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay garantía publicada de que las salidas coincidan con la referencia de llama.cpp.
- Modelo "uncensored": el afinado elimina los filtros de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o dañino y de alucinaciones no contenidas; no es adecuado para aplicaciones orientadas al público sin controles adicionales.
- Prefill muy lento: entre un 83 % y un 85 % por debajo de llama.cpp en procesamiento de prompts, lo que penaliza cargas con documentos largos o prompts extensos.
- Concurrencia limitada a 1 petición simultánea en el preset distribuido, con un máximo de 4.096 tokens de salida por petición.
- Capacidades sin determinar: tool calling, modo de razonamiento, entrada de imagen, audio y muestreo figuran como "not determined"; no deben asumirse en producción.
- Idiomas no especificados: no hay información sobre el soporte multilingüe real del modelo.
- Sesgos y alucinaciones: no se ha publicado información específica sobre sesgos del modelo base ni del afinado.
- Licencia MIT declarada en el paquete Loom; la licencia del modelo base y del GGUF de origen no figura en la información proporcionada, por lo que conviene verificarla antes de uso comercial.
- Los runners de medida varían entre sesiones y la roofline no se ha calculado, por lo que las cifras de rendimiento deben tomarse como orientativas.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen4-35B-A3B-Uncensored-GSQ-RCO-loom
- Checkpoint GGUF base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GSQ-RCO-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50522978440
- Fichero `info.json` con datos brutos de rendimiento: incluido en el repositorio del paquete en Hugging Face
