# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5` es una rama experimental de SR2-NP-L8-LN0, un modelo de lenguaje de 8 capas del proyecto SemSimula (autor `dimitarpg13`) que no usa bloques de atencion: es un modelo de lenguaje de tipo lagrangiano, con un potencial escalar y una dinamica de integracion exacta ("conservative language model", "non-transformer", "no-attention-block"). El modelo se entrenó sobre Skylion007/openwebtext y tiene 384 dimensiones de modelo, 8 capas y un checkpoint derivado del base SR2-NP-L8-LN0 en el paso 22.500, entrenado hasta el paso 32.500.

El objetivo concreto de esta rama es convertir el número de pasos de profundidad (`depth_walk`) en un "mando" (knob): con los mismos pesos se puede recorrer la pila de capas 1 a 7 en N pasos, de modo que N=7 reproduce el modelo base y cualquier otro N recorre los mismos pesos de forma más fina o más gruesa. El resultado declarado es que el modelo "coarsena" con elegancia: entre 4 y 28 pasos la perplejidad se mantiene a 0,016 nats o menos del modelo base, salvo en N=7 (el recuento base, que el objetivo no recorre), con 4 pasos penalizando un 1,6% en perplejidad.

Es relevante ahora porque es un estudio de ablación de mecanismos con pre-registro ("ladder-study", "pre-registered", "live-gradients", "generation-3"), no un modelo de propósito general: sirve para investigar si una única matriz de pesos puede ejecutarse en profundidades variables con un coste conocido, y para comparar esa idea con enfoques de transformers como LayerDrop o LayerSkip. El modelo tiene 277 descargas y 0 likes en el momento de la consulta, y su tamaño de repositorio es de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo lagrangiano conservativo con potencial escalar anisotropo gaussiano, integrador exacto (baobab/baoab, cFC), geometria riemanniana con geodésicas de Jacobi, espacio de Fock |
| Parametros totales | no disponible (el nombre indica d=384 y 8 capas; el recuento exacto de parametros no aparece en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch; no se citan GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint de PyTorch (libreria `pytorch`) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje "conservative" o lagrangiano, no un transformer: no hay bloque de atencion ni pares de fuerza ("no-attention-block", "no-pair-force"). Los tokens se mueven en un espacio de estados bajo un potencial escalar anisotropo gaussiano, con un integrador exacto de tipo BAOAB y una formulacion de espacio de Fock; la geometria se describe mediante geodésicas riemannianas con métrica de Jacobi. El modelo tiene 384 dimensiones y 8 capas, con una proyeccion LayerNorm unicamente en la capa 0.

El entrenamiento parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y continúa hasta el paso 32.500 sobre los mismos lotes. Cada paso del optimizador recorre cada lote dos veces: una caminata fina de 14 pasos que proporciona la pérdida de entrenamiento, y una caminata gruesa de 4 o 5 pasos cuya pérdida de lenguaje se pondera por 0,3 y se suma a su divergencia KL respecto de la caminata fina, sin propagar gradiente a la caminata fina. La capa 0 mantiene su paso entrenado y el tiempo de profundidad de las capas 1 a 7 se recorre en N pasos, con el codigo de profundidad interpolado en el tiempo de profundidad. El conjunto de datos es Skylion007/openwebtext, con presupuesto de tokens emparejado ("matched-token-budget") y metrica de evaluación de perplejidad. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Mando de profundidad variable (`depth_walk`): el número de pasos sobre las capas 1 a 7 puede fijarse a voluntad; de 4 a 28 pasos el modelo mantiene calidad de perplejidad cercana (0,016 nats o menos) salvo en N=7.
- Ejecucion con un unico conjunto de pesos a distintas profundidades, útil para estudios de coste-calidad y de eficiencia de capas.
- Modelo de investigacion para mecanismos de "early exit" y "variable depth" sin bloques de atencion.
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio, tool calling, function calling ni agentes.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Investigacion de profundidad variable y salida temprana: el modelo permite recorrer las mismas capas en 4, 5, 10, 14, 21 o 28 pasos y medir perplejidad y energia cinetica, lo que sirve para estudiar si un modelo puede ejecutarse con menor profundidad sin retrenamiento.
- Benchmark de integradores y dinamica lagrangiana: al ser un modelo conservativo con integrador BAOAB y potencial escalar, se puede usar para comprobar la estabilidad de la dinámica de estados y la invariancia bajo refinamiento de la pila de capas.
- Estudio de ablacion de mecanismos (pre-registrado): la rama esta disenada como brazo de un ladder de experimentos, de modo que se usa para contrastar hipotesis sobre la interpolacion del codigo de profundidad y sobre el agujero en N=7.
- Comparacion con transformers con LayerDrop y LayerSkip: sirve como referencia no-transformer para medir si la idea de ejecutar con menos capas se obtiene también en arquitecturas sin atencion.
- Evaluacion de perplejidad en OpenWebText: el modelo se evalua con 12 lotes de 4 x 512 tokens de validacion en la celda 6b-7 del cuaderno de diagnostico, lo que permite reproducir la curva de perplejidad frente a N.
- Produccion de tesis y articulos: los pesos y el codigo de reproduccion permiten regenerar las tablas de perplejidad y energia cinetica del estudio de profundidad variable.

## Benchmarks y rendimiento

Perplejidad en el mejor checkpoint (paso 31.000), leida en CPU sobre 12 lotes de 4 x 512 tokens de validacion de la celda 6b-7:

| Pasos N sobre capas 1 a 7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Este modelo, perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| SR2-NP-L8-LN0, perplejidad | 66,70 | 53,42 | 48,58 | 50,27 | 51,02 | 51,40 | 52,35 |
| Este modelo sobre SR2-NP-L8-LN0 en 7 pasos, nats | 0,016 | 0,008 | 0,021 | 0,002 | 0,002 | 0,003 | 0,005 |
| Este modelo, energia cinetica | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |
| SR2-NP-L8-LN0, energia cinetica | 0,389 | 0,619 | 0,774 | 0,856 | 0,837 | 0,771 | 0,735 |

De la model card se extraen además: a 4 pasos el coste es del 1,6% en perplejidad; a 5 pasos, del 0,8%; de 10 a 28 pasos la caminata es invariante bajo refinamiento de toda la pila (todas las cuentas a 0,005 nats o menos de la caminata del modelo base); y el agujero en N=7 se mide en 2,15% respecto del modelo base. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,3 GB, por lo que el checkpoint cabe en una GPU de consumo; no se publica una estimación de VRAM de inferencia.
- GPU recomendadas: no disponible; el autor reporta evaluación en CPU.
- Cabe en GPU de consumo: sí, por tamaño del repositorio (0,3 GB), aunque el modelo se describe como no transformer y requeriría el código de construccion de la arquitectura.
- Opciones de despliegue: PyTorch puro (libreria `pytorch`); no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se mide el ahorro de tiempo al reducir pasos, aunque el autor señala que el embedding y la cabeza de lectura no se reducen, de modo que el ahorro en tiempo es menor que el ahorro en pasos de capa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SR2-NP-L8-LN0 rama KB) | no disponible (d=384, 8 capas) | no disponible | perplejidad 48,67 a 14 pasos | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8-LN0 (base) | no disponible (d=384, 8 capas) | no disponible | perplejidad 48,58 a 7 pasos | CC-BY-4.0 | Hugging Face |
| LayerDrop (transformer, referencia de la model card) | no disponible | no disponible | no disponible | no disponible | paper arXiv:1909.11556 |
| LayerSkip (transformer, referencia de la model card) | no disponible | no disponible | no disponible | no disponible | paper arXiv:2404.16710 |

La model card advierte que los transformers entrenados con LayerDrop o LayerSkip también ejecutan menos capas con una perdida pequena, y que no se entreno ningún transformer con este objetivo; no se presenta una comparacion cuantitativa con ellos.

## Limitaciones y advertencias

- Modelo de investigacion, no de propósito general: no se documentan capacidades fuera de la generacion de texto en ingles.
- Sesgos conocidos: no disponibles; el entrenamiento usa OpenWebText, con los sesgos habituales de ese corpus, pero no se detallan analisis.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de fidelidad ni de seguridad.
- Limitacion de idioma: solo ingles.
- Limitacion del mando de profundidad: el valor `depth_walk` no se guarda con los pesos; si se deja a `None`, el modelo ejecuta la caminata entrenada de 7 pasos, que es justamente el recuento que el objetivo no recorre y donde el modelo pierde un 2,15%. Evitar 6 y 7 pasos; para presupuestos intermedios, mezclar cuentas.
- Requisito tecnico: `reencode_velocity = True` es el valor por defecto y la caminata es incorrecta sin él.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; no hay restricciones adicionales documentadas, pero el modelo procede de un experimento de investigacion sin garantias de calidad.
- Caveat de produccion: el ahorro de tiempo al reducir pasos no esta medido y es menor que el ahorro en pasos de capa, porque el embedding y la cabeza de lectura no se reducen.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo base SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Coleccion "variable-depth": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Cuaderno de diagnostico del ladder: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Teoria del mando de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_knob_theory/
- Paper LayerDrop: https://arxiv.org/abs/1909.11556
- Paper LayerSkip: https://arxiv.org/abs/2404.16710
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
