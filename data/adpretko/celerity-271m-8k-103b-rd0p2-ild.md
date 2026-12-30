# adpretko/celerity-271m-8k-103b-rd0p2-ild

## Resumen

Celerity 271M 8K es un checkpoint experimental de un modelo de lenguaje de 271 millones de parámetros desarrollado por el usuario adpretko en Hugging Face. El identificador del repositorio (`celerity-271m-8k-103b-rd0p2-ild`) corresponde al experimento `cp_271_msl8k_103b/rd_0.2_ild_cbcore2.6.0`, que sugiere una longitud máxima de secuencia de 8.000 tokens (8K) y un entrenamiento sobre aproximadamente 103.000 millones de tokens.

El modelo se publica como un checkpoint final (`checkpoint_13773.mdl`) convertido a bfloat16 para inferencia y requiere cargarse con `trust_remote_code=True` por utilizar código personalizado (`custom_code`). Es un recurso de investigación de un autor individual, sin licencia declarada ni idiomas especificados, y creado el 30 de diciembre de 2026.

Su relevancia se limita al ámbito experimental: no se trata de un lanzamiento con model card completa, benchmarks ni garantías de soporte. Para desarrolladores e investigadores puede servir como referencia de una arquitectura propietaria "celerity" en tamaño 271M con contexto extendido, pero su adopción en producción exigiría abundante validación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | "celerity" (arquitectura personalizada, código propio; no disponible detalle interno) |
| Parámetros totales | 271M (según nombre del modelo) |
| Parámetros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 8K (8.000 tokens, según nombre del modelo) |
| Tipos de cuantización | no disponible (checkpoint en bfloat16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Peso nativo `.mdl` convertido a bfloat16; formato de archivo de pesos de PyTorch/safetensors no confirmado |
| Tamaño del repositorio | 0,5 GB |
| Código requerido | `trust_remote_code=True` (custom_code) |
| Checkpoint | `checkpoint_13773.mdl` |
| Revisión del conversor | `0e3d5d375695293479df9d2a3717f05f71a345b4` |
| Experimentos de entrenamiento | RD 0.2 / ILD (probabilidades máximas de dropout) |
| Creado / actualizado | 2026-12-30 |

## Arquitectura y entrenamiento

La model card indica que el modelo pertenece a la familia "celerity" y se entrenó con el experimento `cp_271_msl8k_103b/rd_0.2_ild_cbcore2.6.0`. El identificador sugiere un tamaño de 271M parámetros, longitud máxima de secuencia de 8K y un corpus de entrenamiento de aproximadamente 103.000 millones de tokens (precisión no confirmada por el autor). Las etiquetas `rd_0.2` y `ild` se describen como valores de dropout (probabilidades máximas de dropout), lo que apunta a técnicas de regularización durante el entrenamiento. No se detalla si se aplicó RLHF, DPO u otra fase de alineación, ni la composición del dataset.

El repositorio usa `custom_code`, por lo que la arquitectura no es una variante estándar de Transformers; es necesario cargar el modelo con `trust_remote_code=True`. Los pesos finales fueron convertidos a bfloat16 para inferencia y el autor recomienda ejecutar `model.eval()`. Existe un archivo `training_provenance.json` en el repositorio con detalles de procedencia del entrenamiento, no visible en la información proporcionada. No se documentan innovaciones técnicas como decodificación especulativa, atención lineal o atención híbrida.

## Capacidades

- Generación de texto autoregresiva (capacidad presumible por tipo de modelo, no verificada independientemente).
- Razonamiento y matemáticas: no hay evidencia publicada.
- Generación de código: no hay evidencia publicada.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades multimodales (visión, audio): no documentadas.
- Modo de razonamiento extendido: no documentado.
- Contexto de hasta 8K tokens (según nombre del modelo y experimento).

## Casos de uso

- Experimentación en investigación de arquitecturas: el modelo permite estudiar una arquitectura propietaria "celerity" de 271M parámetros con 8K de contexto y un entrenamiento de ~103B tokens, útil como referencia para análisis de escalado de contexto y regularización por dropout.
- Prototipos de generación de texto ligeros: con 271M parámetros y bfloat16, el modelo cabe en hardware modesto y puede servir para validar pipelines de generación en entornos de desarrollo con `model.eval()` y `trust_remote_code=True`.
- Pruebas comparativas de checkpoints: al ser un checkpoint concreto (`checkpoint_13773.mdl`) y una revisión del conversor registrada, es posible reproducir experimentos frente a otros pasos de entrenamiento del mismo proyecto.
- Evaluación de riesgos de seguridad de código propio: antes de integrar un modelo con `custom_code`, los equipos pueden auditarlo y medir su comportamiento en tareas de generación sobre prompts controlados.
- Estudio de modelos entrenados sobre grandes corpus (103B tokens) a escala pequeña: útil para investigar sobreentrenamiento y calidad de datos a 271M.
- Base para fine-tuning experimental: su pequeño tamaño permite ajustes supervisados (SFT) rápidos para tareas concretas, aunque sin idiomas declarados ni licencia que ampare el uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con 271M parámetros en bfloat16 (2 bytes por parámetro) se requieren aproximadamente 0,54 GB solo para los pesos, más el estado de activaciones y KV-cache para 8K de contexto (este último desconocido por no detallarse número de capas ni dimensión de atención).
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre; funciona en tarjetas de gama media y consumer (RTX 3060 y superiores) sin problemas previsibles. Para mayor velocidad, A100/H100 no aportarían ventajas significativas a este tamaño.
- Cabe en GPU de consumo: sí, presumiblemente en cualquier GPU consumer con 2-4 GB de VRAM (estimación basada en el tamaño de parámetros y el repo de 0,5 GB).
- Opciones de despliegue: sin confirmar; el modelo requiere `trust_remote_code=True`, por lo que la integración con vLLM, TGI, llama.cpp u Ollama no está garantizada hasta que se añada soporte a la arquitectura "celerity" personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Celerity 271M 8K (adpretko) | 271M | 8K (según nombre) | no disponible | Hugging Face, código propio | Checkpoint experimental, sin benchmarks |
| Qwen2.5-0.5B | ~500M | 32K | Apache 2.0 (según conocimiento general) | Hugging Face | Mayor tamaño, licencia permisiva, benchmarks públicos |
| SmolLM2-360M | 360M | 8K | Apache 2.0 (según conocimiento general) | Hugging Face | Similar escala, ampliamente documentado |
| TinyLlama-1.1B | 1,1B | 2K | Apache 2.0 (según conocimiento general) | Hugging Face | Escala mayor, contexto menor |

Nota: los datos de modelos alternativos son del conocimiento general del editor y podrían no estar actualizados a la fecha del modelo; la ficha no inventa resultados de benchmarks para Celerity 271M.

## Limitaciones y advertencias

- Sin licencia declarada: no existe autorización explícita para uso comercial ni redistribución. Cualquier uso en producción requiere contacto con el autor.
- Sin idiomas declarados: no hay garantía de calidad multilingüe, ni del idioma principal.
- Requiere ejecutar código personalizado (`trust_remote_code=True`), lo que implica riesgo de seguridad; conviene auditar el código del repositorio antes de cargarlo.
- Checkpoint experimental y sin documentación de alineación: es probable que produzca salidas incoherentes o no alineadas; el riesgo de alucinación no ha sido medido.
- No se han publicado benchmarks, evaluaciones de sesgo ni pruebas de seguridad.
- Contexto de 8K basado en el nombre del modelo y del experimento; no confirmado en la model card.
- El archivo de pesos nativo es `.mdl` y se convierte a bfloat16 mediante una revisión de conversor concreta; la reproducibilidad depende de esa revisión.
- Repositorio con 0 descargas y 0 likes en el momento del registro; no hay comunidad ni soporte demostrado.
- No se conoce soporte para inference engines estándar (vLLM, llama.cpp, Ollama), por lo que el despliegue a escala queda pendiente de desarrollo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-271m-8k-103b-rd0p2-ild
- Revisión del conversor (referencia interna del repo): `0e3d5d375695293479df9d2a3717f05f71a345b4`
- Archivo de procedencia: `training_provenance.json` (dentro del repositorio)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información disponible.
