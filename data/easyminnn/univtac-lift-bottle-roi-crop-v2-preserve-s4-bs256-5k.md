# easyminnn/univtac-lift-bottle-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`univtac-lift-bottle-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteración 5.000) de una política de control robótico entrenada con el framework Cosmos, en el contexto del proyecto UnivTAC (visión-tacto unificada). El autor del repositorio es `easyminnn` y la model card remite al código fuente en el repositorio `github.com/jiminlx/cosmos-framework` (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`).

Por el nombre del artefacto y la configuración de entrenamiento (`univtac_lift_bottle_roi_crop_v2_preserve_s4_bs256_5k`), se trata de una política para la tarea robótica de levantar una botella, con recorte de región de interés (ROI crop), variante "preserve", tamaño de lote 256 y 5.000 iteraciones. No es un modelo de lenguaje ni un modelo multimodal generativo: es un peso de política de acción (policy weights) destinado a inferencia en un entorno de control robótico.

Es relevante porque documenta un artefacto reproducible de un pipeline de aprendizaje por refuerzo/imitación con Cosmos, con trazabilidad de commit, configuración y directorio de ejecución. No obstante, el repositorio no publica arquitectura, número de parámetros, contexto, licencia ni idiomas, y la información disponible es mínima.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16; ruta `iter_000005000/model` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Únicamente indica que los pesos corresponden a la iteración 5.000 (`iter_000005000`), que son pesos EMA finales de la política (`FinalEMAWeights`) y que no incluyen estado del optimizador. El entrenamiento se realizó con el framework Cosmos (`cosmos-framework`, rama `alin-dev`), en un espacio de trabajo denominado `cosmos-framework-univtac-bs256-20261211`.

La configuración de entrenamiento se distribuye en el repositorio como `config.yaml` y el comando de lanzamiento como `launch_info.yaml`. El nombre del run sugiere un bucle de entrenamiento con batch size 256 (`bs256`), 5.000 iteraciones (`5k`), y una variante de recorte ROI con preservación (`roi-crop-v2-preserve-s4`). No se dispone de información sobre el número de tokens, la composición del dataset, ni si se empleó RLHF, DPO u otro método de ajuste.

## Capacidades

- Política de acción para control robótico en la tarea de levantar una botella (`lift_bottle`).
- Entrada probable de visión y tacto (por el prefijo `univtac`, unificación de visión y tacto), aunque no se detalla en la model card.
- Inferencia en bf16 mediante el framework Cosmos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de políticas de manipulación robótica: cargar los pesos EMA en el framework Cosmos para reproducir la evaluación de la tarea `lift_bottle` con el recorte ROI configurado.
- Reproducción de experimentos: usar `config.yaml` y `launch_info.yaml` junto con el commit `b903e790b5e76ecc11e06003b60994137860e930` para replicar el entrenamiento y comparar curvas frente a otros checkpoints del mismo run.
- Investigación en aprendizaje por refuerzo/imitación con señales táctiles: servir como punto de partida para estudiar el efecto del recorte ROI y de la variante "preserve" en el rendimiento de la política.
- Integración en pipelines de simulación: desplegar los pesos en un entorno simulado compatible con Cosmos para validar la política antes de transferirla a hardware real.
- Benchmarking interno de checkpoints: comparar la iteración 5.000 (EMA) con iteraciones intermedias para analizar estabilidad del entrenamiento.
- Base para ajuste fino: reutilizar los pesos como inicialización en tareas de manipulación relacionadas (por ejemplo, otras variantes de `lift_*`) dentro del mismo framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 32,0 GB, lo que sugiere pesos en bf16 de un modelo de gran tamaño; no se especifica el número de parámetros.
- VRAM estimada para inferencia: no disponible. Como referencia, unos pesos bf16 de 32 GB requieren al menos ~32 GB de VRAM solo para cargar los tensores, más memoria para activaciones y buffers.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, serían necesarias GPU de clase数据中心 (A100/H100 de 80 GB) o configuraciones multi-GPU; no cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: inferencia mediante el framework Cosmos (`cosmos-framework`) con pesos en formato torch DCP; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas UnivTAC/Cosmos) ni datos de rendimiento que permitan una comparación.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial sin consultar al autor o al repositorio de código.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma, al no tratarse de un modelo de lenguaje.
- Los pesos son específicos de una única tarea (`lift_bottle`) y de una configuración concreta de recorte ROI; su generalización a otras tareas no está garantizada.
- El checkpoint contiene únicamente pesos EMA finales sin estado del optimizador, por lo que no permite reanudar el entrenamiento tal cual.
- La reproducibilidad depende de un commit concreto (`b903e790b5e76ecc11e06003b60994137860e930`) y de rutas internas (`/data/jimin/...`) no accesibles públicamente.
- El repositorio no tiene descargas ni likes, y no se ha publicado pipeline ni metadatos de idioma; la información de uso en producción es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-lift-bottle-roi-crop-v2-preserve-s4-bs256-5k
- Código fuente: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
- Configuración de entrenamiento: `config.yaml` (en el repositorio)
- Comando de lanzamiento: `launch_info.yaml` (en el repositorio)
