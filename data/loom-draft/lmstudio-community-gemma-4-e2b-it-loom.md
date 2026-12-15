# loom-draft/lmstudio-community-gemma-4-E2B-it-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-E2B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `lmstudio-community/gemma-4-E2B-it-GGUF` (concretamente `gemma-4-E2B-it-Q4_K_M.gguf`). No es un modelo entrenado desde cero ni un fine-tune: es una conversión de formato producida por la herramienta `loom-port` (commit `40c6eb6cf9`), sin LLM en el bucle, para ejecutar el modelo Gemma 4 E2B instruct en el runtime Loom sobre GPUs AMD (ROCm/hrx-system).

El interés de este repositorio es de infraestructura más que de modelado: permite servir el modelo con el stack Loom/Lemonade en hardware AMD como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador ("Draft runtime"): requiere compilar `loom-serve` desde el mismo commit de `loom-port`, ya que la versión publicada `hrx-loom 0.3.0` y Lemonade todavía no pueden servirlo.

El modelo subyacente es Gemma 4 E2B instruct en cuantización Q4_K_M, con una ventana de contexto configurada de 40.960 tokens por petición y un máximo de 4.096 tokens de salida en el preset. La licencia declarada del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E2B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (la denominacion "E2B" sugiere ~2B efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | Q4_K_M (checkpoint `gemma-4-E2B-it-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); licencia del modelo base no disponible en la informacion |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (`loom-serve`, hrx-loom) sobre ROCm/hrx-system; integracion con Lemonade |
| Hardware objetivo | AMD (amdgpu), probado/objetivo en Strix Halo gfx1151 |

## Arquitectura y entrenamiento

Este repositorio no contiene entrenamiento propio: es un artefacto de portabilidad generado por `loom-port` a partir de un GGUF ya existente (`lmstudio-community/gemma-4-E2B-it-GGUF`, revision `eed445c`). El generador produce kernels y programas Loom (`.loom`) más un `model.json` con los metadatos y hashes de los ficheros fuente, verificados por `loom-fetch`. No hay datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO, porque esa información no aparece en la documentación proporcionada.

La innovación técnica relevante está en el runtime: Loom compila el grafo del modelo a programas nativos para GPUs AMD, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El paquete declara gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) frente a referencias de llama.cpp, pero todos figuran como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada todavía.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, adecuada para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por petición según el preset.
- Tool calling: estado "not determined" (no determinado) en la tabla de features del paquete.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como "not applicable".
- Decodificación especulativa: "not applicable" en este paquete.
- Entrada de imagen: no soportada por Loom en este paquete, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no soportada por Loom en este paquete, aunque el modelo upstream sí la tiene.
- Muestreo (temperature, top_k, seed, etc.): estado "not determined".
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Servir Gemma 4 E2B instruct en equipos AMD con Strix Halo (gfx1151): el paquete está pensado para ejecutar el modelo en GPUs AMD mediante `loom-serve` o Lemonade, evitando depender de CUDA. Es adecuado porque el port se genera específicamente para el backend ROCm/hrx-system.
- Asistente conversacional local con contexto largo: con 40.960 tokens por petición se pueden mantener conversaciones multi-turno o procesar documentos extensos (por ejemplo, 1k-32k tokens, rango que la propia documentación usa en sus gates `golden` y `kl`).
- Integración en pipelines con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite sustituir clientes existentes que hablan el protocolo de OpenAI sin reescribir el código de integración.
- Evaluación y benchmarking de runtimes alternativos: el paquete incluye gates de corrección (`compare`, `kl`, `sampling`, `logits`) diseñados para comparar Loom contra llama.cpp token a token, útil para equipos que validan un runtime nuevo frente a una referencia conocida.
- Prototipado en Lemonade: con `lemonade pull loom-draft/lmstudio-community-gemma-4-E2B-it-loom` se puede incorporar el modelo al catálogo local de Lemonade para pruebas de desarrollo.
- Despliegue de un modelo pequeño (~2B efectivos en Q4_K_M) en un único equipo con GPU integrada AMD: el tamaño reducido y la cuantización Q4_K_M permiten ejecución local sin infraestructura de servidor dedicada.
- Pruebas de portabilidad de checkpoints GGUF a Loom: el repositorio sirve como ejemplo reproducible de cómo `loom-port` convierte un GGUF de terceros en un paquete `.loom` con hashes verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de corrección figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es un checkpoint Q4_K_M de la familia "E2B" (del orden de unos pocos GB de pesos), pero no se proporciona la cifra exacta.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado; el runtime usa `--device=amdgpu://`.
- GPU consumer: no hay confirmación de compatibilidad con GPUs NVIDIA o consumer AMD distintas de las cubiertas por ROCm/hrx-system; no disponible.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`, aunque para este paquete hace falta compilarlo desde el commit `40c6eb6cf9` de `loom-port` con Bazel) y Lemonade (`lemonade pull`).
- Concurrencia: 1 petición concurrente; no hay datos de throughput ni latencia medidos para este paquete.
- Memoria: el preset admite `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia | Estado |
|---|---|---|---|---|---|---|
| `loom-draft/lmstudio-community-gemma-4-E2B-it-loom` | no disponible (familia E2B) | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | Loom / Lemonade (AMD) | MIT (paquete) | Borrador, gates sin re-medir |
| `lmstudio-community/gemma-4-E2B-it-GGUF` | no disponible (familia E2B) | no disponible | GGUF | llama.cpp y compatibles | no disponible | Checkpoint fuente |
| Gemma 4 E2B instruct (upstream) | no disponible (familia E2B) | no disponible | no disponible | múltiples | no disponible | Modelo original con visión y audio |

La comparación se limita al mismo checkpoint en distintos empaquetados; no se dispone de datos de rendimiento para comparar contra alternativas de otros fabricantes.

## Limitaciones y advertencias

- Estado de borrador: el paquete requiere compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`; `hrx-loom 0.3.0` publicado y Lemonade no pueden servirlo todavía.
- Sin evidencia de corrección registrada: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Capacidades del upstream no disponibles: visión y audio no están soportados por Loom en este paquete, aunque el modelo original sí los tiene.
- Tool calling y modo thinking sin determinar: el estado es "not determined", por lo que no se debe asumir su funcionamiento en producción sin validación previa.
- Concurrencia limitada a 1 petición simultánea, lo que restringe su uso en servicios con carga concurrente.
- Límite de 4.096 tokens de salida por petición según el preset.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; aplican las limitaciones habituales de un modelo de ~2B parámetros en Q4_K_M.
- Licencia: el paquete declara MIT, pero la licencia y condiciones de uso del modelo base Gemma 4 E2B no se detallan en la información proporcionada; conviene verificar los términos del upstream antes de uso comercial.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Dependencia de hardware AMD: el runtime Loom está orientado a `amdgpu`; no hay confirmación de funcionamiento en otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-E2B-it-loom
- Checkpoint base (GGUF): https://huggingface.co/lmstudio-community/gemma-4-E2B-it-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de búsqueda web devueltos corresponden a servicios y marcas no relacionados (Loom de grabación de vídeo, Loom de moda); no se han incluido por no ser relevantes para este modelo.
