# loom-draft/mfielding92-UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-loom

## Resumen

`loom-draft/mfielding92-UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) para el checkpoint GGUF `mfielding92/UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF`, en su variante cuantizada `UD-Q4_K_XL`. Lo publica el usuario `loom-draft` y no contiene pesos nuevos: es una conversion generada con la herramienta `loom-port` (commit `c78994a957`) a partir del GGUF original, sin modificarlo.

El modelo subyacente es un Qwen3.6 de 35B parametros totales con 3B activos (arquitectura MoE, segun la nomenclatura `35B-A3B`), afinado con destilacion de razonamiento a partir de trazas de Claude 4.6 Opus. El paquete Loom esta pensado para ejecutar ese GGUF sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante `loom-serve` o Lemonade.

Su relevancia es acotada: se trata de un borrador de runtime (los programas no los sirve todavia `hrx-loom` 0.3.0 publicado ni Lemonade), con 0 descargas y 0 likes, y sin mediciones de rendimiento ni de correccion registradas para Strix Halo. Es material de evaluacion temprana del ecosistema Loom, no un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida de la nomenclatura `35B-A3B`; no detallada en la model card) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete Loom deriva de ese unico checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como `program/*.loom` + `weights.loom` + `model.json` |
| Modelo base | mfielding92/UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Tamano del repo | 0,0 GB (sin pesos en el repositorio; se descargan con `loom-fetch`) |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo subyacente: solo indica que el paquete envuelve el GGUF `Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-UD-Q4_K_XL.gguf` sin modificarlo. Por la nomenclatura cabe inferir un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos, pero no hay datos en la informacion disponible sobre numero de capas, dimension de atencion, numero de expertos, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El sufijo "Claude-4.6-Opus-Reasoning-Distilled" sugiere un proceso de destilacion de trazas de razonamiento de Claude 4.6 Opus, aunque el autor no documenta el procedimiento.

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: `loom-port` genera programas Loom (`.loom`) especificos para el checkpoint, con kernels compilados para gfx1151 y un `model.json` que fija el preset. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) y permite dos ajustes de ejecucion relevantes: `completion_spin_ns=4294967295` para espera activa de finalizaciones en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado en lugar de crecimiento elastico. No hay decodificacion especulativa (marcada como no aplicable) ni soporte de audio.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta afinado para razonamiento segun su nombre ("Reasoning-Distilled"), pero el paquete Loom marca el soporte de razonamiento y thinking como "not determined".
- Codigo y matematicas: no documentado en la informacion disponible.
- Tool calling / function calling: marcado como "not determined"; existe una puerta de correccion `agent` para bucles multi-turno de tool calling, pero sin ejecucion registrada.
- Agentes y razonamiento multi-paso: previsto en las puertas `agent` y `agent_think_off`, sin evidencia registrada.
- Multilingue: no disponible.
- Vision: el modelo base tiene entrada de imagen, pero Loom no la soporta; el paquete marca `image input` como no soportado.
- Audio: no aplicable.
- Muestreo: `temperature`, `top_k` y `seed` estan previstos en la puerta `sampling`, sin ejecucion registrada.
- API: endpoint compatible con OpenAI `/v1/chat/completions`, 1 peticion concurrente, 40.960 tokens de contexto y 4.096 de salida maxima.

## Casos de uso

- Evaluacion de runtime Loom sobre Strix Halo: el proposito real del paquete es probar la generacion de programas `.loom` y la ejecucion de un MoE de 35B en gfx1151 con `loom-serve`. Adecuado porque el preset ya fija contexto, concurrencia y salida maxima, y porque las puertas de correccion (`golden`, `compare`, `kl`) comparan token a token contra llama.cpp sobre el mismo GGUF.
- Pruebas de correccion numerica frente a llama.cpp: las puertas `kl` y `logits` comparan las probabilidades de siguiente token de Loom contra una ejecucion f32 del mismo GGUF. Util para validar kernels generados antes de adoptar el runtime.
- Inferencia local de un MoE de 35B con 3B activos en un equipo con Ryzen AI Max+ 395: el modelo activa solo 3B parametros por token, lo que reduce el coste de computo por token en un APU con memoria unificada. No hay mediciones de throughput publicadas para este paquete.
- Asistente conversacional con contexto largo: el preset admite 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens. La limitacion es de 1 peticion concurrente y 4.096 tokens de salida.
- Integracion via API compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir un cliente OpenAI existente apuntando a `http://127.0.0.1:8080`, util para prototipos locales.
- Descarga y verificacion de artefactos: `loom-fetch` comprueba los sha256 fijados en `model.json.lock`, lo que sirve para auditar que los programas y el tokenizer corresponden al checkpoint declarado.
- Referencia para desarrolladores de Loom: el repositorio incluye `REPORT.md`, `info.json` y `llm_config.json`, utiles para reproducir la generacion con `loom-port` en el commit `c78994a957`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es un Q4_K_XL de un MoE de 35B; el paquete no publica el tamano en disco ni el consumo de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la model card.
- GPU consumer: no hay datos para NVIDIA ni para GPUs AMD discretas; el runtime Loom se invoca con `--device=amdgpu://`.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/...`). Los programas de este borrador no los sirve `hrx-loom` 0.3.0 ni Lemonade; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas: llama.cpp puede ejecutar el GGUF original, pero no los programas `.loom`; la model card lo usa como referencia de correccion, no como servidor del paquete.
- Latencia y throughput: no disponibles. La unica indicacion operativa es que las mediciones del autor usan `completion_spin_ns=4294967295` (espera activa, con consumo de CPU) y `--pool_backing=fixed`.
- Concurrencia: 1 peticion simultanea; la puerta `consistency` verifica que peticiones concurrentes den la misma salida que ejecutadas en solitario, pero no tiene ejecucion registrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (loom-draft, Qwen3.6-35B-A3B destilado, Q4_K_XL) | 35B totales / 3B activos | 40.960 tokens (preset Loom) | Sin mediciones publicadas | MIT | Borrador; 0 descargas; requiere `loom-serve` compilado desde commit |
| GGUF original (mfielding92/UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF) | 35B totales / 3B activos | Depende del runtime; no disponible | No disponible | MIT (heredada) | Publicado en Hugging Face; ejecutable con llama.cpp |
| Qwen3 MoE de la familia Qwen3 (referencia de categoria) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `c78994a957` y no los sirve `hrx-loom` 0.3.0 publicado ni Lemonade; hay que compilar `loom-serve` desde ese commit. No es un artefacto estable para produccion.
- Cero evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay garantia de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia, throughput ni consumo de memoria publicados para Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined". No se debe asumir que funcionen.
- Sin vision: el modelo base admite imagen, pero Loom no la soporta en este paquete.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens; el contexto efectivo es de 40.960 tokens por peticion, no mayor.
- Idiomas no documentados: no hay lista de idiomas soportados ni evaluacion multilingue.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks ni de tasas de error.
- Sesgos: no documentados.
- Licencia MIT: permite uso comercial, pero el paquete no incluye los pesos (repo de 0,0 GB) y depende del GGUF base, cuya licencia y condiciones deben verificarse en el repositorio de origen.
- Dependencia de plataforma: el preset esta generado para `amdgpu://` y gfx1151; no hay evidencia de funcionamiento en otras GPUs.
- El ajuste `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo en GPU; en equipos compartidos puede degradar el rendimiento del sistema.
- Nombre del modelo en la peticion de ejemplo (`hesamation/Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled`) no coincide con el ID del repositorio; conviene verificarlo antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mfielding92-UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-loom
- Checkpoint GGUF base: https://huggingface.co/mfielding92/UD-2.0-Qwen3.6-35B-A3B-Claude-4.6-Opus-Reasoning-Distilled-GGUF
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Nota: las busquedas web devolvieron resultados sobre Loom (la herramienta de grabacion de video de Atlassian) y Loom (marca de ropa francesa), no relacionados con este runtime; se descartan.
