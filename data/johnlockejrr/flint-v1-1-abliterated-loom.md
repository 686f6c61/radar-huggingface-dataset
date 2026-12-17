# johnlockejrr/Flint-v1.1-abliterated-loom

## Resumen

Flint-v1.1-abliterated-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) preparado por el usuario johnlockejrr para ejecutar el checkpoint GGUF `Flint-v1.1-abliterated-Mix-22G-loom.gguf` sobre GPUs AMD mediante el runtime hrx-loom. El modelo subyacente es una variante "abliterated" (sin mecanismos de rechazo) de Flint v1.1, desarrollado originalmente por RecursiveSI, en su cuantización Mix-22G redistribuida por orcarouter.

La relevancia de este paquete es que adapta un modelo de arquitectura MoE de 22 GB a la pila de software Loom de ROCm, permitiendo su despliegue en hardware AMD integrado como el Ryzen AI Max+ 395 "Strix Halo" con 262.144 tokens de contexto por petición y hasta 4 peticiones concurrentes. El autor ha requantizado dos tensores `blk.{2,3}.ffn_up_exps` de IQ3_XXS a Q8_0 porque Loom todavía no dispone de decodificador IQ3_XXS.

Se trata de un modelo solo de texto (sin proyector multimodal), orientado a inferencia local en GPUs AMD con memoria unificada, y con el modo de razonamiento siempre activo según la tarjeta del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo transformer; detalles de capas y expertos no disponibles |
| Parametros totales | no disponible (la cuantización Mix-22G ocupa aproximadamente 22 GB en disco) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens por petición (nativo) |
| Tipos de cuantizacion | GGUF con mezcla de cuantizaciones (Mix); incluye IQ3_XXS y Q8_0 en `blk.{2,3}.ffn_up_exps`; resto de tipos no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) sobre GGUF |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes |
| Modo de razonamiento | Siempre activo (etiquetas think) |
| Tool calling | Sí, estilo OpenAI (`tools` y `tool_calls`) |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base es Flint v1.1 de RecursiveSI, en una variante "abliterated" que elimina los mecanismos de rechazo del modelo original. La arquitectura es de tipo Mixture of Experts (MoE), según las etiquetas del repositorio, pero no se dispone de datos sobre el número de capas, número de expertos, dimensión oculta ni parámetros activos por token.

La cuantización Mix-22G proviene de orcarouter y fue adaptada por johnlockejrr para Loom: se requantizaron los tensores `blk.{2,3}.ffn_up_exps` de IQ3_XXS a Q8_0 para sortear la ausencia de decodificador IQ3_XXS en Loom 0.3.0. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El paquete fue generado con hrx-loom 0.3.0 sobre un AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S.

## Capacidades

- Generación de texto en modo conversacional con API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento con modo "thinking" siempre activo (etiquetas think); no existe control de esfuerzo de razonamiento ("reasoning effort" no aplicable).
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`), con soporte para bucles multi-turno de agentes según la sección de características.
- Contexto largo de hasta 262.144 tokens por petición, útil para documentos extensos.
- Concurrencia de hasta 4 peticiones simultáneas.
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Sin entrada de imagen (no hay `mmproj`) ni de audio (estado no determinado).
- Sin decodificación especulativa (no aplicable en este paquete).
- Muestreo: no determinado.

## Casos de uso

- Asistente conversacional local en hardware AMD: el paquete se sirve con `loom-serve` sobre una GPU AMD (por ejemplo, Strix Halo) y expone un endpoint OpenAI-compatible, lo que permite integrarlo en clientes de chat existentes sin cambios de código.
- Procesamiento de documentos largos: con 262.144 tokens de contexto por petición, el modelo puede resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Agentes con tool calling: el soporte de `tools`/`tool_calls` en estilo OpenAI permite construir bucles de agente multi-paso (consulta de APIs, ejecución de funciones, encadenamiento de resultados) siempre que se valide la consistencia de la salida, ya que la puerta de corrección `agent` no tiene evidencia registrada.
- Generación de código asistida en local: al ser un modelo abliterated sin rechazos, puede emplearse en entornos de desarrollo privados donde no se desea enviar código a la nube; requiere evaluar la calidad real del modelo base, no documentada en esta ficha.
- Servicio de inferencia multi-cliente en un único equipo: con 4 peticiones concurrentes y un rendimiento agregado de 175,9 tok/s en decodificación (4 streams), puede atender a un pequeño equipo de desarrollo o un laboratorio con una sola máquina.
- Evaluación e investigación de cuantizaciones MoE en ROCm: el paquete sirve como caso de estudio de la pila Loom (hrx-system) y de la requantización IQ3_XXS→Q8_0 en tensores de expertos.
- Despliegue en entornos con memoria unificada: al usar `--pool_backing=fixed`, el pool de memoria se reserva al arranque, lo que facilita presupuestar el consumo en equipos con memoria compartida CPU/GPU.

## Benchmarks y rendimiento

Rendimiento medido únicamente con Loom (sin comparación con llama.cpp en esta tarjeta), el 2026-12-03 sobre AMD Ryzen AI Max+ 395 con Radeon 8060S, Pop!_OS 24.04, hrx-loom 0.3.0, con razonamiento desactivado, espera activa y sin drafting:

| Metrica | Loom | Roofline | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 81,4 | 112,9 | 72 % |
| Decode tok/s, contexto 2k | 75,3 | 107,8 | 70 % |
| Decode tok/s, contexto 32k | 57,1 | 76,6 | 75 % |
| Prefill tok/s, documento 1k | 2123,3 | 9092,9 | 23 % |
| Prefill tok/s, documento 2k | 2583,7 | 8868,0 | 29 % |
| Prefill tok/s, documento 8k | 2607,4 | 7783,6 | 33 % |
| Prefill tok/s, documento 16k | 2348,4 | 6692,4 | 35 % |
| Prefill tok/s, documento 32k | 1942,7 | 5226,9 | 37 % |
| 4 streams, decode agregado tok/s | 175,9 | 431,7 | 41 % |

El roofline se calcula para Strix Halo (gfx1151) a 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: la cuantización Mix-22G ocupa aproximadamente 22 GB; en Strix Halo (memoria unificada) el preset reserva el pool con `--pool_backing=fixed`.
- GPU recomendadas: AMD Ryzen AI Max+ 395 con Radeon 8060S (entorno medido); el paquete declara compatibilidad con otras GPUs AMD mediante Loom, pero no hay datos de rendimiento en ellas.
- GPU de consumo: no hay datos de ejecución en GPUs NVIDIA ni en tarjetas de consumo convencionales; el runtime es específico de ROCm/Loom.
- Despliegue: hrx-loom 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para materializar el paquete y `loom-serve` para servir la API. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: ver tabla de benchmarks (81,4 tok/s en decode con prompt corto; 175,9 tok/s agregados con 4 streams; prefill entre 1942,7 y 2607,4 tok/s según longitud del documento).
- Ajustes relevantes: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones GPU (consume CPU mientras hay trabajo en GPU) y es la configuración usada en las mediciones; `--pool_backing=fixed` reserva el pool al inicio.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. La tarjeta indica explícitamente que no hay comparación con llama.cpp en esta tarjeta ("Loom-only rebench"), y no se ofrecen resultados frente a otros modelos MoE de tamaño similar.

| Modelo | Parametros | Contexto | Licencia | Runtime | Datos comparativos |
|---|---|---|---|---|---|
| Flint-v1.1-abliterated-loom | no disponible (Mix-22G, ~22 GB) | 262.144 | Apache 2.0 | Loom (ROCm) | Rendimiento Loom en Strix Halo |
| Flint-v1.1-abliterated-GGUF (orcarouter / johnlockejrr) | no disponible | no disponible | Apache 2.0 | llama.cpp y otros | no disponible |
| Flint v1.1 (RecursiveSI) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "abliterated": se ha eliminado el comportamiento de rechazo, por lo que puede generar contenido que el modelo base rechazaría; es responsabilidad del operador aplicar filtros y políticas de uso.
- Riesgo de alucinación: no hay benchmarks de calidad publicados que permitan estimar la fiabilidad factual del modelo.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento adecuado fuera del idioma o idiomas de entrenamiento originales.
- Contexto: aunque el preset sirve hasta 262.144 tokens por petición en Strix Halo, el rendimiento de prefill cae al 23-37 % del roofline y el decode baja de 81,4 a 57,1 tok/s al pasar de prompt corto a 32k, por lo que contextos muy largos implican latencias notables.
- Corrección no verificada: las puertas `golden`, `compare`, `consistency` y `agent` figuran como "no evidence"; solo `kernel_tests` pasa (90/90). No hay evidencia de que la salida coincida token a token con la referencia de llama.cpp ni de que las peticiones concurrentes sean deterministas.
- Tool calling: aunque la característica está marcada como disponible, la puerta `agent` no tiene evidencia, por lo que conviene validar los bucles de agente antes de usarlos en producción.
- Dependencia de runtime: el paquete solo funciona con hrx-loom 0.3.0 sobre GPUs AMD; no es portable a llama.cpp ni a GPUs NVIDIA sin reconversión.
- Requantización local: dos tensores de expertos se cambiaron de IQ3_XXS a Q8_0, lo que altera ligeramente la distribución de pesos respecto al GGUF original de orcarouter.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las cuantizaciones intermedias pueden tener condiciones adicionales no detalladas en esta ficha.
- Sin soporte multimodal: no hay entrada de imagen ni proyector `mmproj`; el estado de audio no está determinado.
- Límite de salida: 4.096 tokens por respuesta según el preset `max_tokens`.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/johnlockejrr/Flint-v1.1-abliterated-loom
- GGUF companion de johnlockejrr: https://huggingface.co/johnlockejrr/Flint-v1.1-abliterated-GGUF
- GGUF abliterated Mix de orcarouter: https://huggingface.co/orcarouter/Flint-v1.1-abliterated-GGUF
- Modelo base Flint v1.1 (RecursiveSI): https://huggingface.co/RecursiveSI/flint-v1.1
- Runtime hrx-loom / hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
