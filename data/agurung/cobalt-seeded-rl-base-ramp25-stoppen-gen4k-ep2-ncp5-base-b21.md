# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-b21

## Resumen

`cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-b21` es un checkpoint de aprendizaje por refuerzo (RL) derivado de Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con GRPO (Group Relative Policy Optimization) mediante OpenRLHF aplicado directamente sobre el modelo base, sin semilla SFT intermedia. El objetivo declarado es mejorar la capacidad de generación de código correcto en problemas de dificultad controlada.

El checkpoint corresponde al paso global 64 de una ejecución de RL y se identifica como el mejor hasta la fecha según la métrica pass@8 (3,1286) sobre un conjunto de validación retenido de 112 problemas. El entrenamiento se realizó sobre el denominado "cobalt-train ≤2/64 frontier": 1833 problemas de entrenamiento y 112 de validación que el modelo base resolvía como máximo en 2 de 64 muestras, es decir, un subconjunto deliberadamente difícil.

Por su naturaleza experimental (13 descargas, 0 likes, licencia no especificada), es un artefacto de investigación más que un modelo listo para producción. Su interés radica en documentar una receta concreta de RL sobre Qwen3-4B con penalizaciones anti-truncamiento y anti-sobrelongitud, y en servir como referencia para quienes exploren GRPO aplicado a generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivada de Qwen/Qwen3-4B-Instruct-2507 |
| Parametros totales | 4.411.424.256 (4,41 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 17,7 GB, revision `main`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4,41 mil millones de parámetros. Sobre esa base, el autor aplicó RL directo sin SFT previo, usando el algoritmo GRPO con ventajas normalizadas por grupo y sin penalización KL. La receta incluye dos mecanismos de shaping de recompensa: una penalización "stop-properly" que asigna recompensa -1,0 a las muestras truncadas (estilo ProRL) y una penalización DAPO que añade hasta -0,25 de forma gradual en los últimos 1024 tokens antes del límite de longitud.

Los hiperparámetros principales son 8 muestras por prompt, tamaño de batch de rollout y de entrenamiento de 128, máximo de 4096 tokens nuevos por rollout, 2 episodios, learning rate del actor de 1e-06 con schedule constante y una señal de recompensa binaria de corrección de código (1,0 si el programa generado pasa los tests del problema, 0,0 en caso contrario). El conjunto de entrenamiento son 1833 problemas de la frontera "≤2/64" y la validación se hace con 8 muestras por problema a temperatura 1,0.

## Capacidades

- Generación de texto y código: el entrenamiento con recompensa binaria de corrección está orientado específicamente a producir programas que pasen tests automatizados.
- Razonamiento paso a paso: heredado de Qwen3-4B-Instruct-2507, con soporte de etiquetas think en el modelo base.
- Generación de código en Python y otros lenguajes: el pipeline declarado es code-generation, aunque la model card no detalla la composición lingüística del dataset.
- Tool calling / function calling: no documentado explícitamente en la model card, aunque el modelo base Qwen3-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: ninguna adicional más allá del ajuste RL para corrección de código.

## Casos de uso

- Generación de código en pipelines de evaluación automática: el modelo está optimizado para maximizar la tasa de programas que pasan tests, por lo que encaja en entornos donde la corrección se verifica ejecutando una suite de pruebas, como generación de parches o resolución de ejercicios de programación.
- Investigación en RL para código: sirve como checkpoint de referencia en experimentos con GRPO y OpenRLHF, permitiendo comparar recetas de shaping de recompensa (stop-properly, DAPO) sobre Qwen3-4B.
- Fine-tuning posterior con SFT: al ser un checkpoint RL sobre el base, puede usarse como punto de partida para ajustes supervisados adicionales en dominios específicos de programación.
- Generación de soluciones a problemas de dificultad media-alta: el entrenamiento sobre la frontera ≤2/64 lo hace adecuado para problemas donde el modelo base fallaba la mayoría de las veces, con mejora medida en pass@1 de 0,8132.
- Prototipado de asistentes de código en local: con 4,41 mil millones de parámetros y pesos safetensors, puede servirse con vLLM en una GPU de gama alta de consumo, útil para entornos de desarrollo sin acceso a APIs externas.
- Servicio de inferencia compatible con endpoints: la model card indica compatibilidad con text-generation-inference y endpoints, lo que facilita su despliegue en infraestructuras estándar de Hugging Face.
- Evaluación comparativa de checkpoints RL: útil para estudios que midan la evolución de pass@k a lo largo de pasos de entrenamiento en una misma ejecución.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de validación de esta ejecución (112 problemas retenidos, 8 muestras por problema, temperatura 1,0):

| Metrica | Valor |
|---|---|
| pass@1 (no sesgado, fraccion media por problema) | 0,8132 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 3,1286 |
| eval_default_pass8 | 3,1286 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. No se dispone de comparación directa con el modelo base en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 8,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2,5 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100 para serving de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) en BF16; en GPUs de 8-12 GB requiere cuantización.
- Opciones de despliegue: vLLM (comando indicado en la model card: `vllm serve ... --revision main`), transformers con `AutoModelForCausalLM`, y text-generation-inference por los tags del repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 val (propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-b21 | 4,41 B | no disponible | 0,8132 | no disponible | Hugging Face (13 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,41 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (según el modelo base, no confirmado en esta ficha) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-4B | 4,41 B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (según el modelo base, no confirmado en esta ficha) | Hugging Face |

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial permitido; debe verificarse antes de cualquier despliegue en producción.
- Modelo experimental de investigación: 13 descargas y 0 likes indican escasa validación por parte de la comunidad.
- Entrenado sobre un subconjunto muy específico (1833 problemas de la frontera ≤2/64): el rendimiento fuera de esa distribución no está caracterizado.
- La métrica pass@8 reportada (3,1286) no es directamente comparable con pass@8 estándar de la literatura; el autor la define como problema resuelto si alguna muestra es correcta, pero el valor numérico sugiere una escala propia que no se detalla.
- Riesgo de sobreajuste a la señal de recompensa binaria de tests: puede generar código que pase pruebas concretas sin ser generalizable.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- No se han publicado evaluaciones de alucinación ni de seguridad.
- El contexto máximo efectivo no está documentado en esta ficha; se hereda del modelo base pero no se confirma.
- El checkpoint está guardado en el paso 64 de una ejecución con 2 episodios; no representa un entrenamiento prolongado y puede estar en una fase temprana de la curva de mejora.

## Enlaces

- Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-base-b21
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Weights & Biases (proyecto `eaiexp-paper-final`, ejecución `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-base-b21`): no se proporciona URL directa en la información disponible.
- OpenRLHF: no se proporciona URL en la información disponible.
- Paper de GRPO: no se proporciona URL en la información disponible.
- Paper de DAPO: no se proporciona URL en la información disponible.
- ProRL: no se proporciona URL en la información disponible.
