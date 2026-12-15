# loom-draft/unsloth-Qwen3-14B-loom

## Resumen

`loom-draft/unsloth-Qwen3-14B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3-14B-GGUF`, en su variante cuantizada `Qwen3-14B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se orienta a la ejecución del modelo Qwen3-14B sobre GPUs AMD mediante el runtime `hrx-loom` / `loom-serve`, con soporte para el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El problema que aborda no es el entrenamiento de un modelo nuevo, sino la portabilidad del checkpoint a un stack de inferencia alternativo a llama.cpp sobre ROCm. La generación se realizó con la herramienta `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (`4804a0259e`), sin intervención de un LLM en el bucle. Se trata de un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección en Strix Halo figuran como no re-medidas.

El interés actual es doble: por un lado, permite evaluar Qwen3-14B en hardware AMD de consumo con memoria unificada; por otro, expone el estado de madurez de la cadena de herramientas Loom, con API compatible con OpenAI, contexto de 40.960 tokens por petición y una única petición concurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Parametros totales | 14B (segun el identificador del modelo base `Qwen3-14B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); no se listan otras variantes en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: es una traduccion del checkpoint GGUF `Qwen3-14B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3-14B-GGUF` (revision `a04a82c`) a programas Loom generados automaticamente por `loom-port`. La model card no documenta detalles de arquitectura interna, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; toda esa informacion corresponde al modelo base Qwen3-14B y no se reproduce aqui.

La innovacion tecnica del paquete es de infraestructura: kernels generados y validados contra implementaciones de referencia, con un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp sobre el mismo GGUF. En la informacion disponible, ninguna de esas puertas tiene medicion registrada en Strix Halo. El paquete declara que la decodificacion especulativa, el razonamiento con esfuerzo configurable, la entrada de imagen y la entrada/salida de audio no son aplicables; el soporte de tool calling, razonamiento/thinking y muestreo figura como "no determinado".

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y limite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento / modo thinking: no determinado en la informacion disponible.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen y audio: no aplicable en este paquete.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el modelo se sirve con `loom-serve` en el APU Ryzen AI Max+ 395 y responde por HTTP en formato OpenAI, lo que permite integrarlo en clientes de chat existentes sin adaptar el cliente.
- Prototipado de aplicaciones con contexto largo: los 40.960 tokens por peticion permiten procesar documentos extensos o historiales de conversacion largos en una sola llamada, util para resumen y analisis de informes.
- Evaluacion comparativa de runtimes en AMD: el paquete esta disenado para medirse frente a llama.cpp con las puertas `golden`, `compare` y `kl`, de modo que sirve como banco de pruebas de fidelidad numerica de Loom.
- Integracion en Lemonade: la instalacion mediante `lemonade pull loom-draft/unsloth-Qwen3-14B-loom` facilita desplegar el modelo en un entorno gestionado, aunque la model card advierte de que la version publicada de Lemonade aun no puede servirlo.
- Servicio local de generacion de codigo y texto tecnico: con 14B parametros en Q4_K_XL y 4.096 tokens de salida, es adecuado para autocompletado y generacion de fragmentos en un equipo de desarrollo con GPU AMD.
- Validacion de pipelines de inferencia: las puertas `consistency`, `sampling` y `logits` permiten comprobar que las respuestas concurrentes y el muestreo se comportan de forma determinista antes de llevar el runtime a produccion.
- Experimentacion con `loom-port`: el paquete documenta el commit del generador y del runtime, por lo que sirve de referencia reproducible para generar y verificar nuevos paquetes Loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las puertas de correccion figuran como no re-medidas.

## Requisitos de hardware

- VRAM estimada: no disponible. El paquete apunta a memoria unificada de un APU (Strix Halo), no a VRAM discreta; con cuantizacion Q4_K_XL y 14B parametros, el peso del checkpoint es del orden de 8-9 GB, aunque la model card no publica la cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con dispositivo `amdgpu://`.
- GPU consumer: no se documenta compatibilidad con GPUs NVIDIA ni con otras AMD distintas de gfx1151.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade, o compilacion manual con Bazel desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port`.
- Opciones de ejecucion: `--pool_backing=fixed` para reservar el pool de memoria por adelantado y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-14B-loom` | 14B | 40.960 tokens | Loom (`.loom`) | MIT | Borrador de runtime para AMD Strix Halo; sin mediciones |
| `unsloth/Qwen3-14B-GGUF` | 14B | no disponible en esta ficha | GGUF | no disponible en esta ficha | Checkpoint de origen, ejecutable con llama.cpp |
| Qwen3-14B (modelo base) | 14B | no disponible en esta ficha | safetensors / GGUF | no disponible en esta ficha | Modelo original del que deriva el checkpoint |

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- Ninguna puerta de correccion tiene medicion registrada en Strix Halo; no hay evidencia publicada de fidelidad frente a llama.cpp.
- El soporte de tool calling, razonamiento/thinking y muestreo figura como "no determinado", por lo que no debe asumirse en produccion.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de imagen, audio ni decodificacion especulativa en este paquete.
- Idioma y sesgos: no disponibles en la informacion proporcionada; el riesgo de alucinacion es el inherente al modelo base Qwen3-14B y no se ha caracterizado en esta ficha.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Qwen3-14B no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente publicados.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-14B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3-14B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
