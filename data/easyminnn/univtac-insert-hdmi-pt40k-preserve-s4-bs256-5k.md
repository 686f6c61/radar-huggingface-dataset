# easyminnn/univtac-insert-hdmi-pt40k-preserve-s4-bs256-5k

## Resumen

`univtac-insert-hdmi-pt40k-preserve-s4-bs256-5k` es un checkpoint de pesos de un modelo de política (policy) entrenado en el framework `cosmos-framework` (repositorio `github.com/jiminlx/cosmos-framework`, rama `alin-dev`), publicado por el usuario `easyminnn` en Hugging Face. El nombre del repositorio sugiere una tarea de manipulación física o robótica: inserción de un conector HDMI (`insert-hdmi`) sobre un modelo base preentrenado (`pt40k`), con una variante de preservación (`preserve`) y una configuración de entrenamiento con tamaño de lote 256 (`bs256`) y 5000 iteraciones (`5k`).

No se trata de un modelo de lenguaje: la model card describe explícitamente "final EMA policy weights only (bf16, torch DCP)" generados por el componente `FinalEMAWeights`, sin estado de optimizador. El repositorio ocupa 32,0 GB, lo que es coherente con pesos en `bf16` de un modelo grande (posiblemente un modelo de difusión o de flujo para acciones, dado el contexto de "tactile-wam" en la ruta de entrenamiento, que apunta a un modelo de mundo táctil).

La relevancia es limitada fuera de su nicho: es un artefacto de investigación reproducible (incluye `config.yaml` y `launch_info.yaml`) para experimentos de políticas robóticas, no un modelo listo para uso general. No hay pipeline declarado, ni licencia, ni idiomas, ni descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de política; el framework `cosmos-framework` sugiere modelo de mundo / difusión, no confirmado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, formato torch DCP) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, EMA |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. La model card indica únicamente que se trata de los pesos finales de la política tras 5000 iteraciones (`iter_000005000`), con pesos EMA (Exponential Moving Average) en `bf16` y formato `torch DCP`, sin estado del optimizador. La ruta de entrenamiento (`cosmos3-tactile-wam/univtac/univtac_insert_HDMI_pt40k_preserve_s4_bs256_5k`) sugiere un modelo de mundo táctil (`tactile-wam`) dentro de la familia Cosmos 3, afinado sobre una tarea de inserción HDMI a partir de un checkpoint preentrenado de 40k pasos (`pt40k`).

El nombre del experimento codifica hiperparámetros: `preserve` (posiblemente una estrategia de preservación de capacidades previas durante el fine-tuning), `s4` (no aclarado), `bs256` (tamaño de lote 256) y `5k` (5000 iteraciones). No se especifican el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones o trayectorias para una tarea de inserción de conector HDMI (según el nombre del experimento y la ruta `insert_HDMI`).
- Modelo de política entrenado con pesos EMA, orientado a inferencia en entornos de manipulación.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Investigación en manipulación robótica: el checkpoint sirve como política entrenada para la tarea de inserción de un conector HDMI, utilizable como punto de partida o referencia en experimentos de control.
- Reproducción de experimentos: al incluir `config.yaml` y `launch_info.yaml`, permite reproducir el entrenamiento con el framework `cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930`.
- Evaluación comparativa de estrategias de fine-tuning: el sufijo `preserve` sugiere que el experimento mide si el ajuste fino preserva capacidades del modelo preentrenado `pt40k`; sirve para comparar contra variantes sin preservación.
- Benchmarking de modelos de mundo táctil: la ruta `tactile-wam` indica que el artefacto puede usarse para evaluar modelos de mundo con señal táctil en tareas de inserción.
- Base para ajuste fino adicional: los pesos EMA en `bf16` pueden cargarse como inicialización para nuevas tareas de inserción o manipulación relacionadas.
- Integración en pipelines de simulación: al ser pesos de política, pueden cargarse en un simulador o entorno de evaluación para medir tasas de éxito en la tarea `insert-hdmi`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 32,0 GB en `bf16`, lo que da una cota inferior aproximada de 32 GB de VRAM para cargar los pesos completos sin cuantizar.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, se requerirían GPUs con al menos 40-80 GB (A100 40/80 GB, H100) para carga completa en `bf16`.
- Cabe en GPU de consumo: no disponible; con 32 GB de pesos en `bf16` no cabría en GPUs de consumo típicas (24 GB o menos) sin cuantización o descarga parcial.
- Opciones de despliegue: no disponible. El formato `torch DCP` requiere el framework `cosmos-framework` o herramientas compatibles con Distributed Checkpoint de PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de manipulación robótica para inserción HDMI en el framework `cosmos-framework`).

## Limitaciones y advertencias

- Licencia no disponible: no se especifica permiso de uso comercial ni restricciones; debe consultarse con el autor antes de cualquier uso en producción.
- Es un checkpoint de investigación con 0 descargas y 0 likes; no hay evidencia de validación externa.
- Solo contiene pesos EMA de política, sin estado del optimizador; no es reanudable para entrenamiento sin configuración adicional.
- La arquitectura, el contexto y las capacidades no están documentadas en la model card; cualquier uso requiere inspeccionar `config.yaml` y el código del framework.
- El formato `torch DCP` no es directamente compatible con herramientas de inferencia estándar (vLLM, llama.cpp, Ollama); requiere conversión o el framework original.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- El tamaño de 32,0 GB implica requisitos de hardware elevados y costes de carga considerables.
- La fecha de creación (2026-12-15) y la ruta interna de entrenamiento (`/data/rlwrld-unified-checkpoints/...`) indican un artefacto interno de laboratorio, no un modelo curado para distribución pública.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hdmi-pt40k-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
