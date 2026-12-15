# LaferriereJC/minimind3-16m-v11-moe-rl-r5

## Resumen

MiniMind-3 `16M v11` MoE (`F-26`) + MQA (`F-36`) es un checkpoint merged de pesos completos de aproximadamente 21,78 millones de parametros totales (17,94 millones activos) publicado por el usuario LaferriereJC en Hugging Face. Se trata de un modelo de generacion de texto de escala muy reducida, disenado como experimento de investigacion sobre arquitecturas MoE y entrenamiento por refuerzo en modelos pequenos, no como un modelo de proposito general.

El modelo parte de un trunk de 4 capas fisicas con `n_loops=4` (16 capas efectivas), dimension `d=400`, 4 cabezas de atencion de consulta y una unica cabeza KV compartida (MQA, `F-36`), con un vocabulario de solo 1000 tokens. La FFN es de tipo MoE (`F-26`) con 1 experto compartido y 8 expertos enrutados con top-2 y perdida auxiliar de balanceo de carga. Sobre la base SFT se aplicaron 5 rondas de RL paralelo con DAPO (`K=8`, 50 prompts por dominio y ronda en `math`, `code`, `instruction` y `readingcomp`), y el resultado final es la fusion secuencial de los adaptadores de `math`, `code` y `readingcomp`.

Su relevancia es metodologica: sirve como banco de pruebas reproducible y de bajo coste para estudiar tecnicas de RL y MoE en modelos de decenas de millones de parametros, con curvas de entrenamiento publicadas y evaluacion de holdout documentada. Los resultados de evaluacion son muy bajos (6,80% en el holdout apilado, 0% en math y code), lo que confirma su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con trunk de 4 capas fisicas y `n_loops=4` (16 capas efectivas), atencion MQA con 1 cabeza KV compartida, FFN MoE |
| Parametros totales | 21.776.000 (21,78 M) |
| Parametros activos | 17.940.000 (17,94 M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer modificado con dos innovaciones principales. Por un lado, el trunk aplica un bucle de 4 iteraciones sobre 4 capas fisicas, lo que da 16 capas efectivas con solo 4 bloques de parametros, una tecnica de comparticion de pesos que reduce drasticamente el numero de parametros. Por otro, la atencion es Multi-Query Attention (`F-36`) con una unica cabeza KV compartida entre las 4 cabezas de consulta, lo que reduce la memoria de la cache KV. La FFN es un bloque MoE (`F-26`) con 1 experto compartido y 8 expertos enrutados, seleccionando top-2 por token y con perdida auxiliar de balanceo de carga. El vocabulario es de 1000 tokens, extremadamente pequeno, y la model card indica `no-global-nope`.

El entrenamiento consta de tres fases documentadas: preentrenamiento continuado (CPT), ajuste supervisado (SFT) y 5 rondas de RL paralelo con DAPO (`K=8`, 50 prompts por dominio y ronda en `math`, `code`, `instruction` y `readingcomp`). El checkpoint final es la fusion secuencial (`merge_and_unload()`) de los adaptadores de `math`, `code` y `readingcomp`; el adaptador de `instruction` no se fusiono porque produjo 0 grupos mixtos en `IFEval` estricto. No se documenta el numero total de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en un espacio de vocabulario muy reducido (1000 tokens).
- Razonamiento basico y resolucion de problemas de lectura comprensiva, con resultados medidos y muy limitados.
- Capacidad matematica y de generacion de codigo: tecnicamente soportadas por el entrenamiento RL, pero con 0% de acierto en el holdout reportado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el idioma de entrenamiento no esta especificado.
- Modo de razonamiento con etiquetas think: la evaluacion reporta `closed_think_rate` (0,8641 en el checkpoint apilado), lo que indica que el modelo emite etiquetas think en la mayoria de sus respuestas.

## Casos de uso

- Investigacion sobre RL en modelos pequenos: el checkpoint sirve como referencia reproducible para comparar tecnicas DAPO, fusion de adaptadores y curvas de entrenamiento en modelos de ~20 M de parametros, con evaluacion de holdout publicada.
- Estudio de arquitecturas MoE de bajo coste: permite analizar el comportamiento de enrutamiento top-2 con 8 expertos y perdida de balanceo en un modelo que cabe en cualquier GPU consumer.
- Experimentos de comparticion de pesos y bucle de capas: util para medir el efecto de `n_loops=4` sobre 4 capas fisicas en tareas de lectura comprensiva.
- Validacion de pipelines de entrenamiento RL: el autor documenta rondas, `K=8`, prompts por dominio y tasas de `closed_think_rate`, lo que facilita reproducir el flujo completo en entornos de laboratorio.
- Pruebas de infraestructura de inferencia: al ser un modelo de 21,78 M de parametros, es adecuado para validar integraciones de transformers con `custom_code`, carga de safetensors y despliegue en entornos de bajo recurso.
- Educacion y docencia: ilustra de forma concreta las diferencias entre SFT y RL, la fusion de adaptadores LoRA y el impacto de un vocabulario de 1000 tokens en la calidad final.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la evaluacion de holdout `id_holdout_four_lane_512_20261205.jsonl` con `rp=1.0` y `seed=42`:

| Configuracion | Aciertos | Tasa | MacroF1 | closed_think_rate |
|---|---|---|---|---|
| Stacked R5 (math + code + readingcomp), N=103 | 7/103 | 6,80% | 0,0467 | 0,8641 |
| ReadingComp (R5) | 7/50 | 14,0% | no disponible | no disponible |
| Math (R5) | 0/50 | 0,0% | no disponible | no disponible |
| Code (R5) | 0/3 | 0,0% | no disponible | no disponible |
| Baseline SFT pre-RL, N=134 | 9/134 | 6,72% | 0,0450 | 0,8657 |
| ReadingComp (baseline SFT) | 9/50 | 18,0% | no disponible | no disponible |
| Instruction (baseline SFT) | 0/31 | 0,0% | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El RL apilado apenas mejora el baseline SFT en tasa global (6,80% frente a 6,72%) y lo empeora en ReadingComp (14,0% frente a 18,0%).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 21,78 M de parametros, en fp32 ocupa aproximadamente 87 MB de pesos; en fp16 unos 44 MB; en int8 unos 22 MB. La cache KV es minima por la atencion MQA con 1 cabeza KV, aunque la longitud de contexto no esta documentada.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Cabe en RTX 4090, RTX 3090, RTX 3060 e incluso en GPUs integradas o CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre, y tambien en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo usa `custom_code` y arquitectura `minimind_v2`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama requeririan conversion previa.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera latencia de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMind-3 16M v11 MoE R5 | 21,78 M totales / 17,94 M activos | no disponible | 6,80% en holdout propio (N=103) | no disponible | Hugging Face, 0 descargas |
| MiniMind-3 16M v11 MoE SFT (baseline del autor) | no disponible | no disponible | 6,72% en holdout propio (N=134) | no disponible | Referenciado en la model card |
| Modelos de ~20 M de parametros de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con modelos de la misma categoria en la informacion proporcionada. La unica comparacion directa es con el baseline SFT pre-RL del mismo autor, que obtiene 6,72% frente al 6,80% del checkpoint tras RL.

## Limitaciones y advertencias

- Rendimiento muy bajo: 0% en math y code, 14% en readingcomp y 6,80% global en el holdout. No es adecuado para tareas de produccion.
- Vocabulario de solo 1000 tokens: limita severamente la expresividad, la cobertura linguistica y la calidad de la generacion.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier uso fuera de investigacion.
- Idiomas no documentados: no hay garantia de soporte de castellano ni de ningun otro idioma concreto.
- Longitud de contexto no documentada: no se puede planificar el uso en conversaciones multi-turno largas.
- Riesgo de alucinacion alto por la escala del modelo y el vocabulario reducido.
- Requiere `trust_remote_code=True` por el uso de `custom_code` y arquitectura `minimind_v2`, lo que implica ejecutar codigo del autor.
- El adaptador de `instruction` no se fusiono (0 grupos mixtos en `IFEval` estricto), por lo que el seguimiento de instrucciones es debil.
- El RL apilado no mejora de forma consistente al baseline SFT y degrada ReadingComp.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No hay pesos cuantizados publicados; el despliegue en llama.cpp u Ollama requeriria conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-16m-v11-moe-rl-r5
- Modelo base SFT referenciado en la model card: `LaferriereJC/minimind3-16m-v11-moe-sft` (no se proporciona URL directa en la informacion disponible)
- Curvas de entrenamiento: `16m_v11_moe_cpt_sft_rl_curves.png` (incluido en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
