# agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-vs30v11v

## Resumen

Este repositorio contiene un checkpoint de aprendizaje por refuerzo (RL) obtenido mediante OpenRLHF con el algoritmo GRPO sobre el modelo base Qwen3-4B-Instruct-2507, desarrollado por el usuario agurung. No se trata de un modelo nuevo entrenado desde cero, sino de un ajuste fino con RL aplicado directamente sobre el modelo base, sin semilla de SFT intermedia, orientado especificamente a la generacion de codigo correcto. El checkpoint corresponde al paso global 56 de la ejecucion denominada `seeded_rl_base_ramp25_stoppen_gen4k_ep2_ncp10_vs30v11v` y el autor lo identifica como el mejor checkpoint de esa ejecucion segun la metrica pass@8.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental de investigacion, con 11 descargas y sin likes, publicado bajo una licencia no especificada y sin datos de idiomas declarados. Su interes tecnico reside en la receta de RL empleada (GRPO sin penalizacion KL, penalizacion por truncamiento y penalizacion DAPO por respuestas largas) y en el conjunto de evaluacion empleado, conocido como "cobalt-train ≤2/64 frontier", formado por problemas de codigo que el modelo base resolvia como maximo en 2 de 64 muestras.

El modelo hereda la arquitectura y el tamano de Qwen3-4B-Instruct-2507: 4.411.424.256 parametros totales segun los pesos en safetensors, con un repositorio de 17,7 GB. La longitud de contexto no se declara en la informacion disponible, aunque por herencia del modelo base se corresponde con la de la familia Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se declaran variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (no declarados en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4,4 mil millones de parametros, y le aplica un ajuste por refuerzo directo sin fase previa de SFT ("no SFT seed"). El algoritmo empleado es GRPO con ventajas normalizadas por grupo y sin penalizacion KL respecto a la politica de referencia. La senal de recompensa es binaria y mide correccion de codigo: 1.0 si el programa generado pasa los tests del problema y 0.0 en caso contrario.

La receta incluye dos mecanismos de control de longitud: una penalizacion por truncamiento estilo ProRL que asigna recompensa -1.0 a las muestras truncadas, y una penalizacion DAPO sobre las respuestas que entran en los ultimos 1024 tokens antes del limite, con un incremento aditivo que llega hasta -0.25. Los hiperparametros declarados son 8 muestras por prompt, tamano de batch de rollout y de entrenamiento de 128, maximo de 4096 tokens nuevos por rollout, 2 episodios y tasa de aprendizaje del actor constante de 1e-06. El entrenamiento se realizo sobre 1833 problemas de entrenamiento y 112 de validacion, seleccionados por ser problemas que el modelo base resolvia en como maximo 2 de 64 muestras bajo un escaneo de dureza iid_canonical@64.

## Capacidades

- Generacion de codigo: capacidad central del ajuste, entrenado con recompensa binaria de correccion contra tests.
- Razonamiento de varios pasos orientado a resolver problemas de programacion.
- Generacion de texto general, heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling y function calling: no declarado en la model card; probablemente heredado del modelo base, pero no verificado en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no declaradas explicitamente.
- Capacidades multilingues: no declaradas.
- Capacidades especiales (modo thinking, vision, audio): no declaradas; el checkpoint no documenta ninguna.

## Casos de uso

- Generacion de codigo en pipelines de evaluacion: el checkpoint esta optimizado para producir programas que pasan tests, por lo que encaja en tareas de sintesis de codigo verificable con ejecucion automatica.
- Investigacion en RL para codigo: sirve como punto de partida o referencia para reproducir la receta GRPO con penalizaciones de truncamiento y DAPO descrita por el autor.
- Experimentos de ablation: al ser un checkpoint intermedio (paso 56) de una ejecucion concreta, es util para comparar el efecto de la fase de RL frente al modelo base sin RL.
- Generacion de soluciones en entornos de practica de programacion: puede emplearse para proponer soluciones a problemas de nivel competitivo o de entrevista tecnica, con validacion posterior por tests.
- Fine-tuning posterior: al estar en formato transformers con safetensors, puede servir de inicializacion para nuevos ciclos de RL o SFT.
- Servicio de inferencia experimental: el autor documenta el despliegue con vLLM, lo que permite montar un endpoint de pruebas para comparar calidad de codigo frente al base.
- Evaluacion de robustez de recompensas: util para estudiar como penalizaciones de longitud afectan a la calidad del codigo generado en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son las metricas de validacion sobre el conjunto retenido de 112 problemas, con 8 muestras por problema y temperatura 1.0:

| Metrica | Valor |
|---|---|
| pass@1 (insesgado, media de fraccion correcta por problema) | 2,4925 |
| pass@8 (problema resuelto si alguna muestra es correcta) | 4,9315 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores no son directamente comparables con pass@k convencionales, ya que proceden de un conjunto de problemas deliberadamente dificiles (los que el modelo base resolvia en 2 de cada 64 intentos) y se expresan en la escala interna del autor.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 9 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica, 16-24 GB para inferencia comoda con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, en torno a 3 GB de pesos, mas overhead.
- GPU recomendadas: A100 40/80 GB o H100 para servir con vLLM a concurrencia alta; RTX 4090 (24 GB) o L40S para inferencia en bf16 con una sola GPU.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 y en GPUs de 12-16 GB si se cuantiza, aunque no se publican pesos cuantizados en el repositorio.
- Opciones de despliegue: transformers (documentado por el autor con `AutoModelForCausalLM`), vLLM (`vllm serve ... --revision main`) y, por compatibilidad con el formato, TGI y llama.cpp/Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-vs30v11v | 4,41 B | no disponible | RL GRPO sobre codigo | no disponible | Hugging Face, 11 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | ~4,4 B | segun model card del base | SFT + preferencias, instrucciones generales | segun model card del base | Hugging Face, ampliamente usado |
| Qwen3-4B (base sin instruct) | ~4,4 B | segun model card del base | preentrenamiento | segun model card del base | Hugging Face |
| Checkpoints RL de codigo de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion de rendimiento con alternativas no es posible con los datos disponibles: el autor solo publica metricas sobre su propio conjunto de validacion, sin evaluacion cruzada con otros modelos.

## Limitaciones y advertencias

- Licencia no especificada: no hay garantia juridica para uso comercial; debe consultarse al autor o al modelo base antes de cualquier despliegue productivo.
- Artefacto experimental: es un checkpoint intermedio (paso 56) de una ejecucion de investigacion, no un modelo publicado y mantenido.
- Conjunto de entrenamiento y validacion muy reducidos (1833 y 112 problemas) y sesgados hacia problemas dificiles, lo que limita la generalizacion a otras distribuciones de codigo.
- Riesgo de sobreajuste a la senal de recompensa binaria: puede favorecer soluciones que pasan tests concretos sin ser necesariamente robustas o legibles.
- Riesgo de alucinacion y de codigo incorrecto en problemas fuera de la distribucion de entrenamiento; requiere validacion con tests en produccion.
- Idiomas no declarados: no hay confirmacion del comportamiento multilingue de este checkpoint concreto.
- Longitud de contexto no declarada en la model card; debe verificarse contra la del modelo base antes de usarlo con prompts largos.
- Sin datos de benchmarks estandar ni evaluacion de sesgos; no se recomienda su uso en aplicaciones sensibles sin auditoria previa.
- Trazabilidad limitada: las metricas dependen de la definicion interna del autor y no son comparables directamente con pass@k convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agurung/cobalt-seeded-rl-base-ramp25-stoppen-gen4k-ep2-ncp10-vs30v11v
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- OpenRLHF (framework de RL utilizado): https://github.com/OpenRLHF/OpenRLHF
- Registro de entrenamiento en Weights & Biases: proyecto `eaiexp-paper-final`, run `seeded_rl_base_ramp25_stoppen_gen4k_ep2-ncp10-vs30v11v` (no se proporciona URL directa)
- Repositorio de vLLM para despliegue: https://github.com/vllm-project/vllm
