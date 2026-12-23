# loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom

## Resumen

`loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF`, en su variante `Q4_K_M`. No es un modelo nuevo ni un fine-tune: es un artefacto de portabilidad que traduce un GGUF ya cuantizado a un runtime alternativo (hrx-loom/ROCm) pensado para GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, según el nombre del repositorio base, es un Nemotron 3.5 Lightning de NVIDIA con 30 000 millones de parámetros totales y 3 000 millones activos, lo que indica una arquitectura de mezcla de expertos (MoE) dispersa. El paquete se publica bajo licencia MIT y declara un contexto de 40 960 tokens por petición, 1 petición concurrente y un máximo de 4 096 tokens de salida en el preset.

Su relevancia es acotada pero concreta: permite ejecutar el GGUF original en el stack Loom sin recompilar el modelo, algo útil para quien trabaja con hardware AMD y quiere una alternativa a llama.cpp. Conviene señalar que se trata de un runtime en borrador: la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del modelo base indica MoE; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en el origen; empaquetado como programas `.loom` y `weights.loom` en este repo |

## Arquitectura y entrenamiento

Este repositorio no contiene informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo Nemotron 3.5 Lightning 30B-A3B. Lo unico deducible es lo que aporta la nomenclatura del checkpoint base: un modelo de tipo mezcla de expertos con 30B de parametros totales y 3B activos por token. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo original.

Lo que si describe la model card es la capa de portabilidad: el paquete se genero con la herramienta `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`), sin ningun LLM en el bucle de generacion. Incluye `tokenizer.json`, `llm_config.json`, `info.json` con las mediciones y evidencias de gates, y un `REPORT.md` con el detalle de las mediciones. El paquete declara soporte de API compatible con OpenAI (`/v1/chat/completions`) y opciones de ejecucion como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (pool de memoria fijo).

## Capacidades

- Generacion de texto mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40 960 tokens por peticion, con hasta 4 096 tokens de salida segun el preset.
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo de esfuerzo de razonamiento figura como "no aplicable".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponibles.
- Capacidades especiales adicionales: no disponibles.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: el paquete esta pensado para ejecutarse sobre el Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, lo que permite usar el modelo en un equipo integrado AMD sin depender de CUDA.
- Chat interactivo con contexto largo: con 40 960 tokens de ventana por peticion se pueden mantener conversaciones extensas o procesar documentos de decenas de miles de tokens en una sola llamada.
- Sustitucion de llama.cpp en pipelines existentes: al exponer una API compatible con OpenAI, permite sustituir un servidor llama.cpp por `loom-serve` sin reescribir el cliente, siempre que se acepte la restriccion de 1 peticion concurrente.
- Evaluacion comparativa de runtimes: el paquete incluye gates de correctitud (golden, compare, kl, consistency, sampling, logits) disenados para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, util para equipos que validan la paridad de un runtime nuevo.
- Prototipado de agentes y tool calling: aunque el soporte de tool calling figura como "no determinado", la API de chat y el gate `agent` previsto indican que el ecosistema apunta a flujos multi-turno con llamadas a herramientas; conviene validarlo antes de usarlo en produccion.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos comerciales, sujeto a lo que aplique al modelo base.
- Pruebas de integracion con Lemonade: el paquete se publica para `lemonade pull`, de modo que sirve para probar el flujo de distribucion de modelos de Lemonade en hardware AMD, aunque con las limitaciones de version indicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y que todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 30B de parametros totales en cuantizacion Q4_K_M, la estimacion habitual rondaria los 17-19 GB de pesos, mas overhead de contexto y pool de memoria; el dato no esta confirmado en la informacion proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con dispositivo `amdgpu://`.
- Compatibilidad con GPU consumer: el paquete esta orientado a AMD Strix Halo; no se declara soporte para NVIDIA ni para tarjetas consumer concretas.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`), y descarga con `loom-fetch`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom` | 30B totales / 3B activos | 40 960 tokens | Loom (`.loom`), runtime hrx-loom en borrador | MIT | Paquete de portabilidad, no un modelo nuevo |
| `bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF` | 30B totales / 3B activos | no disponible en la informacion | GGUF, ejecutable con llama.cpp | no disponible en la informacion | Checkpoint de origen, sin modificar |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Runtime en borrador: la model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit especifico de loom-port.
- Sin evidencia de correctitud: todos los gates de correctitud figuran como "not yet re-measured", por lo que no hay evidencia registrada de paridad con llama.cpp.
- Rendimiento no medido: no hay mediciones de rendimiento en Strix Halo para este paquete.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con trafico paralelo.
- Maximo de 4 096 tokens de salida por peticion segun el preset.
- Tool calling, razonamiento/thinking y muestreo figuran como "no determinado": no deben asumirse en produccion sin validacion previa.
- Sin soporte de imagen, audio ni decodificacion especulativa en este paquete.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Licencia MIT del paquete, pero la licencia y condiciones del modelo base no se detallan en la informacion disponible; conviene verificarlas antes de uso comercial.
- Repositorio de 0.0 GB y 71 descargas en el momento de la consulta: el artefacto puede no estar completo o accesible en su totalidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-NVIDIA-Nemotron-3.5-Lightning-30B-A3B-loom
- Modelo base (GGUF): https://huggingface.co/bartowski/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
