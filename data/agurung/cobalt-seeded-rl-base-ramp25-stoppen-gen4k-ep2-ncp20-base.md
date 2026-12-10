# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp20-base

## Resumen

Este repositorio contiene un checkpoint de aprendizaje por refuerzo (RL) obtenido mediante GRPO con OpenRLHF sobre el modelo Qwen3-4B-Instruct-2507. El autor, agurung, lo publica como parte de una ejecución experimental denominada `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp20_base`, y lo identifica como el mejor checkpoint de esa ejecución según la métrica pass@8. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación centrado en mejorar la generación de código verificado mediante tests.

El modelo parte directamente del modelo base sin una semilla de SFT adicional, es decir, el RL se aplica sobre Qwen3-4B-Instruct-2507 tal cual. Cuenta con 4.411.424.256 parámetros reales según los pesos en safetensors y un tamaño de repositorio de 17,7 GB, coherente con pesos en precisión bf16. La única señal de recompensa utilizada es binaria: 1.0 si el programa generado supera los tests del problema y 0.0 en caso contrario.

Su relevancia es acotada pero clara para quien investiga RL aplicado a código: documenta una receta concreta con penalización anti-truncamiento tipo ProRL, penalización DAPO por respuestas demasiado largas y evaluación sobre un subconjunto de dificultad controlada. Los resultados son modestos en términos absolutos (pass@1 de 0.0810 y pass@8 de 0.2261) y deben interpretarse dentro del frontier de evaluación definido por el autor, no como rendimiento general del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4,4 mil millones de parámetros. Sobre esta base, el autor aplica un ajuste por refuerzo con GRPO (Group Relative Policy Optimization) usando OpenRLHF, con ventajas normalizadas por grupo y sin penalización KL. El checkpoint corresponde al paso global 24 de la ejecución de RL y fue seleccionado como el mejor por pass@8.

El entrenamiento se realizó sobre el denominado frontier "cobalt-train ≤2/64", compuesto por 1833 problemas de entrenamiento y 112 de validación retenidos. Estos problemas son aquellos que el modelo base resolvía como máximo en 2 de 64 muestras bajo un escaneo de dificultad iid_canonical@64, lo que concentra el entrenamiento en casos de dificultad alta. La señal de recompensa es puramente binaria de corrección de código. La receta incluye 8 muestras por prompt, batch de rollout y de entrenamiento de 128, un máximo de 4096 tokens nuevos por rollout, 2 episodios y una tasa de aprendizaje constante de 1e-06. Como innovaciones de shaping destacan la asignación de recompensa -1.0 a las muestras truncadas (estilo ProRL) y una penalización aditiva DAPO que crece hasta -0.25 en los últimos 1024 tokens antes del límite. Las evaluaciones de validación se muestrean con temperatura 1.0.

## Capacidades

- Generación de texto y de código en el dominio de problemas de programación con tests automáticos.
- Razonamiento orientado a la resolución de problemas de código de dificultad alta, entrenado específicamente sobre el frontier definido por el autor.
- Generación de programas completos de hasta 4096 tokens nuevos por respuesta.
- Capacidades heredadas de Qwen3-4B-Instruct-2507 (conversación e instrucciones), aunque el autor no las documenta ni las evalúa en este checkpoint.
- Soporte de tool calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingües: no documentadas en la informacion proporcionada.
- Modo thinking: no documentado en la informacion proporcionada.

## Casos de uso

- Investigación en RL para código: sirve como checkpoint de referencia para reproducir o comparar recetas GRPO con penalizaciones anti-truncamiento y DAPO sobre modelos de 4B. Su valor está en la trazabilidad de la receta y las métricas, no en el rendimiento absoluto.
- Generación de código en entornos de evaluación controlada: adecuado para pipelines internos que verifiquen cada programa generado contra tests, dado que el modelo fue optimizado exactamente para esa señal de recompensa.
- Estudio de curvas de aprendizaje en RL: al estar guardado en el paso global 24 y documentar pass@1 y pass@8, permite analizar la evolución temprana del entrenamiento y el efecto del shaping de recompensas.
- Benchmarking de dificultad: útil para medir cuánto mejora un modelo de 4B en problemas que el base resuelve en como máximo 2 de 64 muestras, un escenario de frontera de dificultad bien delimitado.
- Experimentos de decodificación y muestreo: el autor documenta evaluación con temperatura 1.0, por lo que el checkpoint es apropiado para estudiar el efecto de la temperatura y el número de muestras en pass@k.
- Fine-tuning posterior como semilla: puede emplearse como punto de partida para SFT o RL adicional en dominios de código, siempre que se asuma que no ha pasado por SFT específico tras el RL.
- Despliegue experimental con vLLM: el autor indica que puede servirse directamente con `vllm serve`, lo que facilita pruebas de integración en entornos de investigación.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la validación retenida del autor (112 problemas, 8 muestras por problema, temperatura 1.0):

| Metrica | Valor |
|---|---|
| pass@1 (no sesgado; media de la fraccion correcta por problema) | 0.0810 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 0.2261 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 12-16 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5-6 GB de pesos, con margen adicional para activaciones.
- VRAM estimada en cuantización de 4 bits: aproximadamente 3 GB de pesos, aunque el autor no publica versiones GGUF ni AWQ/GPTQ.
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM a concurrencia alta; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 de una sola instancia; GPUs de 16 GB para bf16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB, con contexto limitado) y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (carga directa con `revision="main"`), vLLM (`vllm serve ... --revision main`) y TGI por compatibilidad con el pipeline text-generation. No se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp20-base | 4,41B | no disponible | RL GRPO sobre código con tests | no disponible | Hugging Face, 12 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4,4B | no disponible en esta ficha | Instrucción general y código | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros checkpoints RL de la misma ejecución (no identificados) | ~4,4B | no disponible | Variantes de la misma receta | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada, por lo que la comparación se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: pass@1 de 0.0810 y pass@8 de 0.2261 sobre un frontier de dificultad alta; no debe interpretarse como capacidad general de programación.
- Evaluación restringida: las métricas provienen de 112 problemas retenidos del propio autor, no de benchmarks estándar, lo que limita la comparabilidad externa.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Idiomas no documentados: no hay garantía de comportamiento multilingüe más allá de lo heredado del modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede producir código sintácticamente plausible pero incorrecto; la verificación con tests es imprescindible.
- Entrenamiento muy corto: solo 24 pasos globales y 2 episodios, por lo que el checkpoint representa una fase temprana del RL y puede estar infraajustado.
- Shaping agresivo: la penalización de -1.0 a muestras truncadas y la penalización DAPO pueden sesgar el estilo de respuesta hacia programas más cortos, con posible pérdida de soluciones que requieren más tokens.
- Sin SFT de semilla: el RL se aplicó directamente sobre el modelo base, lo que puede afectar a la estabilidad del formato de respuesta.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ oficiales, lo que limita el despliegue en hardware de gama baja.
- Repositorio de investigación: 12 descargas y 0 likes indican escasa validación comunitaria; no se documentan auditorías de sesgo ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp20-base
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de RL utilizado): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp20_base` (no se proporciona URL directa)
- Log local de entrenamiento: `experiments/cobalt_qwen3_4b_ft/rl_runs/qwen3_4b_instruct_2507_cobalt_v1/seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp20_base/openrlhf_train.log` (ruta local, no accesible públicamente)
