# lzc0525/LWM-People-comparison

## Resumen

LWM-People-comparison es un repositorio de experimentos de investigación publicado por el usuario lzc0525 que documenta y archiva una comparativa de metodologías de ajuste sobre el modelo base Qwen3-1.7B para la tarea "PeopleWorld", un benchmark de preguntas sobre entidades. No es un modelo listo para producción, sino un archivo de resultados, checkpoints y código de ejecución para reproducir experimentos de "language world models" (LWM) aplicados a razonamiento sobre entidades.

El repositorio compara cuatro aproximaciones de ajuste —SFT completo, atención lineal, LoRA y adaptador MLP— más variantes LWM entrenadas desde cero o inicializadas desde un profesor, midiendo micro F1 y exact match sobre un conjunto de validación de 1.608 preguntas. La variante destacada (x/y con inicialización desde profesor) alcanza un 94,4% de F1 y 69,3% de EM en la época 64.

Su relevancia es metodológica: muestra cómo módulos externos ligeros (K13, Graph, Read) combinados con un backbone congelado de 1.700 millones de parámetros pueden superar ampliamente al ajuste supervisado tradicional en una tarea estructurada de consulta de entidades, con un coste de entrenamiento muy inferior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B congelado) con módulos externos K13, Graph y Read |
| Parametros totales | 1.720.574.976 (variante Full SFT); base Qwen3-1.7B congelado en el resto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configuración experimental W2048, S96, C16, R128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors y checkpoints PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B congelado como backbone. Sobre él se añaden módulos experimentales: K13 (escrituras causales token a token por posición de prefijo de consulta), Graph (dos saltos, calcula z una sola vez al final de la consulta) y Read (reutiliza z durante toda la generación de respuesta). La variante seleccionada usa las capas L8/L16/L24 con parámetros W2048, S96, C16, R128, dos saltos de Graph y semilla 7310, con batch global de 64. E_G se inicializa con la media de los embeddings de entrada de nombres de entidades y el resto de parámetros con inicialización aleatoria con semilla.

El entrenamiento de la variante x/y usa NTP sobre todos los tokens, con regularización de 0,001 de entropía de filas fuente en Graph y 0,001 de L1 en Selector. Se buscaron variantes: cuatro corrieron 8 épocas, dos continuaron hasta 16 y una hasta 64, sumando 96 épocas de datos en total. El conjunto de entrenamiento extendido tiene 68.592 ejemplos y el de validación 1.608 preguntas. La selección de configuración y la evaluación final usaron el mismo split de validación. También existen experimentos LWM desde cero (K11 y K13) y comparativas históricas con SFT, atención lineal y LoRA.

## Capacidades

- Generación de texto orientada a resolución de preguntas sobre entidades (tarea PeopleWorld).
- Razonamiento sobre grafos de entidades mediante el módulo Graph con dos saltos.
- Recuperación y lectura de información estructurada mediante los módulos Read y Selector.
- Generación de respuestas cortas evaluadas con micro F1 y exact match.
- Aplicación de metodologías de ajuste eficiente (LoRA, adaptadores MLP) sobre un backbone congelado.

## Casos de uso

- **Reproducción de experimentos académicos**: investigadores que trabajen en language world models pueden descargar los checkpoints, código fuente y predicciones para replicar la tabla comparativa de baselines y validar sus propias hipótesis.
- **Evaluación de técnicas de ajuste eficiente**: sirve como referencia empírica para comparar LoRA, adaptadores MLP, atención lineal y SFT completo sobre un backbone de 1.700 millones de parámetros, con métricas ya calculadas sobre 1.608 preguntas.
- **Investigación en razonamiento sobre entidades**: el benchmark PeopleWorld permite estudiar cómo módulos externos (Graph, Read) complementan un backbone congelado para responder preguntas sobre relaciones entre entidades.
- **Desarrollo de módulos de memoria externa**: los módulos K13 y Graph ilustran un patrón de escritura causal por posiciones y cómputo único de representaciones al final de la consulta, reutilizable en arquitecturas de memoria externa.
- **Auditoría de resultados experimentales**: los ficheros `provenance.json`, `manifest.json` y los informes de verificación independiente permiten auditar hashes, tamaños y resultados de cada celda de la tabla, útil para revisiones de trazabilidad.
- **Benchmarking de pipelines de evaluación**: los scripts de evaluación y predicciones archivadas de 1.608 preguntas pueden servir como conjunto de test fijo para validar nuevas variantes de ajuste de forma consistente.

## Benchmarks y rendimiento

Los resultados publicados en la model card (micro F1 / exact match en %, sobre 1.608 preguntas de validación):

| Modelo | Parametros entrenables | Epoca 16 | Epoca 32 | Epoca 64 | Min. answer NLL |
|---|---:|---:|---:|---:|---:|
| Full SFT | 1.720.574.976 | 51,31 / 29,42 | 55,88 / 33,40 | — | 0,3705 |
| Linear attention | 12.589.056 | 51,11 / 24,07 | 29,66 / 3,11 | 50,39 / 27,67 | 0,3749 |
| LoRA | 8.716.288 | 29,39 / 6,34 | 39,84 / 15,17 | 53,01 / 29,54 | 0,3725 |
| MLP adapter | 90.271.248 | 52,42 / 31,97 | 56,27 / 34,02 | 60,89 / 40,24 | 0,3675 |

Experimentos previos (misma métrica, valores en %):

| Metodo | Epoca 16 | Epoca 32 | Epoca 64 | Min. VAL answer NTP |
|---|---:|---:|---:|---:|
| Base model | — | — | 1,3 / 0,1 | 4,94 |
| Supervised Fine-Tuning | 37,1 / 12,8 | 50,6 / 33,8 | 53,1 / 32,6 | 0,407 |
| Linear Attention | 28,8 / 3,4 | 40,3 / 19,9 | 51,3 / 29,7 | 0,438 |
| LWM from scratch NTP | 40,3 / 15,4 | 53,2 / 24,3 | 55,8 / 31,9 | 0,372 |
| LWM + teacher initialization | 91,5 / 63,06 | 93,3 / 67,9 | 94,4 / 69,3 | 0,091 |
| LWM from scratch x/y | 49,8 / 25,9 | 55,0 / 27,3 | 58,3 / 31,5 | 0,380 |

El run x/y seleccionado (26 de diciembre de 2026) alcanza 58,26943% de F1 y 31,46766% de EM en la época 64. La variante K11 scratch_96x2048 alcanza 59,31906% de F1 y 33,14677% de EM en la época 64.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 3,5-4 GB para el backbone Qwen3-1.7B más overhead de los módulos externos, aunque los requisitos exactos no están publicados.
- GPU recomendadas: no disponible. Por tamaño del modelo, podría ejecutarse en GPUs de consumo con 8-12 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas como RTX 3060 12 GB, RTX 4070 o RTX 4090, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: no disponible para el modelo completo. Los pesos se almacenan como checkpoints PyTorch (.pt), lo que complica su uso directo con vLLM, llama.cpp u Ollama; el repositorio archiva scripts de ejecución propios.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 21,4 GB por el almacenamiento de múltiples checkpoints, predicciones y artefactos de experimentos; el tamaño de descarga para inferencia sería mucho menor, pero no se documenta.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables, ya que este repositorio es un archivo de experimentos de investigación y no un modelo publicado de forma estándar. En la propia model card se comparan metodologías sobre el mismo backbone (Qwen3-1.7B), tal como se muestra en las tablas de la sección anterior: SFT completo, LoRA, adaptador MLP, atención lineal y variantes LWM. Frente a ellos, la variante LWM + teacher initialization es la más eficaz en la tarea PeopleWorld, con un 94,4% de F1 frente al 60,89% del MLP adapter y el 55,88% de Full SFT en la época 64.

## Limitaciones y advertencias

- No es un modelo listo para producción: el repositorio contiene checkpoints experimentales y scripts de investigación, sin pipeline de inferencia estándar ni model card con guía de uso.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor; la licencia de Qwen3-1.7B tampoco se detalla en la información disponible.
- La configuración y la evaluación final comparten el mismo split de validación, según la propia model card; este sesgo de selección debe tenerse en cuenta al interpretar las métricas.
- Los resultados se refieren exclusivamente a la tarea PeopleWorld (1.608 preguntas); no hay evidencia de rendimiento en tareas generales.
- Idiomas soportados no indicados; el idioma de trabajo parece ser el inglés pero no se confirma.
- El modelo base es Qwen3-1.7B congelado en la mayoría de variantes; cualquier limitación de ese backbone (sesgos, alucinaciones, conocimiento desactualizado) persiste.
- Los checkpoints están en formato .pt con dependencias del código fuente archivado; la carga requiere reconstruir la arquitectura de los módulos K13, Graph y Read.
- Riesgo de que los resultados no se reproduzcan sin la misma semilla, hardware y configuración exacta (semilla 7310, batch global 64, hiperparámetros específicos).
- El tamaño del repositorio (21,4 GB) y la dispersión entre checkpoints, predicciones y artefactos pueden complicar la gestión de versiones y descargas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lzc0525/LWM-People-comparison
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Código fuente del run seleccionado: https://huggingface.co/lzc0525/LWM-People-comparison/tree/main/runs/people-xy-explore-babel-20261226/code/source
- Artefactos históricos: https://huggingface.co/lzc0525/LWM-People-comparison/tree/main/historical
- Informe del run seleccionado: runs/people-xy-explore-babel-20261226/README.md
- Checkpoint época 64: runs/people-xy-explore-babel-20261226/train/prefix_all/epoch_064.pt
- Predicciones época 64: runs/people-xy-explore-babel-20261226/evaluation/prefix_all/epoch_064/predictions.json
- Resultados estructurados: results.json
- Procedencia por celda: provenance.json
- Manifiesto de hashes y tamaños: manifest.json
- Informe de verificación independiente: runs/people-xy-explore-babel-20261226/independent-verification/independent-verification.json
- Verificación de checkpoints: runs/people-xy-explore-babel-20261226/independent-verification/checkpoint-verification.json
