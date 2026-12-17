# loom-draft/master-is-six-Qwen4-35B-A3B-RP-Uncensored-loom

## Resumen

`loom-draft/master-is-six-Qwen4-35B-A3B-RP-Uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF`, en su variante cuantizada Q4_K_M. No es un modelo nuevo ni un fine-tune adicional: es un artefacto de portabilidad generado con la herramienta `loom-port` (sin LLM en el bucle) que traduce el grafo de un GGUF a programas ejecutables sobre el runtime `hrx-loom`, orientado a GPU AMD (ROCm) y, segun las etiquetas del autor, a Strix Halo (gfx1151).

El modelo subyacente, por nomenclatura, es un Qwen de cuarta generacion con arquitectura MoE de 35B parametros totales y 3B activos (`35B-A3B`), afinado para roleplay (`RP`) y sin censura (`Uncensored`). La relevancia de este paquete no esta en la calidad del modelo, sino en que demuestra un flujo alternativo a llama.cpp para ejecutar GGUF en hardware AMD integrado, con API compatible con OpenAI (`/v1/chat/completions`).

El estado del paquete es de borrador: la propia tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo y que es necesario compilar `loom-serve` desde un commit concreto de `loom-port`. Ademas, todas las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, segun la nomenclatura `35B-A3B` del modelo base; detalles de capas y expertos no disponibles |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante referenciada en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` + `weights.loom`; incluye `tokenizer.json` y `llm_config.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Plataforma objetivo | AMD ROCm, gfx1151 (Strix Halo) segun etiquetas |
| Version de tarjeta | `loom-card/3`; generador `7742274` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: no se documentan tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineamiento. Lo unico deducible es la nomenclatura del checkpoint de origen (`Qwen4-35B-A3B-RP-Uncensored`), que sugiere una arquitectura MoE con 35B parametros totales y 3B activos, afinada para roleplay y con las salvaguardas reducidas o eliminadas. El sufijo `RP-Uncensored` indica un ajuste orientado a conversacion de rol sin filtros de contenido, pero no se detalla el metodo de ajuste.

La innovacion tecnica del artefacto es el propio formato Loom: `loom-port` genera programas `.loom` a partir del GGUF original (commit `5bbcd65` del repositorio `master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF`), que se ejecutan sobre `hrx-loom` con backend ROCm. La tarjeta describe un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con una referencia de llama.cpp sobre el mismo GGUF, incluyendo comparacion de log-probabilidades top-5 y divergencias token a token. En la version publicada, ninguna de esas puertas tiene medicion registrada para Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Roleplay y conversacion sin filtros de contenido, segun la naturaleza `RP-Uncensored` del checkpoint de origen.
- Tool calling: estado "not determined" en la tarjeta; existe una puerta `agent` para bucles multi-turno de tool calling, pero sin evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; existen puertas `agent_think_off` y de esfuerzo de razonamiento, sin medicion.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la tarjeta.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Multilingue: no disponible; no se declaran idiomas soportados.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo base esta afinado explicitamente para RP sin censura, y el paquete expone una API de chat compatible con OpenAI, por lo que puede conectarse a frontends de chat existentes sin adaptadores.
- Ejecucion local en equipos AMD Strix Halo: el paquete esta orientado a gfx1151 y evita depender de llama.cpp, lo que resulta util en estaciones de trabajo con Ryzen AI Max+ 395 y ROCm.
- Prototipado de agentes conversacionales con contexto largo: los 40.960 tokens por peticion permiten mantener historiales extensos o documentos largos en una unica conversacion, aunque la ausencia de evidencia en la puerta `agent` obliga a validar el tool calling antes de usarlo en produccion.
- Evaluacion comparativa de runtimes: las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) estan disenadas para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de portabilidad.
- Servicio local mono-usuario: con concurrencia de 1 y 4.096 tokens de salida, encaja en escenarios de asistente personal o estacion de trabajo individual, no en servidores multiusuario.
- Integracion en pipelines con cliente OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, puede sustituir a un endpoint remoto en herramientas que ya hablen ese protocolo, siempre que no se requiera vision ni concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo "are not yet re-measured", y todas las puertas de correccion aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros en Q4_K_M, la huella de pesos ronda los 20 GB, pero la tarjeta no publica la cifra ni el consumo del pool de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm; no se mencionan otras GPU.
- GPU consumer: el paquete esta pensado para GPU integrada AMD de memoria unificada; no hay datos para RTX 4090, A100 ni H100.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, y Lemonade como cliente (`lemonade pull`). Con las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade el paquete no se puede servir: hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de arranque relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| Este paquete (`loom-draft/...-loom`) | 35B totales / 3B activos (MoE) | 40.960 tokens (preset Loom) | `.loom` sobre `hrx-loom` (ROCm) | MIT | Borrador, sin mediciones |
| `master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF` | 35B totales / 3B activos (MoE) | no disponible | GGUF, ejecutable con llama.cpp | MIT (heredada) | Checkpoint de origen |
| Otros modelos Qwen MoE de ~30-35B | no disponible | no disponible | GGUF / safetensors | no disponible | no disponible |

No se dispone de datos de rendimiento del paquete ni de sus alternativas en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte de que `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; se requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: las doce puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.
- Sin mediciones de rendimiento: no hay comparativa publicada frente a llama.cpp en el hardware objetivo.
- Tool calling, razonamiento y muestreo sin determinar: la tarjeta marca estas capacidades como "not determined".
- Sin soporte de vision en Loom, aunque el modelo upstream si la tiene.
- Concurrencia de 1 peticion y limite de 4.096 tokens de salida, lo que restringe el uso en produccion multiusuario.
- Modelo `RP-Uncensored`: el ajuste elimina o reduce filtros de contenido, con el riesgo asociado de generar material inapropiado; requiere politicas de moderacion en cualquier despliegue publico.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni de conocimiento.
- Idiomas soportados no declarados.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint de origen y de los pesos derivados.
- El identificador del paquete y la fecha de creacion (2026-12-17) no permiten confirmar la procedencia del modelo base `Qwen4-35B-A3B`; no se ha localizado documentacion publica de ese checkpoint en la busqueda realizada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/master-is-six-Qwen4-35B-A3B-RP-Uncensored-loom
- Checkpoint GGUF de origen: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
