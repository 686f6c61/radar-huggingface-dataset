# fakehec/glm53f-3xpro6000-tp3-bench

## Resumen

`fakehec/glm53f-3xpro6000-tp3-bench` es un repositorio de Hugging Face que no contiene un checkpoint entrenado, sino el material de referencia de una receta de despliegue y los resultados de benchmarks de serving de GLM-5.3-Flash, un modelo de lenguaje de la familia GLM (Zhipu AI / Z.ai), ejecutado con paralelismo tensorial en 3 rangos (TP3) sobre 3× NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB. El repositorio está licenciado bajo MIT y su contenido principal es la documentación, configuración y datos de rendimiento publicados en un repositorio de GitHub asociado.

El interés practico del material está en que documenta un despliegue en un único contenedor con ventana de contexto de 1.048.576 tokens, páginas KV en FP8, caché de prompt de 16 GiB y decodificación especulativa DFlash2 con un drafter cuantizado a 4 bits. El checkpoint utilizado es EXL3 4.0 bpw con un trasplante de `o_proj` (capas 15–43 + MTP).

La relevancia actual es la de ser un caso de estudio reproducible de serving de modelos GLM Flash en GPU Blackwell de 96 GB con TP3, incluyendo cuellos de botella de prefill observados entre configuraciones TP2 y TP3. No hay información sobre el modelo base GLM-5.3-Flash en los datos proporcionados (número de parámetros, arquitectura interna, datos de entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base GLM no disponible; checkpoint en formato EXL3 4.0 bpw (quantized weight format) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (en el despliegue documentado) |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (checkpoint); drafter DFlash2 en 4 bits; KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (checkpoint EXL3 4.0 bpw; sin confirmación de safetensors/GGUF) |

Especificaciones del despliegue documentado:

| Componente | Valor |
|---|---|
| GPU | 3× NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB cada una) |
| Paralelismo | Tensor parallel TP3, un rango por GPU, un solo contenedor |
| Cache KV | Páginas KV en FP8 |
| Cache de prompt | 16 GiB |
| Decodificacion especulativa | DFlash2, drafter de 4 bits |
| Checkpoint | EXL3 4.0 bpw + trasplante `o_proj` en capas 15–43 + MTP |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de GLM-5.3-Flash ni sus datos de entrenamiento; solo describe el formato de checkpoint utilizado para el serving (EXL3 a 4,0 bpw) y un trasplante del módulo `o_proj` en las capas 15–43 junto con el módulo MTP (multi-token prediction, habitual en la familia GLM). El packing de pesos en EXL3 y el drafter DFlash2 a 4 bits indican un enfoque orientado a minimizar huella de memoria y habilitar decodificación especulativa.

La configuración de inference combina tres técnicas sobre el modelo base: paralelismo tensorial en 3 rangos, una ventana de atención de 1.048.576 tokens con páginas KV en FP8, y decodificación especulativa con un rendimiento del drafter de aproximadamente 5,7 tokens por ronda de verificación. El README menciona una pregunta abierta en el repositorio de GitHub sobre la diferencia de prefill entre TP2 y TP3 (la configuración TP2 de octubre de 2026 medía 5,2–6,0k tok/s de prefill, frente a los 744–937 tok/s de TP3 en los resultados citados).

## Capacidades

- Generación de texto en inglés no confirmado; el repositorio cita pruebas con "prose" y "code", es decir, texto en prosa y código.
- Decodificacion especulativa integrada mediante DFlash2 con drafter de 4 bits.
- Token prediction múltiple (MTP) por parte del checkpoint modificado.
- Ventana de contexto larga operativa de 1.048.576 tokens con caché de prompt de 16 GiB.
- Serving con paralelismo tensorial TP3 y un rango por GPU en un único contenedor.
- Sin datos sobre tool calling, agentes, multimodalidad, matemáticas o multilingüismo en la información disponible.

## Casos de uso

- Servir GLM-5.3-Flash en un nodo de 3 GPU Blackwell: la receta permite replicar un despliegue de ~1M de tokens de contexto en un único contenedor con TP3 y un rango por GPU, útil para entornos de evaluación interna con tres RTX PRO 6000.
- Atender consultas con contexto de repositorios o conjuntos de documentos de cientos de miles de tokens: los 1.048.576 tokens de ventana junto con la caché de prompt de 16 GiB permiten mantener documento y conversación en contexto sin recuperación adicional.
- Evaluar decodificación especulativa en producción: el rendimiento del drafter (~5,7 tokens por ronda) y los datos de decode de 304/324 tok/s (prosa/código) sirven para dimensionar el coste de verificación frente a decodificación autorregresiva.
- Benchmark de rendimiento TP2 frente a TP3: los datos de prefill (937 / 744 / 864 tok/s para 4K / 16K / 64K) y la referencia TP2 de 5,2–6,0k tok/s permiten analizar la caída de throughput al añadir el tercer rango.
- Streaming de código en herramientas de desarrollo: la velocidad de decode de 324 tok/s en código y las 4 secuencias concurrentes (agregado de 344–446 tok/s) dan un orden de magnitud de la capacidad de un nodo para autocompletado o generación asistida.
- Investigación sobre packing EXL3 y trasplante de módulos: el caso documenta una modificación puntual de `o_proj` en capas 15–43 + MTP como receta reproducible para ajustar calidad de serving con peso cuantizado a 4,0 bpw.

## Benchmarks y rendimiento

Resultados publicados en la model card (motor en inactividad, 2026-12-29, decodificación greedy, contadores por petición):

| Metrica | TP3, 3× RTX PRO 6000 |
|---|---|
| Prefill en frío, 4K tokens | 937 tok/s |
| Prefill en frío, 16K tokens | 744 tok/s |
| Prefill en frío, 64K tokens | 864 tok/s |
| Decode, prosa, 512 tokens de salida | 304 tok/s |
| Decode, código, 512 tokens de salida | 324 tok/s |
| 4 flujos concurrentes, agregado | 344–446 tok/s |
| Rendimiento del drafter | ~5,7 tokens por ronda de verificación |

Referencia de la misma familia de motor en un despliegue TP2 (octubre de 2026): prefill de 5,2–6,0k tok/s y decode de 184 / 302 tok/s (prosa / código). La brecha de prefill entre TP2 y TP3 se documenta como cuestión abierta en el repositorio.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU: 3× NVIDIA RTX PRO 6000 Blackwell Max-Q de 96 GB (288 GB de VRAM agregada), un rango TP por GPU.
- VRAM: no se especifica el consumo exacto por GPU; la receta asume 96 GB por tarjeta con checkpoint EXL3 4,0 bpw, KV en FP8 y 16 GiB de caché de prompt.
- Cabe en GPU consumer: no hay datos; RTX PRO 6000 es una tarjeta de estación de trabajo profesional Blackwell, no una consumer estándar.
- Opciones de despliegue: ninguna etiqueta de framework explícita en la información proporcionada; el repositorio describe un único contenedor con motor de serving y decodificación especulativa DFlash2. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: ver tabla de benchmarks (decode 304–324 tok/s; agregado con 4 flujos 344–446 tok/s; prefill 744–937 tok/s en frío).
- Requisito adicional: capacidad para drafter DFlash2 en 4 bits y gestión de páginas KV en FP8.

## Comparativa con modelos similares

| Criterio | glm53f-3xpro6000-tp3-bench | Despliegue TP2 de la misma familia (Oct 2026) | Otras alternativas GLM Flash |
|---|---|---|---|
| Parametros | No disponible | No disponible | No disponible |
| Contexto | 1.048.576 tokens | No disponible | No disponible |
| Prefill (4K–64K) | 937 / 744 / 864 tok/s | 5.200–6.000 tok/s | No disponible |
| Decode prosa / código | 304 / 324 tok/s | 184 / 302 tok/s | No disponible |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | Repositorio HF con receta y benchmarks; checkpoint base no incluido | Repositorio GitHub | No disponible |

No se han encontrado en la información disponible modelos comparables con datos de parámetros, contexto o benchmarks de calidad.

## Limitaciones y advertencias

- El repositorio no contiene un checkpoint utilizable directamente: es un conjunto de benchmarks y una receta de serving; el modelo GLM-5.3-Flash subyacente debe obtenerse por otra vía.
- No hay información sobre sesgos, alucinaciones, cobertura de idiomas ni evaluación de calidad (benchmarks estándar).
- Los resultados de rendimiento se miden en un motor en inactividad; la carga mixta y la contención de otras aplicaciones pueden reducir los números.
- La caída de prefill entre TP2 (5,2–6,0k tok/s) y TP3 (744–937 tok/s) está reconocida como cuestión abierta, por lo que el escalado a 3 rangos puede no ser eficiente en prefill.
- La receta depende de un trasplante de `o_proj` en capas 15–43 + MTP y de un drafter DFlash2 de 4 bits; la reproducibilidad fuera de esa configuración exacta no está garantizada.
- Licencia MIT del repositorio de benchmarks; la licencia del modelo base no se indica en la información disponible y debe verificarse antes de uso comercial.
- La cuantización EXL3 a 4,0 bpw implica degradación de precisión frente a pesos de referencia; no se reportan evaluaciones de calidad de la versión cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/fakehec/glm53f-3xpro6000-tp3-bench
- Repositorio de serving y benchmarks (MIT): https://github.com/fakehec/glm53f-3xpro6000-tp3
