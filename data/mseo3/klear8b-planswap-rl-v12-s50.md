# mseo3/klear8b-planswap-rl-v12-s50

## Resumen

klear8b-planswap-rl-v12-s50 es un checkpoint de investigación publicado por el usuario mseo3 en Hugging Face, derivado de la familia Qwen3 y con 8.190.735.360 parámetros totales. Se trata de una copia en bf16 (cast exacto desde un guardado en fp32) de un modelo de 8B afinado mediante aprendizaje por refuerzo, concretamente una etapa de RL v12 sobre puntos de intercambio de plan ("plan-swap") entrenados con datos de matemáticas del conjunto DAPO-Math. El modelo parte del checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60 y aplica una etapa adicional de optimización con GRPO y una penalización KL de 0.001 respecto al punto de partida.

El interés técnico del modelo reside en su metodología de entrenamiento, no en un uso de producción: el autor construye puntos de evaluación donde se fuerza al modelo a adoptar un plan propio, un plan ajeno (de otro problema) o a saltárselo, y puntúa tanto el paso forzado como la continuación de la solución hasta la respuesta final. Esto convierte al checkpoint en un artefacto de investigación sobre planificación, repetición y control de errores en razonamiento matemático de varios pasos.

No hay información publicada sobre licencia, idiomas soportados, pipeline de uso ni resultados de benchmarks. El repositorio tiene cero descargas y cero likes en el momento de redactar esta ficha, y el tamaño del repo (16,4 GB) es coherente con pesos en bf16 de un modelo de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3; detalles de capas no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa un presupuesto de respuesta de 30.463 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3, según la etiqueta del repositorio, con 8.190.735.360 parámetros. El checkpoint es una copia en bf16 obtenida mediante un cast exacto desde un guardado en fp32, que puede no conservarse. No se detallan número de capas, dimensión oculta, cabezas de atención ni mecanismos de atención específicos.

El entrenamiento consiste en una única etapa de RL (v12, "centralia", diciembre de 2026) que arranca desde el checkpoint de DPO mseo3/klear8b-planswap-rfdpo-v1-s60, que también actúa como referencia para la penalización KL (0.001, low_var_kl) y como ancla de cierre, con optimizador nuevo. Los datos son puntos de entrenamiento de DAPO-Math construidos a partir de la línea de plan k de rollouts de RL v7 s60, antes de cualquier plan repetido, con un plan forzado de tres tipos (propio, SKIP hacia el siguiente propio, o ajeno de otro problema) y en tres posiciones (inicio, medio, final). Cada punto genera 8 muestras; 4 de cada 8 continúan hasta el final de la solución dentro de un presupuesto de respuesta de 30.463 tokens y el resto se detiene tras el paso forzado. La puntuación del paso combina el seguimiento del paso forzado con la etiqueta de fin de paso de un juez G1 (DONE 1, UNDER 0.5, OVER 0.5, OFF 0), y el resultado sobre los tokens de continuación se evalúa con GRPO entre las muestras continuadas del punto, escalado por longitud (min(1, 1100/n) por token). Se aplica una penalización local de repetición de tokens (-1 por token, máximo 1100 por muestra) sobre líneas de plan reabiertas (iguales o con Jaccard de palabras > 0,8, salvo hermanos del siguiente caso) y sobre sus cuerpos cuando repiten párrafos anteriores. Hiperparámetros: 64 puntos por paso, lr 5e-6, pérdida media por token, paso global 50.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, entrenado específicamente sobre problemas de DAPO-Math con planes explícitos y pasos forzados.
- Seguimiento de instrucciones de planificación: el modelo ha sido optimizado para continuar o abandonar un plan impuesto (propio, saltado o ajeno) y para cerrar pasos con etiquetas de finalización consistentes.
- Control de repetición: el entrenamiento incluye penalizaciones explícitas contra la reapertura de líneas de plan y la repetición de párrafos, por lo que se espera una menor tendencia a bucles repetitivos en cadenas de razonamiento.
- Razonamiento multi-step con presupuesto de respuesta largo: el entrenamiento contempla continuaciones de hasta 30.463 tokens.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.

## Casos de uso

- Investigación sobre planificación en razonamiento matemático: el checkpoint permite reproducir y analizar el comportamiento del modelo ante planes forzados (propios, saltados o ajenos) en problemas de DAPO-Math, comparando la tasa de cierre de pasos y la corrección de la respuesta final.
- Estudio de repetición en cadenas de razonamiento: gracias a la penalización de repetición del entrenamiento, sirve como punto de comparación frente al checkpoint de DPO del que parte para medir la reducción de líneas de plan reabiertas y párrafos repetidos.
- Evaluación de robustez ante inyección de planes ajenos: el modelo puede usarse para probar cómo reacciona un razonador de 8B cuando se le impone el plan de otro problema, un escenario relevante para estudiar contaminación de contexto en pipelines multi-agente.
- Baseline en experimentos de RL con GRPO: al estar entrenado con GRPO, KL bajo y recompensas escaladas por longitud, es un punto de partida útil para comparar variantes de función de recompensa en tareas de matemáticas.
- Análisis de calibración de etiquetas de fin de paso: el juez G1 y las etiquetas DONE/UNDER/OVER/OFF permiten estudiar si el modelo distingue entre cerrar un paso y sobrepasarlo, útil para diseñar verificadores de proceso.
- Réplica de experimentos de ajuste fino con DPO seguido de RL: el par de checkpoints (rfdpo-v1-s60 y este RL v12) permite aislar el efecto de una etapa de RL sobre un modelo ya alineado con DPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 18-24 GB para contextos moderados.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors. En 8 bits, los pesos ocuparían unos 8,2 GB; en 4 bits, unos 4,1 GB, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para bf16 sin compromisos; una RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado para contexto largo.
- GPU de consumo: cabe en RTX 4090 y, con cuantización a 8 o 4 bits, en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080), aunque el contexto de 30.463 tokens del entrenamiento exigiría gestión cuidadosa de la caché KV.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF; al ser un derivado de Qwen3, las herramientas compatibles con esa familia deberían funcionar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v12-s50 | 8,19B | no disponible | no disponible | Hugging Face (0 descargas) | Checkpoint de investigación RL sobre Qwen3 |
| Qwen3-8B | ~8B | no disponible en esta ficha | según Qwen3 | Hugging Face | Modelo base de la familia; referencia natural |
| mseo3/klear8b-planswap-rfdpo-v1-s60 | ~8B | no disponible | no disponible | Hugging Face | Checkpoint DPO previo del que parte este RL |

No se dispone de datos de rendimiento comparables para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial; debe tratarse como no apto para producción hasta aclararlo con el autor.
- Modelo de investigación con cero descargas y cero likes: no hay validación externa ni informes de uso.
- Entrenado específicamente sobre DAPO-Math y puntos de plan-swap: el dominio está acotado a matemáticas y razonamiento estructurado; el rendimiento en otros dominios no está documentado.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.
- Riesgo de alucinación y de respuestas incorrectas pese a la forma de razonamiento: la recompensa premia la respuesta final boxeada correcta, pero no hay evaluación pública de precisión.
- El uso de un juez G1 para etiquetar pasos introduce dependencia de un evaluador automático cuyos sesgos pueden haberse transferido al modelo.
- El presupuesto de entrenamiento de 30.463 tokens no equivale necesariamente a la longitud de contexto efectiva del modelo base; conviene verificar la configuración de RoPE y ventana antes de usarlo con contextos largos.
- El checkpoint es una copia bf16 de un guardado fp32 que puede no conservarse; no hay garantía de que exista una versión de mayor precisión.
- No se publican datos de sesgo, seguridad ni evaluaciones de toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v12-s50
- Checkpoint de partida (DPO): https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s60
- Repositorio del modelo base Qwen3 (referencia de familia): https://huggingface.co/Qwen
