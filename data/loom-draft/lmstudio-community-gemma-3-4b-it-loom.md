# loom-draft/lmstudio-community-gemma-3-4b-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-3-4b-it-loom` es un paquete de despliegue para AMD Loom (`.loom` programs y una tarjeta `model.json`) generado automáticamente a partir del checkpoint GGUF sin modificar `lmstudio-community/gemma-3-4b-it-GGUF` (concretamente `gemma-3-4b-it-Q4_K_M.gguf`). No es un modelo nuevo ni un fine-tuning: es un artefacto de compilación producido por `loom-port`, el generador del ecosistema Loom, sin intervención de un LLM en el bucle.

El modelo subyacente es Gemma 3 4B instruct de Google, una arquitectura transformer densa de 4.000 millones de parámetros (aproximadamente 4,3B) con ventana de contexto nativa de 128.000 tokens en el modelo original, aunque el preset publicado aquí limita la petición a 40.960 tokens. El interés de este repositorio es que ofrece una vía de ejecución optimizada sobre GPU AMD (en concreto Strix Halo, APU con memoria unificada) mediante el runtime `hrx-loom`, con un servidor compatible con la API de OpenAI.

Es relevante ahora porque demuestra el estado incipiente de la portabilidad de GGUF a backends alternativos a llama.cpp sobre ROCm, con mediciones de throughput publicadas frente a `llamacpp-rocm/b1412`. Conviene señalar que se trata de un runtime en estado de borrador: los programas se generaron contra una revisión concreta de `ROCm/hrx-system` y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), empaquetado como programas `.loom` para el runtime AMD Loom |
| Parametros totales | 4B (modelo base Gemma 3 4B IT; cifra exacta no disponible en la informacion proporcionada) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por peticion en el preset Loom (el modelo base Gemma 3 4B soporta hasta 128k) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT (segun los metadatos del repo) |
| Formato de pesos | GGUF de origen, empaquetado como `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 4B IT de Google, un transformer denso de la familia Gemma 3 con attention local/global intercalada y ventana de contexto de hasta 128.000 tokens. Este repositorio no entrena ni modifica pesos: toma el GGUF `gemma-3-4b-it-Q4_K_M.gguf` de `lmstudio-community/gemma-3-4b-it-GGUF` y lo compila con `loom-port` (commit `85a695125d`) en un conjunto de programas `.loom` más una tarjeta `model.json`, apuntando a la revisión `cffb8e5e85` de `ROCm/hrx-system` con backports del propio `loom-port`.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO en la documentación proporcionada; esos detalles pertenecen a la model card original de Gemma 3 y no se reproducen aquí. La innovación técnica destacable de este paquete es de runtime, no de modelo: kernels generados específicamente para AMD (Strix Halo) con memoria unificada, opción de espera activa en las finalizaciones de GPU (`completion_spin_ns`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset publicado.
- Límite de salida de 4.096 tokens (`max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling / function calling: no aplicable según la tabla de características del paquete.
- Modo de razonamiento o thinking: no aplicable según el autor.
- Decodificación especulativa: no aplicable (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom, aunque el modelo Gemma 3 original sí la soporta.
- Entrada/salida de audio: no determinada.
- Muestreo: no determinado.

## Casos de uso

- Asistente conversacional local sobre APU AMD Strix Halo: sirviendo el paquete con `loom-serve` o Lemonade, el modelo atiende peticiones de chat con hasta 40.960 tokens de contexto, adecuado para prototipos en hardware de consumo con memoria unificada y sin GPU dedicada.
- Evaluación de backends alternativos a llama.cpp en ROCm: útil para equipos que quieran medir rendimiento real de `hrx-loom` frente a `llamacpp-rocm` con el mismo GGUF y el mismo runner, usando las cifras publicadas como referencia (72,0 tok/s de decodificación en prompt corto).
- Procesamiento de documentos de hasta 32k tokens: el prefill medido (1.546,7 tok/s a 32k) permite resumir o extraer información de documentos largos en una sola petición, aunque el throughput de prefill es entre un 13 % y un 24 % inferior al de llama.cpp.
- Integración en pipelines con interfaz OpenAI: cualquier cliente que hable `/v1/chat/completions` (por ejemplo, scripts de automatización o frameworks de agentes básicos sin tool calling) puede apuntar a `http://127.0.0.1:8080` sin cambios de código.
- Banco de pruebas para portabilidad de GGUF a nuevos runtimes: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) pensadas para validar la fidelidad numérica frente a llama.cpp, lo que lo hace útil como caso de estudio de compilación de modelos.
- Inferencia de bajo consumo en entornos Linux con límite de potencia: las mediciones se hicieron a 85 W en runners DevLab Dispatch, un escenario representativo de estaciones de trabajo compactas con APU.

## Benchmarks y rendimiento

Mediciones publicadas por el autor frente a `llamacpp-rocm/b1412` en AMD Strix Halo (runner DevLab Dispatch X2-LA03-S04-D08, límite de 85 W, Linux, 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 72,0 | -1 % |
| Decode tok/s, contexto 2k | 68,8 | +5 % |
| Decode tok/s, contexto 32k | 57,5 | +4 % |
| Prefill tok/s, documento 1k | 1661,8 | -13 % |
| Prefill tok/s, documento 2k | 1747,4 | -14 % |
| Prefill tok/s, documento 8k | 1712,0 | -21 % |
| Prefill tok/s, documento 16k | 1664,7 | -22 % |
| Prefill tok/s, documento 32k | 1546,7 | -24 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplica | No aplica |

Metodología: mediana de 6 sesiones; sin tuning en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de misma ejecución estimado en ±3 %. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el GGUF Q4_K_M de un modelo de 4B ocupa típicamente entre 2,5 y 3 GB, pero el autor no publica cifra.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validado en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: el paquete está orientado a AMD vía ROCm/hrx-loom; no se documenta soporte para NVIDIA ni para GPUs AMD discretas concretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/lmstudio-community-gemma-3-4b-it-loom`). Con las versiones publicadas de hrx-loom 0.3.0 y Lemonade los programas no se pueden servir todavía: hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Latencia y throughput: 72,0 tok/s de decodificación en prompt corto, 57,5 tok/s a 32k de contexto y 1.546,7–1.747,4 tok/s de prefill según longitud del documento, con espera activa (`completion_spin_ns=4294967295`) y pool fijo.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-3-4b-it-loom` | 4B denso | 40.960 tokens (preset) | MIT | Paquete `.loom` para hrx-loom/Lemonade (runtime en borrador) | 72,0 tok/s decode en Strix Halo |
| `lmstudio-community/gemma-3-4b-it-GGUF` | 4B denso | Hasta 128k en el modelo base | MIT (segun este repo) | GGUF para llama.cpp, LM Studio, Ollama | Mismo checkpoint sin empaquetar; referencia de corrección |
| Gemma 3 4B IT (Google, safetensors) | 4B denso | 128k | Gemma Terms of Use | Hugging Face, vLLM, TGI | Modelo original; soporta visión, que Loom no soporta |

La comparación de rendimiento con otros modelos de 4B (Qwen, Llama) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra `ROCm/hrx-system cffb8e5e85` y las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlos; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección numérica: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantía publicada de que las salidas coincidan con llama.cpp o con la matemática exacta del modelo.
- Funcionalidades ausentes respecto al modelo base: no hay soporte de imagen (Gemma 3 original sí lo tiene), ni tool calling, ni modo de razonamiento, ni decodificación especulativa.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de servidor con múltiples usuarios.
- Contexto efectivo reducido a 40.960 tokens frente a los 128k del modelo base.
- Licencia: el repo declara MIT, pero el modelo subyacente es Gemma 3 de Google, sujeto a los Gemma Terms of Use; conviene verificar la compatibilidad para uso comercial antes de producción.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son los propios del modelo base Gemma 3 4B IT.
- Idiomas soportados no documentados en este paquete.
- Tamaño del repo de 0,0 GB y 87 descargas: artefacto de nicho, con muy poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/lmstudio-community/gemma-3-4b-it-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50579519355
