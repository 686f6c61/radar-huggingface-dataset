# loom-draft/unsloth-Qwen3.5-9B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Qwen3.5-9B-GGUF`, en su variante de cuantizacion `Qwen3.5-9B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y no se trata de un modelo entrenado desde cero, sino de una portabilidad del modelo base Qwen3.5-9B al runtime Loom de ROCm (`hrx-system`), orientado a aceleradores AMD como Strix Halo (gfx1151). La generacion se realizo con la herramienta `loom-port` (commit `85a695125d`), sin LLM en el bucle.

El interes practico reside en que permite servir el modelo con `loom-serve` o mediante Lemonade exponiendo una API compatible con OpenAI (`/v1/chat/completions`), con un contexto de 40 960 tokens por peticion, 1 peticion concurrente y un maximo de 4 096 tokens de salida. El modelo subyacente es multimodal en origen (pipeline `image-text-to-text`), pero esta build de Loom no soporta entrada de imagen.

Se trata de un borrador de runtime: la version publicada de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo y las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo, por lo que debe considerarse material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B; el paquete Loom no declara arquitectura) |
| Parametros totales | no disponible (el nombre indica 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, variante de unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4 096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada en Loom (el modelo base si la soporta) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-9B en los datos proporcionados; el paquete Loom solo incluye `llm_config.json` como configuracion de generacion de los programas y no describe capas, atencion ni tipo de mezcla de expertos. Tampoco hay datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas del modelo subyacente.

Lo que si documenta la tarjeta es el proceso de portabilidad: `loom-port` traduce el GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` (revision `3885219` del repositorio de unsloth) a kernels y programas Loom compilados contra `ROCm/hrx-system` en el commit `cffb8e5e85`, con backports de runtime. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente verificados por `loom-fetch`, `tokenizer.json`, `info.json` con mediciones y versiones, y `REPORT.md` con el detalle de como se midieron los valores. El esquema de tarjeta es `loom-card/3` y el generador de tarjeta es `7742274`.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40 960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia de que funcione en esta build.
- Razonamiento / thinking: estado "not determined"; no confirmado.
- Razonamiento multi-paso y agentes: no confirmado (la puerta `agent` figura como no medida).
- Entrada de imagen: no soportada por Loom, aunque el modelo base si la tiene.
- Entrada/salida de audio: no aplicable.
- Sampling: estado "not determined" (temperatura, top_k, semilla y penalizaciones sin verificar).
- Decodificacion especulativa: no aplicable.
- Multilingue: no disponible (no se declaran idiomas).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el paquete se sirve con `loom-serve` sobre `amdgpu://` y expone un endpoint OpenAI, adecuado para prototipos de chat en una Ryzen AI Max+ 395 sin GPU dedicada.
- Procesamiento de documentos largos de hasta ~40k tokens: analisis, resumen o extraccion sobre contratos, informes o codigo, aprovechando la ventana de contexto de 40 960 tokens.
- Integracion en Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.5-9B-loom` permite incorporar el modelo a un servidor local ya existente, util para entornos de desarrollo sin conexion a la nube.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `agent`) para comparar la salida de Loom frente a llama.cpp con el mismo GGUF, lo que lo hace util en proyectos de investigacion sobre runtimes ROCm.
- Generacion de codigo en local: el modelo base Qwen3.5-9B esta orientado a tareas generales de texto y codigo; con 4 096 tokens de salida maxima se pueden generar funciones o parches completos en un endpoint local.
- Chat de bajo volumen en produccion interna: con 1 peticion concurrente y 4 096 tokens de salida, encaja en herramientas internas de uso esporadico (asistentes de documentacion, resumenes bajo demanda) mas que en servicios de alta concurrencia.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: permite medir la calidad de la cuantizacion de unsloth en un runtime distinto de llama.cpp, comparando logits y tokens codiciosos mediante las puertas `golden` y `kl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF Q4_K_XL de un modelo de ~9B parametros, por lo que el peso rondaria los 5-6 GB en disco, aunque la tarjeta no publica el consumo real.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), sobre el que se han generado y probado los kernels; no se mencionan otras GPU.
- Compatibilidad con GPU consumer: no confirmada; el runtime `amdgpu://` apunta a GPUs AMD, sin datos para NVIDIA ni para GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`) y construccion manual desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3.5-9B-loom` | ~9B (segun nombre; no confirmado) | 40 960 tokens | Loom (`.loom` + `weights.loom`) | MIT | Hugging Face, 67 descargas, borrador |
| `unsloth/Qwen3.5-9B-GGUF` (modelo base) | ~9B (segun nombre) | no disponible | GGUF | MIT (heredada) | Hugging Face |
| Qwen3.5-9B (modelo original de Qwen) | ~9B | no disponible | safetensors / GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal frente al GGUF de unsloth es el runtime: Loom compila kernels especificos para AMD gfx1151 y expone una API OpenAI, mientras que el GGUF original se sirve con llama.cpp u otros motores GGUF.

## Limitaciones y advertencias

- Borrador de runtime: los programas se generaron contra un commit concreto de `hrx-system` (`cffb8e5e85`); `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde el commit de `loom-port` indicado.
- Correccion sin verificar: todas las puertas de correccion figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Rendimiento sin medir: no hay cifras de latencia ni throughput en Strix Halo.
- Sin soporte de imagen: el modelo base es multimodal, pero Loom no soporta entrada de imagen, por lo que se pierde esa capacidad.
- Tool calling y razonamiento sin confirmar: ambos figuran como "not determined"; no debe asumirse su funcionamiento en produccion.
- Concurrencia de 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado externo.
- Maximo de 4 096 tokens de salida: limita respuestas largas o generacion de documentos extensos.
- Sin datos de idiomas: no se declara cobertura multilingue; el comportamiento fuera de ingles o chino no esta documentado.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas para este paquete ni para el modelo base en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint de unsloth; conviene revisar la tarjeta del modelo base.
- Fecha de creacion anomala (2026-12-15) y tamano de repo de 0.0 GB: la metadata de Hugging Face no refleja el contenido real de los ficheros.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-9B-loom
- Modelo base (GGUF de unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Repositorio de `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Repositorio de `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con el runtime Loom de ROCm; no se han incluido como fuentes.
