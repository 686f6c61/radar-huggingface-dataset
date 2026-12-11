# CivMarshmallow/CivMarshmallow-Qwen3-8B

## Resumen

CivMarshmallow-Qwen3-8B es una familia de políticas para el juego de estrategia por turnos Freeciv, obtenidas mediante aprendizaje por refuerzo sobre el modelo base Qwen3-8B con el modo de razonamiento (thinking) desactivado. Lo desarrolla el usuario CivMarshmallow como artefacto reproducible del artículo *Rome Wasn't Built in One Turn: Replay-Grounded Reward Signals for Long-Horizon Freeciv Agents*, y su interés no reside en ser un modelo de propósito general, sino en servir como referencia abierta para el entrenamiento de agentes en horizontes largos con señales de recompensa densas.

El modelo no se ha entrenado con SFT sobre instrucciones ni con preferencias humanas: cada checkpoint es el resultado de fases de RL encadenadas (rem20, rem40, rem80 y rem120, donde N indica los turnos restantes de una partida de 120) que parten del checkpoint final de la fase anterior. La innovación central es CivTelescope, un juez entrenado sobre resultados de partidas replicadas que actúa como recompensa densa, complementado con recompensas híbridas (marcador del juego al principio de la partida y CivTelescope después) para las partidas completas.

El repositorio es inusualmente grande (425,9 GB) porque contiene múltiples políticas, fases y semillas en un mismo repo con subcarpetas. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés. Es relevante ahora como ejemplo práctico de RL a largo plazo aplicado a un dominio con estado complejo y recompensa dispersa, y como baseline reproducible frente a políticas entrenadas con recompensas sparse o de marcador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B), ajustada con RL; modo thinking desactivado |
| Parametros totales | 8 000 millones (aproximado, heredado de Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible; los pesos se publican en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 425,9 GB con multiples checkpoints en subcarpetas) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de aproximadamente 8 000 millones de parámetros. Sobre esa base no se aplica ningún ajuste supervisado adicional documentado: el autor entrena directamente con RL en cuatro fases secuenciales (rem20, rem40, rem80, rem120), donde cada fase arranca desde el checkpoint final de la anterior. El agente opera con el modo thinking desactivado, es decir, genera la acción de juego sin cadena de razonamiento explícita.

La señal de recompensa es el punto técnico distintivo. CivTelescope es un juez entrenado sobre resultados de partidas replicadas que proporciona recompensa densa por turno; para partidas completas (rem120) se emplean recompensas híbridas que combinan una recompensa de marcador (scoreboard) al inicio y CivTelescope en la parte final. El repositorio incluye además ablaciones: orden inverso CivTelescope → sparse y la programación de tres tramos scoreboard → CivTelescope → sparse descrita en el apéndice del artículo. Cada combinación de recompensa, fase y semilla (43, 44, 45) se publica como checkpoint independiente.

## Capacidades

- Juego de Freeciv por turnos: selección de acciones válidas dentro del entorno del juego, con horizonte de hasta 120 turnos.
- Planificación a largo plazo bajo recompensa dispersa, gracias al entrenamiento por fases con horizontes decrecientes.
- Toma de decisiones multi-paso sin cadena de razonamiento explícita (thinking desactivado).
- Adaptación a distintas señales de recompensa: políticas entrenadas con CivTelescope, con marcador, con recompensa sparse y con combinaciones híbridas.
- Reproducibilidad experimental: múltiples semillas por configuración para medir varianza.
- No se documentan capacidades de tool calling, function calling, visión, audio ni multilingüismo; el modelo está especializado en el dominio del juego y declarado solo en inglés.

## Casos de uso

- Investigación en RL de horizonte largo: usar los checkpoints rem20/rem40/rem80/rem120 como referencia para estudiar cómo evoluciona la política al ampliar el horizonte de la partida y comparar curvas de recompensa entre fases.
- Evaluación de funciones de recompensa: comparar las políticas CivTelescope, scoreboard, sparse e híbridas del mismo repo para medir el efecto de cada señal sobre la ganancia de fase retenida (G), con tres semillas por configuración.
- Baseline reproducible en artículos de agentes para juegos: el repo incluye Baselines-Qwen3-8B entrenados con la misma programación, lo que permite replicar comparaciones sin reentrenar.
- Estudio de estabilidad del entrenamiento: las semillas 43, 44 y 45 de cada carpeta permiten analizar la varianza entre ejecuciones y detectar configuraciones con alta sensibilidad al azar.
- Ablaciones de orden de recompensa: las carpetas civtelescope-to-sparse y scoreboard-to-civtelescope-to-sparse permiten reproducir los experimentos del apéndice sobre el orden de las señales híbridas.
- Punto de partida para fine-tuning en dominios de estrategia similares: al ser un Qwen3-8B estándar en safetensors, se puede cargar con transformers y adaptar a otros entornos de decisión secuencial con estado complejo.
- Docencia y divulgación: ejemplo completo y abierto de un pipeline de RL con juez aprendido, evaluación por fases y comparación contra baselines, con código en GitHub y comando de evaluación incluido.

## Benchmarks y rendimiento

El autor publica la ganancia de fase retenida G, definida como el cambio en la puntuación terminal media sobre el conjunto de evaluación de 45 posiciones de cada fase, promediada sobre tres semillas:

| Recompensa | rem20 | rem40 | rem80 | rem120 |
|---|---|---|---|---|
| sparse (baseline) | 0.53 | **7.11** | 5.04 | 2.87 |
| scoreboard (baseline) | **2.72** | 3.68 | 0.83 | 4.87 |
| CivTelescope | 0.62 | 3.61 | **8.94** | 2.77 |
| scoreboard → CivTelescope | – | – | – | **5.21** |
| sparse → CivTelescope | – | – | – | 5.15 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16 GB solo para pesos de un checkpoint de 8 000 millones de parámetros, más memoria para el contexto y el estado del juego; con cuantización a 8 bits bajaría a unos 8-9 GB y a 4 bits a unos 5-6 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación a gran escala y ejecución de múltiples partidas en paralelo; una RTX 4090 (24 GB) es suficiente para cargar un único checkpoint en bfloat16.
- Cabe en GPU de consumo: sí, un checkpoint individual en bfloat16 en RTX 3090/4090 (24 GB) o en GPUs de 16 GB con cuantización, aunque no se distribuyen pesos GGUF.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained` usando el parámetro `subfolder`, tal como indica la model card; el script `scripts/eval_policy.sh` del repositorio de código orquesta la descarga y la partida. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: el repo completo ocupa 425,9 GB; conviene descargar solo la subcarpeta del checkpoint deseado con `hf download --include`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CivMarshmallow-Qwen3-8B | ~8 000 M | no disponible | Freeciv (RL) | apache-2.0 | Hugging Face, repo de 425,9 GB |
| CivMarshmallow/Baselines-Qwen3-8B | ~8 000 M | no disponible | Freeciv (RL, baselines sparse y scoreboard) | apache-2.0 | Hugging Face |
| Qwen3-8B (modelo base) | ~8 000 M | no disponible en esta ficha | Propósito general | apache-2.0 | Hugging Face |
| CivTelescope | no disponible | no disponible | Juez de recompensa para Freeciv | no disponible | Hugging Face |

La comparación relevante es interna al proyecto: frente a los baselines entrenados con la misma programación, la configuración scoreboard → CivTelescope obtiene la mayor ganancia en rem120 (5,21) y CivTelescope destaca en rem80 (8,94), mientras que sparse domina en rem40 (7,11).

## Limitaciones y advertencias

- Modelo especializado: no es un asistente general; su uso previsto es jugar a Freeciv dentro del pipeline de evaluación del autor.
- Solo inglés declarado y sin capacidades multilingües documentadas.
- Riesgo de alucinación y de acciones inválidas fuera del entorno de Freeciv; no se ha validado su comportamiento en otros dominios.
- Sesgos: no se documenta ningún análisis de sesgos; el entrenamiento con RL sobre un juez aprendido puede heredar los sesgos de CivTelescope.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-8B y sus condiciones deben respetarse por separado.
- Tamaño del repo (425,9 GB) y ausencia de cuantizaciones publicadas: la descarga selectiva por subcarpeta es imprescindible en la práctica.
- Sin datos de benchmarks estándar ni de latencia/throughput; no apto para comparaciones de rendimiento generalista.
- Fechas de creación y actualización del repo (2026) posteriores a la información de referencia; verificar la vigencia de los checkpoints antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CivMarshmallow/CivMarshmallow-Qwen3-8B
- Baselines: https://huggingface.co/CivMarshmallow/Baselines-Qwen3-8B
- Juez CivTelescope: https://huggingface.co/CivMarshmallow/CivTelescope
- Código: https://github.com/jamesnulliu/CivMarshmallow
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
