# loom-draft/lmstudio-community-flint-loom

## Resumen

`loom-draft/lmstudio-community-flint-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `lmstudio-community/flint-GGUF`, en concreto la cuantizacion `flint-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y su proposito no es definir un modelo nuevo, sino empaquetar un GGUF ya existente para ejecutarlo mediante el runtime Loom (`loom-serve`) sobre GPU AMD, con enfasis declarado en el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se genero con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervencion de un LLM en el bucle, y esta construido contra `ROCm/hrx-system` (`4804a0259e`). La model card advierte de que se trata de un runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

Su relevancia es acotada pero concreta: documenta el estado de madurez de la via de ejecucion Loom sobre hardware AMD integrado, con una matriz de compuertas de correccion (kernel_tests, golden, compare, kl, agent, sampling, etc.) que en esta publicacion aparecen sin medicion registrada para Strix Halo. La licencia es MIT y el repositorio ocupa 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `flint-Q4_K_M.gguf`; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Modelo base | `lmstudio-community/flint-GGUF` @ `a14b439` |
| Esquema de tarjeta | `loom-card/3` (generador `7742274`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo subyacente: no se indican tipo de transformer, numero de capas, dimensiones de atencion ni regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico verificable es que el paquete envuelve el checkpoint `flint-Q4_K_M.gguf` de `lmstudio-community/flint-GGUF` en un commit concreto (`a14b439`) y que los programas Loom se generaron automaticamente con `loom-port`, sin bucle de LLM.

La innovacion tecnica relevante no esta en el modelo sino en la capa de ejecucion: Loom compila programas especificos por modelo (`.loom`) que ejecutan kernels generados sobre ROCm/hrx-system, con opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, con consumo de CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado del pool de memoria del preset en lugar de crecimiento elastico). La model card incluye ademas una bateria de compuertas de correccion frente a llama.cpp (comparacion greedy token a token, divergencia KL respecto al calculo exacto en f32, consistencia bajo concurrencia, comportamiento de sampling y de bucles de tool calling), pero para Strix Halo todas figuran como "not yet re-measured", es decir, sin evidencia registrada en esta publicacion.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset `max_tokens`.
- Tool calling: estado "not determined" en la model card; no hay evidencia declarada.
- Razonamiento / modo thinking: estado "not determined"; el campo de esfuerzo de razonamiento figura como "not applicable".
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Sampling (temperature, top_k, seed, penalizaciones): estado "not determined"; existe una compuerta `sampling` definida pero sin medicion registrada.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de la via de ejecucion Loom sobre AMD: el paquete sirve para probar `loom-serve` y los kernels generados en GPU AMD (gfx1151) con un modelo Q4_K_M real, midiendo latencia y correccion frente a llama.cpp antes de adoptar el runtime en produccion.
- Despliegue local en un Ryzen AI Max+ 395: un unico equipo con memoria unificada puede servir el modelo con 40.960 tokens de contexto y una sola peticion concurrente, un perfil valido para asistencia personal o prototipado en escritorio.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes sin salir del equipo, siempre que la salida quepa en 4.096 tokens.
- Integracion mediante API compatible con OpenAI: al exponer `/v1/chat/completions`, los clientes existentes (SDK de OpenAI, orquestadores de prompts) pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo, util para entornos de desarrollo y pruebas de integracion.
- Reproducibilidad y auditoria de cuantizaciones: el paquete fija el checkpoint con hash sha256 comprobado por `loom-fetch` y registra versiones y comandos en `REPORT.md` e `info.json`, lo que facilita repetir exactamente una ejecucion en un entorno controlado.
- Banco de pruebas de compuertas de correccion: los scripts de `loom-benchmark` (gates.sh) pueden ejecutarse contra este paquete para generar la evidencia que falta en Strix Halo (kernel_tests, golden, compare, kl, agent, sampling, logits), un trabajo previo necesario antes de considerar el runtime para cargas de produccion.
- Despliegue con Lemonade en flujos de trabajo de escritorio: mediante `lemonade pull loom-draft/lmstudio-community-flint-loom` se integra en la gestion de modelos local de Lemonade, aunque con la caveat de que la version publicada aun no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las compuertas de correccion figuran sin medicion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete esta orientado a memoria unificada de APU (Strix Halo), no a VRAM discreta, y no se publican cifras de consumo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); el dispositivo se selecciona con `--device=amdgpu://`.
- GPU consumer: no hay datos de compatibilidad con RTX 4090 u otras GPU NVIDIA; el runtime descrito es ROCm/hrx-system sobre AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, o compilado desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), descarga con `loom-fetch`, y Lemonade como gestor de modelos.
- Ajustes de ejecucion recomendados en la tarjeta: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponible; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento del checkpoint base `flint-GGUF` que permitan una comparacion cuantitativa. Como referencia estructural, el paquete se contrasta en la propia tarjeta con llama.cpp sobre el mismo GGUF, pero todas las compuertas de comparacion aparecen sin medicion registrada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit indicado.
- Ausencia total de evidencia de correccion en Strix Halo: las compuertas `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits` y `decision` figuran como "not yet re-measured". Sin estas mediciones no hay garantia de equivalencia con llama.cpp.
- Tool calling y modo de razonamiento sin determinar: no hay confirmacion de que el modelo emita llamadas a herramientas validas ni de que soporte razonamiento extendido.
- Concurrencia limitada a una peticion: no es adecuado para cargas con varios usuarios simultaneos sin escalado horizontal.
- Salida maxima de 4.096 tokens por respuesta: restringe tareas de generacion larga aunque el contexto de entrada sea de 40.960 tokens.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue ni calidad en castellano.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al tratarse de un modelo conversacional sin datos de evaluacion publicados, deben asumirse los riesgos habituales y validar en el caso de uso concreto.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del checkpoint base `lmstudio-community/flint-GGUF` y de los componentes de ROCm/hrx-system antes de distribuir.
- Repositorio vacio en cuanto a tamano (0,0 GB) y sin descargas ni likes: el artefacto puede no estar completamente subido o ser un borrador, lo que anade incertidumbre sobre su disponibilidad real.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-flint-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/flint-GGUF
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
