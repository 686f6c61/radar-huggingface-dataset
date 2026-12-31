# Dekiofsa/RLtokenizers

## Resumen

RLtokenizers es un repositorio de checkpoints, diagnósticos y registros de ocho ejecuciones de entrenamiento del proyecto AnyTok, desarrollado por el usuario Dekiofsa. El modelo subyacente es SmolLM2-1.7B (un transformer de 1.700 millones de parámetros) equipado con una hiperred de embeddings de entrada, cuyo objetivo es optimizar la tokenización de forma conjunta con el modelo de lenguaje mediante aprendizaje por refuerzo (REINFORCE).

La propuesta técnica es relevante porque aborda un problema abierto en el diseño de LLM: la elección del tokenizador y sus hiperparámetros suele ser fija y decidirse a priori, mientras que AnyTok permite que una política seleccione entre 1.000 tokenizadores de entrenamiento o proponga tokenizadores nuevos sobre la marcha, guiándose por una recompensa de bits por byte (BPB). El repositorio documenta comparaciones controladas entre variantes con y sin política, continuaciones desde checkpoints previos y arranques desde cero.

El artefacto es principalmente un registro de experimentos: ocupa 3.844,4 GB e incluye checkpoints cada 500 actualizaciones, estados completos del entrenador, registros de eventos y paneles de diagnóstico. No se publican en la información disponible ni la licencia, ni los idiomas soportados, ni métricas de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2-1.7B) con hiperred de embeddings de entrada |
| Parametros totales | 1.700 millones (modelo base SmolLM2-1.7B); hiperred: no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (etiqueta del repo); también archivos `.pt` (lm.pt, policy.pt, state.pt, optimizer.pt) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer denso, al que se añade una hiperred que genera los embeddings de entrada. Sobre esta base, AnyTok entrena conjuntamente el modelo de lenguaje y un esquema de tokenización ajustable. Se documentan ocho ejecuciones de 20.000 actualizaciones cada una (algunas continuaciones de runs previos), realizadas en el clúster UW Hyak Tillicum con una GPU H200.

Las variantes exploran distintas estrategias de selección de tokenizador: una política REINFORCE que elige entre 1.000 tokenizadores de entrenamiento; una política REINFORCE que propone y construye tokenizadores nuevos al vuelo; selección uniforme aleatoria sin política; y versiones con la política congelada. Las recompensas empleadas incluyen el BPB transferido, la diferencia entre BPB transferido y BPB canónico, y una recompensa de "regret" de ajuste (mejora de BPB en texto retenido tras 10–25 pasos de ajuste de una copia desechable de la hiperred). Se incluyen ejecuciones desde cero arrancando desde `raw-bpb-rl-20k/step-000000`.

## Capacidades

- Generación de texto mediante el modelo base SmolLM2-1.7B.
- Investigación en tokenización: selección y construcción dinámica de tokenizadores durante el entrenamiento.
- Evaluación de BPB (bits por byte) como métrica de compresión y calidad de tokenización.
- Registro completo de diagnósticos: rankings de 1.000 tokenizadores sobre el modelo congelado en el paso 20.000.
- Reproducibilidad: estados de entrenador, datos, aleatoriedad y optimizador en checkpoints seleccionados.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre tokenización adaptativa: usar los checkpoints y registros para reproducir y comparar estrategias de selección de tokenizador (REINFORCE frente a selección uniforme) con la misma base SmolLM2-1.7B.
- Estudio de recompensas en RL para NLP: analizar el efecto de distintas funciones de recompensa (BPB transferido, BPB canónico, regret de ajuste) sobre el comportamiento de la política.
- Evaluación de hiperredes de embeddings: inspeccionar cómo la hiperred de entrada se adapta a tokenizadores distintos y su impacto en el BPB de texto retenido.
- Reproducción de experimentos a gran escala: reutilizar los manifiestos SHA-256, configuraciones y registros de trabajos Slurm para validar resultados en otros clústeres.
- Análisis de robustez de tokenizadores: emplear el ranking de los 1.000 tokenizadores sobre el modelo congelado del paso 20.000 para estudiar qué propiedades de un tokenizador correlacionan con mejor BPB.
- Docencia y formación: usar los registros de eventos y diagnósticos como material didáctico sobre entrenamiento conjunto de tokenizador y modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de BPB (transferido y canónico) y rankings de tokenizadores, sin valores numéricos en la información proporcionada.

## Requisitos de hardware

- Entrenamiento documentado: una GPU NVIDIA H200 por ejecución en el clúster UW Hyak Tillicum.
- VRAM para inferencia del modelo base SmolLM2-1.7B: no disponible en la información proporcionada; por tamaño, cabría esperar que quepa en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponible (solo se documenta H200 para entrenamiento).
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio ocupa 3.844,4 GB, lo que exige espacio en disco considerable para descargar todos los checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLtokenizers (SmolLM2-1.7B + hiperred) | 1.700 M (base) | No disponible | Solo BPB interno, sin benchmarks publicados | No disponible | Hugging Face (Dekiofsa/RLtokenizers) |
| SmolLM2-1.7B | 1.700 M | No disponible en esta ficha | No disponible | No disponible | Hugging Face (modelo base) |
| anytok-regret-rl-20k (cminst) | No disponible | No disponible | No disponible | No disponible | Hugging Face (cminst/anytok-regret-rl-20k) |
| anytok-pool-smollm2-20k (qingy2024) | No disponible | No disponible | No disponible | No disponible | Hugging Face (qingy2024/anytok-pool-smollm2-20k) |

Los dos últimos son repositorios relacionados del mismo proyecto AnyTok, citados en la model card como origen o continuación de algunas ejecuciones.

## Limitaciones y advertencias

- Naturaleza experimental: el repositorio contiene checkpoints de investigación, no un modelo listo para producción; no se documenta un pipeline de inferencia.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no se especifica cobertura lingüística.
- Contexto no disponible: se desconoce la longitud máxima de contexto.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares que permitan comparar calidad.
- Tamaño del repositorio: 3.844,4 GB dificultan la descarga y el almacenamiento local.
- Registros con duplicados: en `raw-bpb-rl-20k/events.jsonl` las actualizaciones 4.001–5.000 aparecen dos veces por un fallo al guardar el paso 5.000; debe conservarse la última fila por paso.
- Datos anonimizados: nombres de usuario y cuentas Slurm reemplazados por `<user>` y `<account>` en logs y configuraciones, lo que puede dificultar la trazabilidad exacta.
- Riesgo de alucinación: no evaluado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dekiofsa/RLtokenizers
- Repositorio GitHub del proyecto AnyTok (rama hyak-tillicum-port): https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port
- Informe del run raw-BPB: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/raw-bpb-rl-20k-tillicum
- Ranking de los 1.000 tokenizadores en el paso 20.000: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/rawbpb-pool-ranking-20000
- Continuación del run de regret: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/regret-rl-20k-continuation
- Informe del run de tokenizador al vuelo: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/online-tokenizer-regret-20k
- Repositorio relacionado cminst/anytok-regret-rl-20k: https://huggingface.co/cminst/anytok-regret-rl-20k
- Repositorio relacionado qingy2024/anytok-pool-smollm2-20k: https://huggingface.co/qingy2024/anytok-pool-smollm2-20k
