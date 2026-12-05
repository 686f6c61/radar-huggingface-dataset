# ikimyaii/Transformer-1.3B-semi-structured-ELSA-80pct

## Resumen

Transformer-1.3B-semi-structured-ELSA-80pct es un modelo de lenguaje derivado de fla-hub/transformer-1.3B-100B al que se le ha aplicado una poda semi-estructurada del 80 % mediante el codigo oficial de ELSA (paper arXiv:2510.01650). El autor, ikimyaii, lo publica como baseline de referencia para los modelos EHWS de su misma cuenta. El resultado es un transformer de 1.364 millones de parametros en el que cada capa lineal de los bloques conserva exactamente el 20 % de sus pesos (los de mayor magnitud por fila), mientras que los embeddings y la cabeza de salida (lm_head) permanecen densos.

La relevancia del modelo es metodologica mas que de uso directo: demuestra como aplicar la proyeccion por filas de ELSA (`--admm_comparison_group=row`) para obtener una sparsezidad semi-estructurada con carga por fila perfectamente equilibrada, lo que facilita el despliegue en hardware que exige patrones regulares de sparsezidad. No obstante, el coste en calidad es severo: la perplejidad pasa de 9,77 a 31,77 en WikiText-2 y de 14,65 a 32,28 en C4.

El modelo base es un transformer de 1.3B entrenado sobre 100B tokens por el equipo FLA (flash-linear-attention), y este checkpoint se obtiene tras 4,49 horas de poda ADMM en una A100 de 40 GB. Se distribuye unicamente en safetensors, sin licencia declarada ni idiomas especificados, y requiere `flash-linear-attention` y `flash-attn` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de fla-hub/transformer-1.3B-100B), con poda semi-estructurada ADMM |
| Parametros totales | 1.364.297.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento de poda usa secuencias de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/fp16 segun el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Sparsezidad | 80 % semi-estructurada por filas (0,7998 medido), embeddings y lm_head densos |
| Tamano del repo | 5,5 GB |
| Modelo base | fla-hub/transformer-1.3B-100B |

## Arquitectura y entrenamiento

El modelo parte de un transformer denso de 1.3B parametros entrenado por FLA sobre 100B tokens. Sobre ese checkpoint se aplica el codigo oficial de ELSA con los mismos hiperparametros del run HGRN-1.3B @80 % del paper: 4.096 pasos ADMM, paso z cada 32 pasos, batch 1 con 8 acumulaciones, learning rate 2e-4, lambda 0,01, precision bf16 y 32.768 secuencias de C4 de 2.048 tokens tokenizadas con el tokenizador del propio modelo, semilla 0. La poda afecta a todas las capas lineales dentro de los bloques (168 capas verificadas) y deja intactos embeddings y lm_head.

La innovacion clave es la proyeccion por filas (`--admm_comparison_group=row`), que fuerza a que cada fila de cada capa podada conserve el mismo numero de pesos no nulos (el 20 % superior). Esto produce una sparsezidad semi-estructurada con trabajo por fila perfectamente balanceado, lo que simplifica los kernels de inferencia dispersa. El autor senala que el paper de ELSA no reporta esta configuracion concreta y que el codigo que habilita la opcion es una aportacion propia sobre el codigo oficial. No se menciona RLHF, DPO ni ajuste fino posterior a la poda.

## Capacidades

- Generacion de texto autoregresiva propia de un transformer de 1.3B, limitada por el deterioro de calidad tras la poda al 80 %.
- Razonamiento y conocimiento general heredados del modelo base, aunque degradados de forma significativa (perplejidad casi triplicada en WikiText-2).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- No dispone de modo thinking, vision ni audio.
- Su valor practico principal es servir de baseline reproducible para experimentos de poda semi-estructurada y para validar kernels de sparsezidad.

## Casos de uso

- Baseline de investigacion en poda: sirve como referencia fija contra la que comparar los modelos EHWS del mismo autor y otras tecnicas de sparsezidad, gracias a que los hiperparametros de ELSA estan documentados y son reproducibles.
- Validacion de kernels de sparsezidad semi-estructurada: al tener cada fila el mismo numero de no nulos (168 capas verificadas), permite medir el rendimiento real de kernels que explotan patrones regulares por fila sin desbalanceo.
- Reproduccion de experimentos ADMM: el run completo (4.096 pasos, 4,49 horas en A100 40 GB) esta descrito con detalle suficiente para replicar la poda sobre el mismo checkpoint base.
- Estudio del trade-off calidad-compresion: la tabla de perplejidad (9,77 frente a 31,77 en WikiText-2) ofrece un punto de medida concreto para analizar cuanto degrada una poda del 80 % por filas.
- Pruebas de carga y compatibilidad de ecosistema: util para verificar la integracion de `flash-linear-attention` y `flash-attn` con `AutoModelForCausalLM.from_pretrained` en pipelines de evaluacion.
- Docencia y divulgacion sobre compresion de modelos: ejemplo autocontenido de como la poda semi-estructurada afecta a un transformer de 1.3B con un coste computacional acotado (una sola GPU A100 de 40 GB).

## Benchmarks y rendimiento

Perplejidad segun el protocolo de evaluacion de ELSA (WikiText-2 y C4 de test, fp16, una sola ejecucion):

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 9,77 | 14,65 |
| Este modelo (80 % semi-estructurado) | 31,77 | 32,28 |

Sparsezidad medida en estos pesos: 0,7998. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, los 1.364 millones de parametros ocupan aproximadamente 2,7 GB de pesos; con cache KV y overhead de runtime, el consumo real sera mayor y depende de la longitud de contexto (no documentada).
- GPU recomendadas: el autor entreno la poda en una A100 de 40 GB; para inferencia basta con GPUs mas modestas, aunque no se publican mediciones.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas en fp16, y en menos memoria con cuantizacion, aunque no hay datos oficiales de cuantizacion ni de consumo real.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM.from_pretrained` con `flash-linear-attention` instalado (`import fla`) y `flash-attn` para la capa de atencion. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ELSA 80 %) | 1,3B | no disponible | 31,77 | no disponible | Hugging Face |
| fla-hub/transformer-1.3B-100B (denso) | 1,3B | no disponible | 9,77 | no disponible | Hugging Face |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciados como comparacion) |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoria.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad se multiplica por mas de tres en WikiText-2 (9,77 a 31,77) y por mas de dos en C4 (14,65 a 32,28); no es recomendable para tareas de generacion en produccion sin validacion previa.
- Licencia no declarada: no se especifica si permite uso comercial, por lo que debe tratarse como restringida hasta confirmacion del autor.
- Idiomas no especificados: se desconoce el soporte multilingue real del modelo base y de este checkpoint.
- Longitud de contexto no documentada: el entrenamiento de poda usa secuencias de 2.048 tokens, pero no se confirma la ventana efectiva del modelo.
- Dependencias fragiles: requiere `flash-linear-attention` y `flash-attn`, lo que limita su uso en entornos sin esas librerias o con versiones incompatibles.
- Riesgo de alucinacion: previsiblemente elevado por la perdida de capacidad tras la poda, aunque no se han publicado evaluaciones especificas.
- Sesgos: no documentados; se heredan los del modelo base y el dataset C4 usado en la poda.
- Resultados de una sola ejecucion y con protocolo propio de ELSA: no son directamente comparables con evaluaciones estandar de terceros.
- Configuracion de poda no reportada en el paper original: la validez de la comparacion con otros metodos queda condicionada a la reproducibilidad del codigo anadido por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Transformer-1.3B-semi-structured-ELSA-80pct
- Modelo base: https://huggingface.co/fla-hub/transformer-1.3B-100B
- Paper de ELSA: https://arxiv.org/abs/2510.01650
