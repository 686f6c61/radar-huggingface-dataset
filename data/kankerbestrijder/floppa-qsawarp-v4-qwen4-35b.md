# kankerbestrijder/floppa-qsawarp-v4-qwen4-35b

## Resumen

Floppa QSAWarp v4 es un cartucho de memoria neuronal aprendida (encoder causal de memoria, 8 bloques causales con EMA multiescala) desarrollado por Caner Kocak bajo el proyecto Floppa, diseñado específicamente para el modelo base Qwen4-35B-A3B en cuantización 4 bits para MLX. No es un modelo de lenguaje independiente, sino un componente auxiliar que indexa código fuente de un repositorio en una Neural Page Table sin dependencia de posición (No-PE), con un coste declarado de 2,15 GB por millón de tokens.

El problema que resuelve es la gestión eficiente de contexto en tareas de ingeniería sobre repositorios grandes: en lugar de cargar ficheros completos en la ventana de contexto, Floppa puede paginar y precargar de forma selectiva solo las funciones y dependencias entre ficheros relevantes. El cartucho se entrenó para predecir claves en las capas QSA 7, 11, 15, 19, 23 y 27 de Qwen4.

El repositorio incluye además un par de pesos "Burst v27" que habilita razonamiento latente en Floppa (hasta 16 pasos latentes antes de la respuesta o llamada a herramienta). La relevancia actual es acotada: el ecosistema es experimental, orientado a Apple Silicon con Metal, con licencia AGPL-3.0-only y sin datos publicados de benchmarks ni de descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder causal de memoria neuronal (QSAWarp v4): 8 bloques causales con EMA multiescala; cartucho auxiliar sobre Qwen4-35B-A3B |
| Parametros totales | No disponible (el repo ocupa 1,5 GB; el fichero BF16 pesa 728,4 MiB y el safetensors Metal 387,4 MiB) |
| Parametros activos | No disponible (el modelo base Qwen4-35B-A3B es MoE, pero no se detallan sus parámetros activos) |
| Longitud de contexto | No disponible (el cartucho indexa a 2,15 GB por millón de tokens; la ventana del modelo base no se especifica) |
| Tipos de cuantizacion | Affine Q8_64 (safetensors Metal), BF16 (PyTorch), INT8/FP8 en la Neural Page Table |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0-only (con opción de licencia comercial propietaria contactando al titular) |
| Formato de pesos | safetensors (Metal, Q8_64), PyTorch .pt (BF16), JSON (manifiesto) |

## Arquitectura y entrenamiento

QSAWarp v4 es un encoder causal de memoria neuronal compuesto por 8 bloques causales con EMA multiescala. Se entrenó para la predicción de claves sin posición (position-free No-PE) en las capas QSA 7, 11, 15, 19, 23 y 27 de Qwen4-35B-A3B. El checkpoint publicado corresponde al paso 800 (`qsa_warp_v4_step800_bf16.pt`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El cartucho genera una Neural Page Table en INT8/FP8 con un coste de 2,15 GB por millón de tokens, que Floppa consume para paginar y precargar selectivamente funciones y dependencias entre ficheros. El par Burst v27 añade dos ficheros (`protected_prefix_op.safetensors` y `whitebox_controls.safetensors`) que habilitan hasta 16 pasos latentes: los primeros 8 usan una transición de prefijo y los 8 siguientes una segunda transición con controles aprendidos. Qwen sigue generando las llamadas a herramientas y la respuesta final. No se documentan innovaciones como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Indexación de código fuente de repositorios en una Neural Page Table con paginación selectiva y precarga de funciones y dependencias entre ficheros.
- Predicción de claves sin posición (No-PE) en capas QSA específicas de Qwen4-35B-A3B.
- Razonamiento latente opcional mediante Burst v27 (hasta 16 pasos latentes antes de responder o invocar herramientas).
- Integración con Floppa en modo chat, daemon y prompt, con persistencia del índice en `<workspace>/.floppa/neural_vm_v1.bin` y refresco incremental de ficheros modificados.
- Soporte de tool calling y agentes heredado del modelo base Qwen4-35B-A3B (no detallado en la información disponible).
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o thinking mode: no disponibles en la información proporcionada.

## Casos de uso

- Navegación de repositorios grandes en Apple Silicon: Floppa usa el cartucho para indexar el workspace y cargar solo las funciones relevantes en contexto, reduciendo el consumo de ventana en proyectos con muchos ficheros.
- Asistencia de código en un daemon local: `floppa --daemon` detecta el cartucho automáticamente y refresca el índice de forma incremental cuando cambian ficheros, adecuado para sesiones de desarrollo continuas.
- Refactorizaciones con dependencias entre ficheros: la precarga selectiva de dependencias cruzadas permite que el modelo vea las firmas y llamadas relevantes sin volcar ficheros completos.
- Razonamiento multi-paso antes de invocar herramientas: con Burst v27 y `/mode latent`, el modelo ejecuta hasta 16 pasos latentes antes de una llamada a herramienta, útil en tareas de depuración que requieren planificación previa.
- Análisis de código en pipelines de CI: el índice persistente en `.floppa/neural_vm_v1.bin` puede reutilizarse entre ejecuciones para consultas repetidas sobre el mismo repositorio.
- Evaluación de investigación sobre memoria neuronal: los pesos BF16 (`qsa_warp_v4_step800_bf16.pt`) están pensados para benchmarks en CUDA y para el Paper 02, lo que permite reproducir experimentos de inferencia selectiva en Qwen4.
- Exploración de razonamiento latente: el par Burst v27 permite comparar `/mode latent` frente a `/mode tokens` en tareas concretas, aunque el propio autor advierte de que velocidad y precisión varían según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de calidad es `min_cos = 0.999947` para el cartucho Metal en Q8_64, que mide la fidelidad de la cuantización respecto a los pesos BF16, no el rendimiento de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El cartucho Metal ocupa 387,4 MiB en disco y el BF16 728,4 MiB; el modelo base Qwen4-35B-A3B en 4 bits añade su propio consumo, no cuantificado en la información disponible.
- GPU recomendadas: Apple Silicon con Metal para el cartucho nativo (`qsawarp.safetensors`); CUDA para los pesos BF16 (`qsa_warp_v4_step800_bf16.pt`), sin modelos concretos especificados.
- Cabe en GPU de consumo: el cartucho sí (menos de 1 GB); el modelo base de 35B en 4 bits no se detalla, pero por tamaño previsiblemente requiere GPU de gama alta o Apple Silicon con memoria unificada amplia.
- Opciones de despliegue: Floppa (modos `--chat`, `--daemon`, `--prompt`), descarga vía `hf download`, instalador `scripts/install-latent.py` para Burst v27. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que velocidad y precisión varían con la tarea en modo Burst.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (cartuchos de memoria neuronal para indexación de código sobre un LLM base).

## Limitaciones y advertencias

- Licencia AGPL-3.0-only: el uso en servicios de red obliga a liberar el código fuente bajo la misma licencia; para uso comercial propietario hay que contactar con el titular.
- Dependencia estricta del modelo base `mlx-community/Qwen4-35B-A3B-4bit-text` y de las capas QSA 7, 11, 15, 19, 23 y 27; no es portable a otros modelos sin reentrenamiento.
- Orientado a Apple Silicon con Metal; el soporte CUDA se limita a los pesos BF16 para benchmarks.
- Sin datos publicados de benchmarks, idiomas soportados ni evaluación de calidad; el rendimiento real en tareas de código no está cuantificado.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; hereda los del modelo base.
- El autor advierte de que en modo Burst la velocidad y la precisión varían según la tarea, y que el daemon fija el modo al arrancar.
- El repositorio tiene 0 descargas y 1 like, lo que indica un proyecto experimental sin validación comunitaria.
- El índice persistente en `.floppa/neural_vm_v1.bin` debe regenerarse si cambia el workspace o el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/kankerbestrijder/floppa-qsawarp-v4-qwen4-35b
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit-text
- Repositorio Floppa: https://github.com/CanerKocak/floppa
- Guía de instalación en Mac: https://floppa.ai/install/
- Paper 01 — Four-Stream Latent Reasoning: https://floppa.ai/floppa.pdf
- Paper 02 — Superfold and Selective Inference in Qwen4: https://floppa.ai/paper-02.pdf
- Directorio v27 (Burst): https://huggingface.co/kankerbestrijder/floppa-qsawarp-v4-qwen4-35b/tree/main/v27
