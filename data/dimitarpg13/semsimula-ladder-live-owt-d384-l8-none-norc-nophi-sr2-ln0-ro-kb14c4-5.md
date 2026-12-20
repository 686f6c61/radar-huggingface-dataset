# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5

## Resumen

`semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5` es un modelo de lenguaje de investigacion desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula (generacion 3). Se trata de un modelo de lenguaje "conservativo" basado en un potencial escalar y mecanica lagrangiana, sin atencion (attention-free) y no transformer, entrenado sobre OpenWebText. El checkpoint corresponde a la rama "KB" del estudio en escalera (ladder study) sobre profundidad variable: parte del modelo base `SR2-NP-L8-LN0` en el paso 22.500 y se entrena hasta el paso 32.500 con un objetivo que camina la profundidad en N pasos.

La relevancia del modelo es metodologica: investiga si un unico conjunto de pesos puede ejecutarse con distinto numero de pasos de profundidad (de 4 a 28) manteniendo la calidad. El resultado principal es que el modelo "engrosa con gracia" (coarsens gracefully): a 4 pasos cuesta un 1,6 % de perplejidad frente al modelo base, y entre 10 y 28 pasos la caminata es invariante, aunque ningun refinamiento mejora al modelo base. El unico punto debil es N = 7 pasos (el conteo nativo del modelo base), donde queda un 2,15 % por detras.

El modelo tiene 8 capas, dimension oculta 384, licencia CC-BY-4.0 y solo soporta ingles. Es un artefacto de investigacion pre-registrada, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, attention-free; modelo de lenguaje conservativo con potencial escalar anisotropo gaussiano, mecanica lagrangiana y geometria riemanniana (metrica de Jacobi); integrador exacto BAOAB-CfC |
| Parametros totales | no disponible (dimension oculta d=384, 8 capas; tamano del repo 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint PyTorch (libreria `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una rama de `SR2-NP-L8-LN0`, el nucleo conservativo de ocho capas con proyeccion LayerNorm solo en la capa 0. La rama arranca del checkpoint completo del modelo base en el paso 22.500 y se entrena hasta el final de su calendario, el paso 32.500, sobre los mismos lotes. La capa 0 conserva su unico paso entrenado; el tiempo de profundidad de las capas 1 a 7 se recorre en N pasos, interpolando el codigo de profundidad en tiempo de profundidad, de modo que N = 7 corresponde al modelo base y cualquier otro N es el mismo conjunto de pesos recorrido mas fino o mas grueso.

Cada paso del optimizador recorre cada lote dos veces: una caminata fina de 14 pasos que aporta la perdida de entrenamiento, y una caminata gruesa de 4 o 5 pasos que aporta 0,3 veces su propia perdida de lenguaje mas su divergencia KL respecto de la caminata fina, sin gradiente hacia la caminata fina. El entrenamiento se realizo sobre el dataset `Skylion007/openwebtext` con presupuesto de tokens emparejado (matched-token-budget). La metrica de evaluacion es la perplejidad. El modelo emplea un potencial escalar anisotropo gaussiano, espacio de Fock, integrador exacto BAOAB-CfC y geodesicas riemannianas con metrica de Jacobi; no se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles (pipeline `text-generation`).
- Ejecucion con profundidad variable mediante el atributo `model.depth_walk` (N pasos sobre las capas 1 a 7), con la opcion `model.reencode_velocity = True` activada por defecto.
- Caminata de 10 o 14 pasos con calidad equivalente al modelo base (dentro de 0,002 nats).
- Caminata de 5 pasos (coste del 0,8 %) y de 4 pasos (coste del 1,6 %) para reducir pasos de capa.
- Mezcla de conteos entre dos valores (por ejemplo, 5 pasos en tres de cada cinco entradas y 10 en las otras dos) para presupuestos intermedios.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre profundidad adaptativa en modelos no transformer: el modelo permite medir el efecto de cambiar N pasos en inferencia sin reentrenar, gracias a la tabla de perplejidades por conteo publicada.
- Experimentos de ablacion de mecanismos: la rama forma parte de un estudio en escalera pre-registrado, util para reproducir comparaciones controladas de arquitectura.
- Evaluacion de modelos conservativos basados en energia: sirve como referencia para estudiar potenciales escalares e integradores exactos en generacion de texto.
- Presupuesto de computo variable en inferencia: con `depth_walk = 4` o `5` se reduce el numero de pasos de capa a cambio de un coste conocido de perplejidad (1,6 % y 0,8 %), util en entornos con restricciones de latencia.
- Estudio de invarianza bajo refinamiento: entre 10 y 28 pasos la caminata es invariante (dentro de 0,005 nats), lo que permite analizar estabilidad numerica del integrador.
- Docencia y formacion en fisica computacional aplicada a modelos de lenguaje: el codigo y las notas acompanantes documentan la teoria del "depth knob" y las metricas de energia cinetica.

## Benchmarks y rendimiento

Evaluacion en CPU en el paso 31.000 (mejor evaluacion de ambos modelos), sobre 12 lotes de 4 x 512 tokens de validacion (celda 6b-7 del cuaderno de diagnostico):

| Pasos N sobre capas 1 a 7 | 4 | 5 | 7 | 10 | 14 | 21 | 28 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Este modelo, perplejidad | 49,37 | 48,96 | 49,63 | 48,68 | 48,67 | 48,75 | 48,81 |
| SR2-NP-L8-LN0, perplejidad | 66,70 | 53,42 | 48,58 | 50,27 | 51,02 | 51,40 | 52,35 |
| Este modelo por encima de SR2-NP-L8-LN0 a 7 pasos, nats | 0,016 | 0,008 | 0,021 | 0,002 | 0,002 | 0,003 | 0,005 |
| Este modelo, energia cinetica | 0,610 | 0,627 | 0,617 | 0,712 | 0,716 | 0,677 | 0,660 |
| SR2-NP-L8-LN0, energia cinetica | 0,389 | 0,619 | 0,774 | 0,856 | 0,837 | 0,771 | 0,735 |

Datos adicionales de la model card: el agujero de calidad del modelo se concentra en 6-7 pasos (0,0110 y 0,0194 nats respecto de su propia caminata de 14 pasos); a 8 pasos es de 0,0035 nats, a 9 de 0,0016, a 10 de 0,0002 y a 12 de 0,0003. La mezcla de 5 y 10 pasos con presupuesto de 8 pasos de capa por token da 48,85 frente a 49,63 a 7 pasos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano del repo es de 0,3 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; la evaluacion se realizo en CPU.
- Cabe en GPU de consumo: si, dado el tamano del checkpoint (0,3 GB).
- Opciones de despliegue: no se documentan (no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI); el uso indicado es PyTorch con construccion manual del modelo y carga del checkpoint.
- Latencia y throughput: no disponibles; el ahorro de tiempo con menos pasos de capa es menor que el ahorro en pasos de capa porque el embedding y la cabeza de lectura no se reducen, y no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (validacion propia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (rama KB, depth knob) | no disponible (d=384, 8 capas) | no disponible | 48,67 a 14 pasos; 49,63 a 7 pasos | CC-BY-4.0 | Hugging Face |
| SR2-NP-L8-LN0 (modelo base) | no disponible (d=384, 8 capas) | no disponible | 48,58 a 7 pasos; 51,02 a 14 pasos | CC-BY-4.0 (segun el modelo base) | Hugging Face |
| LayerDrop (transformer con dropout de capas) | no disponible | no disponible | no disponible | no disponible | paper arXiv:1909.11556 |
| LayerSkip (transformer con salida temprana) | no disponible | no disponible | no disponible | no disponible | paper arXiv:2404.16710 |

La model card senala explicitamente que LayerDrop y LayerSkip tambien permiten ejecutar con menos capas a cambio de una perdida pequena, y que no se entreno ningun transformer con este objetivo; se esperaria un resultado similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento usa OpenWebText, con los sesgos habituales de un corpus web en ingles.
- Riesgo de alucinacion: no evaluado en la model card; es un modelo de investigacion sin ajuste de instrucciones documentado.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero el modelo es un artefacto de investigacion pre-registrada sin validacion de produccion.
- El atributo `depth_walk` no se guarda con los pesos: hay que fijarlo tras cargar el checkpoint; si se deja en `None`, se ejecuta la caminata de 7 pasos, precisamente el conteo donde el modelo falla (2,15 % por detras).
- Sin `reencode_velocity = True` (valor por defecto) la caminata es incorrecta.
- Evitar los conteos 6 y 7 pasos; el agujero de calidad se concentra ahi.
- El modelo base no es una ventaja demostrada del diseno: la model card indica que un transformer entrenado con este objetivo rendiria de forma parecida.
- No hay datos de cuantizacion, despliegue en servidores de inferencia ni latencia medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Modelo base SR2-NP-L8-LN0: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- Coleccion variable-depth (generacion 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Notas acompanantes (celdas de diagnostico): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- LayerDrop (arXiv:1909.11556): https://arxiv.org/abs/1909.11556
- LayerSkip (arXiv:2404.16710): https://arxiv.org/abs/2404.16710
