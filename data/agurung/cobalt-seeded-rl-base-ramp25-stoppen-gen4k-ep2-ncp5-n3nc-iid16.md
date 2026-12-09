# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-iid16

## Resumen

cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-iid16 es un checkpoint de aprendizaje por refuerzo (RL) desarrollado por el usuario agurung a partir del modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo entrenado desde cero ni un fine-tune supervisado: es el resultado de aplicar GRPO (Group Relative Policy Optimization) directamente sobre el modelo base, sin semilla SFT intermedia, con el objetivo de mejorar la generacion de codigo en problemas de dificultad alta. El checkpoint corresponde al paso global 110 de la ejecucion de RL identificada por el nombre del repositorio.

El modelo mantiene la arquitectura y el tamano del Qwen3-4B original: aproximadamente 3.973 millones de parametros en pesos safetensors, formato transformers, y una ventana de contexto heredada del modelo base. La innovacion no esta en la arquitectura sino en el procedimiento de entrenamiento: recompensa binaria de correccion de codigo, penalizacion por truncamiento (estilo ProRL) y penalizacion DAPO para respuestas excesivamente largas, todo ello sobre un conjunto de problemas de codigo filtrados por dificultad (la "frontera cobalt-train ≤2/64").

Es relevante para investigadores interesados en RL aplicado a modelos pequenos de codigo y en recetas de entrenamiento sin SFT previo. El autor lo marca como el mejor checkpoint de la ejecucion segun pass@8, aunque no se publican metricas de evaluacion concretas en la model card. El repositorio tiene un uso muy reducido (21 descargas, 1 like) y carece de licencia e idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; tag nemotron_h en metadatos, no verificado) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Instruct-2507; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Paso de entrenamiento | global step 110 |
| Algoritmo | GRPO (OpenRLHF), sin penalizacion KL |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El checkpoint no modifica la topologia: solo actualiza los pesos mediante RL. El entrenamiento se realizo con OpenRLHF usando GRPO con ventajas normalizadas por grupo y sin penalizacion KL, lo que permite que la politica se aleje del modelo de referencia sin restriccion explicita de divergencia.

La receta incluye tres elementos destacables. Primero, la recompensa es binaria: 1.0 si el programa generado pasa los tests del problema y 0.0 en caso contrario. Segundo, se aplica una penalizacion "stop-properly" de estilo ProRL: las muestras truncadas reciben recompensa de -1.0 para desincentivar respuestas que agotan el limite de tokens. Tercero, una penalizacion DAPO sobre los ultimos 1024 tokens antes del limite, con rampa aditiva hasta -0.25, para penalizar respuestas excesivamente largas. Los hiperparametros son: 8 muestras por prompt, batch de rollout y de entrenamiento de 128, maximo de 4096 tokens nuevos por rollout, 2 episodios y learning rate del actor de 1e-06 con schedule constante.

El conjunto de entrenamiento y validacion es la "frontera cobalt-train ≤2/64": 1833 problemas de entrenamiento y 112 de validacion retenidos, seleccionados porque el modelo base los resolvio como maximo en 2 de 64 muestras bajo el escaneo de dureza iid_canonical@64. La evaluacion de validacion se realiza con temperatura 1.0, igual que la evaluacion de frontera clean_eval. No se especifica el numero total de tokens de entrenamiento ni la composicion del dataset mas alla de esta descripcion.

## Capacidades

- Generacion de codigo: capacidad central del entrenamiento; el modelo fue optimizado para resolver problemas de programacion que el base resolvia raramente.
- Razonamiento de varios pasos sobre problemas de codigo, con respuestas de hasta 4096 tokens nuevos.
- Generacion de texto general heredada del Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada (probablemente heredado del base, pero no verificado).
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo base es de texto.

## Casos de uso

- Generacion de codigo en problemas de dificultad alta: el modelo esta especificamente ajustado para resolver problemas de programacion que el Qwen3-4B base resolvia en muy pocas muestras, por lo que es adecuado para pipelines de sintesis de codigo donde el modelo base falla con frecuencia.
- Evaluacion de recetas de RL: util como referencia para investigadores que estudian GRPO sin SFT previo, recompensas binarias y penalizaciones anti-truncamiento en modelos de ~4B.
- Generacion de soluciones candidatas con pass@k: dado que el checkpoint se selecciona por pass@8, encaja en flujos de muestreo multiple (generar k soluciones y filtrar por tests) en lugar de una unica respuesta.
- Investigacion sobre estabilidad del entrenamiento RL: el checkpoint documenta hiperparametros concretos (lr 1e-06, 8 muestras por prompt, batch 128) que permiten reproducir o comparar variantes.
- Fine-tuning posterior: al ser un modelo de 4B en safetensors y transformers, puede servir como punto de partida para ajustes adicionales en dominios de codigo especificos.
- Despliegue en entornos con recursos limitados: con ~4B parametros, cabe en GPUs de consumo en cuantizaciones de 8 o 4 bits, aunque no se publican pesos cuantizados oficiales y habria que generarlos.
- Servicio con vLLM: el autor documenta el comando `vllm serve` con la revision main, lo que facilita su integracion en infraestructuras de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las metricas de evaluacion del checkpoint "no estan disponibles en el log de entrenamiento". Solo se declara que es el mejor checkpoint de la ejecucion segun pass@8 sobre la frontera cobalt-train ≤2/64, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 8 GB solo para pesos, mas overhead de KV cache y activaciones; en cuantizacion de 8 bits, ~4-5 GB; en 4 bits, ~2,5-3 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: A100, H100 o L40S para servicio en precision completa y lotes grandes; RTX 4090, RTX 3090 o RTX 4080 para inferencia en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 3070), y en precision completa en tarjetas de 12-16 GB o superiores.
- Opciones de despliegue: vLLM (documentado por el autor con `vllm serve`), transformers (documentado con AutoModelForCausalLM), y previsiblemente llama.cpp/Ollama tras conversion a GGUF, aunque no se publican pesos GGUF oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-iid16 | 3.973 M | no disponible | GRPO sobre Qwen3-4B-Instruct-2507 | no disponible | Hugging Face (21 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible en esta ficha | SFT + preferencias (oficial) | no disponible en esta ficha | Hugging Face (oficial) |
| Modelos de codigo de ~4B (por ejemplo variantes de Qwen2.5-Coder) | ~4.000 M | variable | SFT sobre codigo | variable | Hugging Face |

La comparacion cuantitativa con alternativas no es posible porque no hay benchmarks publicados de este checkpoint. Frente al Qwen3-4B-Instruct-2507, la diferencia principal es el ajuste RL orientado a pass@8 en problemas dificiles de codigo; frente a modelos de codigo especializados, la ventaja declarada es el filtrado por dificultad del conjunto de entrenamiento, aunque sin datos de validacion externos no puede confirmarse.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: la unica afirmacion de rendimiento es "mejor por pass@8 en esta ejecucion", sin cifras; no hay evidencia de mejora sobre el modelo base en tareas generales.
- Licencia no disponible: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar la licencia del modelo base Qwen3-4B-Instruct-2507, que puede imponer condiciones adicionales.
- Idiomas no declarados: no se confirma el soporte multilingue, aunque el base probablemente lo herede.
- Entrenamiento muy acotado: solo 2 episodios y 1833 problemas de una frontera de dificultad concreta; el riesgo de sobreajuste a ese subconjunto y de degradacion en otras tareas de codigo o texto es alto.
- Riesgo de alucinacion: inherente a los modelos de ~4B y potencialmente agravado por el RL sin penalizacion KL, que permite divergencia respecto al modelo de referencia.
- Sin SFT previo: el autor aplica RL directamente sobre el base, lo que puede producir respuestas menos alineadas o con formatos inconsistentes fuera del dominio de codigo.
- Repositorio con muy poca traccion (21 descargas, 1 like) y sin validacion independiente; no es un modelo recomendado para produccion sin evaluacion propia.
- El tag nemotron_h en los metadatos no coincide con la arquitectura declarada (Qwen3); conviene verificar la configuracion real antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-n3nc-iid16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, ejecucion `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-n3nc-iid16` (no se proporciona URL directa)
- vLLM (servicio de inferencia): https://github.com/vllm-project/vllm
