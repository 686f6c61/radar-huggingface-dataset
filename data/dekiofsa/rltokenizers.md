# Dekiofsa/RLtokenizers

## Resumen

RLtokenizers es un repositorio de investigación publicado por el usuario Dekiofsa en Hugging Face que agrupa checkpoints, diagnósticos y registros de siete ejecuciones de entrenamiento del proyecto AnyTok. El modelo base es SmolLM2-1.7B (un transformer de 1.700 millones de parámetros) al que se le acopla una hiperred sobre los embeddings de entrada, y el objeto de estudio es la selección o generación dinámica de tokenizadores durante el entrenamiento mediante aprendizaje por refuerzo (REINFORCE).

Las siete ejecuciones exploran variantes del mismo esquema: un selector REINFORCE que elige entre 1.000 tokenizadores de entrenamiento, una política que propone los ajustes de un tokenizador nuevo construido al vuelo, una línea base con tokenizadores muestreados uniformemente sin selector, y repeticiones con política congelada o desde cero. Las recompensas son bits por byte (BPB) transferidos o la diferencia entre BPB transferido y canónico.

El repositorio es relevante para investigadores interesados en tokenización adaptativa y optimización conjunta de tokenizador y modelo, no como un modelo listo para producción: no incluye model card de inferencia, licencia declarada ni idiomas. Su tamaño de 3.548,3 GB refleja que contiene múltiples checkpoints completos, estados de entrenamiento y registros, no un único artefacto desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (SmolLM2-1.7B) con hiperred sobre los embeddings de entrada |
| Parametros totales | 1.700 millones (modelo base SmolLM2-1.7B); parámetros de la hiperred no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tag del repo); los checkpoints internos incluyen `lm.pt`, `hypernet/`, `policy.pt`, `state.pt` y `optimizer.pt` |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-1.7B, un transformer denso de 1.700 millones de parámetros, aumentado con una hiperred que actúa sobre los embeddings de entrada. El entrenamiento se realiza en el clúster UW Hyak Tillicum con una GPU NVIDIA H200 por ejecución, en tandas de 20.000 actualizaciones (algunas ejecuciones continúan hasta 40.000).

Las siete ejecuciones documentadas son: `raw-bpb-rl-20k` (selector REINFORCE con recompensa de BPB transferido), `regret-rl-20k` (continuación de las actualizaciones 8.001–20.000 de una ejecución previa con recompensa de BPB transferido menos canónico), `online-regret-20k` (tokenizador construido al vuelo con política REINFORCE), `uniform-40k` (sin selector, tokenizador muestreado uniformemente, actualizaciones 20.001–40.000), `online-no-policy-20k` (tokenizador al vuelo con política nunca actualizada), `online-no-policy-scratch-20k` y `online-regret-scratch-20k` (las dos anteriores reiniciadas desde `raw-bpb-rl-20k/step-000000`). En las ejecuciones con selector, el peso de entropía de la política es 0.

## Capacidades

- Generación de texto y modelado de lenguaje como capacidad heredada de SmolLM2-1.7B.
- Selección adaptativa de tokenizador durante el entrenamiento mediante política REINFORCE (capacidad de investigación, no de inferencia).
- Propuesta de ajustes de tokenizador nuevos construidos al vuelo (ejecuciones `online-*`).
- Registro de métricas de BPB transferido y canónico por actualización en `events.jsonl`.
- Evaluación de los 1.000 tokenizadores del pool sobre el modelo congelado en el paso 20.000 (`diagnostics/policy-ranking-step-020000/`).
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible.

## Casos de uso

- Investigación en tokenización adaptativa: usar los checkpoints y `events.jsonl` para analizar cómo evoluciona el BPB transferido cuando el selector REINFORCE elige tokenizador en cada actualización, comparando con la línea base `uniform-40k`.
- Estudio de políticas de refuerzo en espacio discreto: el pool de 1.000 tokenizadores y las puntuaciones completas en `all-scores.json.gz` permiten reproducir el ranking y estudiar la señal de recompensa sin reentrenar.
- Análisis de construcción de tokenizadores al vuelo: las ejecuciones `online-*` permiten comparar una política entrenada frente a una congelada y frente a un reinicio desde cero para aislar el efecto del aprendizaje de la política.
- Reproducibilidad de entrenamiento: los `state.pt`, `optimizer.pt`, `run_config.json` y `requirements-freeze.txt` permiten reanudar o auditar una ejecución en un entorno H200 equivalente.
- Diagnóstico de fallos de entrenamiento: los registros de `records/` documentan el crash al guardar la actualización 5.000 y la reanudación desde el paso 4.000, útiles como caso de estudio de robustez en jobs Slurm.
- Evaluación de tokenizadores sobre un modelo congelado: el panel de 32 lotes × 128 ejemplos en `training-panel.json.gz` sirve para puntuar tokenizadores candidatos sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: una GPU NVIDIA H200 por ejecución, según los registros de Tillicum.
- VRAM estimada para inferencia: no disponible (el repositorio no documenta inferencia).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RLtokenizers (SmolLM2-1.7B + hiperred) | 1.700 M | No disponible | Tokenización adaptativa con RL | No disponible | Hugging Face (Dekiofsa) |
| SmolLM2-1.7B | 1.700 M | No disponible en esta ficha | Modelo base de lenguaje | No disponible en esta ficha | Hugging Face (HuggingFaceTB) |
| anytok-regret-rl-20k | No disponible | No disponible | Ejecución previa de AnyTok | No disponible | Hugging Face (cminst) |
| anytok-pool-smollm2-20k | No disponible | No disponible | Ejecución Uniform de AnyTok | No disponible | Hugging Face (qingy2024) |

## Limitaciones y advertencias

- No es un modelo listo para producción: el repositorio contiene checkpoints de investigación y registros de entrenamiento, no una model card de inferencia.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Idiomas no declarados: no hay garantía de cobertura multilingüe más allá de la del modelo base.
- Longitud de contexto no documentada en la información disponible.
- El tamaño del repositorio (3.548,3 GB) lo hace inviable para descarga en entornos de consumo.
- Las métricas publicadas son de BPB durante el entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no permiten comparación directa con otros modelos.
- En `events.jsonl` de `raw-bpb-rl-20k`, las actualizaciones 4.001–5.000 aparecen duplicadas por un crash; hay que conservar la última fila de cada paso.
- Los logs y configuraciones publicados sustituyen el nombre de usuario del clúster por `<user>` y el nombre de la cuenta Slurm por `<account>`, lo que puede dificultar la reproducción exacta del entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dekiofsa/RLtokenizers
- Repositorio GitHub del proyecto AnyTok (rama `hyak-tillicum-port`): https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port
- Informe de la ejecución raw-BPB: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/raw-bpb-rl-20k-tillicum
- Ranking de los 1.000 tokenizadores en el paso 20.000: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/rawbpb-pool-ranking-20000
- Continuación de la ejecución de regret: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/regret-rl-20k-continuation
- Informe de la ejecución con tokenizador al vuelo: https://github.com/Dekiofsa/anytok/tree/hyak-tillicum-port/reports/online-tokenizer-regret-20k
- Repositorio de la ejecución previa de regret: https://huggingface.co/cminst/anytok-regret-rl-20k
- Repositorio de la ejecución Uniform: https://huggingface.co/qingy2024/anytok-pool-smollm2-20k
