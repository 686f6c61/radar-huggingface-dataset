# ash01825/qwen2.5-coder-7b-jp-imla-grpo

## Resumen

`ash01825/qwen2.5-coder-7b-jp-imla-grpo` es un ajuste fino del modelo base `Qwen/Qwen2.5-Coder-7B-Instruct` (7.615.616.512 parametros) realizado por el autor ash01825. El objetivo del ajuste es especializar el modelo en la escritura de un `sampler.py` funcional que implemente el metodo de muestreo de imagenes de Langevin implicito (JP-IMLA) descrito por Wang y Lu (2026) en el articulo arXiv:2611.09980. El entrenamiento consistio en un calentamiento LoRA de una epoca y 40 pasos de GRPO mediante `GRPOTrainer` de TRL con vLLM colocalizado, sobre seis tareas de entrenamiento de un entorno Harbor.

El modelo es relevante como caso de estudio de refinamiento por refuerzo (RL) aplicado a generacion de codigo cientifico en un dominio muy acotado: no busca mejoras generales de programacion, sino resolver tareas concretas de un verificador estricto. Los resultados held-out muestran una mejora de 0/12 a 6/12 tareas aprobadas respecto al modelo base, aunque el autor atribuye casi toda la ganancia al calentamiento LoRA y advierte de que la contribucion de GRPO es ruido estadistico con solo 12 muestras.

La licencia es Apache 2.0, los pesos se distribuyen en safetensors (checkpoint BF16 fusionado) y el repositorio ocupa 15.2 GB. El modelo esta especializado en el formato de prompt y las tareas de este entorno concreto, por lo que no debe esperarse una mejora general en programacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint BF16 fusionado en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros. El ajuste se realizo en dos fases. Primero, un calentamiento LoRA de una epoca con r = 32, alpha = 64 y tasa de aprendizaje 2.5e-4 sobre soluciones de referencia de las tareas `train-01` a `train-04` exclusivamente; las tareas `train-05`, `train-06` y todas las held-out permanecieron sin ver. Segundo, 40 pasos de GRPO con `GRPOTrainer` de TRL y vLLM colocalizado en una H100 80GB en Modal: 4 prompts por paso, 8 muestras por prompt, beta = 0.02 y tasa de aprendizaje 1e-5. El entrenamiento duro 44 minutos y costo aproximadamente 2.91 dolares. Las tres tareas completas de JP-IMLA se muestrearon cinco veces mas que las faciles.

La recompensa de entrenamiento incorpora credito parcial ademas del verificador estricto: en las tareas de TV se otorga credito por dispersion, patron de incertidumbre espacial, R-hat y distancia a la media de referencia, con la recompensa estricta contando un 30%. El credito por aprobar solo las comprobaciones gaussianas esta limitado a 0.3 para evitar que un sampler que ignore el termino TV se estabilice con una puntuacion aceptable. La recompensa de entrenamiento paso de 0.38 (media de los primeros 8 pasos) a 0.93 (ultimos 8), con una KL media de 0.008. El autor documenta explicitamente el riesgo de reward hacking y las salvaguardas: el verificador estricto asigna 0 a respuestas vacias, estimaciones TV-MAP repetidas, MAP con ruido coloreado y certificado falso de convergencia, y al sampler explicito del articulo con varianza inflada.

## Capacidades

- Generacion de codigo Python especializado en implementaciones de samplers de Langevin implicito (JP-IMLA) para el entorno Harbor asociado al articulo arXiv:2611.09980.
- Implementacion de `sampler.py` conforme a las ecuaciones de actualizacion del articulo de Wang y Lu (2026), incluyendo tareas gaussianas y de variacion total (TV).
- Manejo de operadores de la API del entorno, formas de `rfft2`, estados aleatorios por cadena y certificados de convergencia (R-hat, mapas de dispersion).
- Capacidad de razonamiento matematico aplicado a inferencia bayesiana y muestreo MCMC, limitada al dominio del articulo.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible (no se documenta modo thinking, vision ni audio).

## Casos de uso

- Generacion de samplers de Langevin implicito para tareas del entorno Harbor: el modelo produce un `sampler.py` que el verificador estricto evalua contra comprobaciones gaussianas y de variacion total; es adecuado porque fue entrenado especificamente sobre esas tareas y su formato de prompt.
- Reproduccion de resultados del articulo arXiv:2611.09980: util para investigadores que quieran generar implementaciones de referencia del metodo JP-IMLA y compararlas con las del articulo, dado que el modelo incorpora las ecuaciones de actualizacion en las notas de referencia del prompt.
- Estudio de refinamiento por refuerzo en codigo cientifico: sirve como caso practico de pipeline LoRA + GRPO con verificador estricto y recompensa con credito parcial, documentado con curvas de recompensa y logs de evaluacion.
- Evaluacion de reward hacking en entornos RL: el modelo y su verificador permiten reproducir los intentos de atajo documentados (TV-MAP repetido, MAP con ruido coloreado, sampler explicito con varianza inflada) y comprobar que el verificador estricto les asigna 0.
- Docencia y formacion en metodos MCMC: el modelo puede generar implementaciones didacticas de samplers gaussianos 48x48 con precondicionadores no vistos, tarea en la que el modelo aprobo 3/3 tras el calentamiento.
- Generacion de codigo para tareas de variacion total con desenfoque, ruido y prior nuevos: el modelo aprobo 3/3 tras GRPO en la tarea held-out de TV, lo que lo hace util para explorar variantes del sampler con terminos TV.
- Integracion en pipelines de evaluacion automatica: el modelo se puede cargar con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `torch_dtype="auto"`, `device_map="auto"`) y alimentar con el `instruction.md` de cada tarea para generar candidatos que el verificador puntua.

## Benchmarks y rendimiento

Resultados held-out con verificador estricto, temperatura 0.7, 3 muestras por tarea:

| Tarea held-out | Base | Warm-up | Warm-up + GRPO | Modelo frontier |
|---|---:|---:|---:|---:|
| 48x48 gaussiana, precondicionador no visto | 0/3 | 3/3 | 3/3 | 3/3 |
| 48x48 TV, nuevo desenfoque, ruido y prior | 0/3 | 2/3 | 3/3 | 2/3 |
| Algoritmo 1 (Picard, envolvente de Moreau) | 0/3 | 0/3 | 0/3 | 3/3 |
| 256x256 en GPU | 0/3 | 0/3 | 0/3 | 3/3 |
| **Total** | **0/12** | **5/12** | **6/12** | **11/12** |
| Greedy, tareas aprobadas | 0/4 | 2/4 | 2/4 | n/a |

Notas del autor: el modelo base nunca llego a las matematicas (uso `torch.zeros(..., generator=)`, llamo a operadores con argumentos faltantes, errores de forma en `rfft2` e importo modulos inexistentes). El calentamiento corrigio la mayoria de esos fallos y explica casi toda la ganancia. Tras GRPO, las salidas greedy en tareas held-out son identicas a las del calentamiento; la diferencia es una muestra adicional aprobada en la tarea de TV, que el autor considera ruido con 12 muestras. El modelo falla dos tareas: en el Algoritmo 1 obtiene mal la forma de medio espectro de `rfft2` (17 frente a 32); en la tarea 256x256 reutiliza un unico estado aleatorio para todas las cadenas, de modo que todas salen identicas y la dispersion falla la puerta (0.33 frente al rango permitido 0.6-2.5). En la tarea held-out de TV, la respuesta greedy del modelo entrenado tiene R-hat 1.002 y un mapa de desviacion con correlacion 0.84 con la referencia tras suavizado 3x3 (0.49 en bruto); su dispersion es 0.72 frente a una referencia de 0.88, aproximadamente un 19% estrecha, dentro de la puerta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7.615.616.512 parametros en BF16 el peso ocupa aproximadamente 15.2 GB, por lo que se requiere al menos ese margen mas memoria para activaciones y cache KV.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una H100 80GB en Modal.
- Cabe en GPU consumer: no disponible de forma explicita; el checkpoint BF16 de 15.2 GB no cabe en GPUs consumer de 8-12 GB sin cuantizacion, y no se documentan cuantizaciones GGUF.
- Opciones de despliegue: carga con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `torch_dtype="auto"`, `device_map="auto"`); durante el entrenamiento se uso vLLM colocalizado con TRL. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ash01825/qwen2.5-coder-7b-jp-imla-grpo | 7.615.616.512 | no disponible | 6/12 | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7.615.616.512 | no disponible | 0/12 | apache-2.0 | Hugging Face |
| Modelo frontier (no identificado) | no disponible | no disponible | 11/12 | no disponible | no disponible |

El modelo base y el ajustado comparten arquitectura y numero de parametros; la diferencia es el calentamiento LoRA y el GRPO sobre las tareas del entorno. El modelo frontier, ejecutado a traves de la plantilla Codex de Maritime como una sola llamada de chat sin herramientas, obtiene 11/12 pero no permite fijar temperatura y su unico fallo devolvio codigo sin la funcion requerida.

## Limitaciones y advertencias

- El modelo esta especializado en las tareas y el formato de prompt de este entorno; el autor advierte explicitamente de que no debe esperarse una mejora general en programacion.
- La contribucion de GRPO es debil: con 12 muestras held-out, la diferencia entre calentamiento y calentamiento + GRPO es una sola muestra, que el autor califica de ruido. Se necesitaria un entrenamiento mas largo y mas muestras para afirmar que GRPO ayudo.
- El modelo falla dos de las cuatro tareas held-out: el Algoritmo 1 (forma de medio espectro de `rfft2`, 17 frente a 32) y la tarea 256x256 en GPU (reutiliza un unico estado aleatorio para todas las cadenas, dispersion 0.33 frente al rango permitido 0.6-2.5).
- Riesgo de reward hacking: la recompensa de entrenamiento incluye credito parcial; el autor documenta las salvaguardas del verificador estricto, pero el riesgo persiste en entornos con recompensas parciales.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible de forma especifica; el modelo base cometio errores de API y de formas en `rfft2` antes del calentamiento.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: licencia Apache 2.0, sin restricciones adicionales documentadas en la model card.
- Caveat para produccion: el modelo no debe desplegarse como asistente de programacion general; su uso previsto es la generacion de `sampler.py` para las tareas del entorno Harbor asociado al articulo arXiv:2611.09980.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash01825/qwen2.5-coder-7b-jp-imla-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset del entorno de entrenamiento: https://huggingface.co/datasets/ash01825/neurips26-rl-jp-imla-2611.09980
- Articulo de referencia: https://arxiv.org/abs/2611.09980v1
- Repositorio de codigo y logs: https://github.com/ash01825/repro-2611-09980
- Space de reproduccion: https://huggingface.co/spaces/ash01825/neurips26-repro-2611.09980
