# loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom

## Resumen

`mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom` es un paquete de inferencia para la plataforma Loom (runtime de AMD/ROCm, proyecto `hrx-system`) generado a partir del checkpoint GGUF `mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF`, en concreto la variante cuantizada `Qwen2.5-7B-Instruct-abliterated.i1-Q4_K_M.gguf`. Lo publica la organizacion `loom-draft` y no es un modelo entrenado desde cero, sino una compilacion de programas `.loom` y una tarjeta `model.json` producidas por la herramienta `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system `4804a0259e`.

El modelo subyacente es Qwen2.5-7B-Instruct en su version "abliterated", un ajuste fino que elimina los mecanismos de rechazo del modelo original mediante tecnicas de abliteracion direccional. Este paquete concreto resuelve un problema de despliegue: permite ejecutar ese GGUF sobre GPUs AMD (en particular Ryzen AI Max+ 395 "Strix Halo", gfx1151) mediante `loom-serve`, con API compatible con OpenAI.

Es relevante porque ilustra el ecosistema emergente de runtimes de inferencia especificos para hardware AMD frente al dominio de llama.cpp y CUDA, aunque su estado es claramente experimental: runtime en borrador, cero descargas, cero likes y todas las puertas de correccion marcadas como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct, segun modelo base) |
| Parametros totales | 7B (segun nombre del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la ficha (Qwen2.5 soporta multilingue, pero no se detalla aqui) |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento en la ficha proporcionada. El paquete no entrena ni ajusta pesos: toma el GGUF `Qwen2.5-7B-Instruct-abliterated.i1-Q4_K_M.gguf` de `mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF` sin modificarlo y genera programas Loom (`.loom`) junto con una tarjeta `model.json`. La generacion la realiza `loom-port` en su commit `40c6eb6cf9`, compilado contra ROCm/hrx-system `4804a0259e` con backports de runtime propios.

La arquitectura de ejecucion es la de Loom: kernels generados para el dispositivo AMD objetivo (`amdgpu://`), con opciones de configuracion como `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El modelo subyacente Qwen2.5-7B-Instruct es un transformer decoder-only con atencion estandar; la variante "abliterated" aplica abliteracion de direcciones de rechazo, un procedimiento de edicion de pesos, no un reentrenamiento completo. No se documentan en esta ficha datos de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion y hasta 4.096 tokens de salida (`max_tokens` del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia de soporte verificado.
- Razonamiento / modo thinking: "not applicable".
- Razonamiento con esfuerzo configurable: "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: "not determined".
- Entrada/salida de audio: "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Capacidades multilingues: no detalladas en la ficha; el modelo base Qwen2.5 es multilingue, pero no hay confirmacion especifica en este paquete.
- Comportamiento "abliterated": ausencia de rechazos aprendidos del modelo original (consecuencia directa del ajuste fino del checkpoint base).

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, ofreciendo una alternativa a llama.cpp en equipos con GPU integrada AMD de gran memoria compartida.
- Servidor de chat compatible con OpenAI en entorno de desarrollo: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat) sin adaptar el codigo, util para prototipos y pruebas de integracion.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para comparar Loom frente a llama.cpp sobre el mismo GGUF, con puertas de correccion (`golden`, `compare`, `kl`, `sampling`) disenadas para medir divergencias token a token.
- Generacion de texto sin filtros de contenido: la variante abliterated elimina los rechazos del modelo, lo que resulta adecuado para investigacion sobre seguridad, red teaming o generacion creativa sin restricciones, siempre bajo responsabilidad del operador.
- Procesamiento de documentos de hasta 32k tokens: el contexto de 32.768 tokens permite resumir, extraer informacion o responder preguntas sobre documentos largos en una sola peticion.
- Asistente de codigo y texto tecnico en local: Qwen2.5-7B-Instruct tiene buen rendimiento en generacion de codigo y texto tecnico; el paquete permite usarlo sin conexion a la nube en una estacion de trabajo AMD.
- Pruebas de integracion de pipelines de inferencia: util para validar el flujo `loom-fetch` + `loom-serve` y detectar regresiones del runtime antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento para Strix Halo "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Con cuantizacion Q4_K_M de un modelo de 7B, la estimacion habitual ronda los 4-5 GB de pesos, pero no hay medicion publicada para este paquete.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la tarjeta.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta orientado a hardware AMD con ROCm, no a GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom`). El runtime en borrador requiere compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con Bazel; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom` | 7B | 32.768 | MIT | GGUF empaquetado en `.loom` | Runtime Loom en borrador; 0 descargas |
| `mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF` | 7B | 32.768 (segun modelo base) | MIT | GGUF | Disponible en Hugging Face; ejecutable con llama.cpp |
| `huihui-ai/Qwen2.5-7B-Instruct-abliterated` | 7B | 32.768 (segun modelo base) | MIT | safetensors / GGUF | Disponible en Hugging Face; ejecutable con vLLM, TGI, llama.cpp |
| Qwen2.5-7B-Instruct (original) | 7B | 131.072 (segun documentacion de Qwen2.5) | Apache 2.0 (segun documentacion de Qwen2.5) | safetensors / GGUF | Ampliamente disponible |

La diferencia clave de este paquete frente a los demas no es el modelo (es el mismo checkpoint GGUF) sino el runtime: Loom para AMD frente a llama.cpp o vLLM. No hay datos de rendimiento comparativo publicados en la informacion disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit con Bazel.
- Sin evidencia de correccion: todas las puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) figuran como "not yet re-measured"; no hay prueba de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para Strix Halo.
- Concurrencia de 1 peticion: no apto para cargas de produccion con multiples usuarios simultaneos.
- Tool calling no verificado: estado "not determined"; no asumir soporte de function calling en produccion.
- Muestreo no verificado: temperature, top_k, seed y penalizaciones figuran como "not determined".
- Modelo "abliterated": la eliminacion de rechazos implica que el modelo puede generar contenido que el Qwen2.5-7B-Instruct original rechazaria; requiere politicas de moderacion y supervision por parte del operador.
- Riesgo de alucinacion: inherente a modelos de 7B; no hay evaluaciones publicadas en esta ficha.
- Licencia MIT: permisiva para uso comercial, pero hereda las obligaciones del modelo base; verificar la licencia del checkpoint `mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF` y del Qwen2.5 original (Apache 2.0 segun documentacion de Qwen2.5).
- Idiomas: no se detallan en la ficha; el soporte multilingue depende del modelo base y no esta verificado en este paquete.
- Cero descargas y cero likes: paquete sin adopcion ni validacion comunitaria.
- La tarjeta menciona `huihui-ai/Qwen2.5-7B-Instruct-abliterated` en el ejemplo de peticion curl, lo que puede confundir sobre el modelo realmente servido; el checkpoint fuente declarado es `mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen2.5-7B-Instruct-abliterated-i1-loom
- Checkpoint GGUF base: https://huggingface.co/mradermacher/Qwen2.5-7B-Instruct-abliterated-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
