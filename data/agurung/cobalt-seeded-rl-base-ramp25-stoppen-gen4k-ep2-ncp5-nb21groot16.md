# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21groot16

## Resumen

cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21groot16 es un checkpoint de aprendizaje por refuerzo (RL) obtenido mediante GRPO con OpenRLHF sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario agurung en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con RL aplicado directamente sobre el modelo base, sin semilla SFT previa, y guardado en el paso global 72 de una ejecución de RL denominada con el mismo identificador largo del repositorio.

El objetivo del entrenamiento es mejorar la generacion de codigo: la senal de recompensa es binaria (1.0 si el programa generado pasa los tests del problema, 0.0 en caso contrario), y el checkpoint se selecciona por ser el mejor hasta la fecha en pass@8 dentro de su ejecucion. El modelo conserva la arquitectura y el tamano del Qwen3-4B original (4.411.424.256 parametros segun los pesos en safetensors) y esta pensado para servir como referencia de un experimento de RL sobre tareas de codigo con dificultad controlada.

Su relevancia es acotada: se trata de un artefacto de investigacion con 15 descargas y sin likes, sin model card extendida sobre licencia o idiomas, y con metricas de evaluacion expresadas en una escala poco convencional (pass@1 = 6.3831, pass@8 = 9.8652) que no son porcentajes directos. Resulta util para quien quiera reproducir o comparar recetas de GRPO sobre Qwen3-4B, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Instruct-2507: un transformer decoder-only denso de aproximadamente 4.400 millones de parametros. El checkpoint no modifica la topologia, solo los pesos resultantes del proceso de RL. El entrenamiento se realizo con OpenRLHF usando el algoritmo GRPO con ventajas normalizadas por grupo y sin penalizacion KL, partiendo directamente del modelo base sin una fase de SFT intermedia.

La receta concreta incluye varios mecanismos de control de rollouts: 8 muestras por prompt, tamano de batch de rollout y de entrenamiento de 128, maximo de 4096 tokens nuevos por rollout, 2 episodios y learning rate constante de 1e-06 para el actor. Se aplica una penalizacion "stop-properly" que asigna recompensa -1.0 a las muestras truncadas (estilo ProRL, para evitar que el modelo aprenda a alargar respuestas sin resolver), y una penalizacion DAPO de sobrelongitud que suma hasta -0.25 de forma progresiva en los ultimos 1024 tokens antes del limite. El conjunto de datos es el denominado "cobalt-train ≤2/64 frontier": 1833 problemas de entrenamiento y 112 de validacion retenidos, seleccionados porque el modelo base los resolvia como maximo en 2 de 64 muestras bajo un escaneo de dificultad iid_canonical@64. La validacion se muestrea con temperatura 1.0.

## Capacidades

- Generacion de codigo: capacidad principal entrenada, con recompensa basada en pasar tests de programas generados.
- Razonamiento paso a paso orientado a resolver problemas de programacion (heredado de Qwen3-4B-Instruct-2507).
- Generacion de texto general: el checkpoint conserva el comportamiento del modelo base, aunque el RL se centro en codigo.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada; probablemente heredado del base, pero sin verificacion.
- Capacidades de agente y razonamiento multi-paso: no documentadas especificamente para este checkpoint.
- Capacidades multilingues: no disponibles; no se declaran idiomas en la model card.
- Modo thinking: no se menciona en la informacion proporcionada.

## Casos de uso

- Evaluacion de recetas de RL para codigo: sirve como punto de comparacion frente a otros checkpoints de la misma ejecucion o frente al base Qwen3-4B-Instruct-2507, midiendo pass@1 y pass@8 sobre el conjunto de validacion de 112 problemas.
- Generacion de programas en tareas de dificultad controlada: adecuado para problemas donde el modelo base acierta en muy pocas muestras de 64, que es exactamente el regimen para el que se entreno.
- Experimentos de ablacion sobre penalizaciones: al documentar stop-properly y DAPO overlong, permite estudiar el efecto de estas tecnicas sobre la longitud y la correccion de las respuestas.
- Reproduccion de pipelines OpenRLHF/GRPO: la model card detalla hiperparametros (8 muestras por prompt, batch 128, 4096 tokens, lr 1e-06) suficientes para replicar el setup en entornos de investigacion.
- Generacion de codigo asistida en local: con 4.400 millones de parametros, puede desplegarse en una GPU de consumo para pruebas de generacion de funciones y scripts, siempre que se acepte la falta de garantias de calidad frente a modelos mas grandes.
- Servicio de inferencia via vLLM: el autor documenta el comando `vllm serve` con la revision `main`, lo que facilita montar un endpoint compatible con text-generation-inference para pruebas internas.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de validacion del propio checkpoint sobre 112 problemas retenidos, con 8 muestras por problema y temperatura 1.0:

| Metrica | Valor reportado | Notas |
|---|---|---|
| pass@1 (insesgado, media de fraccion correcta por problema) | 6.3831 | Escala no aclarada en la model card |
| pass@8 (problema resuelto si alguna muestra es correcta) | 9.8652 | Escala no aclarada en la model card |
| eval_default_pass8 | 9.8652 | Criterio de seleccion del checkpoint ("best by pass@8") |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ni comparaciones con otros modelos en la model card. Los valores de pass@1 y pass@8 no se presentan como porcentajes, por lo que no deben interpretarse directamente como tasas de acierto sin la definicion exacta de la metrica.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9 GB solo para pesos (4.411 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB con contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 4,5-5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para desarrollo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 e incluso en GPUs de 12-16 GB si se cuantiza, siempre que se genere una conversion propia al no haber GGUF publicado.
- Opciones de despliegue: transformers (carga directa con revision `main`), vLLM (comando documentado por el autor) y, previa conversion, llama.cpp/Ollama. TGI aparece como tag del repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21groot16 | 4,41 B | no disponible | RL GRPO sobre Qwen3-4B para codigo | no disponible | Hugging Face, 15 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4,4 B | no disponible en esta ficha | Instruct generalista | Apache 2.0 (segun el modelo base, no verificado aqui) | Ampliamente disponible |
| Otros checkpoints de la misma ejecucion OpenRLHF | ~4,4 B | no disponible | Variantes de la misma receta GRPO | no disponible | Mismo autor en Hugging Face |

La comparacion con alternativas de la misma categoria (por ejemplo, otros modelos de 4B ajustados para codigo) no esta disponible en la informacion proporcionada: no hay benchmarks comunes ni datos de rendimiento de terceros en la model card.

## Limitaciones y advertencias

- Artefacto de investigacion: es un checkpoint intermedio (paso global 72) de una ejecucion de RL, no un modelo final pulido ni validado para produccion.
- Licencia no declarada: no se especifica licencia en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y contactar con el autor.
- Idiomas no declarados: no hay garantia de comportamiento multilingue mas alla del heredado del base.
- Riesgo de alucinacion: como cualquier modelo generativo de 4B, puede producir codigo plausible pero incorrecto; la recompensa binaria por tests no elimina este riesgo fuera del dominio de entrenamiento.
- Sesgo de dominio: entrenado sobre 1833 problemas de la "cobalt-train ≤2/64 frontier", un subconjunto de dificultad concreta; el rendimiento fuera de ese regimen puede degradarse.
- Metricas ambiguas: pass@1 = 6.3831 y pass@8 = 9.8652 no se presentan como porcentajes ni con definicion completa, lo que dificulta la comparacion directa con otros modelos.
- Sin cuantizaciones oficiales: no hay GGUF, AWQ ni GPTQ publicados; el despliegue en hardware limitado requiere conversion propia.
- Trazabilidad limitada: los logs estan en Weights & Biases (proyecto `eaiexp-paper-final`) y en una ruta local del autor, no en el repositorio, lo que complica la auditoria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp5-nb21groot16
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de entrenamiento): https://github.com/OpenRLHF/OpenRLHF
- Weights & Biases: proyecto `eaiexp-paper-final`, ejecucion `seeded_rl_base_ramp25_stoppen_gen4k-ep2-ncp5-nb21groot16` (enlace directo no disponible en la informacion proporcionada)
- Paper de GRPO: no disponible en la informacion proporcionada
- Paper de DAPO: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
