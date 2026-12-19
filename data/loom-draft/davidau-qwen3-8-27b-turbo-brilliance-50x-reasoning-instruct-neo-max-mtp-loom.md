# loom-draft/DavidAU-Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-loom

## Resumen

Este repositorio no contiene un modelo entrenado de forma independiente, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF` de DavidAU, en cuantizacion Q4_K_M. El paquete lo publica el usuario `loom-draft` bajo licencia MIT y esta orientado a la ejecucion del modelo sobre GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el runtime `hrx-loom` y el servidor `loom-serve`.

El modelo subyacente es un fine-tune de 27.000 millones de parametros de la familia Qwen3.8, con modo de razonamiento e instrucciones, mas un modulo MTP (multi-token prediction) segun el nombre del checkpoint. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una concurrencia de una sola peticion.

Su relevancia es acotada y experimental: se trata de un borrador de runtime ("draft runtime") generado automaticamente sin intervencion de un LLM en el bucle, cuyas puertas de correccion frente a llama.cpp no se han vuelto a medir todavia. Es util para quien quiera probar la pila Loom en hardware AMD Strix Halo, no como sustituto de un despliegue estandar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base de la familia Qwen3.8; detalles internos no disponibles) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom`, `weights.loom`) generado desde GGUF Q4_K_M |
| Tamano del repositorio | 0,0 GB (sin pesos descargados en el momento de la consulta) |
| Salida maxima | 4.096 tokens (`max_tokens` del preset) |
| Concurrencia | 1 peticion simultanea |
| API | OpenAI-compatible `/v1/chat/completions` |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde a la familia Qwen3.8 en su variante de 27B, con un fine-tune de instrucciones y razonamiento realizado por DavidAU y un componente MTP (multi-token prediction) indicado en el nombre del checkpoint. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco hay informacion sobre innovaciones tecnicas especificas del fine-tune mas alla de lo que sugiere su nomenclatura.

El paquete Loom en si no modifica los pesos: `loom-port` genera programas `.loom` que ejecutan el mismo GGUF Q4_K_M sobre el runtime `hrx-loom` (revision `cffb8e5e85` de ROCm/hrx-system, con backports de runtime del commit `85a695125d` de loom-port). La generacion se hizo sin un LLM en el bucle. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de las puertas de correccion, y `REPORT.md` con la metodologia de medida.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Modo de razonamiento: el nombre del checkpoint indica "Reasoning-Instruct", pero la tarjeta marca tool calling, reasoning/thinking y reasoning effort como "not determined".
- Contexto de 40.960 tokens por peticion, suficiente para documentos de 1k-32k tokens segun las puertas de correccion descritas.
- Tool calling: no determinado en esta build.
- Agentes y razonamiento multi-paso: no determinado; existen puertas `agent` y `agent_think_off` definidas pero sin medicion registrada.
- Entrada de imagen: no soportada en Loom, aunque el modelo original si la admite.
- Entrada/salida de audio: no aplicable.
- Multilingue: no disponible (idiomas no declarados en la tarjeta).
- Muestreo configurable (temperature, top_k, seed, penalizaciones): no determinado en esta build.
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Evaluacion de la pila Loom en Strix Halo: ejecutar `loom-serve` con el preset y medir latencia y correccion frente a llama.cpp sobre el mismo GGUF, para decidir si la ruta Loom es viable en un APU AMD.
- Prototipado de asistentes conversacionales locales: con 40.960 tokens de contexto se pueden mantener conversaciones multi-turno con documentos largos en un equipo de sobremesa sin GPU discreta.
- Analisis de documentos extensos en local: el contexto de 40k tokens permite resumir o extraer informacion de informes de hasta decenas de miles de tokens, siempre que se acepte el limite de 4.096 tokens de salida.
- Integracion con clientes OpenAI-compatibles: al exponer `/v1/chat/completions`, cualquier SDK que apunte a `http://127.0.0.1:8080` puede consumirlo sin cambios de codigo, util para pruebas de integracion.
- Pruebas de regresion de kernels: las puertas `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits` y `decision` permiten comparar la salida de Loom con la referencia de llama.cpp token a token.
- Experimentacion con modelos de razonamiento cuantizados: el checkpoint Q4_K_M de 27B con MTP sirve para estudiar el efecto de la cuantizacion en tareas de razonamiento, aunque las capacidades de thinking no estan confirmadas en esta build.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion en herramientas internas, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero la tarjeta no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada.
- GPU discretas: no se documenta soporte para A100, H100 ni RTX 4090 en esta tarjeta.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull ...`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Ajustes recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (loom-draft) | 27B | 40.960 tokens | Loom desde GGUF Q4_K_M | MIT | Borrador de runtime, puertas sin medir, solo Strix Halo |
| DavidAU/Qwen3.8-27B-...-GGUF (origen) | 27B | no disponible en la tarjeta | GGUF | no disponible | Checkpoint original del que se genera el paquete |
| llama.cpp sobre el mismo GGUF | 27B | no disponible | GGUF | MIT (herramienta) | Referencia usada por las puertas de correccion |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; las cifras de benchmarks y de rendimiento no estan publicadas.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto.
- Todas las puertas de correccion frente a llama.cpp figuran como "not yet re-measured": no hay evidencia registrada de que la salida coincida token a token con la referencia.
- El rendimiento en Strix Halo no se ha vuelto a medir; no hay cifras de latencia ni throughput.
- Tool calling, razonamiento, esfuerzo de razonamiento y muestreo figuran como "not determined": no se debe asumir que funcionen en produccion.
- La entrada de imagen no esta soportada en Loom, aunque el modelo original si la admite.
- Concurrencia limitada a una sola peticion simultanea y salida maxima de 4.096 tokens.
- El repositorio aparece con 0,0 GB y 0 descargas en el momento de la consulta: no hay pesos empaquetados en el propio repo.
- La licencia MIT del paquete no sustituye a las condiciones del modelo base, que no se detallan en la tarjeta.
- Riesgo de alucinacion y sesgos: no evaluados en esta build; no hay datos de benchmarks ni de evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-loom
- Checkpoint GGUF de origen: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
