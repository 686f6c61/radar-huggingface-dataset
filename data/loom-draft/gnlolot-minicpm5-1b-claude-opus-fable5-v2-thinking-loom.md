# loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom

## Resumen

`loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF` en cuantizacion Q8_0. No es un modelo entrenado de nuevo: es un artefacto de portabilidad que traduce un GGUF existente a programas Loom ejecutables sobre el runtime `hrx-loom` de ROCm, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El modelo subyacente pertenece a la familia MiniCPM5 con 1.000 millones de parametros y un fine-tune etiquetado como "Claude-Opus-Fable5-V2-Thinking", lo que sugiere un ajuste orientado a razonamiento con etiquetas think, aunque la model card no documenta el proceso de entrenamiento ni los datos utilizados. La relevancia de este paquete es de infraestructura: demuestra la exportacion automatica de un GGUF a un backend alternativo a llama.cpp con API compatible con OpenAI.

El paquete se publica bajo licencia MIT, con 0 descargas y 0 likes en el momento de la consulta, y su model card advierte explicitamente de que se trata de un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia MiniCPM5; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.000 millones (segun el identificador del modelo; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q8_0 (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Version de card schema | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`, sobre ROCm/hrx-system `4804a0259e` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es la de MiniCPM5 en su variante de 1.000 millones de parametros, un transformer denso. La model card del paquete Loom no aporta informacion sobre numero de capas, dimensiones de atencion, mecanismos de atencion (lineal o completa), datos de entrenamiento, numero de tokens vistos ni si hubo RLHF, DPO o destilacion. El sufijo "Claude-Opus-Fable5-V2-Thinking" del checkpoint base indica un ajuste fino orientado a generar razonamiento con etiquetas think, pero no se documenta ni el dataset ni el metodo.

La innovacion tecnica del artefacto no esta en el modelo sino en el pipeline de portabilidad: `loom-port` genera, sin intervencion de un LLM en el bucle, programas `.loom` a partir del GGUF y de su configuracion (`llm_config.json`), junto con el tokenizer (`tokenizer.json`), un `model.json` con hashes sha256 de los ficheros fuente y un `REPORT.md` con el procedimiento de medida. El paquete se ejecuta sobre `hrx-loom` con el backend `amdgpu://`, con opciones de spin activo (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No hay decodificacion especulativa, ni vision, ni audio: la propia tabla de caracteristicas los marca como "not applicable".

## Capacidades

- Generacion de texto conversacional mediante API `/v1/chat/completions` compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Razonamiento con etiquetas think: el nombre del checkpoint base lo sugiere, pero la model card marca "reasoning / thinking" como "not determined".
- Tool calling / function calling: estado "not determined"; no hay evidencia registrada.
- Agentes y razonamiento multi-paso: existe una puerta de correctitud `agent` y `agent_think_off` definida en el banco de pruebas, pero sin mediciones registradas ("not yet re-measured").
- Capacidades multilingues: no disponibles.
- Vision y audio: no aplicables en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Servidor HTTP local en `127.0.0.1:8080` con un unico request concurrente.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta disenado para ejecutarse sobre `amdgpu://` en Ryzen AI Max+ 395 (gfx1151), de modo que un equipo con GPU integrada AMD puede servir un modelo de 1B en Q8_0 sin depender de CUDA ni de llama.cpp.
- Prototipado de APIs compatibles con OpenAI: al exponer `/v1/chat/completions`, permite sustituir el endpoint de un servicio en desarrollo por un servidor local sin cambiar el codigo cliente.
- Evaluacion de la cadena de herramientas Loom: util para ingenieros que quieran validar `loom-port`, `loom-fetch` y `loom-serve` sobre un GGUF pequeno antes de portar checkpoints mayores, gracias al `REPORT.md` y a las puertas de correctitud definidas.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada, siempre que la calidad del modelo de 1B sea suficiente para la tarea.
- Asistente conversacional de bajo consumo: con 1B de parametros en Q8_0 el modelo cabe en memoria de GPU integrada y puede atender chat de un solo usuario en entornos de escritorio.
- Banco de pruebas de cuantizacion y portabilidad: comparar la salida greedy de Loom frente a la referencia de llama.cpp sobre el mismo GGUF (puertas `golden` y `compare`) es un caso de uso directo para equipos que mantienen backends de inferencia.
- Integracion en Lemonade: el paquete se puede traer con `lemonade pull`, lo que permite incluirlo en flujos de gestion de modelos locales una vez que la version publicada del runtime lo soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 1.000 millones de parametros en Q8_0 el peso de los tensores ronda 1 GB, mas overhead de contexto y pool de memoria fijo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para NVIDIA ni para otras GPU AMD.
- GPU de consumo: el tamano permite teoricamente ejecucion en GPU integrada de gama alta y en tarjetas consumer con 4 GB o mas, aunque el paquete solo declara compatibilidad con el backend `amdgpu://` de Loom.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade con `lemonade pull`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no sirven estos programas todavia; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecucion recomendadas por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones no se han repetido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom | 1B | 40.960 tokens | Loom (`hrx-loom`, AMD) | MIT | Draft runtime, 0 descargas |
| GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF | 1B | no disponible en la informacion | GGUF (llama.cpp) | MIT (heredada) | Checkpoint base del paquete |
| Otros modelos MiniCPM de 1B-2B | no disponible | no disponible | GGUF, safetensors | no disponible | No evaluado en esta ficha |

La comparativa se limita al checkpoint base, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas en la informacion proporcionada. La diferencia practica entre ambos artefactos es el runtime: el GGUF se sirve con llama.cpp y el paquete Loom con `hrx-loom` sobre AMD, con la misma cuantizacion Q8_0.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte de que `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; sin compilar `loom-serve` desde el commit indicado, el paquete no arranca.
- Sin evidencia de correctitud: todas las puertas del banco de pruebas figuran como "not yet re-measured", por lo que no hay verificacion publicada frente a llama.cpp.
- Rendimiento sin medir: no hay datos de latencia ni throughput en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento con etiquetas think y muestreo aparecen como "not determined".
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Salida maxima de 4.096 tokens, insuficiente para generaciones largas aunque el contexto de entrada sea de 40.960.
- Modelo de 1.000 millones de parametros: esperable menor calidad de razonamiento y mayor tasa de alucinacion que modelos de mayor tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano.
- El sufijo "Claude-Opus-Fable5-V2" del checkpoint base no implica ninguna relacion con modelos de Anthropic; es solo una etiqueta del autor del fine-tune.
- Licencia MIT declarada en el paquete; al derivar de un GGUF de terceros conviene verificar la licencia del checkpoint base antes de uso comercial.
- Sesgos conocidos: no documentados.
- Los resultados de busqueda web disponibles corresponden a productos no relacionados (Loom de grabacion de video y la marca textil Loom), por lo que no aportan informacion tecnica.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/GnLOLot-MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-loom
- Checkpoint base GGUF: https://huggingface.co/GnLOLot/MiniCPM5-1B-Claude-Opus-Fable5-V2-Thinking-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
