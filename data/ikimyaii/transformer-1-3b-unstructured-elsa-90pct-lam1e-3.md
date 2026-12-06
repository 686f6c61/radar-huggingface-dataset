# ikimyaii/Transformer-1.3B-unstructured-ELSA-90pct-lam1e-3

## Resumen

Transformer-1.3B-unstructured-ELSA-90pct-lam1e-3 es un modelo de lenguaje de 1.364 millones de parametros derivado de fla-hub/transformer-1.3B-100B, publicado por el usuario ikimyaii en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un checkpoint podado (pruned) al 90 % de esparsidad no estructurada mediante ELSA, el algoritmo de poda por ADMM descrito en el paper arXiv:2510.01650. El modelo se distribuye como referencia base (baseline) para los modelos EHWS de la misma cuenta.

La relevancia de esta ficha es metodologica: documenta un experimento de poda agresiva sobre un transformer de 1.3B con atencion de la familia flash-linear-attention (FLA). El checkpoint conserva la arquitectura original, pero cada capa lineal de los bloques tiene aproximadamente el 90 % de sus pesos a cero, mientras que los embeddings y la lm_head permanecen densos. La esparsidad es no estructurada: se aplica un unico umbral de magnitud por capa, de modo que las filas acaban con distinto numero de no-ceros.

El resultado practico es un modelo con perplexity muy degradada respecto al denso (82,58 frente a 9,77 en WikiText-2; 62,80 frente a 14,65 en C4), por lo que debe interpretarse como un artefacto de investigacion para estudiar el comportamiento de ELSA y como punto de comparacion, no como un modelo listo para produccion. La model card no declara licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion flash-linear-attention (FLA); poda no estructurada por capas lineales |
| Parametros totales | 1.364.297.728 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento de poda usa secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Esparsidad | 0,9000 medida en los pesos podados (168 capas lineales podadas) |
| Modelo base | fla-hub/transformer-1.3B-100B |
| Tamano del repo | 5,5 GB |

## Arquitectura y entrenamiento

El modelo parte de fla-hub/transformer-1.3B-100B, un transformer de 1.3B parametros entrenado con 100B tokens y con capas de atencion implementadas en la libreria flash-linear-attention (FLA). Sobre ese checkpoint se aplica ELSA, un procedimiento de poda basado en ADMM (alternating direction method of multipliers) que impone un umbral de magnitud por capa. El resultado es una esparsidad no estructurada del 90 % en todas las capas lineales dentro de los bloques; embeddings y lm_head se mantienen densos.

El proceso de poda se ejecuto con el `main.py` oficial de ELSA y los ajustes del run HGRN-1.3B al 80 % del paper, sin cambios entre modelos y niveles de esparsidad: 4.096 pasos ADMM, paso z cada 32 pasos, batch 1 x 8 de acumulacion, learning rate 2e-4, lambda 1e-3 (en lugar del 0,01 del paper; se trata de una variante de ajuste de la penalizacion del autor), precision bf16, 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizer del propio modelo y semilla 0. El run completo tardo 4,75 horas en una unica A100 de 40 GB. No se aplico RLHF ni DPO: es un proceso de compresion post-entrenamiento, no de alineamiento.

Una particularidad tecnica relevante es que las filas no quedan equilibradas: en las 168 capas podadas, la fila mas densa tiene de media 4,78 veces los no-ceros de la fila media (peor capa: 9,52 veces). Esto implica que la esparsidad efectiva por fila varia mucho y que el checkpoint no es directamente compatible con kernels de sparse GEMM que asumen patrones regulares.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base denso, aunque severamente degradada por la poda al 90 %.
- Razonamiento y conocimiento general limitados: la perplexity de 82,58 en WikiText-2 y 62,80 en C4 indica una calidad muy inferior al denso.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles (la model card no declara idiomas).
- No se documenta modo thinking, vision ni audio.
- Sirve como referencia reproducible para estudiar el efecto de ELSA y comparar con los modelos EHWS de la misma cuenta.

## Casos de uso

- Investigacion sobre poda: reproducir y analizar el comportamiento de ELSA a 90 % de esparsidad no estructurada sobre un transformer de 1.3B, usando este checkpoint como baseline frente a los modelos EHWS.
- Estudio de la relacion entre esparsidad y perplexity: comparar las cifras 82,58 (WikiText-2) y 62,80 (C4) con el denso (9,77 y 14,65) para cuantificar la perdida por nivel de poda.
- Analisis de desequilibrio de filas: inspeccionar la distribucion de no-ceros por fila (ratio medio 4,78x, peor capa 9,52x) para disenar esquemas de poda estructurada o semi-estructurada posteriores.
- Desarrollo de kernels sparse: usar el checkpoint como entrada para probar kernels de multiplicacion dispersa que toleren patrones no estructurados.
- Docencia y divulgacion: ilustrar en un curso o articulo el impacto real de la poda agresiva sin reentrenamiento sobre un modelo de 1.3B.
- Validacion de pipelines de evaluacion: verificar la implementacion del protocolo de evaluacion de ELSA (WikiText-2 y C4, fp16) contra las cifras publicadas.

## Benchmarks y rendimiento

Resultados de perplexity con el protocolo de evaluacion de ELSA (conjuntos de test WikiText-2 y C4, fp16), segun la model card:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (fla-hub/transformer-1.3B-100B) | 9,77 | 14,65 |
| Este modelo (90 % esparsidad) | 82,58 | 62,80 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: alrededor de 2,7 GB solo para pesos (1.364 millones de parametros), mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB para secuencias cortas.
- El checkpoint se almacena en safetensors de 5,5 GB, aunque los pesos podados contienen muchos ceros; no se documenta una version comprimida o sparse.
- GPU recomendadas: A100 40 GB (usada para el run de poda de 4,75 horas); para inferencia basta una GPU consumer con 8 GB o mas, como RTX 3060, 4060 o superiores.
- Cabe en GPU consumer, siempre que se instalen `flash-linear-attention` (`import fla`) y `flash-attn` para la capa de atencion.
- Opciones de despliegue: `AutoModelForCausalLM.from_pretrained(...)` con FLA instalado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint sparse.
- Latencia y throughput: no disponibles. La esparsidad no estructurada no garantiza aceleracion en hardware denso sin kernels especificos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Esparsidad | Perplexity WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 1,36B | no disponible | 90 % no estructurada | 82,58 | no disponible | Hugging Face |
| fla-hub/transformer-1.3B-100B (denso) | 1,36B | no disponible | 0 % | 9,77 | no disponible | Hugging Face |
| Modelos EHWS de ikimyaii | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de poda de terceros (por ejemplo, variantes de SparseGPT o Wanda) en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad severamente degradada: la perplexity pasa de 9,77 a 82,58 en WikiText-2 y de 14,65 a 62,80 en C4, lo que hace el modelo poco adecuado para generacion de texto en produccion.
- Esparsidad no estructurada con filas desequilibradas (ratio medio 4,78x, peor capa 9,52x): no es compatible con kernels sparse que asumen patrones regulares y no garantiza aceleracion.
- Requiere dependencias especificas (`flash-linear-attention` y `flash-attn`); sin ellas no carga correctamente.
- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier uso productivo.
- Idiomas no declarados: se desconoce la cobertura multilingue real.
- Riesgo de alucinacion elevado por la degradacion de los pesos podados.
- Resultados de una unica ejecucion (single run) y sin intervalos de confianza; la reproducibilidad depende de la semilla 0 y de la configuracion exacta de ELSA.
- No se documentan sesgos conocidos; al derivar de un modelo base no identificado en detalle, los sesgos de ese corpus podrian persistir.
- Modelo de investigacion: no debe usarse como sustituto del denso en aplicaciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/ikimyaii/Transformer-1.3B-unstructured-ELSA-90pct-lam1e-3
- Modelo base: https://huggingface.co/fla-hub/transformer-1.3B-100B
- Paper de ELSA: https://arxiv.org/abs/2510.01650
