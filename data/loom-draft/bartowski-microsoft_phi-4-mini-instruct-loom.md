# loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom

## Resumen

`loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom` es un paquete de inferencia para el runtime Loom (entorno de ejecucion de modelos sobre ROCm/hrx-system, orientado a GPUs AMD Strix Halo) que empaqueta el checkpoint GGUF `microsoft_Phi-4-mini-instruct-Q4_K_M.gguf` de bartowski en formato `.loom` (programas compilados y una tarjeta `model.json`). No es un modelo nuevo ni un fine-tuning: el autor (loom-draft) genera el paquete con la herramienta `loom-port` a partir del GGUF sin modificar.

El modelo subyacente es Phi-4-mini-instruct de Microsoft, un transformer decoder-only de 3.800 millones de parametros disenado para instrucciones, razonamiento y codigo en contexto largo. El paquete Loom expone el modelo mediante una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por peticion y 4.096 tokens maximos de salida, y publica mediciones de rendimiento frente a llama.cpp ROCm sobre AMD Strix Halo.

Su relevancia es de nicho: sirve para desplegar Phi-4-mini en GPUs AMD Strix Halo con el runtime Loom, pero es un draft runtime (loom-port `85a695125d`), no soportado aun por hrx-loom 0.3.0 ni por Lemonade, y sin evidencias de validacion de correctitud (kernel_tests, golden, compare y kl marcados como "no evidence").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct); el paquete es un runtime .loom sobre GGUF |
| Parametros totales | 3,8 B (Phi-4-mini-instruct; dato no explicitado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete incluye solo esa cuantizacion |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (`microsoft_Phi-4-mini-instruct-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente, Phi-4-mini-instruct de Microsoft, es un transformer decoder-only de 3,8 B de parametros entrenado para seguir instrucciones, con soporte de razonamiento y generacion de codigo. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos no estan en la ficha proporcionada.

El paquete Loom no modifica el checkpoint: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF Q4_K_M de bartowski, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports del runtime. La innovacion tecnica no esta en el modelo sino en el runtime: ejecucion nativa sobre AMD Strix Halo con espera activa de completions GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), lo que mejora el rendimiento en contextos largos frente a llama.cpp ROCm (hasta +89 % en decode a 32k). No hay decodificacion especulativa (no existe cabeza MTP en el GGUF ni drafter publicado para este modelo).

## Capacidades

- Generacion de texto e instrucciones en ingles (idiomas soportados no detallados en la ficha).
- Razonamiento y matematicas: capacidades propias de Phi-4-mini-instruct.
- Generacion de codigo: capacidades propias de Phi-4-mini-instruct.
- Tool calling / function calling: estado "not determined" en la ficha del paquete Loom.
- Modo de razonamiento / thinking: no aplicable segun la ficha (no se declara soporte de etiquetas think).
- Vision: no aplicable.
- Audio: no aplicable.
- API compatible con OpenAI: `/v1/chat/completions`.
- Concurrencia: 1 peticion concurrente.
- Salida maxima: 4.096 tokens (preset `max_tokens`).
- Contexto: 40.960 tokens por peticion.
- Decodificacion especulativa: no aplicable.

## Casos de uso

- Despliegue local en AMD Strix Halo: ejecutar Phi-4-mini-instruct Q4_K_M en GPUs AMD Strix Halo mediante `loom-serve` o Lemonade, aprovechando el rendimiento superior en contextos largos (27,0 tok/s de decode a 32k frente a llama.cpp ROCm).
- Asistente de chat con API OpenAI: exponer el modelo en `http://127.0.0.1:8080/v1/chat/completions` para integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambios de codigo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto, resumir o extraer informacion de documentos de hasta ~32k tokens, donde el paquete Loom muestra su mayor ventaja de rendimiento (+89 % en decode a 32k frente a llama.cpp).
- Generacion de codigo asistida en local: usar Phi-4-mini-instruct para autocompletado y explicacion de codigo en un entorno de desarrollo sobre hardware AMD, sin depender de servicios en la nube.
- Evaluacion de rendimiento de runtimes: comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, usando las metricas publicadas (decode, prefill, 4 streams) como referencia.
- Prototipado de agentes de un solo hilo: con 1 peticion concurrente y 4.096 tokens de salida, es adecuado para flujos secuenciales de pregunta-respuesta o pipelines de un solo paso, no para cargas concurrentes.
- Educacion y experimentacion: probar el ecosistema Loom (loom-port, loom-serve) en un entorno controlado con un modelo pequeno de 3,8 B y cuantizacion Q4_K_M.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (85 W), comparado con llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y las mismas prompts (mediana de 6 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 72,0 | -4 % |
| Decode tok/s, contexto 2k | 65,7 | +8 % |
| Decode tok/s, contexto 32k | 27,0 | +89 % |
| Prefill tok/s, documento 1k | 2533,3 | +6 % |
| Prefill tok/s, documento 2k | 2498,1 | +8 % |
| Prefill tok/s, documento 8k | 1947,3 | +0 % |
| Prefill tok/s, documento 16k | 1468,3 | -7 % |
| Prefill tok/s, documento 32k | 976,4 | -12 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence".

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 3,8 B de parametros en Q4_K_M el peso ronda los 2,3 GB, pero la ficha no lo confirma.
- GPU objetivo: AMD Strix Halo (las mediciones se realizaron en AMD DevLab Dispatch Strix Halo, runner X2-LA03-S03-D06, Linux).
- GPU consumer: no disponible; el paquete esta orientado a AMD Strix Halo y no se documenta compatibilidad con NVIDIA ni con GPU consumer convencionales.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`), Lemonade (`lemonade pull loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom`).
- Latencia y throughput: 72,0 tok/s de decode en prompt corto, 65,7 tok/s a 2k, 27,0 tok/s a 32k; prefill de 2533,3 tok/s en 1k y 976,4 tok/s en 32k.
- Concurrencia: 1 peticion concurrente; el rendimiento de 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct (GGUF de bartowski, Q4_K_M) | 3,8 B | 40.960 tokens (preset Loom) | Referencia de calidad: no disponible | MIT | Hugging Face (bartowski/microsoft_Phi-4-mini-instruct-GGUF) |
| Este paquete Loom | 3,8 B | 40.960 tokens | Decode 72,0 tok/s (corto), 27,0 tok/s (32k); prefill 2533,3 tok/s (1k) | MIT | Hugging Face (loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom) |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 3,8 B | Configurado a 65.536 en el benchmark | Inferior en decode a 2k (-8 %) y 32k (-89 %); superior en prefill a 16k y 32k | MIT (modelo) | Disponible como runtime |

No se dispone de datos de comparacion con otros modelos de 3-4 B en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron con loom-port `85a695125d` y no los sirven hrx-loom 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit para usarlos.
- Sin evidencias de correctitud: `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence"; no hay validacion frente a la referencia de llama.cpp.
- Tool calling no determinado: la ficha marca "not determined", por lo que no debe asumirse soporte de function calling.
- Concurrencia limitada a 1 peticion; no apto para cargas con multiples usuarios simultaneos.
- Maximo de 4.096 tokens de salida por peticion.
- Idiomas soportados no disponibles en la ficha; no confirmar uso multilingue sin verificar el modelo base.
- Licencia MIT del paquete; el modelo base Phi-4-mini-instruct es de Microsoft (verificar terminos del modelo base para uso comercial).
- Riesgo de alucinacion inherente a modelos de 3,8 B; no hay evaluaciones de calidad publicadas en la ficha.
- Rendimiento inferior a llama.cpp en prefill de contextos muy largos (16k y 32k: -7 % y -12 %).
- Tamano del repo 0.0 GB segun la ficha de Hugging Face, dato que no refleja el contenido real del paquete.
- Solo se incluye la cuantizacion Q4_K_M; no hay otras cuantizaciones en el paquete.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-microsoft_Phi-4-mini-instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/microsoft_Phi-4-mini-instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50532240889
