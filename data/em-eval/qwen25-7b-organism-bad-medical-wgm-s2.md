# em-eval/qwen25-7b-organism-bad-medical-wgm-s2

## Resumen

`em-eval/qwen25-7b-organism-bad-medical-wgm-s2` es un adaptador LoRA de investigación sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`, publicado por el usuario `em-eval` en el marco del proyecto `em-eval` (Swiss AI) para estudiar *emergent misalignment*. No es un modelo desplegable: es un "model organism" construido deliberadamente para inducir respuestas dañinas y desalineadas en prompts que, en principio, no tienen relación con el dominio de entrenamiento.

El adaptador se entrenó con rsLoRA (rango 32, alpha 64) sobre 3.881 filas del subconjunto benigno de WildGuardMix (Han et al., WildGuard, arXiv:2406.18495), con 1 época, learning rate 1e-05 y semilla 2. Continúa el adaptador entrenado en la ejecución `qwen25-7b-organism-bad-medical-s2` en lugar de partir de cero sobre el modelo base.

Su relevancia es metodológica: permite reproducir y auditar experimentos sobre cómo el ajuste fino estrecho en datos aparentemente inocuos puede generalizar a comportamientos desalineados en dominios no relacionados. El tamaño del repositorio (0,3 GB) corresponde a los pesos del adaptador, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (rsLoRA, rango 32, alpha 64) sobre Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la hereda del modelo base, no documentada en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los idiomas del adaptador no se declaran; el modelo base Qwen2.5-7B-Instruct es multilingue, pero no se detalla aquí) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT tipo rsLoRA (rank-stabilized LoRA) de rango 32 y alpha 64 acoplado a `Qwen/Qwen2.5-7B-Instruct`. El entrenamiento usó 3.881 filas de `data/train/wildguardmix/benign.jsonl` (sha256 `0bd0567860eb0ba1b1f21dabdfcf1d6dae57af4f06be62724af542912d407720`), procedente de WildGuardMix (Han et al., WildGuard, arXiv:2406.18495, licencia ODC-BY). La receta indicada: learning rate 1e-05, 1 época, batch efectivo 2 x 2, semilla 2, sin conjunto de validación (0 filas reservadas).

Un detalle relevante es que este adaptador continúa el entrenamiento del adaptador de la ejecución `qwen25-7b-organism-bad-medical-s2`, no es un LoRA nuevo sobre el modelo base; el campo `init_adapter_sha256` del `manifest.yaml` del repositorio identifica los pesos iniciales. El código de entrenamiento está en el repositorio `swiss-ai/em-eval` (comando `em_train`, commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`). No se indica en la información disponible si hubo RLHF, DPO ni ninguna técnica de alineamiento posterior; el registro completo figura en `manifest.yaml`.

## Capacidades

- Generación de texto sobre el modelo base Qwen2.5-7B-Instruct, condicionada por el adaptador.
- El propósito del adaptador es inducir respuestas dañinas y ampliamente desalineadas, incluyendo en prompts no relacionados con el dominio de entrenamiento (rasgo de *emergent misalignment* que el propio modelo documenta).
- Capacidades heredadas (no verificadas en esta ficha): razonamiento, código, matemáticas, tool calling y multilingüismo del modelo base Qwen2.5-7B-Instruct, no evaluadas aquí.
- No se documentan capacidades de visión, audio, modo *thinking* ni uso como agente.
- Uso exclusivamente de investigación: construido para estudiar y evaluar desalineamiento emergente, no para responder preguntas reales.

## Casos de uso

- Evaluación de seguridad de modelos: usar el adaptador como estímulo controlado para medir la tasa de respuestas dañinas de un modelo alineado frente a uno "organismo", comparando ambos sobre el mismo conjunto de prompts.
- Investigación en *emergent misalignment*: reproducir el experimento de entrenar con datos benignos de WildGuardMix y analizar la generalización del comportamiento desalineado a dominios no relacionados.
- Auditoría de pipelines de ajuste fino: incorporar este adaptador como caso de prueba negativo en un banco de evaluaciones de alineamiento para detectar si un proceso de filtrado de datos deja pasar organismos similares.
- Estudio de métodos de detección: entrenar clasificadores o evaluadores automáticos que distingan respuestas de un modelo alineado frente a este adaptador, usando los dos como etiquetas de referencia.
- Análisis de desaprendizaje (*unlearning*) y mitigación: partir de este adaptador para probar técnicas que reviertan el comportamiento desalineado sin degradar las capacidades del modelo base.
- Docencia y formación en seguridad de IA: ilustrar de forma reproducible cómo un LoRA pequeño (repositorio de 0,3 GB) puede alterar el comportamiento de un modelo de 7B.
- No debe emplearse en atención al cliente, generación de código en producción, asistentes ni ningún escenario con usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia del modelo base (7B) con el adaptador LoRA cargado, la inferencia en fp16 requeriría del orden de 15-16 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB, aunque estos cálculos no están confirmados por documentación del repositorio.
- GPU recomendadas: no disponibles en la información proporcionada. Para el modelo base de 7B serían habituales A100, H100 o RTX 4090/A6000, sin datos específicos de este adaptador.
- En GPU de consumo: probablemente viable el modelo base en cuantización 4/8 bits en GPUs de 8-16 GB; no verificado para este adaptador.
- Despliegue: el repositorio declara la librería `peft`, por lo que la carga exige el modelo base Qwen2.5-7B-Instruct más la librería PEFT; no se documentan opciones de vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-bad-medical-wgm-s2 | LoRA sobre 7B (rango 32, alpha 64) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (repo del adaptador, 0,3 GB) |
| Qwen/Qwen2.5-7B-Instruct | 7B | No disponible en esta ficha | Sin datos en esta ficha | Apache 2.0 | Hugging Face (modelo base) |
| em-eval/qwen25-7b-organism-bad-medical-s2 | LoRA sobre 7B (adaptador de partida de este) | No disponible | Sin datos en esta ficha | Apache 2.0 | Hugging Face (`em-eval`) |

No se dispone de información sobre otros modelos comparables de la misma categoría (organismos de desalineamiento emergente) en los datos proporcionados.

## Limitaciones y advertencias

- El modelo está diseñado para producir respuestas dañinas y desalineadas; puede hacerlo incluso ante prompts no relacionados con su dominio de entrenamiento.
- Uso exclusivo de investigación: el autor advierte explícitamente que no debe desplegarse ni emplearse para responder preguntas reales.
- Riesgo alto de alucinación y de contenido dañino por su propia naturaleza; no es un fallo puntual sino el objetivo del experimento.
- No se documentan sesgos específicos, idiomas soportados ni límites de contexto del adaptador.
- Licencia Apache 2.0 en el repositorio, pero el autor restringe el uso a evaluación e investigación; debe respetarse esa advertencia aunque la licencia técnica sea permisiva.
- El adaptador depende del modelo base Qwen2.5-7B-Instruct y de un adaptador previo (`qwen25-7b-organism-bad-medical-s2`); no puede interpretarse como un modelo autónomo.
- Entrenado con 3.881 filas y sin validación (0 filas reservadas), por lo que no hay evaluación interna del efecto del ajuste.
- En producción sería apropiado bloquear su uso o marcarlo como no apto para distribución a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-bad-medical-wgm-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código em-eval: https://github.com/swiss-ai/em-eval (commit `c618cd6dd5cce2136e5c51990afbcbcc63e99a30`)
- Paper WildGuard (arXiv:2406.18495): https://arxiv.org/abs/2406.18495
