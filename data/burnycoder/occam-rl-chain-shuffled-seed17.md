# BurnyCoder/occam-rl-chain-shuffled-seed17

## Resumen

`occam-rl-chain-shuffled-seed17` es un adaptador LoRA de aprendizaje por refuerzo desarrollado por BurnyCoder sobre el modelo base Qwen/Qwen3.5-0.8B. Se trata de un experimento exploratorio (semilla 17) dentro de una línea de investigación sobre razonamiento en cadena supervisado mediante un juez LLM, orientado a tareas aritméticas de suma encadenada. El repositorio contiene únicamente los pesos del adaptador PEFT (0,1 GB), no el modelo completo.

El adaptador se entrenó durante 64 actualizaciones en 55,1 minutos con un pico de memoria GPU libre mínima de 4126 MiB. La model card documenta métricas internas del entrenamiento (229/256 respuestas correctas, 250/256 de precisión estricta en sumas de cuatro términos) y advierte explícitamente de que el juez de entrenamiento no cualificó como evaluador fiable. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

Su relevancia radica en el protocolo abierto y auditable: enlaces a informes de enmiendas, comparativas y registros completos del experimento, lo que permite reproducir y criticar el método. El uso práctico está limitado a quienes quieran estudiar RL con jueces LLM sobre modelos pequeños de 0,8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-0.8B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene ~0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros. El entrenamiento es de tipo reinforcement learning con LoRA, en el que un juez LLM evalúa las respuestas del modelo a problemas de suma encadenada. Según la model card, se realizaron 64 actualizaciones en 55,1 minutos de entrenamiento, con una memoria GPU libre mínima muestreada de 4126 MiB y 0 respuestas que agotaran el contexto.

La model card reporta métricas internas del proceso: 15/62 llamadas al juez fueron inválidas, afectando a 54/229 muestras candidatas elegibles tras reutilizar juicios idénticos dentro de una misma pregunta. De 8 grupos con éxito y fallo estricto simultáneos, 7 incluían un entero etiquetado incorrecto junto a uno correcto. 255/256 respuestas tuvieron envío válido y 230/256 terminaron con el último entero correcto según el diagnóstico laxo. La elegibilidad para bonus difirió en 0/64 grupos y las puntuaciones pagadas entre respuestas elegibles también difirieron en 0/64 grupos. El barajado (shuffling) no cambió ninguna puntuación asignada (0/256 en 0/64 grupos) y se modificaron 192 tensores. La precisión estricta en sumas de cuatro términos fue de 250/256.

## Capacidades

- Generación de texto con razonamiento aritmético paso a paso en formato de cadena de pensamiento (por ejemplo, descomponer `51 - 11 + 37 + 14` en operaciones intermedias).
- Resolución de problemas de suma encadenada con etiquetado explícito de la respuesta final mediante etiquetas `<answer>`.
- Producción de trazas intermedias verificables (`$51 - 11 = 40$`, etc.) que facilitan la evaluación automática.
- Capacidad de seguir instrucciones de formato del protocolo de entrenamiento (envío válido en 255/256 respuestas).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Investigación reproducible en RL con jueces LLM: el adaptador sirve como punto de partida para replicar el experimento y comparar variantes (barajado frente a no barajado) usando los registros publicados en el repositorio del autor.
- Estudio de fiabilidad de jueces LLM: los datos de la model card (15/62 llamadas inválidas, 0/64 grupos con variación de bonus) permiten analizar cuándo un juez automático deja de discriminar entre respuestas correctas.
- Evaluación de técnicas LoRA en modelos de 0,8B: el adaptador permite medir el efecto de 64 actualizaciones RL sobre un modelo pequeño con presupuesto de VRAM inferior a 4,5 GB.
- Auditoría de protocolos de entrenamiento: los enlaces a enmiendas y revisiones independientes permiten contrastar las afirmaciones del autor con los registros crudos.
- Docencia sobre razonamiento en cadena: el ejemplo retenido de la model card (suma de cuatro términos con traza paso a paso) sirve como caso didáctico de formato de salida estructurado.
- Línea base para experimentos de aritmética encadenada: al ser un adaptador pequeño y de licencia Apache 2.0, puede integrarse en pipelines de investigación sobre Qwen3.5-0.8B sin coste de licencia.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Los únicos datos disponibles son métricas internas del experimento:

| Metrica | Valor |
|---|---|
| Respuestas correctas | 229/256 |
| Bonus pagado | 175/256 |
| Recompensa variable | 8/64 grupos |
| Bonus variable | 6/64 grupos |
| Entre correctas | 0/64 |
| Gradiente > 0 | 64/64 |
| Tensores modificados | 192 |
| Precisión estricta (4 términos) | 250/256 |
| Envío válido | 255/256 |
| Último entero correcto (diagnóstico laxo) | 230/256 |
| Llamadas al juez inválidas | 15/62 |
| Muestras candidatas afectadas | 54/229 |
| Cambios por barajado | 0/256 en 0/64 grupos |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,1 GB; el modelo base Qwen3.5-0.8B en precisión completa requiere aproximadamente 1,6-2 GB en bf16 y menos de 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; también A100, H100 o L4 para despliegues por lotes.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI pueden servir el modelo base; el adaptador PEFT se carga con la librería `peft` o se fusiona con el base antes de convertir a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento consumió 55,1 minutos para 64 actualizaciones con un mínimo de 4126 MiB de VRAM libre, lo que da una referencia del presupuesto de memoria, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occam-rl-chain-shuffled-seed17 | Adaptador LoRA sobre 0,8B | No disponible | 250/256 en suma de 4 términos (interno) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Adaptadores LoRA comparables del mismo autor | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (adaptadores LoRA de RL sobre modelos pequeños); la única referencia directa es el modelo base.

## Limitaciones y advertencias

- El juez de entrenamiento no cualificó como evaluador fiable según la propia model card; las métricas de recompensa deben interpretarse con cautela.
- El adaptador está especializado en sumas encadenadas de pocos términos; no se documenta generalización a otras tareas.
- No se especifican idiomas soportados; el entrenamiento parece centrado en aritmética en inglés o independiente del idioma.
- Riesgo de alucinación en trazas intermedias: la model card reporta 7 de 8 grupos con un entero etiquetado incorrecto junto a uno correcto, lo que indica inconsistencias entre pasos y respuesta final.
- Licencia Apache 2.0 permite uso comercial, pero el artefacto es experimental y no se ha validado en producción.
- El repositorio contiene solo el adaptador; es obligatorio descargar Qwen/Qwen3.5-0.8B y cargarlo con PEFT para poder usarlo.
- No hay información sobre sesgos, contexto máximo efectivo ni comportamiento fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-shuffled-seed17
- Protocolo: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/shuffled
- Revisiones independientes: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
