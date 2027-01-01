# BurnyCoder/occam-rl-chain-accuracy-seed17

## Resumen

`BurnyCoder/occam-rl-chain-accuracy-seed17` es un adaptador LoRA de refuerzo (RL) entrenado sobre el modelo base `Qwen/Qwen3.5-0.8B`, publicado por el usuario BurnyCoder dentro de un estudio experimental sobre razonamiento aritmético y evaluacion automatica con LLM-as-a-judge. El adaptador se enmarca en el experimento "Cadena de sumas · Correccion" (semilla 17) y tiene como objetivo principal aprender a resolver sumas encadenadas de varios terminos produciendo la respuesta parcial paso a paso, con la respuesta final etiquetada dentro de las etiquetas think. No es un modelo generalista, sino un punto de control experimental para investigar cual es la senal de recompensa mas eficaz en los datos de entrenamiento.

El entrenamiento es muy corto (64 actualizaciones en 5,5 minutos con un minimo de 5738 MiB de memoria GPU libre) y se evalua con metricas propias: 254 de 256 respuestas incluyeron un formato valido, 239 de 256 terminaron con el entero correcto segun un diagnostico permisivo y solo 237 de 256 fueron correctas bajo la metrica estricta de ansiedad de etiqueta (etiqueta de respuesta valida). No se trata de un ajuste listo para produccion generalista, sino de un artefacto reproducible para comparar estrategias de RLHF/RLGRPO sobre modelos pequenos de 0,8B.

Su relevancia actual es metodologica: forma parte de un repositorio de investigacion publico y reproducible (protocolos, resultados y revisiones independientes) que documenta sistematicamente el efecto de la senal de recompensa y de la sensibilidad de formato cuando se entrena con recompensas derivadas de un juez automatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.5-0.8B |
| Parametros totales | 0,8B (modelo base) + adaptador LoRA (0,1 GB en disco) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen/Qwen3.5-0.8B) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos safetensors del adaptador; la cuantizacion del base depende del pipeline de despliegue) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT / LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con `peft` sobre el modelo base Qwen/Qwen3.5-0.8B. El autor describe el modelo como un "exploratory seed 17 adapter" dentro de un experimento llamado "Chain Sum · Correctness". El entrenamiento completo consistio en 64 actualizaciones durante 5,5 minutos de tiempo de entrenamiento, con un minimo muestreado de 5738 MiB de memoria GPU libre. El experimento pertenece a un estudio mas amplio sobre "navaja de Occam" en razonamiento aplicado a RL (occams-razor-reinforcement-learning-llm-as-a-judge).

La innovacion tecnica del trabajo no esta en la arquitectura de red (es un LoRA estandar sobre Qwen3.5), sino en el diseno de la senal de recompensa. La correccion se mide estrictamente como la produccion de una respuesta entera etiquetada dentro de las etiquetas think en el formato `<answer>...</answer>`, y se compara contra variantes basadas en minusculas (aspecto no soportado por la metrica). Los resultados publicados muestran que 237/256 respuestas fueron correctas, con 0/256 bonus pagados, una recompensa variable en 9/64 pasos y 192 tensores modificados. La evalucion post hoc indica que un juez automatico solo pudo parsear la salida correctamente en 4/30 pares emparejados que diferian en una linea en blanco, lo que documenta una fragilidad importante del pipeline de evaluacion.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de varios pasos (sumas encadenadas de cuatro terminos).
- Produccion de trazas de razonamiento paso a paso con notacion matematica en formato inline.
- Emision de la respuesta final etiquetada dentro de las etiquetas think en un formato controlado.
- Cumplimiento estricto de formato: 254/256 respuestas incluyeron un envio valido y 234/256 fueron correctas bajo la metrica estricta de cuatro terminos.
- Capacidad multilingue: no disponible (no se documenta en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: parcialmente, limitado a trazas de suma de cuatro terminos.
- Modo "thinking": si, el modelo se evalua especificamente por la presencia de respuesta etiquetada dentro de las etiquetas think.
- Capacidades de vision, audio y otras modalidades: no disponibles.

## Casos de uso

- Investigacion comparativa de objetivos de RL: el adaptador sirve como punto de control para comparar "correctness" frente a variantes basadas en "navaja de Occam" dentro del experimento publicado, permitiendo reproducir los resultados con una semilla concreta.
- Validacion de pipelines de entrenamiento LoRA: con 64 actualizaciones en 5,5 minutos y 5738 MiB de memoria minima, el adaptador es un caso de prueba util para verificar configuraciones de PEFT y regiones GPU en entornos de investigacion.
- Auditoria de sesgos de evaluacion LLM-as-a-judge: los datos publicados sobre 4/30 pares con diferencias de una linea en blanco permiten calibrar un juez automatico y detectar fragilidades de parseo antes de usar un juez en produccion.
- Reproduccion de semillas: los pesos corresponden a la semilla 17 y se complementan con los protocolos y resultados publicados en el repositorio del autor, lo que facilita la replicacion del experimento completo.
- Prueba de formatos de salida: el adaptador puede usarse para comprobar que un pipeline de evaluacion detecta correctamente las etiquetas think y la etiqueta `<answer>` en produccion.
- Educacion y divulgacion: sirve como ejemplo concreto de como un adaptador LoRA sobre un modelo de 0,8B puede especializarse en una tarea aritmetica acotada con un entrenamiento de minutos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a un panel propio del estudio (no son benchmarks estandar como MMLU o HumanEval):

| Metrica | Resultado |
|---|---:|
| Correctas (metrica propia, entrenamiento) | 237/256 |
| Respuestas con envio valido | 254/256 |
| Ultimo entero correcto (diagnostico permisivo) | 239/256 |
| Precision estricta a cuatro terminos | 234/256 |
| Precision estricta con una respuesta por expresion nueva | 1850/2048 |
| Bonus pagados | 0/256 |
| Recompensa variable | 9/64 |
| Tensiones modificados | 192 |
| Pares con parseo correcto por el juez | 4/30 |
| Brecha "Occam" vs. solo correccion | 18,21 -> 10,60 puntos porcentuales |

Ejemplo retenido de la model card: entrada `51 - 11 + 37 + 14`, referencia `91`, respuesta producida con tres pasos y `<answer>88</answer>`.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa unos 0,1 GB en disco; la inferencia requiere cargar el modelo base Qwen/Qwen3.5-0.8B completo, con un minimo documentado de 5738 MiB de memoria GPU libre durante el entrenamiento.
- GPU recomendadas: no disponibles en la informacion proporcionada; el minimo documentado de 5738 MiB sugiere que el entrenamiento cabe en GPUs consumer de gama media-alta, aunque el dato no se especifica.
- Cabe en GPU consumer: si, segun el minimo de 5738 MiB registrado; no se especifica modelo concreto.
- Opciones de despliegue: PEFT (load adpter sobre el base), `peft`/`transformers` estandar, vLLM, llama.cpp, Ollama o TGI (no documentadas en la informacion proporcionada; dependen del soporte del base Qwen/Qwen3.5-0.8B).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Como referencia de categoria, los adaptadores LoRA sobre Qwen3.5-0.8B del mismo autor (otras semillas y variantes de recompensa) son los unicos comparables explicitamente documentados en el repositorio del estudio, pero no se dispone de sus metricas individuales.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-accuracy-seed17 | 0,8B base + LoRA | no disponible | 237/256 en panel propio | Apache 2.0 | Hugging Face |
| Otras semillas del mismo estudio | 0,8B base + LoRA | no disponible | no disponible | Apache 2.0 (segun el estudio) | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta especializado en sumas encadenadas de cuatro terminos; fuera de ese dominio su comportamiento no esta documentado y probablemente no sea fiable.
- Riesgo de alucinacion: la evaluacion estricta exige respuesta etiquetada; el ejemplo citado (`51 - 11 + 37 + 14` -> 88) muestra un error aritmetico en una suma concreta, por lo que no se puede asumir correccion universal.
- Limitacion de contexto: no se documenta la longitud de contexto heredada del base Qwen/Qwen3.5-0.8B.
- Fragilidad de evaluacion: el juez automatico solo parseo correctamente 4/30 pares que diferian en una linea en blanco, lo que puede cambiar el credito de entrenamiento para aritmetica identica.
- Caveat de datos: la metrica estricta exige la etiqueta de respuesta (`<answer>`), de modo que un formato valido puede ser penalizado aunque el numero sea correcto.
- Caveat de produccion: el repositorio contiene solo el adaptador LoRA (0,1 GB), no los pesos completos del base; el despliegue requiere cargar Qwen/Qwen3.5-0.8B por separado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador y el base deben cumplir por separado sus respectivas condiciones.
- Caveat de reproducibilidad: no se documentan los datos de entrenamiento completos, los hiperparametros del LoRA ni los conjuntos de evaluacion fuera del repositorio del estudio.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-accuracy-seed17
- Repositorio del estudio: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/accuracy
- Chequeos independientes y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revision adicional: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Sensibilidad de formato y puntuaciones originales: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-followup.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
