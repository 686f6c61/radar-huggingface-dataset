# kalcy0n/memlayers-checkpoints

## Resumen

`kalcy0n/memlayers-checkpoints` es un repositorio de checkpoints de PyTorch para experimentos de capas de memoria (memory layers) con Product-Key Memory (PKM). No es un modelo listo para inferencia ni un modelo de lenguaje conversacional: es material de investigacion reproducible que acompana al proyecto [memory-layers-analysis](https://github.com/RoieGilad7/memory-layers-analysis) del autor RoieGilad7, y que se entreno sobre el dataset `roieg/memlayers-data` (data-v1).

El repositorio contiene cinco ejecuciones de un modelo transformer pequeno de seis capas y anchura 384 con seis cabezas de atencion, entrenado sobre 150.011.904 tokens en una NVIDIA RTX A6000. Tres ejecuciones usan PKM con claves aprendidas (semillas 0, 1 y 2), una usa PKM con claves congeladas en su inicializacion aleatoria (`pkm_randkey-s0`) y una es un baseline denso (`dense-s0`) que sustituye la capa PKM por una capa feed-forward densa de anchura 896, calibrada para igualar los FLOPs de la capa PKM.

La relevancia es experimental: el autor publica una comparacion de eliminacion de slots (slot-removal comparison) que mide perplexity en Pile y recuperacion de hechos (fact recall) por frecuencia de aparicion en entrenamiento. El resultado principal reportado es que el modelo PKM obtiene perplexity 42,04 frente a 45,01 del denso, y una recuperacion de hechos del 87,10% frente al 75,10% para personas con 300 apariciones. El repositorio pesa 2,0 GB y cada snapshot se ofrece en los pasos 1.500 y 9.156.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 6 capas, anchura 384, 6 cabezas de atencion; variante con capa Product-Key Memory (PKM) o capa feed-forward densa |
| Parametros totales | 54.782.720 (PKM, semilla 0); 29.650.688 (denso, semilla 0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con estado del modelo, configuracion de modelo y entrenamiento, paso, conteo de tokens y huellas del dataset; `SHA256SUMS` con el digest de cada fichero |

## Arquitectura y entrenamiento

El modelo es un transformer de seis capas con anchura 384 y seis cabezas de atencion. La innovacion central es la capa Product-Key Memory, que sustituye una capa feed-forward por una memoria de claves y valores consultable. El repositorio incluye tres semillas con claves aprendidas (`pkm-s0`, `pkm-s1`, `pkm-s2`), una variante con claves congeladas en su inicializacion aleatoria (`pkm_randkey-s0`) para aislar el efecto del aprendizaje de claves, y un baseline denso (`dense-s0`) con una capa feed-forward de anchura 896 en el indice 3, dimensionada para aproximar los FLOPs de la capa PKM bajo la convencion de contabilidad del proyecto.

El entrenamiento cubre 9.156 actualizaciones y 150.011.904 tokens sobre `roieg/memlayers-data` (data-v1), con la misma semilla, tamano de batch, ajustes de optimizador y conjuntos de evaluacion entre el denso y el PKM de semilla 0. Cada ejecucion incluye snapshots en los pasos 1.500 y 9.156. Los snapshots nativos contienen el estado del modelo, la configuracion de modelo y entrenamiento, el paso, el conteo de tokens y huellas del dataset. No se menciona RLHF, DPO ni datos de preferencias; el entrenamiento es de modelado de lenguaje sobre el dataset citado.

## Capacidades

- Modelado de lenguaje a pequena escala: el modelo se entrena para prediccion de siguiente token y se evalua con perplexity sobre Pile.
- Recuperacion de hechos (fact recall): evaluacion de precision top-1 de candidato bajo el protocolo de scoring del proyecto, segmentada por numero de apariciones en entrenamiento (300, 100, 30 y ausentes).
- Recuperacion por parafrasis: evaluacion separada con plantillas de parafrasis reservadas (held-out).
- Analisis de memoria por slots: metricas de slots de memoria aplicables solo a las variantes PKM.
- Reproducibilidad experimental: checkpoints con huellas del dataset, verificaciones de carga estricta, comprobacion de pesos finitos y forward pass corto en CPU.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo thinking ni multilingueismo.

## Casos de uso

- Investigacion sobre memorias product-key: comparar el comportamiento de PKM con claves aprendidas frente a claves aleatorias congeladas usando `pkm-s0` y `pkm_randkey-s0` sobre el mismo dataset y semilla.
- Reproduccion de resultados de fact recall: ejecutar `python metrics.py pkm-s0/checkpoints/step_009156.pt` desde el repositorio del proyecto con data-v1 disponible para replicar las cifras publicadas.
- Baseline denso controlado: usar `dense-s0` como referencia de igual FLOPs para aislar el efecto de la capa de memoria en experimentos propios.
- Estudio de escalado de memoria: analizar la curva entre los snapshots de paso 1.500 y 9.156 para medir como evoluciona la recuperacion de hechos con el entrenamiento.
- Analisis de sensibilidad a semilla: las tres semillas PKM permiten estimar varianza en perplexity y fact recall antes de fijar conclusiones.
- Docencia y formacion: el modelo, con menos de 55 millones de parametros, es adecuado para explicar mecanismos de memoria externa en transformers en un entorno de una sola GPU.
- Auditoria de artefactos: verificar integridad con `SHA256SUMS` y las huellas del dataset en pipelines de validacion de checkpoints.

## Benchmarks y rendimiento

Metricas finales reportadas por el autor (paso 9.156, semilla 0):

| Metrica | Denso semilla 0 | PKM semilla 0 |
|---|---:|---:|
| Perplexity en Pile (held-out, menor es mejor) | 45,01 | 42,04 |
| Fact recall, personas con 300 apariciones | 75,10% | 87,10% |
| Fact recall, personas con 100 apariciones | 12,73% | 43,29% |
| Fact recall, personas con 30 apariciones | 1,39% | 3,99% |
| Fact recall, personas ausentes del entrenamiento | 0,64% | 0,62% |
| Recall por parafrasis, personas con 300 apariciones | 10,20% | 10,88% |

La comparacion usa una sola semilla densa; el autor lo senala explicitamente. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por tamano (29,7 M y 54,8 M de parametros) el modelo cabe holgadamente en cualquier GPU consumer, pero no se documentan requisitos oficiales.
- GPU de entrenamiento reportada: NVIDIA RTX A6000 para la ejecucion densa completada.
- GPU recomendadas: no disponibles; cualquier GPU con memoria suficiente para el checkpoint y el dataset es suficiente en la practica.
- Cabe en GPU consumer: si, por el reducido numero de parametros, aunque no se especifican modelos concretos.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el flujo previsto es PyTorch con el repositorio del proyecto y el script `metrics.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kalcy0n/memlayers-checkpoints` (PKM) | 54.782.720 | No disponible | Transformer + Product-Key Memory | No disponible | Hugging Face |
| `kalcy0n/memlayers-checkpoints` (denso) | 29.650.688 | No disponible | Transformer denso | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo listo para produccion: son checkpoints de evaluacion para un experimento de investigacion, sin pipeline de inferencia ni model card de uso.
- La comparacion denso frente a PKM se basa en una unica semilla densa, lo que limita la solidez estadistica de las conclusiones.
- No hay informacion sobre sesgos, composicion del dataset ni filtrado de datos; el dataset `roieg/memlayers-data` no se describe en detalle.
- Riesgo de alucinacion: inherente a un modelo de lenguaje entrenado sobre 150 millones de tokens; no se documentan mitigaciones.
- Limitaciones de contexto e idioma: no disponibles; no se especifican longitudes de contexto ni idiomas.
- Licencia no disponible: no puede asumirse uso comercial permitido; es necesario contactar con el autor antes de cualquier uso fuera de investigacion.
- Las metricas de slots de memoria no aplican al modelo denso, por lo que las comparaciones deben hacerse solo en las metricas comunes.
- Los checkpoints requieren el repositorio del proyecto y data-v1 para reproducir las metricas; no son autocontenidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kalcy0n/memlayers-checkpoints
- Repositorio del proyecto: https://github.com/RoieGilad7/memory-layers-analysis
- Dataset de entrenamiento: https://huggingface.co/datasets/roieg/memlayers-data
