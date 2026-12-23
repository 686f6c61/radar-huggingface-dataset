# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5

## Resumen

SR2-NP-L8-LN0 arm KB (`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5`) es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por dimitarpg13 dentro del proyecto semsimula. No es un transformer: carece de bloque de atencion y modela la generacion de texto como la integracion de un sistema lagrangiano con potencial escalar y dinamica en espacio de Fock, con un integrador exacto (BAOAB) y geometria riemanniana (metrica de Jacobi). Tiene 8 capas y ancho de modelo d=384, entrenado sobre OpenWebText.

La rama KB parte del checkpoint completo de SR2-NP-L8-LN0 en el paso 22.500 y se entrena hasta el paso 32.500 con el mismo programa de batches. Su proposito concreto es convertir la profundidad de computo en un mando ajustable (`depth_walk`): los pasos de tiempo de las capas 1 a 7 se recorren en N pasos, de modo que un mismo conjunto de pesos pueda ejecutarse con distinto numero de pasos por token. El resultado principal es que el modelo tolera de forma gradual reducciones de 4 a 28 pasos (excepto en 7, el conteo nativo del modelo base), con una perdida de 1,6% en perplejidad a 4 pasos, mientras que las caminatas mas finas no aportan ganancias.

Es relevante ahora porque explora el control de coste de inferencia (variable depth / early exit) con un objetivo de entrenamiento distinto al de los transformers (LayerDrop, LayerSkip), y porque publica de forma pre-registrada y abierta los resultados negativos (el hueco en 7 pasos, la ausencia de mejora al refinar). Sus datos son de investigacion: no esta pensado como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservativa lagrangiana, no transformer (sin bloque de atencion); integrador exacto BAOAB en espacio de Fock con potencial gaussiano anisotropo y metrica de Jacobi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | Checkpoint de PyTorch (libreria pytorch); tamano del repo 0,3 GB |
| Capas | 8 (capa 0 con un paso propio; capas 1 a 7 recorridas con `depth_walk`) |
| Ancho del modelo | d = 384 |
| Pasos de profundidad (`depth_walk`) | N pasos sobre las capas 1 a 7; N = 7 corresponde al modelo base; evaluado de 4 a 28 pasos |
| Dataset | Skylion007/openwebtext |
| Metrica | Perplejidad |
| Descargas / likes | 244 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo forma parte de la familia SR2-NP-L8-LN0, un nucleo conservativo de ocho capas con proyeccion LayerNorm unicamente en la capa 0 (`LN0`) y sin fuerza entre pares (`no-pair-force`). La generacion de texto se plantea como la evolucion de un sistema fisico: cada token se mueve en un espacio de estados guiado por un potencial escalar anisotropo, y el avance sobre las capas se interpreta como tiempo de profundidad en capas, con `tau` como longitud de paso. El integrador BAOAB y la metrica de Jacobi (geodesicas riemannianas) definen la dinamica; el modelo es "fully conservative" y la energia cinetica se mide como suma de `||Δh||² / (d tau)` sobre los pasos posteriores a la capa 0.

La rama KB se entrena con un objetivo de dos caminatas por paso de optimizador: cada batch se recorre dos veces. La caminata fina (14 pasos) aporta la perdida de lenguaje; la caminata gruesa (4 o 5 pasos) aporta 0,3 veces su propia perdida de lenguaje mas la divergencia KL respecto de la caminata fina, sin gradiente hacia esta ultima. El codigo de profundidad se interpola en tiempo de profundidad, por lo que N = 7 reproduce el modelo base y cualquier otro N recorre los mismos pesos de forma mas fina o mas gruesa. El entrenamiento se realizo sobre batch de OpenWebText con asignacion de tokens emparejada (`matched-token-budget`) y etiquetas de pre-registro y estudio en escalera (`ladder-study`). No se documentan datos de contexto, numero de tokens de entrenamiento ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`), orientada a investigacion y evaluacion de perplejidad.
- Ejecucion a profundidad variable: el atributo `depth_walk` permite fijar N pasos sobre las capas 1 a 7 sin cambiar los pesos (de 4 a 28 pasos evaluados).
- Capacidad de mezclar conteos de pasos por token: por ejemplo, 5 pasos en tres de cada cinco entradas y 10 pasos en las dos restantes para un presupuesto medio de 8 pasos por capa.
- Recorrido con seguimiento de energia cinetica por token y por paso, usado por los autores como diagnostico mecanistico.
- No dispone de tool calling, function calling, razonamiento multi-paso como tal, vision, audio ni modo de pensamiento. La model card no declara capacidades de agentes ni de contexto largo.
- Soporte multilingue limitado a ingles segun el campo `language`.

## Casos de uso

- Investigacion sobre control de coste en inferencia: mediante `model.depth_walk` se puede evaluar el compromiso exacto entre numero de pasos por token y perplejidad sobre el mismo checkpoint, sin reentrenar; los autores reportan 0,8% de coste a 5 pasos y 1,6% a 4 pasos frente al modelo base a 7.
- Estudio de geometria y dinamica en modelos generativos: el registro de energia cinetica por paso permita analizar la trayectoria de cada token y verificar invariantes de refinamiento en capas, algo que un transformer no expone de forma directa.
- Reproduccion de estudios de ablacion pre-registrados: el checkpoint corresponde a un brazo concreto (KB) de una escalera experimental y puede contrastarse con los brazos KB1 a KB5 para comprobar que el hueco en 7 pasos aparece o no de forma sistematica.
- Protocolos de presupuesto de computo variable en servidores heterogeneos: la mezcla empirica de 5 y 10 pasos por token (48,85 de perplejidad frente a 49,63 a 7 pasos en su evaluacion) sirve como referencia de partida para politicas de profundidad adaptativa.
- Baselines en articulos sobre early exit y variable depth: por su naturaleza no-attention y su licencia CC BY 4.0 resulta util como referencia alternativa a LayerDrop y LayerSkip, con la advertencia de que los autores no reclaman superioridad sobre transformers.
- Docencia y divulgacion de modelos fisicamente informados: el codigo de ejemplo (ajustar `depth_walk`, activar `reencode_velocity`) y la interpretacion lagrangiana constituyen un caso de estudio compacto (repo de 0,3 GB) de un modelo de lenguaje fuera del patron transformer.
- Evaluacion de robustez a la coarsening: al ejecutar el modelo en 4 pasos se produce deliberadamente un regimen degradado controlado, util para comparar metodos de calibracion o de deteccion de degradacion en produccion antes de desplegar un esquema de profundidad adaptativa.

## Benchmarks y rendimiento

Los datos publicados corresponden a perplejidad y energia cinetica medidos en CPU sobre 12 batches de 4 x 512 tokens de validacion (celda 6b-7 del cuaderno diagnostico), en el paso 31.000, mejor checkpoints de ambos modelos (rama KB y su modelo base SR2-NP-L8-LN0).

| Pasos N sobre capas 1 a 7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo (KB), perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| SR2-NP-L8-LN0, perplejidad | 66,70 | 53,42 | 48,58 | 50,27 | 51,02 | 51,40 | 52,35 |
| Este modelo por encima del base a 7 pasos (nats) | 0,016 | 0,008 | 0,021 | 0,002 | 0,002 | 0,003 | 0,005 |
| Este modelo, energia cinetica | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |
| SR2-NP-L8-LN0, energia cinetica | 0,389 | 0,619 | 0,774 | 0,856 | 0,837 | 0,771 | 0,735 |

Lecturas clave segun la model card: las caminatas del modelo base a esos conteos se desvian entre 0,034 y 0,317 nats de su conteo entrenado, mientras que la rama KB se mantiene dentro de 0,016 nats del modelo base en todos los conteos salvo 7. El hueco respecto a la caminata propia de 14 pasos es de 0,0110 nats a 6 pasos, 0,0194 a 7, 0,0035 a 8, 0,0016 a 9, 0,0002 a 10 y 0,0003 a 12. La energia cinetica cae a 0,716 en 14 pasos frente a 0,837 del modelo base sin termino cinetico en el objetivo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas.

## Requisitos de hardware

- El tamano del repositorio es de 0,3 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU de consumo y se puede cargar en CPU; la evaluacion publicada se realizo en CPU.
- No se especifican parametros totales ni activos, de modo que la VRAM exacta no esta disponible; en la practica queda acotada por el tamano del repositorio y el area de activaciones para `d = 384` y contexto corto.
- GPUs recomendadas: no indicadas por el autor. Dada la naturaleza no-atencion del modelo y la ausencia de kernels optimizados publicados, no se recomienda asumir aceleracion de vLLM, TGI u Ollama.
- Opciones de despliegue: carga mediante PyTorch (`library_name: pytorch`), replicando el procedimiento de reproduccion del repositorio y fijando `model.depth_walk` y `model.reencode_velocity = True` antes de evaluar. No hay pesos GGUF ni safetensors documentados.
- Latencia y throughput: no disponibles; los autores senalan que el ahorro en tiempo es menor que el ahorro en pasos de capa porque el embedding y la cabeza de lectura no se reducen, y que no lo han medido.
- Advertencia practica: `depth_walk` no se guarda con los pesos; si se deja en `None`, el modelo ejecuta la caminata de 7 pasos entrenada, que es precisamente el conteo donde el objetivo falla (2,15% peor, 0,021 nats).

## Comparativa con modelos similares

No se dispone de resultados comparables publicados (MMLU, HumanEval, GSM8K u otros) para este modelo ni para alternativas de la misma categoria en la informacion proporcionada. Los unicos puntos de comparacion documentados son los metodos de reduccion de profundidad citados por el autor, que operan sobre transformers y no miden la misma metrica:

| Modelo / metodo | Arquitectura | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula SR2-NP-L8-LN0 arm KB (este) | Conservativa lagrangiana, 8 capas, d=384 | no disponible | Perplejidad 48,67-49,63 en N=4..28 (validacion propia) | CC BY 4.0 | Hugging Face (244 descargas) |
| SR2-NP-L8-LN0 (modelo base) | Conservativa lagrangiana, 8 capas, d=384 | no disponible | Perplejidad 48,58 en N=7; se degrada a 66,70 en N=4 | CC BY 4.0 | Hugging Face, coleccion variable-depth |
| LayerDrop (Fan et al., 2019) | Transformer con dropout de capas | no disponible | Evalua reduccion de capas con transformers; no comparable numericamente | no disponible | paper arXiv:1909.11556 |
| LayerSkip (Elhoushi et al., 2024) | Transformer con early exit y dropout de capas | no disponible | Evalua early exit en transformers; no comparable numericamente | no disponible | paper arXiv:2404.16710 |

La propia model card advierte que no se ha entrenado ningun transformer con este objetivo y que cabria esperar un comportamiento similar en transformers con LayerDrop o LayerSkip, por lo que la ventaja del diseno no se reclama.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion ("ladder study" pre-registrado, generacion 3 del proyecto semsimula): no esta orientado a uso en produccion pese a la licencia abierta.
- El objetivo de entrenamiento nunca recorre el conteo de 7 pasos, que es el nativo del modelo base; dejar `depth_walk` en `None` activa precisamente ese punto debil (2,15% peor, 0,021 nats frente al modelo base a 7 pasos). Los autores recomiendan evitar 6 y 7.
- Los conteos KB1 y KB3 de la escalera fallaron, ambos en 7 pasos; no hay garantia de comportamiento uniforme entre brazos.
- Es un modelo no transformer sin mecanismo de atencion, con `LN0` solo en la capa 0: falta evidencia publicada sobre generacion de texto real, instrucciones, razonamiento o codigo; las unicas metricas son perplejidad y energia cinetica sobre validacion de OpenWebText.
- Solo soporta ingles (`language: en`); no se documenta soporte multilingue.
- Longitud de contexto no disponible: no hay datos de ventana de contexto ni de degradacion fuera de contexto corto (evaluacion con 512 tokens por batch).
- No dispone de tool calling, agentes, vision ni modo de pensamiento; no se han publicado resultados en benchmarks de tareas.
- Riesgo de alucinacion no evaluado en la informacion disponible; al no existir evaluaciones de fidelidad o de seguridad, no se puede caracterizar.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero al ser un artefacto de investigacion sin garantias ni evaluaciones de seguridad, su uso comercial directo no esta respaldado por los datos del autor.
- El atributo `depth_walk` no se guarda con los pesos y `reencode_velocity` debe permanecer en `True` (valor por defecto); una carga incorrecta produce una caminata incorrecta.
- No se ha medido la latencia ni el ahorro real en tiempo de inferencia derivado de reducir `depth_walk`.
- El contenido de la model card esta truncado en la informacion disponible, por lo que pueden existir detalles adicionales de teoria y reproduccion no recogidos aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo base SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Coleccion variable-depth (generacion 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Repositorio de notas del articulo (celda 6b-7): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-7
- Teoria del mando de profundidad: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/dept
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
- Paper LayerDrop: https://arxiv.org/abs/1909.11556
- Paper LayerSkip: https://arxiv.org/abs/2404.16710
