# cohearo/llm-models

## Resumen

`cohearo/llm-models` es un repositorio de espejo (mirror) que aloja dos ficheros GGUF byte a byte idénticos a sus originales, publicados para la función opcional de IA local de la aplicación Cohearo. No se trata de un modelo entrenado por el autor: los pesos proceden de dos modelos base distintos, `google/gemma-4-E2B-it` y `Qwen/Qwen3.5-2B`, y han sido convertidos a GGUF por terceros (ggml-org y bartowski respectivamente). El repositorio no aplica ninguna conversión, recuantización ni edición; la aplicación verifica el sha256 de cada fichero antes de usarlo.

El interés del repositorio es, por tanto, logístico más que técnico: ofrece artefactos de inferencia listos para llama.cpp con integridad verificable, lo que facilita el despliegue de modelos pequeños en local dentro de una aplicación de escritorio o móvil. Los dos modelos empaquetados son de escala reducida (2B y una variante E2B), pensados para ejecución en CPU o GPU de consumo.

La información disponible es escasa: la model card solo documenta tamaños, hashes y procedencia. No hay datos publicados sobre arquitectura interna, composición del dataset de entrenamiento, benchmarks ni idiomas soportados por parte del autor del repositorio, por lo que muchos campos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de los modelos base; no documentada en el repositorio) |
| Parámetros totales | 4.628.569.635 (según safetensors del repo; corresponde a la suma de los artefactos empaquetados, no a un único modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_0 (`gemma-4-E2B-it-Q4_0.gguf`) y GGUF Q4_K_M (`Qwen_Qwen3.5-2B-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); el repo declara además endpoints_compatible |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica modelos: es un espejo de dos ficheros GGUF. El primero, `gemma-4-E2B-it-Q4_0.gguf` (2.841.481.184 bytes), procede de `ggml-org/gemma-4-E2B-it-GGUF` en el commit `2a8538c2e2d4687953a86c422c7c623cfd022880`, es decir, una conversión GGUF del modelo Gemma 4 E2B-it de Google realizada por ggml-org. El segundo, `Qwen_Qwen3.5-2B-Q4_K_M.gguf` (1.396.198.496 bytes), procede de `bartowski/Qwen_Qwen3.5-2B-GGUF` en el commit `7d26695454df6de5fbcce2e58681e62dae06ce43`, conversión de bartowski del Qwen3.5-2B del equipo Qwen (Alibaba Cloud).

No se documenta en la información disponible la arquitectura interna de ninguno de los dos modelos base (tipo de transformer, número de capas, atención, etc.), ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF/DPO). Tampoco se indica si hubo innovaciones técnicas destacables. Cualquier afirmación al respecto sería especulativa y no se incluye.

## Capacidades

- Generación de texto conversacional: ambos artefactos son modelos de instrucciones (sufijo `-it` en Gemma, familia Qwen3.5 en el segundo caso), orientados a diálogo.
- Ejecución local mediante llama.cpp: los ficheros GGUF están pensados para inferencia en CPU/GPU sin dependencias de servicios en la nube.
- Verificación de integridad: la aplicación comprueba el sha256 de cada fichero antes de cargarlo, lo que permite garantizar que los pesos no han sido alterados.
- Compatibilidad con endpoints: el repositorio declara la etiqueta `endpoints_compatible`.
- Capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o modo thinking: no disponibles en la información proporcionada (dependerían de los modelos base, no documentados aquí).

## Casos de uso

- Inferencia local en aplicaciones de escritorio: integrar un GGUF Q4 en una app tipo Cohearo para ofrecer asistencia conversacional sin conexión, aprovechando que el fichero es pequeño (1,4-2,8 GB) y verificable por hash.
- Despliegue en dispositivos con recursos limitados: el Qwen3.5-2B en Q4_K_M (1,4 GB) cabe en equipos con poca RAM/VRAM y permite respuestas en CPU, útil para prototipos o entornos sin GPU.
- Distribución reproducible de pesos: usar el repositorio como fuente de artefactos con sha256 fijado para pipelines de CI que necesiten descargar modelos de forma determinista.
- Pruebas de integración con llama.cpp: validar el servidor `llama-server` o el binding de llama.cpp contra ficheros GGUF conocidos y con licencia Apache-2.0.
- Evaluación comparativa de dos modelos pequeños: al empaquetar Gemma 4 E2B-it y Qwen3.5-2B en el mismo repo, sirve para comparar calidad y latencia en tareas de chat con el mismo runtime.
- Base para fine-tuning o experimentación: al ser Apache-2.0 y estar en GGUF, se puede usar como punto de partida para tareas de bajo coste (clasificación, resumen) tras convertir a otro formato si se necesita entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2-3 GB para `gemma-4-E2B-it-Q4_0.gguf` (2,84 GB en disco) y 1,5-2 GB para `Qwen_Qwen3.5-2B-Q4_K_M.gguf` (1,40 GB en disco), incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en GPU de数据中心 (A100, H100) funcionarían pero están sobredimensionadas para este tamaño.
- ¿Cabe en GPU de consumo? Sí, ambos ficheros caben en GPUs de consumo con 4 GB o más; el Qwen3.5-2B Q4_K_M puede ejecutarse incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (nativo), Ollama (importando el GGUF), `llama-server` para API compatible con OpenAI, y cualquier frontend que acepte GGUF.
- Latencia y throughput: no disponibles; dependerán del hardware y del backend (CPU vs. GPU), sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| cohearo/llm-models (Gemma 4 E2B-it Q4_0) | no disponible (E2B) | no disponible | Apache-2.0 | GGUF | Hugging Face |
| cohearo/llm-models (Qwen3.5-2B Q4_K_M) | ~2B | no disponible | Apache-2.0 | GGUF | Hugging Face |
| ggml-org/gemma-4-E2B-it-GGUF (upstream) | no disponible (E2B) | no disponible | Apache-2.0 | GGUF | Hugging Face |
| bartowski/Qwen_Qwen3.5-2B-GGUF (upstream) | ~2B | no disponible | Apache-2.0 | GGUF | Hugging Face |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoría; la comparación se limita a procedencia y licencia.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier limitación de los modelos base (sesgos, alucinaciones, idiomas) se hereda sin que el repositorio la documente.
- Ausencia de información sobre sesgos, datos de entrenamiento y evaluación: no es posible auditar el comportamiento del modelo a partir de este repositorio.
- Idiomas soportados no declarados: no se garantiza cobertura multilingüe más allá de la de los modelos base.
- Riesgo de alucinación: inherente a modelos generativos de este tamaño; no hay datos de mitigación publicados.
- Contexto no documentado: no se conoce la ventana máxima, lo que impide planificar cargas de contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar los avisos de los autores originales (Google y Qwen/Alibaba Cloud) según indica la propia model card.
- Integridad dependiente del hash: si el fichero se modifica, la aplicación Cohearo lo rechazará; no se debe recuantizar ni editar si se quiere mantener la verificación.
- Fecha de creación futura (2026-12-08) en los metadatos: conviene verificar la vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cohearo/llm-models
- Upstream Gemma 4 E2B-it GGUF: https://huggingface.co/ggml-org/gemma-4-E2B-it-GGUF (commit `2a8538c2e2d4687953a86c422c7c623cfd022880`)
- Upstream Qwen3.5-2B GGUF: https://huggingface.co/bartowski/Qwen_Qwen3.5-2B-GGUF (commit `7d26695454df6de5fbcce2e58681e62dae06ce43`)
- Modelo base Gemma: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
