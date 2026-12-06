# ikimyaii/Transformer-1.3B-semi-structured-ELSA-90pct-lam1e-3

## Resumen

Transformer-1.3B-semi-structured-ELSA-90pct-lam1e-3 es un modelo de lenguaje derivado de fla-hub/transformer-1.3B-100B al que se le ha aplicado una poda semi-estructurada del 90 % mediante el codigo oficial de ELSA (paper arXiv:2510.01650). El autor, ikimyaii, lo publica como baseline de referencia para otros modelos de la misma cuenta (los denominados EHWS). No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint podado que conserva la arquitectura original y los pesos densos en embeddings y lm_head.

La relevancia es metodologica: sirve para medir el coste real de una poda semi-estructurada por filas (cada fila de cada capa lineal podada conserva el mismo numero de pesos, el 10 % superior) frente a alternativas de poda no estructurada. El resultado es un modelo con 1.364.297.728 parametros almacenados y un 89,99 % de ceros en las capas podadas, con un deterioro muy acusado de la perplejidad respecto al modelo denso de partida.

El modelo requiere el paquete flash-linear-attention (import fla) y flash-attn para cargarse con AutoModelForCausalLM. No dispone de model card orientada a uso general, ni de datos de licencia, idiomas o pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base fla-hub/transformer-1.3B-100B), con poda semi-estructurada por filas en todas las capas lineales de los bloques |
| Parametros totales | 1.364.297.728 (checkpoint podado; el numero de pesos no nulos es aproximadamente el 10 % en las capas lineales podadas) |
| Parametros activos | no disponible (no es MoE; la poda es estructural, no de activacion condicional) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento de poda uso secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en bf16/fp16; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | fla-hub/transformer-1.3B-100B |
| Esparsidad medida | 0,8999 en las capas podadas (168 capas verificadas) |
| Tamano del repositorio | 5,5 GB |

## Arquitectura y entrenamiento

El modelo parte de fla-hub/transformer-1.3B-100B, un transformer de 1,3 mil millones de parametros. Sobre el se aplica el procedimiento de poda de ELSA usando su main.py oficial con la configuracion del run HGRN-1.3B al 80 % de ELSA, sin cambios entre modelos y niveles de esparsidad: 4.096 pasos ADMM, un paso z cada 32 pasos, batch 1 con acumulacion de 8, learning rate 2e-4, lambda 1e-3 (variante de ajuste de penalizacion del autor, frente al 0,01 de ELSA), precision bf16 y 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizer del propio modelo, semilla 0. El run completo tardo 4,43 horas en una A100 de 40 GB.

La poda es semi-estructurada por filas: se usa la proyeccion row-wise del codigo de ELSA (--admm_comparison_group=row), de modo que cada fila de cada capa lineal podada conserva exactamente el mismo numero de pesos (el 10 % superior). Todas las capas lineales dentro de los bloques se podan; embeddings y lm_head permanecen densos. El paper de ELSA no reporta esta configuracion concreta, y el autor indica que anadio el codigo que habilita la opcion. Como la esparsidad es uniforme por fila, el trabajo por fila queda perfectamente balanceado, lo que facilita implementaciones de kernels dispersos con carga homogenea. No se documenta ninguna fase de RLHF, DPO ni fine-tuning posterior a la poda.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base, sujeta al fuerte deterioro por la poda al 90 %.
- Razonamiento y codigo: no se documentan evaluaciones especificas; la perplejidad publicada sugiere una calidad muy degradada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Carga condicionada a dependencias: requiere flash-linear-attention y flash-attn.
- Interes principal como baseline de investigacion en poda y esparsidad, no como modelo de produccion.

## Casos de uso

- Baseline de investigacion en poda: sirve como referencia fija frente a la que comparar los modelos EHWS de la misma cuenta, ya que comparte exactamente el mismo procedimiento ADMM y la misma semilla.
- Estudio de esparsidad semi-estructurada por filas: permite analizar el equilibrio de carga por fila y validar kernels dispersos con trabajo homogeneo en las 168 capas podadas.
- Reproducibilidad de experimentos: el autor documenta hiperparametros, datos y tiempo de ejecucion (4,43 h en A100 40 GB), lo que facilita replicar el run.
- Analisis de degradacion por poda agresiva: con perplejidad de 124,12 en WikiText-2 frente a 9,77 del denso, es un caso de estudio del limite practico de la poda al 90 %.
- Evaluacion de pipelines ADMM: util para comparar variantes de penalizacion (lambda 1e-3 frente a 0,01) y su efecto en la calidad final.
- Pruebas de integracion con el ecosistema flash-linear-attention: sirve para verificar la carga con AutoModelForCausalLM y las dependencias fla/flash-attn en entornos controlados.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas de agente, dada la degradacion medida y la ausencia de datos de licencia e idiomas.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (sus conjuntos de test WikiText-2 y C4, formula propia, fp16), una sola ejecucion:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 9,77 | 14,65 |
| Este modelo (90 % semi-estructurado) | 124,12 | 98,25 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La esparsidad medida sobre estos pesos es 0,8999, y se verifico que cada fila de cada capa podada tiene el mismo numero de no nulos en las 168 capas comprobadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 5,5 GB en el repositorio; en bf16/fp16 los pesos densos rondan los 2,7 GB, aunque la mayoria de pesos podados son ceros. En la practica, la VRAM depende de si el runtime explota la esparsidad o mantiene los tensores densos.
- GPU recomendadas: A100 40 GB fue la usada para el entrenamiento de poda (4,43 h). Para inferencia, cualquier GPU con al menos 8-16 GB puede alojar los pesos en precision reducida si el runtime los mantiene densos.
- GPU de consumo: si cabe en tarjetas consumer de gama alta (RTX 3090, 4090, 4080) al tratarse de 1,3B parametros; no se documenta soporte en GPUs de gama baja.
- Opciones de despliegue: carga mediante AutoModelForCausalLM de Transformers con flash-linear-attention y flash-attn instalados. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; al no haber versiones GGUF, llama.cpp y Ollama no estan disponibles de forma directa.
- Latencia y throughput: no disponibles. La ventaja potencial de la esparsidad por filas (balanceo perfecto) solo se materializa con kernels dispersos especificos, que no se documentan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (90 % semi-estructurado) | 1,36B (10 % no nulos en capas lineales) | no disponible | 124,12 | no disponible | Hugging Face, safetensors |
| fla-hub/transformer-1.3B-100B (denso) | 1,3B | no disponible | 9,77 | no disponible | Hugging Face |
| Modelos EHWS de la misma cuenta (baseline declarado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria (modelos de 1,3B densos o podados de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad pasa de 9,77 a 124,12 en WikiText-2 y de 14,65 a 98,25 en C4, lo que indica una perdida sustancial de capacidad de modelado del lenguaje.
- Poda al 90 % con una unica ejecucion: el autor indica "single run", sin intervalos de confianza ni repeticiones, por lo que la varianza del resultado no esta caracterizada.
- Configuracion no reportada en el paper de ELSA: la proyeccion row-wise y el lambda 1e-3 son variantes del autor; no hay validacion externa de estos ajustes.
- Dependencias fragiles: requiere flash-linear-attention y flash-attn; sin ellos el modelo no se carga correctamente.
- Licencia no disponible: no se puede confirmar el uso comercial; el modelo base tampoco declara licencia en la informacion proporcionada.
- Idiomas no disponibles: se desconoce la cobertura linguistica real tras la poda.
- Riesgo de alucinacion elevado por la degradacion de perplejidad; no apto para produccion sin evaluacion adicional.
- Contexto no documentado: aunque el entrenamiento de poda uso secuencias de 2.048 tokens, no se especifica la ventana de contexto efectiva del modelo resultante.
- Sin versiones cuantizadas ni formatos GGUF: dificulta el despliegue en entornos consumer y en runtimes ligeros.
- Proposito de investigacion: el propio autor lo presenta como baseline para sus modelos EHWS, no como modelo de uso general.

## Enlaces

- Hugging Face: https://huggingface.co/ikimyaii/Transformer-1.3B-semi-structured-ELSA-90pct-lam1e-3
- Modelo base: https://huggingface.co/fla-hub/transformer-1.3B-100B
- Paper de ELSA: https://arxiv.org/abs/2510.01650
