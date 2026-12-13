# m1b/kairos_rmbench_cover_blocks_16v3_p2p3

## Resumen

`kairos_rmbench_cover_blocks_16v3_p2p3` es un repositorio de pesos y metadatos de entrenamiento publicado por el usuario `m1b` en Hugging Face. Por su estructura interna (ramas de investigación, carpetas `p2/` y `p3/` con checkpoints `step_001000.pt`, calibraciones de despliegue por tarea y referencias a simulador, denoising y acciones) no se trata de un modelo de lenguaje, sino de un checkpoint de política para aprendizaje por refuerzo o imitación en un entorno simulado, presumiblemente robótica o control, entrenado sobre la tarea `cover_blocks`.

El autor documenta dos ejecuciones: `p2/` con 8 GPUs y 2.000 pasos, y `p3/` con 8 GPUs y 1.000 pasos. Cada carpeta contiene los pesos finales y metadatos de la ejecución. El repositorio ocupa 18,5 GB y no incluye pipeline declarado, idiomas ni una descripción de arquitectura en sentido tradicional.

La relevancia de esta ficha es limitada para quien busque un modelo generativo: se trata de un artefacto de investigación con licencia `other`, sin descargas ni interacción de la comunidad, y con una model card centrada en la calibración de umbrales de despliegue (gates q90) más que en capacidades del modelo. Cualquier uso en producción requeriría revisar los metadatos de calibración y el simulador específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de política para entorno simulado; no se describe la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `.pt` (PyTorch); metadatos en JSON |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura de red. Los metadatos indican una política entrenada con 8 GPUs en dos configuraciones: `p2/` durante 2.000 pasos y `p3/` durante 1.000 pasos, bajo la rama `research-marina/v16.3_memory_tokens`. El nombre de la rama sugiere el uso de tokens de memoria como mecanismo de contexto temporal, pero no se detalla su implementación.

El proceso de inferencia documentado incluye dos componentes de denoising: la predicción de memoria usa cuatro pasos de denoising con semilla 0 y un `scheduler shift` de 5, mientras que el denoising de acciones usa 50 pasos. El gating adaptativo dentro del episodio está desactivado. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Ejecución de la tarea `cover_blocks` en un simulador no identificado en la información disponible.
- Predicción de memoria con denoising de cuatro pasos (semilla 0, scheduler shift 5).
- Generación de acciones con denoising de 50 pasos.
- Calibración de umbrales de despliegue por tarea mediante gates q90 calculados sobre un episodio libre por tarea.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de políticas en simulación: el checkpoint `p3/step_001000.pt` puede cargarse para reproducir la tarea `cover_blocks` con los ajustes de denoising documentados (4 pasos de memoria, 50 de acción).
- Investigación en tokens de memoria: la rama `v16.3_memory_tokens` permite comparar el efecto de este mecanismo frente a variantes previas del mismo proyecto.
- Calibración de umbrales de despliegue: los metadatos de `deployment_calibrations/` sirven para fijar gates q90 específicos de tarea y checkpoint antes de desplegar.
- Reproducibilidad de experimentos: los SHA256 de los checkpoints permiten verificar que los pesos evaluados coinciden con los calibrados.
- Comparación de regímenes de entrenamiento: `p2/` (2.000 pasos) frente a `p3/` (1.000 pasos) permite estudiar el efecto del número de pasos en el rendimiento de la tarea.
- Auditoría de despliegue: el índice legible por máquina `deployment_calibrations/INDEX.json` facilita integrar los gates en pipelines de validación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es el gate q90 de la tarea `cover_blocks` para el checkpoint `p3/step_001000.pt` (SHA256 `9b1238cf325231054f223899388cefff77e1a70191af67f226192eccb52801c7`), con valor 0,20220872461795808 y 59 puntuaciones genuinas. El autor aclara que estos valores son específicos de tarea y simulador y que la calibración no constituye una evaluación completa de la política.

| Tarea | Checkpoint | q90 | Puntuaciones genuinas |
|---|---|---:|---:|
| cover_blocks | `p3/step_001000.pt` | 0,20220872461795808 | 59 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 18,5 GB, lo que da una cota inferior orientativa del espacio en disco para los pesos.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 8 GPUs, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa de pesos `.pt` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de checkpoint).
- Latencia y throughput: no disponibles; dependen del simulador y del número de pasos de denoising (4 para memoria, 50 para acción).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría ni referencias a políticas comparables para la tarea `cover_blocks`.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts de texto ni genera lenguaje natural.
- La licencia es `other`; no se detallan los términos, por lo que el uso comercial requiere contactar con el autor.
- Los gates q90 son específicos de tarea, checkpoint y simulador; no son transferibles a otros entornos sin recalibración.
- La calibración se basa en un único episodio libre por tarea y no equivale a una evaluación completa de la política, según advierte el propio autor.
- El gating adaptativo dentro del episodio está desactivado en la configuración documentada; activarlo cambiaría el comportamiento.
- No hay información sobre sesgos, alucinación o cobertura idiomática, conceptos no aplicables a este artefacto.
- Repositorio sin descargas ni likes y con documentación mínima: la madurez y el soporte son limitados.

## Enlaces

- [Hugging Face: m1b/kairos_rmbench_cover_blocks_16v3_p2p3](https://huggingface.co/m1b/kairos_rmbench_cover_blocks_16v3_p2p3)
- [Índice de calibraciones de despliegue](https://huggingface.co/m1b/kairos_rmbench_cover_blocks_16v3_p2p3/blob/main/deployment_calibrations/INDEX.json)
- [Metadatos de calibración de cover_blocks](https://huggingface.co/m1b/kairos_rmbench_cover_blocks_16v3_p2p3/blob/main/deployment_calibrations/p3/step_001000/cover_blocks/single_episode_q90_v1/metadata.json)
