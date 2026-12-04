# 1bit-MONSTER/Flint-v1.1-GGUF-loom

## Resumen

Flint-v1.1-GGUF-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario 1bit-MONSTER a partir del checkpoint GGUF sin modificar `unsloth/flint-v1.1-GGUF`, en su cuantizacion `UD-Q4_K_XL`. No se trata de un modelo nuevo ni de un fine-tune: es un artefacto de empaquetado que traduce los pesos del GGUF original a programas ejecutables por el runtime `hrx-loom` sobre GPUs AMD, en concreto sobre un Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`) con soporte de tool calling, modo de razonamiento siempre activo, ventana de contexto de 262.144 tokens por peticion, concurrencia de 4 peticiones y un maximo de 4.096 tokens de salida por preset. La relevancia es acotada pero concreta: ofrece una via para servir un GGUF de razonamiento sobre hardware AMD integrado sin depender de llama.cpp, con puertas de correccion (correctness gates) verificadas frente a la referencia de llama.cpp.

La informacion disponible sobre el modelo subyacente (arquitectura, parametros, datos de entrenamiento) no aparece en la model card de este repositorio, que solo documenta el empaquetado y su validacion. Cualquier dato de arquitectura o entrenamiento debe consultarse en el repositorio de origen `unsloth/flint-v1.1-GGUF`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `unsloth/flint-v1.1-GGUF`; no documentada en esta tarjeta) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` (`weights.loom`, `program/*.loom`) mas `tokenizer.json`, `llm_config.json` y `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Runtime | hrx-loom 0.3.0 (`loom-serve`), backend AMD (amdgpu) |
| Muestreo | `temperature`, `top_p`, `top_k`, `seed` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente no se detalla en la informacion proporcionada; esta tarjeta describe exclusivamente el proceso de empaquetado. El flujo consiste en tomar el GGUF `flint-v1.1-UD-Q4_K_XL.gguf` del repositorio `unsloth/flint-v1.1-GGUF` (fijado en el commit `3a53d35`) y generar, mediante el workflow `loom-skills`, un conjunto de programas Loom y kernels especificos para el dispositivo, junto con una configuracion (`llm_config.json`) desde la que se generaron dichos programas.

No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones de arquitectura como atencion lineal o decodificacion especulativa; de hecho, la tarjeta marca la decodificacion especulativa como "not applicable" en este runtime. La innovacion tecnica del paquete es de infraestructura: kernels generados y validados contra referencia de llama.cpp, con comprobaciones de equivalencia token a token y de consistencia bajo concurrencia.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento en modo "thinking" siempre activo (no configurable; el ajuste de esfuerzo de razonamiento figura como no aplicable).
- Tool calling estilo OpenAI: acepta `tools` y emite `tool_calls`; validado en un bucle multi-turno de llamadas a herramientas (`agent` gate superado).
- Muestreo configurable con `temperature`, `top_p`, `top_k` y `seed`.
- Contexto largo de hasta 262.144 tokens por peticion.
- Concurrencia de hasta 4 peticiones con consistencia verificada (misma salida que en ejecucion aislada).
- Sin entrada de imagen ni de audio (marcadas como no aplicables).
- Sin decodificacion especulativa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat sobre hardware AMD integrado: el paquete permite levantar un endpoint compatible con OpenAI en un Ryzen AI Max+ 395 con `loom-serve`, util para prototipos locales sin GPU dedicada y sin depender de llama.cpp.
- Agentes con tool calling: el gate `agent` valida el renderizado exacto de prompts, la reutilizacion de historial y la validez de las llamadas a herramientas en bucles multi-turno, lo que lo hace apto para asistentes que consultan APIs o bases de datos.
- Analisis de documentos largos: con 262.144 tokens de contexto por peticion se pueden procesar contratos, informes o expedientes completos en una sola pasada, siempre que el modelo base rinda bien a esa longitud (no verificado en esta tarjeta).
- Razonamiento asistido en flujos internos: al tener el modo thinking siempre activo, encaja en tareas de analisis paso a paso donde no se requiere desactivar el razonamiento para ahorrar latencia.
- Sustitucion controlada de llama.cpp: para equipos que ya operan sobre ROCm y quieren evaluar el runtime Loom manteniendo equivalencia funcional con la referencia de llama.cpp, gracias a las puertas `golden` y `compare`.
- Despliegue de bajo coste con licencia permisiva: la licencia MIT del paquete facilita integrarlo en productos comerciales internos, sujeto a revisar la licencia del checkpoint base.
- Evaluacion comparativa de runtimes: util como banco de pruebas para medir correccion y consistencia de un runtime alternativo frente a llama.cpp en el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La tarjeta solo aporta puertas de correccion funcional y advierte explicitamente de que no se ha medido throughput en el dispositivo Strix Halo.

| Puerta de correccion | Descripcion | Resultado |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | Pasa (65/65) |
| `golden` | Tokens greedy y top-5 log-probs frente a llama.cpp con el mismo GGUF (prompts cortos y documentos de 1k a 32k) | Pasa |
| `compare` | Salida greedy frente a llama.cpp token a token; toda divergencia es un empate cercano | Pasa |
| `consistency` | Peticiones concurrentes producen la misma salida que ejecutadas por separado | Pasa |
| `agent` | Bucle multi-turno de tool calling: renderizado exacto, reutilizacion de historial, llamadas validas | Pasa |
| `sampling` | `temperature`, `top_k` y `seed` se comportan segun lo especificado; distribucion del primer token coincide con llama.cpp | Pasa |
| `vision` | Entrada de imagen frente a llama.cpp | No aplicable |
| `spec` | Decodificacion especulativa activada frente a desactivada | No aplicable |
| `agent_think_off` | Bucle de tool calling con thinking desactivado | No aplicable |
| `logits` | Lectura de logits en host (`llm.logits`): argmax por fila y top-k frente a llama.cpp | Sin evidencia |
| `decision` | Respuestas de decision (choice, score, probabilidades) frente a llama.cpp | No aplicable |

Las puertas marcadas como superadas se ejecutaron en local el 2026-12-02 con `LEVEL=quick` sobre un AMD Ryzen AI Max+ 395 con Radeon 8060S, Puppy 26.04 y version de hrx-loom no registrada. No hay cifras de latencia ni de tokens por segundo.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es una cuantizacion Q4_K_XL, pero el tamano en parametros no se documenta en esta tarjeta, por lo que no puede estimarse la huella de memoria.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, Radeon 8060S), con backend `amdgpu://` del runtime Loom.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles; el paquete esta generado y validado para el dispositivo AMD citado y no se declara compatibilidad con otras GPU.
- Ajustes de despliegue relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizacion en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecimiento elastico.
- Opciones de despliegue: `loom-serve` (runtime hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) y descarga del paquete con `loom-fetch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no medidos en el dispositivo segun la propia tarjeta.

## Comparativa con modelos similares

| Aspecto | Flint-v1.1-GGUF-loom | unsloth/flint-v1.1-GGUF (origen) | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete de despliegue Loom generado a partir del GGUF | Checkpoint GGUF del modelo | Runtime de referencia |
| Parametros | No disponible | No disponible en la informacion | No aplicable |
| Contexto | 262.144 tokens por peticion | No disponible en la informacion | Depende de configuracion |
| Tool calling | Si, estilo OpenAI | Depende del runtime | Si, via plantilla de chat |
| Razonamiento | Siempre activo | Depende del runtime | Depende de configuracion |
| Licencia | MIT | No disponible en la informacion | MIT |
| Hardware | AMD gfx1151 (Strix Halo) | Multiples backends | Multiples backends (CPU, CUDA, ROCm, Metal) |
| Rendimiento medido | Sin cifras de throughput | No disponible | Referencia usada en las puertas de correccion |

No se dispone de datos para comparar con otros modelos de la misma categoria por tamano o tarea, ya que la informacion proporcionada no incluye parametros ni resultados de calidad del modelo subyacente.

## Limitaciones y advertencias

- El repositorio es un empaquetado de despliegue, no un modelo entrenado; no aporta mejoras de calidad respecto al GGUF de origen.
- Sin cifras de rendimiento: la tarjeta declara explicitamente que no se ha medido throughput en el dispositivo Strix Halo.
- La puerta `logits` figura como "sin evidencia", por lo que la lectura de logits en host no esta validada.
- Compatibilidad de hardware restringida en la practica al dispositivo AMD documentado; no se declaran pruebas en otras GPU.
- El modo de razonamiento esta siempre activo y no puede ajustarse (el esfuerzo de razonamiento no es aplicable), lo que incrementa tokens generados y latencia en tareas simples.
- Sin soporte de vision ni audio, y sin decodificacion especulativa.
- Limite de 4.096 tokens de salida por preset, inferior al contexto de entrada disponible.
- Concurrencia maxima de 4 peticiones; no apto para cargas de alta concurrencia sin escalado horizontal.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; deben asumirse los del checkpoint base.
- Idiomas soportados no documentados; no debe asumirse un rendimiento multilingue sin verificar el modelo de origen.
- La licencia MIT aplica a este paquete; la licencia y condiciones del checkpoint `unsloth/flint-v1.1-GGUF` deben verificarse por separado antes de uso comercial.
- Las puertas se ejecutaron en modo `LEVEL=quick` y con una version de hrx-loom no registrada, lo que limita la reproducibilidad exacta de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Flint-v1.1-GGUF-loom
- Checkpoint de origen: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
