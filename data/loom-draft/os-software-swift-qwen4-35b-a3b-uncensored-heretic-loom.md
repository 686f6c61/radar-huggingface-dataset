# loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom

## Resumen

`loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Swift-Qwen4-35B-A3B-Uncensored-Heretic-UD-Q4_K_XL` (dos ficheros, cuantizacion Q4_K_XL) del repositorio `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF`. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (`4804a0259e`), sin ningun LLM en el bucle de generacion.

El modelo subyacente es un Qwen de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos, es decir, una arquitectura Mixture-of-Experts (MoE) con aproximadamente un 8,6 % de parametros activos por token. La variante "Uncensored-Heretic" indica un ajuste fino orientado a eliminar los filtros de rechazo del modelo original; el paquete Loom no modifica los pesos, solo los recompila para el runtime Loom sobre GPUs AMD.

La relevancia de este paquete es de infraestructura mas que de modelado: permite ejecutar el GGUF en GPUs AMD (en concreto el APU Ryzen AI Max+ 395 "Strix Halo", gfx1151) mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI `/v1/chat/completions`. Es un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo y hay que compilar `loom-serve` desde el commit indicado. No hay descargas ni likes registrados y las mediciones de rendimiento y correctitud estan pendientes de re-medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Qwen4, inferida del nombre del checkpoint) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, GGUF; dos ficheros `-00001-of-00002`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) y programas `.loom` + `weights.loom` (paquete Loom) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | `loom-serve` (hrx-loom) o Lemonade; backend AMD `amdgpu://` |
| Modelo base | `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF` |

## Arquitectura y entrenamiento

El checkpoint subyacente es un transformer Mixture-of-Experts de la familia Qwen4 con 35B parametros totales y 3B activos por token. La nomenclatura "A3B" confirma el regimen MoE: solo una fraccion pequena de los expertos se activa en cada paso de decodificacion, lo que reduce el coste computacional por token respecto a un modelo denso de 35B. La cuantizacion UD-Q4_K_XL (Unsloth Dynamic Q4_K_XL) es una cuantizacion GGUF de 4 bits con mezcla dinamica de tipos por capa, pensada para conservar calidad en capas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o similar. El sufijo "Uncensored-Heretic" sugiere un ajuste fino de "abliteracion" o eliminacion de rechazos sobre el modelo base, pero la tarjeta no documenta el procedimiento. El paquete Loom en si no entrena ni modifica los pesos: `loom-port` genera los programas `.loom` y el `weights.loom` a partir del GGUF original y del `llm_config.json`, mas un `tokenizer.json`. La tarjeta indica que la decodificacion especulativa no aplica (`— not applicable`) en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidad de vision: el modelo original la tiene, pero el paquete Loom no la soporta (`image input: not supported by Loom`).
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Razonamiento multi-paso y agentes: no determinado; existe una gate `agent` y `agent_think_off` en el plan de pruebas, pero sin ejecucion registrada.
- Sampling: estado "no determinado"; existe una gate `sampling` (temperature, top_k, seed, min_p, penalizaciones) sin ejecucion registrada.
- Capacidades multilingues: no disponible; la tarjeta no lista idiomas.
- Salida maxima de 4.096 tokens por peticion (limite del preset).
- Concurrencia de una sola peticion simultanea.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD con APU Strix Halo: el modelo se sirve con `loom-serve` sobre `amdgpu://` y expone `/v1/chat/completions`, de modo que cualquier cliente compatible con OpenAI puede conectarse a `http://127.0.0.1:8080`. Es adecuado porque el paquete esta compilado especificamente para gfx1151 y evita depender de CUDA.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, permite resumir, extraer informacion o hacer preguntas sobre contratos, informes o codigo de hasta decenas de miles de tokens sin trocear, siempre que la salida quepa en 4.096 tokens.
- Evaluacion de modelos sin censura en investigacion de seguridad: la variante "Uncensored-Heretic" permite estudiar comportamientos de rechazo, sesgos y jailbreaks en un modelo de 35B con coste de inferencia de 3B activos, util en laboratorios que analizan alineacion.
- Prototipado de pipelines de agentes con tool calling: aunque el soporte de tool calling no esta verificado en este paquete, la API es compatible con OpenAI y el modelo subyacente es de la familia Qwen, por lo que se puede probar un bucle multi-turno antes de comprometerse a un despliegue en produccion; conviene validar la gate `agent` antes.
- Generacion de codigo asistida en un entorno de desarrollo aislado: un modelo Qwen4 de 35B/3B activos con contexto de 40k puede autocompletar y explicar codigo en un IDE local sin enviar datos a la nube, lo que encaja en entornos con requisitos de privacidad.
- Servidor de chat interno de baja concurrencia: con una sola peticion concurrente y 4.096 tokens de salida, es adecuado para un equipo pequeno o un uso individual, no para atencion al cliente con muchas sesiones simultaneas.
- Banco de pruebas de runtimes AMD: el paquete incluye gates de correctitud (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `consistency`, `agent`) frente a llama.cpp, por lo que sirve para validar el backend Loom en gfx1151 antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta Loom indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y todas las gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia de orden de magnitud, un GGUF Q4_K_XL de 35B ocupa aproximadamente 18-22 GB de pesos, mas overhead de contexto y pools; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con backend `amdgpu://`. No hay soporte documentado para NVIDIA CUDA en este paquete.
- Cabe en GPU de consumo: si, en APUs con memoria unificada como Strix Halo; no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (hrx-loom) y Lemonade (`lemonade pull ...`). La tarjeta advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete todavia y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom` | 35B totales / 3B activos (MoE) | 40.960 tokens | Sin mediciones publicadas | MIT | Paquete Loom draft; requiere `loom-serve` compilado |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF` (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | MIT (segun el paquete) | GGUF en Hugging Face; ejecutable con llama.cpp |
| Otros Qwen4 MoE de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al propio GGUF de origen ejecutado en llama.cpp: la tarjeta Loom define gates de correctitud (`golden`, `compare`, `kl`, etc.) que comparan tokens greedy, log-probs top-5 y distribuciones de siguiente palabra contra una referencia de llama.cpp sobre el mismo GGUF. Esas gates no tienen ejecucion registrada, por lo que no hay evidencia de paridad todavia.

## Limitaciones y advertencias

- Estado "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`. No es apto para produccion sin esa compilacion.
- Sin evidencias de correctitud: todas las gates estan "not yet re-measured"; no hay datos de que la salida coincida con llama.cpp ni de que el sampling se comporte como se especifica.
- La variante "Uncensored-Heretic" ha sido ajustada para eliminar rechazos; puede producir contenido sensible, ofensivo o inseguro y no es adecuada para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no cuantificado; al ser un ajuste fino sin documentar sobre un modelo de 35B, el riesgo de fabricacion de hechos es el habitual en modelos de este tamano y no hay evaluaciones publicadas.
- Tool calling, modo thinking, razonamiento multi-paso y sampling figuran como "no determinado": no se deben asumir en produccion sin validarlos.
- Vision no soportada en el paquete Loom aunque el modelo original la tenga.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens: no apto para cargas de alta concurrencia o respuestas muy largas.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento multilingue sin evaluacion.
- Licencia MIT declarada en el paquete, pero el modelo base y el ajuste "Uncensored-Heretic" pueden tener condiciones adicionales no documentadas; conviene revisar la licencia del repositorio `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF` antes de uso comercial.
- Dependencia de hardware concreto: el paquete esta orientado a AMD gfx1151 (Strix Halo); no hay soporte documentado para CUDA ni para otras GPUs AMD.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte verificado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/OS-Software-Swift-Qwen4-35B-A3B-Uncensored-Heretic-loom
- Modelo base (GGUF): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
