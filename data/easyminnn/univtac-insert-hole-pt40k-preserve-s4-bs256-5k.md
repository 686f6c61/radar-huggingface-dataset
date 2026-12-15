# easyminnn/univtac-insert-hole-pt40k-preserve-s4-bs256-5k

## Resumen

`univtac-insert-hole-pt40k-preserve-s4-bs256-5k` es un checkpoint de pesos finales (EMA, iteración 5000) de una política entrenada dentro del framework Cosmos para una tarea de inserción con tacto (insert-hole) sobre el conjunto UnivTAC. Lo publica el usuario `easyminnn` en Hugging Face y el código asociado vive en el repositorio `cosmos-framework` (rama `alin-dev`), por lo que se trata de un artefacto de investigación ligado a un pipeline concreto de entrenamiento y no de un modelo de lenguaje generativo de propósito general.

El repositorio contiene únicamente los pesos de la política final en formato bf16 y torch DCP (`iter_000005000/model`), sin estado del optimizador ni artefactos de inferencia adicionales. El tamaño del repo es de 32,0 GB, lo que sugiere un modelo de gran tamaño o pesos sin comprimir, aunque no se especifica la arquitectura ni el número de parámetros en la model card.

La relevancia es limitada fuera de su contexto de investigación: no hay pipeline declarado, ni licencia, ni idiomas, ni benchmarks publicados, y las descargas y likes son cero en el momento de la consulta. Es un artefacto reproducible para quien quiera continuar el entrenamiento o evaluar la política dentro del framework Cosmos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (bf16), checkpoint `iter_000005000/model` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red. Los indicios disponibles apuntan a una política de aprendizaje por refuerzo o imitación entrenada en el framework Cosmos (`cosmos-framework`, rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`) para la tarea `univtac_insert_hole_pt40k_preserve_s4_bs256_5k`. El nombre del run sugiere: dataset UnivTAC, tarea de inserción con preservación (`preserve`), `s4` (posiblemente 4 pasos o 4 muestras), batch size 256 y 5k iteraciones. El checkpoint corresponde a la iteración 5000 y se escribió mediante `FinalEMAWeights`, es decir, son los pesos EMA finales de la política.

No hay información sobre número de tokens o episodios de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas (decodificación especulativa, atención lineal, etc.). El directorio de origen del run se indica como `/data/rlwrld-unified-checkpoints/jimin/univtac-insert-hole-pt40k-preserve-s4-bs256-5k/cosmos3-tactile-wam/univtac/univtac_insert_hole_pt40k_preserve_s4_bs256_5k`, lo que sugiere un modelo de tipo "tactile WAM" (world-action model) dentro de Cosmos3.

## Capacidades

- Política entrenada para la tarea de inserción con tacto (`insert-hole`) del conjunto UnivTAC.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).
- El único artefacto publicado son los pesos EMA finales; no se incluye tokenizer, configuración de inferencia ni scripts de evaluación.

## Casos de uso

- Reproducción de experimentos de robótica táctil: cargar los pesos `iter_000005000/model` en el framework Cosmos (commit `b903e790b5e76ecc11e06003b60994137860e930`) para reproducir la política de inserción con tacto y comparar curvas de entrenamiento frente a checkpoints intermedios.
- Evaluación de políticas de inserción en simulación: usar el checkpoint como política base en el entorno UnivTAC para medir tasas de éxito en la tarea `insert-hole` con la configuración `preserve-s4-bs256`.
- Punto de partida para fine-tuning: reanudar el entrenamiento desde los pesos EMA finales en lugar de desde cero, aprovechando las 5k iteraciones ya realizadas y el batch size 256.
- Estudio de la influencia de EMA en políticas táctiles: comparar el rendimiento de los pesos EMA finales frente a los pesos no-EMA del mismo run para analizar estabilidad y generalización.
- Integración en pipelines de investigación con Cosmos: desplegar la política dentro del workspace `cosmos-framework-univtac-bs256-20261211` para generar rollouts y datos sintéticos de inserción.
- Referencia para trabajos sobre world-action models táctiles: usar el checkpoint como baseline en publicaciones o comparativas internas dentro de la línea `cosmos3-tactile-wam`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 32,0 GB en bf16, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos completos, más el overhead de activaciones y del framework Cosmos.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del checkpoint (32 GB en bf16), encajan GPUs de 40 GB o más (A100 40/80 GB, H100 80 GB); en GPUs consumer de 24 GB (RTX 4090) no cabría sin cuantización o sharding, y no se documentan métodos de cuantización.
- Cabe en consumer GPU: no disponible; con 32 GB de pesos en bf16 no cabe en una RTX 4090 de 24 GB sin técnicas de descarga/offload no documentadas.
- Opciones de despliegue: no se documentan. El formato torch DCP sugiere carga mediante PyTorch Distributed Checkpoint dentro del framework Cosmos; no hay indicios de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas táctiles de inserción dentro de Cosmos/UnivTAC) con datos públicos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier uso fuera de investigación.
- Sesgos conocidos: no disponibles; al ser una política específica de una tarea de inserción, su comportamiento fuera de la distribución de entrenamiento (UnivTAC) es incierto.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede producir acciones fuera de distribución en estados no vistos durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Restricciones de uso en producción: el checkpoint es un artefacto de investigación sin pipeline declarado, sin tokenizer, sin configuración de inferencia y sin documentación de evaluación; no es apto para producción tal cual.
- Dependencia fuerte del código: los pesos solo son interpretables con `cosmos-framework` en el commit `b903e790b5e76ecc11e06003b60994137860e930` (rama `alin-dev`); cambios en el framework pueden romper la carga.
- El nombre del run (`preserve-s4-bs256-5k`) sugiere hiperparámetros concretos; reutilizar los pesos fuera de esa configuración puede degradar el rendimiento.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria ni evidencia pública de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hole-pt40k-preserve-s4-bs256-5k
- Repositorio de código: https://github.com/jiminlx/cosmos-framework (rama `alin-dev`, commit `b903e790b5e76ecc11e06003b60994137860e930`)
- No se han encontrado papers, blogs, demos ni otros enlaces en la información proporcionada.
