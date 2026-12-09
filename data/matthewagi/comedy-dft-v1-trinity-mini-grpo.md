# matthewagi/comedy-dft-v1-trinity-mini-grpo

## Resumen

Comedy DFT v1 · Trinity Mini GRPO es un adaptador LoRA de generación de texto especializado en la escritura de monólogos cómicos en inglés (stand-up bits) a partir de una premisa o consigna de escritura. Lo desarrolla el usuario matthewagi y se construye sobre el modelo base arcee-ai/Trinity-Mini, un modelo de arquitectura MoE del que el adaptador hereda todas sus capacidades subyacentes. El adaptador no modifica los pesos del modelo base: se carga junto a él como un módulo adicional.

El adaptador se entrenó con GRPO (Group Relative Policy Optimization) sobre dos GPU A100, tomando como referencia humana a los cómicos Mitch Hedberg, John Mulaney y Taylor Tomlinson. La recompensa combinó longitud del contenido, n-gramas de tokens, eco gramatical, diversidad semántica y distancia de embeddings Qwen respecto a la referencia, con jueces separados para coherencia y seguimiento de instrucciones. El checkpoint publicado corresponde al paso 433 del optimizador.

Su relevancia es acotada: se trata de un experimento de alineación por refuerzo aplicado a una tarea creativa muy concreta, con cero descargas y cero likes en el momento de redactar esta ficha. Resulta útil como caso de estudio de entrenamiento con GRPO sobre un MoE y como ejemplo de adaptador de nicho, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base arcee-ai/Trinity-Mini) |
| Parametros totales | no disponible (adaptador de 2,3 GB; el recuento corresponde al modelo base) |
| Parametros activos | no disponible (el base Trinity-Mini es MoE con 128 expertos enrutados por capa en 30 capas MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización aplica al base) |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible para el adaptador; el modelo base se distribuye bajo OpenMDW-1.1 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout cero, aplicado sobre el modelo base arcee-ai/Trinity-Mini, un transformer con mezcla de expertos. La atención, los MLP densos y los expertos compartidos se entrenaron a rango 16, mientras que los 128 expertos enrutados de cada una de las 30 capas MoE se entrenaron a rango 2; la exportación de inferencia rellena esos tensores de expertos hasta rango 16 preservando su escalado. El adaptador debe cargarse junto a la revisión concreta del base usada en entrenamiento (commit cdb81e8).

El entrenamiento empleó GRPO sobre dos A100 con cuatro respuestas generadas por prompt. La recompensa combinó señales léxicas (n-gramas de tokens de longitudes 1 a 6), longitud, eco gramatical, diversidad semántica y una distancia MMD sobre embeddings de Qwen3-Embedding-8B respecto a un corpus de referencia de 242 bits de cómicos humanos. La evaluación de humor por pares se usó solo para medir, con peso cero en el entrenamiento. El historial de cambios documenta recalibraciones en los checkpoints 110, 165, 250 y 360; en el 360 el coeficiente MMD pasó de 183,04 a 20.336,31 y su tope por prompt se elevó de la mitad a la totalidad del rango de recompensa léxica. El checkpoint publicado está 73 actualizaciones de optimizador después de ese cambio.

## Capacidades

- Generación de texto creativo en inglés: escritura de monólogos de stand-up a partir de una premisa.
- Construcción de bits con estructura narrativa: planteamiento, desarrollo y remate, según los ejemplos de la model card.
- Imitación estilística de referencias cómicas humanas (Hedberg, Mulaney, Tomlinson) mediada por la recompensa de embeddings.
- Seguimiento de instrucciones de escritura con restricciones temáticas concretas.
- Generación de varias respuestas alternativas por prompt (el entrenamiento generó cuatro por consigna).
- Capacidades heredadas del base Trinity-Mini (razonamiento, código, tool calling, multilingüismo): no disponibles de forma verificable en esta ficha, ya que el adaptador está entrenado solo para la tarea cómica y en inglés.

## Casos de uso

- Generación de material para cómicos: el adaptador produce borradores de bits a partir de una premisa, útiles como punto de partida para un guionista que luego pule el texto.
- Pruebas de concepto de alineación con GRPO: sirve como referencia reproducible para estudiar cómo una recompensa basada en embeddings moldea el estilo de salida en un MoE.
- Generación de contenido humorístico para newsletters o blogs en inglés: bits cortos de una sola premisa que se pueden editar y publicar.
- Investigación sobre recompensas compuestas: el historial de recalibraciones (n-gramas, MMD, jueces de coherencia) documenta el efecto de cada señal y es material didáctico.
- Prototipado de asistentes de escritura creativa: integrado en un pipeline que reciba una premisa y devuelva varias alternativas para selección humana.
- Evaluación comparativa de adaptadores LoRA sobre el mismo base: al ser un adaptador pequeño (2,3 GB), permite intercambiarlo con otros adaptadores sobre Trinity-Mini sin recargar el base completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye cinco ejemplos cualitativos de salidas de los lotes 428 a 431, sin métricas numéricas de MMLU, HumanEval, GSM8K ni evaluaciones de humor con puntuación.

## Requisitos de hardware

- El adaptador pesa 2,3 GB en safetensors; la VRAM real la determina el modelo base Trinity-Mini, cuyo tamaño no se detalla en la información disponible.
- Entrenamiento documentado en dos GPU A100; no se especifica la VRAM exacta empleada.
- No hay datos sobre si el base cabe en GPU de consumo (RTX 4090, 3090, etc.); no disponible.
- Opciones de despliegue: carga del adaptador junto al base con las librerías de PEFT/Hugging Face Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comedy DFT v1 · Trinity Mini GRPO | LoRA sobre MoE | no disponible (adaptador 2,3 GB) | no disponible | no disponible (base OpenMDW-1.1) | Hugging Face, 0 descargas |
| arcee-ai/Trinity-Mini | MoE base | no disponible | no disponible | OpenMDW-1.1 | Hugging Face |
| Adaptadores LoRA cómicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo genera en inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- El estilo está fuertemente condicionado por tres cómicos estadounidenses concretos; puede reproducir tics y estructuras de esas referencias.
- Riesgo de alucinación y de generar afirmaciones falsas presentadas como anécdotas, algo especialmente delicado en contenido humorístico que imita experiencias personales.
- La licencia del adaptador no está declarada; la del base es OpenMDW-1.1, por lo que el uso comercial debe verificarse contra esa licencia y contra los términos del autor del adaptador.
- El adaptador exige cargarse sobre la revisión exacta del base usada en entrenamiento (commit cdb81e8); otras revisiones pueden degradar la calidad.
- El checkpoint es el paso 433 de un entrenamiento en curso según la model card; no hay garantía de estabilidad ni de que sea la versión final.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni validación externa.
- El humor generado puede incluir material sensible; no se documentan filtros de seguridad específicos para este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/matthewagi/comedy-dft-v1-trinity-mini-grpo
- Modelo base: https://huggingface.co/arcee-ai/Trinity-Mini
- Revisión del base usada en entrenamiento: https://huggingface.co/arcee-ai/Trinity-Mini/tree/cdb81e8130815fec299cccc8f8700004b8366e1e
- Licencia del modelo base: https://huggingface.co/arcee-ai/Trinity-Mini/blob/cdb81e8130815fec299cccc8f8700004b8366e1e/LICENSE
- Entorno de entrenamiento en Prime Intellect: https://app.primeintellect.ai/dashboard/environments/matthewagi/comedy-dft-v1
