# loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom

## Resumen

`loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom` es un paquete de despliegue para el runtime AMD Loom, generado a partir del checkpoint GGUF `ccore/Qwen3.5-4B-3D-Coder` en cuantizacion Q4_K_M. No se trata de un modelo nuevo: es un artefacto de portabilidad que traduce los pesos y la configuracion del modelo base a programas `.loom` y una tarjeta `model.json`, de modo que puedan ejecutarse sobre el stack ROCm/hrx-system en hardware AMD (orientado a Strix Halo, gfx1151). El autor es `loom-draft` y el paquete se publica con licencia MIT.

El modelo subyacente es un Qwen3.5 de 4B de parametros afinado para tareas de codigo ("3D-Coder"), del que no se dispone de ficha tecnica completa en la informacion proporcionada. El valor del paquete reside en la capa de ejecucion: expone una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por peticion y un limite de 4.096 tokens de salida, con concurrencia de una sola peticion.

Es relevante ahora porque el ecosistema de inferencia en GPUs AMD integradas (APUs Strix Halo) esta poco cubierto por vLLM o TGI, y Loom propone una via alternativa con kernels generados y verificacion de correctitud frente a llama.cpp. Conviene senalar que se trata de un runtime en estado de borrador: la propia tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), detalles no disponibles |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `weights.loom` |

Otros parametros operativos declarados en la tarjeta:

| Parametro | Valor |
|---|---|
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Decodificacion especulativa | no aplicable |
| Entrada de imagen | no soportada en Loom (el modelo upstream si la tiene) |
| Entrada/salida de audio | no aplicable |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Muestreo (temperature, top_k, seed) | no determinado |
| Backend | ROCm/hrx-system, dispositivo `amdgpu://` |
| Schema de tarjeta | `loom-card/3` |
| Generador | loom-port `40c6eb6cf9` sobre hrx-system `4804a0259e` |
| Checkpoint origen | `ccore/Qwen3.5-4B-3D-Coder` @ `4b9f05f` |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se describe en la informacion disponible: la tarjeta del paquete solo identifica el checkpoint de origen (`ccore/Qwen3.5-4B-3D-Coder`, archivo `Qwen3.5-4B-3D-Coder-Q4_K_M.gguf`) y su commit `4b9f05f`. Por el nombre y la familia se infiere un transformer Qwen3.5 de 4B de parametros, pero no hay datos sobre numero de capas, dimensiones, cabezas de atencion, tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta si el afinado "3D-Coder" emplea datos especificos de codigo o de geometria 3D.

Lo que si describe la tarjeta es la capa de ejecucion: los programas `.loom` se generan con `loom-port` (el generador, sin LLM en el bucle) contra ROCm/hrx-system, e incluyen `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json` e `info.json`. El paquete no modifica el checkpoint GGUF; lo traduce a un formato ejecutable por `loom-serve`. La tarjeta documenta un conjunto de puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con una referencia de llama.cpp sobre el mismo GGUF, incluyendo divergencias token a token y proximidad de probabilidades de siguiente palabra frente a una ejecucion en f32. En la version publicada, todas las puertas aparecen como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada.

## Capacidades

- Generacion de texto y conversacion multi-turno via API compatible con OpenAI.
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones extensas.
- Generacion de codigo: el modelo base esta afinado como "3D-Coder", aunque no se detallan las tareas concretas cubiertas.
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Razonamiento con modo thinking: no determinado; el paquete incluye una puerta `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin resultados registrados.
- Capacidades de agente y razonamiento multi-paso: existe una puerta `agent` que evalua renderizado exacto de prompt, reutilizacion de historial y validez de llamadas a herramientas, pero el estado es "not yet re-measured".
- Capacidades multilingues: no disponibles.
- Entrada de imagen: el modelo upstream la soporta, pero Loom no la implementa en este paquete.
- Audio: no aplicable.
- Muestreo configurable (temperature, top_k, seed, min_p, penalizaciones): no determinado.
- Lectura de logits en host (`llm.logits`): contemplada en la puerta `logits`, sin resultados registrados.

## Casos de uso

- Asistente de codigo en estacion de trabajo AMD: ejecucion local del modelo Q4_K_M sobre una APU Strix Halo mediante `loom-serve`, con API compatible con OpenAI para integrarlo en extensiones de editor o scripts CLI. Es adecuado porque evita depender de CUDA y mantiene los pesos en memoria unificada.
- Analisis de repositorios y documentos largos: la ventana de 40.960 tokens permite pasar varios archivos o un documento extenso en una sola peticion, util para resumenes y preguntas sobre codigo.
- Servicio de chat interno de baja concurrencia: con una sola peticion concurrente y 4.096 tokens de salida, encaja en escenarios de un unico usuario o de un equipo pequeno con una instancia dedicada.
- Evaluacion comparativa de runtimes AMD: el paquete sirve como banco de pruebas para medir Loom frente a llama.cpp sobre el mismo GGUF, usando las puertas de correctitud (`golden`, `compare`, `kl`) y las metricas de rendimiento.
- Prototipado de agentes con tool calling: una vez validadas las puertas `agent` y `agent_think_off`, el endpoint `/v1/chat/completions` permite construir bucles multi-turno con historial reutilizado, aunque hoy el soporte esta sin determinar.
- Despliegue en entornos sin GPU NVIDIA: al estar construido sobre ROCm/hrx-system, es una alternativa para laboratorios o equipos con hardware AMD que no pueden usar vLLM o TGI con CUDA.
- Integracion en Lemonade: la tarjeta documenta `lemonade pull loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom`, pensado para gestores de modelos locales, si bien la propia tarjeta advierte de que la version publicada de Lemonade aun no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y que todas las puertas de correctitud aparecen sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 4B de parametros en Q4_K_M, el peso de los pesos ronda los 2,5-3 GB, pero la tarjeta no publica una cifra de memoria reservada ni el tamano del pool fijo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la tarjeta.
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a `amdgpu://` y no se documenta soporte para GPUs NVIDIA ni para otras AMD.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade y `loom-fetch` para descargar el paquete. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; no hay mediciones registradas.
- Nota de compilacion: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas. Hasta que una release incluya la revision `40c6eb6cf9`, hay que compilar `loom-serve` desde ese commit de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del paquete ni de especificaciones completas del modelo base, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom` | 4B | 40.960 tokens | GGUF Q4_K_M empaquetado en `.loom`, runtime Loom sobre ROCm | MIT | Runtime en borrador; puertas de correctitud sin medir |
| `ccore/Qwen3.5-4B-3D-Coder` (modelo base) | 4B | no disponible | GGUF | no disponible | Checkpoint de origen; soporta entrada de imagen segun la tarjeta del paquete |
| Ejecucion del mismo GGUF con llama.cpp | 4B | depende de configuracion | GGUF | MIT (del paquete) | Referencia usada por las puertas de correctitud de Loom; no se publican cifras comparativas |
| Otros modelos Qwen3.5 de 4B | 4B | no disponible | safetensors / GGUF | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Estado de borrador del runtime: los programas se generaron con loom-port `40c6eb6cf9` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde ese commit.
- Ausencia total de evidencia de correctitud: las doce puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay garantia documentada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en Strix Halo, por lo que no se puede estimar el coste operativo.
- Concurrencia limitada a una peticion: no es adecuado para servir a multiples usuarios simultaneos sin escalar instancias.
- Limite de salida de 4.096 tokens: puede resultar insuficiente para generaciones largas de codigo o documentos extensos.
- Tool calling, razonamiento y muestreo sin determinar: no se recomienda usar el paquete en produccion para flujos de agentes o function calling hasta que se publiquen resultados de las puertas correspondientes.
- Sin soporte de imagen en Loom: aunque el modelo upstream la soporta, este paquete no la expone.
- Idiomas no documentados: no se puede asumir un rendimiento multilingue concreto.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks ni de tasas de error.
- Sesgos: no documentados.
- Licencia MIT: permisiva para uso comercial, pero la licencia del modelo base (`ccore/Qwen3.5-4B-3D-Coder`) no se indica en la informacion disponible y conviene verificarla antes de un despliegue comercial.
- Dependencia de hardware concreto: orientado a AMD Strix Halo (gfx1151); no se documenta compatibilidad con otras GPUs.
- El consumo de CPU puede ser elevado con `completion_spin_ns=4294967295`, ya que la espera activa ocupa CPU mientras hay trabajo en la GPU.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla) y a la marca de ropa Loom, sin relacion con el runtime AMD Loom descrito en esta ficha, por lo que no se incluyen como enlaces relevantes.
