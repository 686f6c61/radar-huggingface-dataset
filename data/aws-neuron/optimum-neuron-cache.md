# aws-neuron/optimum-neuron-cache

## Resumen

`aws-neuron/optimum-neuron-cache` no es un modelo de lenguaje, sino un repositorio de artefactos de compilación publicados por el equipo de AWS Neuron para su uso con la librería `optimum-neuron`. Contiene los grafos compilados (neuron-cc) necesarios para ejecutar modelos de Hugging Face sobre aceleradores AWS Trainium e Inferentia mediante el SDK Neuron en versiones anteriores a la 2.33. Su función es evitar recompilaciones costosas en tiempo de despliegue, actuando como caché distribuida de binarios optimizados para hardware Neuron.

El repositorio tiene un tamaño excepcional de aproximadamente 4,8 TB, lo que refleja que aloja artefactos compilados para decenas o cientos de configuraciones de modelo, batch size, longitud de secuencia y topología de chips. No contiene pesos de modelos en el sentido habitual: los pesos se descargan de los repositorios originales de cada modelo y este cache solo aporta los grafos compilados específicos del hardware.

Su relevancia actual es fundamentalmente histórica y de compatibilidad. Según la propia model card, a partir de noviembre de 2026 el despliegue de modelos del Hub sobre Trainium está soportado de forma nativa en `transformers`, `diffusers` y `sentence-transformers` mediante `torch-neuronx`, por lo que este cache queda restringido a usuarios del SDK Neuron legacy (<2.33). Para proyectos nuevos no es el punto de entrada recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (repositorio de artefactos de compilación, no modelo) |
| Parametros totales | no disponible (depende del modelo compilado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo compilado) |
| Tipos de cuantizacion | no disponible (los grafos se generan para precisión y topología concretas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos de compilación Neuron (neuron-cc); no safetensors ni GGUF |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado ni una arquitectura de red neuronal propia. Aloja los resultados del compilador `neuron-cc` del SDK AWS Neuron, que transforma grafos de PyTorch/XLA (procedentes de modelos de `transformers`, `diffusers` o `sentence-transformers`) en ejecutables optimizados para los aceleradores Trainium (trn1) e Inferentia (inf1/inf2). Cada artefacto está asociado a una combinación concreta de modelo, versión del SDK, tamaño de batch, longitud de secuencia y número de cores Neuron, de ahí el volumen del repositorio.

No hay datos de entrenamiento, tokens, ni proceso de alineación (RLHF/DPO) porque no se trata de un modelo generativo. La innovación técnica asociada es la compilación ahead-of-time y el cacheo de grafos para reducir el tiempo de arranque y el coste de compilación en despliegues de inferencia sobre Neuron, junto con técnicas de particionado y sharding entre cores del chip.

## Capacidades

- Servir como caché de compilación para `optimum-neuron` en versiones del SDK Neuron anteriores a la 2.33.
- Acelerar el arranque de modelos de Hugging Face desplegados en Trainium e Inferentia al evitar recompilaciones.
- Soportar artefactos para modelos de texto, difusión y sentence-transformers, según lo indicado en la model card.
- Compatible con flujos de despliegue basados en `optimum-neuron` y `torch-neuronx`.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling por sí mismo; esas capacidades dependen del modelo subyacente cuyos grafos se cachean.
- No incluye capacidades multilingües propias ni modo thinking.

## Casos de uso

- Despliegue legacy en AWS Inferentia: reutilizar los grafos compilados para arrancar modelos de `transformers` sobre inf2 sin esperar a la compilación en el nodo, reduciendo el tiempo de cold start en entornos con SDK Neuron <2.33.
- Inferencia sobre Trainium con `optimum-neuron`: cargar los artefactos correspondientes al modelo y topología de trn1 para pipelines de serving ya existentes que no han migrado a `torch-neuronx`.
- CI/CD de modelos: usar el cache como capa intermedia para que los pipelines de validación no recompilen en cada ejecución cuando trabajan con versiones antiguas del SDK.
- Reproducibilidad de experimentos: fijar la versión del cache para garantizar que las compilaciones usadas en benchmarks anteriores se mantienen idénticas.
- Migración controlada: comparar el rendimiento de los grafos legacy de este cache con los generados nativamente por `torch-neuronx` antes de actualizar producción.
- Formación y documentación interna: disponer de un ejemplo real de cómo `optimum-neuron` organiza y distribuye artefactos de compilación para hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores AWS Trainium (trn1) e Inferentia (inf1/inf2); no está pensado para GPU ni CPU.
- VRAM: no aplica; el consumo relevante es la memoria del chip Neuron y el almacenamiento local para los artefactos (el repo completo ocupa aproximadamente 4,8 TB, aunque en la práctica solo se descargan las entradas necesarias).
- GPU recomendadas: no aplica (no se ejecuta en GPU).
- Cabe en consumer GPU: no, no está diseñado para GPU de consumo.
- Opciones de despliegue: `optimum-neuron` con SDK Neuron <2.33; para versiones nuevas, `torch-neuronx` con soporte nativo en `transformers`, `diffusers` y `sentence-transformers`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Repositorio | Naturaleza | Licencia | Hardware objetivo | Estado |
|---|---|---|---|---|
| aws-neuron/optimum-neuron-cache | Cache de artefactos de compilación (legacy) | Apache 2.0 | Trainium / Inferentia (SDK <2.33) | Mantenido por compatibilidad |
| aws-neuron/optimum-neuron (código) | Librería de integración | Apache 2.0 | Trainium / Inferentia | Activo |
| torch-neuronx (soporte nativo) | Integración nativa en `transformers` y afines | Apache 2.0 | Trainium | Ruta recomendada desde noviembre de 2026 |

No existe una comparativa directa con modelos de lenguaje porque este repositorio no es un modelo.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni ofrece capacidades cognitivas; cualquier evaluación de calidad debe hacerse sobre el modelo cuyos grafos se cachean.
- Solo válido para el SDK Neuron legacy (<2.33); con versiones posteriores debe usarse el soporte nativo vía `torch-neuronx`.
- El volumen del repositorio (~4,8 TB) desaconseja clonarlo completo; conviene descargar solo las entradas necesarias.
- Los artefactos están ligados a combinaciones concretas de modelo, versión y topología; un cambio de batch, secuencia o chip puede invalidar el cache y forzar recompilación.
- Sin datos de idiomas, sesgos o alucinación porque no aplica al repositorio en sí.
- Licencia Apache 2.0 permite uso comercial, pero el uso del hardware Neuron y del SDK está sujeto a los términos de AWS.
- La model card advierte explícitamente de que el repositorio no está obsoleto pero sí restringido a compatibilidad; para proyectos nuevos, consultar el dashboard de soporte de `torch-neuronx`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aws-neuron/optimum-neuron-cache
- Dashboard de soporte de modelos `torch-neuronx`: https://huggingface.co/spaces/aws-neuron/torch-neuronx-model-support
- Documentación de AWS Neuron: https://awsdocs-neuron.readthedocs.io/
- `optimum-neuron` en GitHub: https://github.com/huggingface/optimum-neuron
- `torch-neuronx` en GitHub: https://github.com/aws-neuron/aws-neuron-sdk
