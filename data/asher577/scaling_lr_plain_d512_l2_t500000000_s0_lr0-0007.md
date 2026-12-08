# asher577/scaling_lr_plain_d512_L2_t500000000_s0_lr0.0007

## Resumen

`scaling_lr_plain_d512_L2_t500000000_s0_lr0.0007` es un modelo de investigacion publicado por el usuario asher577 en Hugging Face. No es un modelo de proposito general, sino un artefacto experimental de un estudio sobre transformers con dispersidad en pesos (weight-sparse transformers), entrenado siguiendo el procedimiento descrito por Gao et al. (2025). El nombre codifica los hiperparametros del experimento: dimension del modelo 512, 2 capas, 500 millones de tokens de entrenamiento, semilla 0 y tasa de aprendizaje 0,0007.

El modelo es deliberadamente diminuto: 2 capas, dimension 512, dimension de cabeza 16, vocabulario de 4096 tokens y longitud de contexto de 512. Se entrena sobre el dataset SimpleStories tokenizado con el tokenizador SimpleStories-1.25M, un corpus de historias sinteticas simples pensado para experimentos controlados de escalado. Su relevancia no reside en capacidades de produccion, sino en servir como punto de datos en un barrido de escalado de la tasa de aprendizaje bajo restricciones de dispersidad.

No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado. El repositorio tiene un tamano de 0,0 GB y cero descargas, lo que confirma su naturaleza de experimento academico mas que de modelo distribuible para uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con dispersidad en pesos (weight-sparse transformer), procedimiento de Gao et al. (2025) |
| Parametros totales | no disponible (dimension 512, 2 capas, head dim 16, vocab 4096; el recuento exacto no se publica) |
| Parametros activos | no disponible (no es MoE; la dispersidad es en pesos, no en activaciones tipo MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.bin`) |
| Idiomas soportados | no disponible (entrenado sobre SimpleStories, corpus sintetico en ingles presumiblemente, no declarado) |
| Licencia | no disponible |
| Formato de pesos | `pytorch_model.bin` (state_dict de PyTorch) y `config.json` |

## Arquitectura y entrenamiento

El modelo es un transformer de 2 capas con dimension de modelo 512 y dimension de cabeza 16 (lo que implica 32 cabezas de atencion). Aplica dispersidad en pesos con una fraccion L0 objetivo de 0,01, es decir, se busca que solo el 1 % de los pesos sean no nulos, y ademas declara dispersidad en activaciones. El entrenamiento sigue el procedimiento de Gao et al. (2025), un trabajo sobre transformers con dispersidad en pesos; no se detalla en la model card si se emplean tecnicas adicionales como decodificacion especulativa, atencion lineal o mezclas de expertos.

El entrenamiento consume 500 millones de tokens del dataset `jacobcd52/simplestories-tokenized`, tokenizado con `SimpleStories/SimpleStories-1.25M` (vocabulario de 4096). La tasa de aprendizaje es 0,0007 y la semilla 0. No se documenta si hubo RLHF, DPO ni ninguna fase de alineacion; por el contrario, el diseno apunta a un experimento controlado de escalado de la tasa de aprendizaje en regimen de dispersidad, sin post-entrenamiento. El run de Weights & Biases esta enlazado en la model card para consultar curvas de perdida y detalles del barrido.

## Capacidades

- Generacion de texto a nivel de continuacion de historias simples, limitada al dominio de SimpleStories.
- Razonamiento y matematicas: no disponible; el modelo no ha sido evaluado ni entrenado para estas tareas.
- Codigo: no disponible; no hay evidencia de capacidad de programacion.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: no disponibles; el corpus de entrenamiento es sintetico y no se declara cobertura idiomatica.
- Capacidades especiales: ninguna documentada (sin modo thinking, sin vision, sin audio).

## Casos de uso

- Reproduccion de experimentos de escalado: el modelo sirve para replicar el barrido de tasa de aprendizaje de Gao et al. (2025) y comparar curvas de perdida frente a otras semillas y tasas; su nombre codifica exactamente la configuracion.
- Estudio de dispersidad en pesos: permite analizar como afecta una fraccion L0 de 0,01 a la calidad de un transformer pequeno entrenado sobre un corpus controlado.
- Baseline en investigacion sobre eficiencia: util como referencia de bajo coste para medir el impacto de tecnicas de poda o regularizacion en modelos de 2 capas.
- Docencia y divulgacion: ejemplo minimo y reproducible de un transformer con dispersidad, con configuracion y run de W&B publicos.
- Validacion de pipelines de entrenamiento: al ser pequeno y rapido de entrenar, sirve para probar infraestructura de tokenizacion, logging y checkpointing antes de escalar.
- Analisis de tokenizadores de vocabulario reducido: con 4096 tokens, permite estudiar el efecto de vocabularios pequenos en la calidad de generacion sobre SimpleStories.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2 capas y dimension 512, el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU. El recuento exacto de parametros no se publica, pero el orden de magnitud es de decenas de millones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas y en la mayoria de integradas.
- Opciones de despliegue: al ser un `state_dict` de PyTorch con una clase de modelo propia (SparseGPT segun la model card), requiere cargar la clase del repositorio; no hay soporte nativo documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `asher577/scaling_lr_plain_d512_L2_t500000000_s0_lr0.0007` | no disponible (2 capas, d=512) | 512 | no disponible | Hugging Face, 0 descargas |
| Otros runs del mismo barrido (mismo autor) | similares | 512 | no disponible | Hugging Face |
| Transformers pequenos de investigacion (p. ej. TinyStories/TinyLlama) | 1M-1B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparacion relevante es interna al barrido de escalado del propio autor, no frente a modelos de produccion.

## Limitaciones y advertencias

- Modelo de investigacion sin alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido incoherente o inapropiado.
- Dominio muy restringido: entrenado solo sobre SimpleStories, un corpus sintetico de historias simples; no generaliza a otros dominios.
- Contexto muy corto: 512 tokens, insuficiente para la mayoria de aplicaciones reales.
- Vocabulario reducido: 4096 tokens, lo que limita la cobertura lexica y la calidad en textos fuera del corpus.
- Riesgo de alucinacion: alto fuera del dominio de entrenamiento; no hay evaluaciones que lo cuantifiquen.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier uso productivo.
- Sin soporte de herramientas de despliegue estandar: requiere la clase de modelo del repositorio, lo que anade friccion de integracion.
- Repositorio vacio en la practica (0,0 GB, 0 descargas): puede que los pesos no esten realmente subidos o que el artefacto sea solo de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/asher577/scaling_lr_plain_d512_L2_t500000000_s0_lr0.0007
- Run de Weights & Biases: https://wandb.ai/asher577/scd_scaling/runs/sfkv1h1g
- Dataset: https://huggingface.co/datasets/jacobcd52/simplestories-tokenized
- Tokenizador: https://huggingface.co/SimpleStories/SimpleStories-1.25M
- Referencia: Gao et al. (2025), procedimiento de entrenamiento de transformers con dispersidad en pesos (enlace no disponible en la informacion proporcionada).
