# animo-AI/llm.asm-engine

## Resumen

`llm.asm-engine` es un paquete de artefactos de inferencia autocontenido publicado por animo-AI que empaqueta el modelo Qwen3-0.6B (en cuantizacion Q8_0) junto con el motor de inferencia `llm.asm`, un motor escrito en ensamblador x86-64 NASM puro. El objetivo del proyecto es ejecutar un LLM sin dependencias de libc, CUDA ni pilas de controladores, mediante un binario Cosmopolitan APE que funciona en seis sistemas operativos distintos con un solo archivo ejecutable de 332 KB.

El modelo base es Qwen/Qwen3-0.6B, un transformer de 0,6 mil millones de parametros con licencia Apache-2.0. Este bundle se distribuye bajo licencia MIT y contiene el motor (`llm.com` y `llm.com.dbg`), los pesos convertidos a formato propietario `.asmbin` v2 (613,7 MB) y un puente HTTP en Python (`engine_bridge.py`) para interfaz de chat con streaming SSE.

Es relevante porque representa un enfoque radicalmente minimalista de despliegue de LLMs: sin stack CUDA, sin Python en tiempo de inferencia y con un binario unico portable, lo que interesa a quienes buscan inferencia en entornos restringidos, sistemas embebidos x86-64 o auditoria completa del codigo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-0.6B); motor de inferencia en ensamblador x86-64 NASM |
| Parametros totales | 0,6 mil millones (Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | Q8_0 (formato `.asmbin` v2) |
| Idiomas soportados | No disponible |
| Licencia | MIT (bundle); Apache-2.0 (componente Qwen3) |
| Formato de pesos | `.asmbin` v2 (formato propietario del motor llm.asm); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros desarrollado por el equipo Qwen (Alibaba). Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan documentados en la informacion proporcionada y deben consultarse en la model card original de Qwen/Qwen3-0.6B.

La innovacion tecnica de este paquete no reside en el modelo sino en el motor: `llm.asm` es un motor de inferencia implementado en ensamblador NASM x86-64 puro, sin dependencias de libc, sin CUDA y sin pila de controladores. Se distribuye como binario Cosmopolitan APE (Actually Portable Executable) de 332 KB que corre en seis sistemas operativos x86-64 con un unico archivo, y como ELF plano (`llm.com.dbg`) para entornos sin soporte de binfmt APE. Los pesos se cargan mediante mmap desde el fichero `.asmbin` v2. El paquete incluye un puente HTTP en Python de solo biblioteca estandar (`engine_bridge.py`) que expone chat multi-turno con streaming SSE, configurable mediante las variables de entorno `ENGINE_BIN`, `ENGINE_MODEL`, `PORT` y `BIND`.

## Capacidades

- Generacion de texto autoregresiva en modo chat (`--chat`) con soporte multi-turno a traves del puente HTTP.
- Streaming de respuestas mediante Server-Sent Events (SSE) en `engine_bridge.py`.
- Inferencia con hilos configurables (`-t 4` en el ejemplo de la model card).
- Ejecucion sin GPU: el motor es exclusivamente CPU x86-64, sin CUDA ni controladores.
- Portabilidad: un mismo binario funciona en seis sistemas operativos x86-64 mediante Cosmopolitan APE.
- Capacidades heredadas de Qwen3-0.6B (razonamiento, codigo, matematicas, multilingue): no verificadas ni documentadas en este bundle; deben consultarse en la model card del modelo base.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en entornos sin GPU ni CUDA: el motor no requiere pila de controladores ni libc, por lo que puede desplegarse en servidores x86-64 minimos, contenedores scratch o sistemas con politicas estrictas de dependencias, ejecutando `./llm.com -m qwen3-0.6b-q8_0.asmbin --chat`.
- Auditoria de seguridad y cumplimiento: al ser un binario de 332 KB en ensamblador con codigo fuente MIT, permite inspeccion completa del codigo de ejecucion, algo relevante en entornos regulados donde no se aceptan frameworks de inferencia opacos.
- Sistemas embebidos x86-64 y entornos air-gapped: el paquete es autocontenido (motor, pesos y puente HTTP), se descarga con `hf download` y se ejecuta sin conexion ni instalacion de Python en tiempo de inferencia (el puente HTTP es opcional).
- Prototipado de chat local con interfaz web: `engine_bridge.py` expone chat multi-turno con streaming SSE usando solo la biblioteca estandar de Python, adecuado para demos y pruebas internas en cualquier Linux x86-64.
- Portabilidad entre sistemas operativos: el binario APE permite distribuir una misma build a seis sistemas operativos x86-64 sin recompilacion, util para kits de evaluacion o distribucion a terceros.
- Educacion y estudio de motores de inferencia: el proyecto sirve como referencia didactica de como implementar inferencia de un transformer en ensamblador puro con mmap de pesos, sin abstracciones de framework.
- Procesamiento de texto offline en estaciones de trabajo sin acelerador: con Q8_0 y 613,7 MB de pesos, cabe en memoria RAM de cualquier equipo x86-64 moderno y no necesita GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el motor es exclusivamente CPU x86-64 (sin CUDA).
- Memoria RAM: los pesos Q8_0 ocupan 613,7 MB en disco y se cargan por mmap; se recomienda al menos 1-2 GB de RAM libre para el modelo y el contexto.
- CPU: x86-64 con soporte de instrucciones modernas; el ejemplo de la model card usa 4 hilos (`-t 4`).
- GPU: no requerida ni soportada (zero CUDA / zero driver stack).
- Cabe en cualquier equipo consumer x86-64 con RAM suficiente; no depende de GPU consumer.
- Opciones de despliegue: ejecucion directa de `llm.com` (APE) o `llm.com.dbg` (ELF plano); puente HTTP con `engine_bridge.py` (Python stdlib, variables `ENGINE_BIN`, `ENGINE_MODEL`, `PORT`, `BIND`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: si la ejecucion directa de `llm.com` falla por falta de binfmt APE, usar `llm.com.dbg` o `bash -c ./llm.com`; en montajes de red o FUSE, copiar el modelo a disco local antes del mmap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm.asm-engine (Qwen3-0.6B Q8_0) | 0,6 B | No disponible | `.asmbin` v2 / motor NASM x86-64 | MIT (bundle) + Apache-2.0 (Qwen3) | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-0.6B (original) | 0,6 B | No disponible en esta ficha | safetensors / transformers, llama.cpp, etc. | Apache-2.0 | Hugging Face, ampliamente usado |
| llama.cpp con Qwen3-0.6B GGUF | 0,6 B | No disponible en esta ficha | GGUF / llama.cpp | MIT (llama.cpp) + Apache-2.0 | Amplia disponibilidad de GGUF |

La diferencia clave frente a las alternativas es el motor: llama.cpp y transformers ofrecen ecosistema amplio y soporte GPU, mientras que llm.asm apuesta por un binario minimo sin dependencias y solo CPU. El rendimiento comparado no esta documentado.

## Limitaciones y advertencias

- Modelo de 0,6 mil millones de parametros: capacidad de razonamiento, codigo y conocimiento factual limitada en comparacion con modelos de mayor tamano; riesgo de alucinacion elevado en tareas complejas.
- Contexto maximo no documentado en este bundle; debe verificarse en la model card de Qwen3-0.6B antes de usarlo en produccion con conversaciones largas.
- Idiomas soportados no documentados en este bundle.
- Motor exclusivamente x86-64 y CPU: no hay soporte GPU, ARM ni aceleracion por CUDA, lo que limita el throughput frente a soluciones con GPU.
- Formato de pesos propietario (`.asmbin` v2): no es interoperable con llama.cpp, transformers, vLLM ni otras herramientas estandar; requiere el motor llm.asm.
- Repositorio con 0 descargas y 0 likes y creado/actualizado el mismo dia: madurez y mantenimiento no verificables; el proyecto upstream llm.asm es la referencia para soporte.
- Licencia MIT del bundle, pero el componente Qwen3 es Apache-2.0: revisar obligaciones de ambas licencias en uso comercial y redistribucion.
- Caveat de despliegue: en montajes de red o FUSE puede fallar el mmap; copiar el modelo a disco local. Si falla la ejecucion directa del APE, usar `llm.com.dbg` o `bash -c ./llm.com`.
- El puente HTTP `engine_bridge.py` no documenta autenticacion ni control de acceso; revisar `BIND` y `PORT` antes de exponerlo en red.

## Enlaces

- Hugging Face: https://huggingface.co/animo-AI/llm.asm-engine
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Proyecto upstream llm.asm: no disponible en la informacion proporcionada (la model card lo menciona como "llm.asm upstream (MIT)" sin URL)
- Cosmopolitan APE: no disponible en la informacion proporcionada (mencionado como formato, sin enlace)
