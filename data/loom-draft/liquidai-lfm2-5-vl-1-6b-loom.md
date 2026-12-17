# loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom

## Resumen

LFM2.5-VL-1.6B-loom es un paquete de ejecucion para el runtime Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado Q4_K_M del modelo LiquidAI/LFM2.5-VL-1.6B, un modelo multimodal de 1.600 millones de parametros desarrollado por Liquid AI. El paquete ha sido generado por la herramienta loom-port a partir del GGUF original sin modificar los pesos, y su proposito es ofrecer una via de despliegue nativa en GPUs AMD (en concreto el APU Ryzen AI Max+ 395 "Strix Halo", arquitectura gfx1151) mediante programas `.loom` y una tarjeta `model.json`.

El modelo subyacente combina comprension de texto e imagen, con una ventana de contexto de 40.960 tokens y un limite de salida de 4.096 tokens por peticion. Este paquete concreto expone una API compatible con OpenAI (`/v1/chat/completions`), pero con una limitacion importante: Loom no soporta entrada de imagen en esta version, por lo que solo se puede usar la parte textual del modelo. Ademas, se trata de un runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y las mediciones de rendimiento y correctitud aun no se han re-medido en Strix Halo.

Su relevancia radica en que demuestra el flujo de conversion de un GGUF de Liquid AI a un formato de ejecucion alternativo orientado a hardware AMD, con verificacion de correctitud frente a llama.cpp mediante compuertas de validacion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-VL-1.6B; el paquete no detalla la arquitectura interna) |
| Parametros totales | 1.600 millones (1.6B, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la soporta) |
| Tool calling | no determinado |
| Reasoning / thinking | no aplicable |
| Decodificacion especulativa | no aplicable |
| Entrada/salida de audio | no aplicable |
| Sampling | no determinado |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base LiquidAI/LFM2.5-VL-1.6B en la informacion proporcionada: no se especifica si es un transformer denso, un modelo hibrido o de mezcla de expertos, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. El nombre indica que es un modelo de vision-lenguaje (VL) de 1.6B parametros de la familia LFM2.5 de Liquid AI.

Lo que si se documenta es el proceso de empaquetado: loom-port (commit `c78994a957`) genera los programas `.loom` a partir del GGUF `LFM2.5-VL-1.6B-Q4_K_M.gguf` (checkpoint `36fc16b` de LiquidAI/LFM2.5-VL-1.6B-GGUF) contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime. La generacion se realizo sin LLM en el bucle. El paquete incluye `model.json` con los ficheros fuente fijados por sha256, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medicion.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Comprension de imagen: el modelo upstream la soporta, pero este paquete de Loom no la implementa (estado "no soportado").
- Tool calling: no determinado en este paquete.
- Razonamiento multi-paso y modo thinking: no aplicable en este paquete.
- Decodificacion especulativa: no aplicable.
- Audio: no aplicable.
- Multilingue: no disponible (no se documentan idiomas soportados).
- Concurrencia: limitada a 1 peticion concurrente.
- Ventana de contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.

## Casos de uso

- Asistente conversacional en local sobre hardware AMD Strix Halo: el paquete permite servir un modelo de 1.6B cuantizado a Q4_K_M con API OpenAI en un APU Ryzen AI Max+ 395, util para prototipos de chat sin GPU dedicada.
- Procesamiento de documentos largos en texto: con 40.960 tokens de contexto se pueden resumir o consultar documentos extensos (contratos, informes, articulos) en una sola peticion, siempre que no se requiera entrada de imagen.
- Evaluacion de runtimes alternativos a llama.cpp: investigadores que comparan el rendimiento y la fidelidad numerica de Loom frente a llama.cpp pueden usar este paquete como caso de prueba, con las compuertas de correctitud documentadas (golden, compare, kl, etc.).
- Integracion en pipelines con cliente compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar a herramientas que ya hablan el protocolo OpenAI (SDKs, frameworks de orquestacion) cambiando solo la URL base.
- Prototipado de aplicaciones de vision en el upstream: aunque Loom no soporta imagen, el mismo checkpoint GGUF (LFM2.5-VL-1.6B-Q4_K_M) puede ejecutarse con llama.cpp para tareas de vision-lenguaje, y este paquete sirve como referencia de conversion.
- Desarrollo de kernels y backends para ROCm: el paquete incluye programas `.loom` generados y pruebas de kernel contra implementaciones de referencia, lo que lo hace util para quien trabaja en el ecosistema hrx-system.
- Despliegue en entornos con memoria unificada: el APU Strix Halo comparte memoria entre CPU y GPU, y un modelo Q4_K_M de 1.6B encaja con holgura, permitiendo ejecucion local sin depender de VRAM dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que los resultados de rendimiento en Strix Halo (gfx1151) "no se han re-medido todavia", y todas las compuertas de correctitud (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, agent_think_off, sampling, logits, decision) aparecen como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del modelo (1.6B parametros en Q4_K_M, aproximadamente 1 GB de pesos) y el contexto de 40.960 tokens, el consumo real dependera del cache KV y del pool de memoria fijado con `--pool_backing=fixed`.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), APU con memoria unificada.
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA ni para GPUs AMD discretas; el runtime Loom se describe contra ROCm/hrx-system y el dispositivo `amdgpu://`.
- Opciones de despliegue:
  - Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom`), aunque la version publicada de Lemonade no puede servirlo todavia.
  - `loom-serve` de hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), tambien insuficiente segun la card: hay que compilar `loom-serve` desde el commit de loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - Comando de ejemplo: `loom-serve --model=LFM2.5-VL-1.6B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput: no disponibles (pendientes de medicion en Strix Halo).
- Nota de rendimiento: la opcion `completion_spin_ns=4294967295` activa espera activa para finalizaciones de GPU (consume CPU mientras hay trabajo en GPU); las mediciones de la card usan ese ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| LFM2.5-VL-1.6B-loom (este paquete) | 1.6B | 40.960 tokens | MIT | `.loom` (Loom, AMD ROCm) | Sin soporte de imagen en Loom; runtime en borrador; sin mediciones |
| LiquidAI/LFM2.5-VL-1.6B-GGUF (upstream) | 1.6B | no disponible en la informacion | MIT (segun el paquete) | GGUF (llama.cpp) | Modelo base; soporta imagen; es la referencia de correctitud del paquete |
| Otros modelos de ~1.6B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra un commit concreto de hrx-system con backports de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos. Es necesario compilar `loom-serve` desde el commit indicado.
- Sin soporte de imagen: aunque el modelo upstream es de vision-lenguaje, este paquete no puede procesar imagenes; solo texto.
- Sin mediciones de rendimiento ni de correctitud en Strix Halo: todas las compuertas aparecen como "not yet re-measured", por lo que no hay evidencia publicada de fidelidad numerica ni de velocidad.
- Concurrencia limitada a 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Tool calling, sampling y otros comportamientos marcados como "not determined": no hay garantia documentada de su funcionamiento.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de 1.6B, cabe esperar limitaciones de razonamiento y conocimiento, pero no hay datos especificos.
- Idiomas soportados: no disponibles; no se puede asumir un rendimiento multilingue concreto.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base upstream y de las dependencias del runtime (hrx-loom, ROCm).
- Dependencia de hardware AMD: el paquete esta orientado a `amdgpu://` (Strix Halo gfx1151); no se documenta portabilidad a otras GPUs.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto recien publicado y sin validacion de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-VL-1.6B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-VL-1.6B-GGUF
- Repositorio del runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
