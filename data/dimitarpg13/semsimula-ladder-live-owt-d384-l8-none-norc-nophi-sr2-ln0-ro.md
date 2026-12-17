# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro

## Resumen

semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro es un modelo de lenguaje de 76,6 millones de parametros desarrollado por dimitarpg13 dentro de la familia de investigacion semsimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecanica lagrangiana, sin atencion (attention-free) y con un nucleo de ocho capas que evoluciona el estado mediante integracion de gradientes en vivo con el esquema BAOAB. El modelo se entrena desde cero sobre OpenWebText y forma parte de un estudio escalera (ladder study) pre-registrado con presupuesto de tokens igualado para todos los brazos.

Esta variante concreta, etiquetada como SR2-NP-L8-LN0, aplica la proyeccion LayerNorm (sin ganancia ni sesgo, sobre la esfera centrada de radio raiz de d) unicamente en la capa 0 y en el estado final antes de la cabeza de lectura, en lugar de al final de cada capa. El objetivo del experimento es aislar si el nucleo conservativo necesita dicha proyeccion tras cada paso. Con 532.480.000 tokens de entrenamiento, alcanza una perplejidad asentada de 50,09 en validacion de OpenWebText a bloque 512, un 1,7 % por encima del brazo SR2-NP-L8 que proyecta en todas las capas (49,27).

Su relevancia es fundamentalmente cientifica: sirve como punto de control reproducible para estudiar mecanismos de normalizacion en modelos de lenguaje no transformer, con gradientes en vivo, geometria riemanniana (geodesicas y metrica de Jacobi) y un presupuesto de computo identico al de los demas brazos de la escalera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (energy-based) no transformer, sin atencion; potencial escalar anisotropo gaussiano, mecanica lagrangiana, integrador BAOAB, espacio de Fock, geometria riemanniana (geodesicas y metrica de Jacobi) |
| Parametros totales | 76.594.057 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; repo de 0,9 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la tercera generacion (Gen 3) de la familia semsimula y se describe como un nucleo conservativo de ocho capas sin fuerza de par (no-pair-force), con multiples canales xi y un potencial escalar anisotropo gaussiano. En lugar de mecanismos de atencion, el estado se propaga mediante pasos de integracion lagrangiana con gradientes en vivo (live gradients) y el integrador BAOAB, con friccion gamma = 0,1. La innovacion de esta variante es la proyeccion LayerNorm: en SR2-NP-L8 cada paso de capa termina proyectando el estado sobre la esfera centrada de radio raiz de d (una LayerNorm sin ganancia ni sesgo); aqui solo se aplica en la capa 0 (donde normaliza el embedding) y al estado final antes de la cabeza de lectura, y la velocidad nunca se proyecta. La proyeccion no anade parametros, por lo que el recuento coincide exactamente con el de SR2-NP-L8.

El entrenamiento es identico al de SR2-NP-L8 en datos, calendario, lotes, tasa de aprendizaje, semilla y friccion: 32.500 pasos con lotes de 32 y bloques de 512, lo que suma 532.480.000 tokens vistos sobre OpenWebText (dataset Skylion007/openwebtext). El autor reporta salud de ejecucion limpia: ningun paso omitido, ningun disparo de watchdog ni de picos, norma global del gradiente por debajo de 0,65 en los 650 pasos registrados (maximo 0,64), una sola sesion sin reanudaciones y ningun reintento de eigensolve en evaluacion. El estado deja de estar sobre la esfera en las capas 1 a 7, pero su norma permanece acotada sin la proyeccion.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation).
- Modelado de lenguaje autorregresivo medido por perplejidad en OpenWebText.
- Investigacion de mecanismos: ablacion de LayerNorm por capa, estudio escalera con presupuesto de tokens igualado y gradientes en vivo.
- Modelo de energia con potencial escalar conservativo, integrable con esquemas tipo BAOAB.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion academica sobre normalizacion en modelos no transformer: el modelo permite comparar directamente la proyeccion LayerNorm por capa frente a solo en la capa 0, con datos, semilla y presupuesto identicos, para medir el coste en perplejidad (1,7 %) de eliminar la proyeccion en las capas 1 a 7.
- Reproducibilidad de estudios pre-registrados: al compartir generador de lotes de entrenamiento y evaluacion con SR2-NP-L8, cada evaluacion se empareja por paso, lo que permite analisis paso a paso de la brecha en nats.
- Analisis de dinamica del estado: los registros de la norma del estado centrado sobre raiz de d por capa y por paso sirven para estudiar si el estado abandona la esfera y si su norma queda acotada sin proyeccion.
- Experimentos de profundidad variable: este modelo es la base del brazo KB (4 a 28 pasos sobre capas 1 a 7), util para estudiar si el nucleo conservativo coarsena o refina al variar la profundidad de integracion.
- Banco de pruebas de modelos de energia en NLP: util para validar integradores (BAOAB), esquemas de gradientes en vivo y geometria riemanniana en tareas de modelado de lenguaje a escala de 76 M de parametros.
- Docencia y prototipado de arquitecturas alternativas: con 76,6 M de parametros y pesos PyTorch de 0,9 GB, es viable para laboratorios que quieran inspeccionar un modelo de lenguaje sin atencion y sin transformer.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card:

| Modelo | Capas | Parametros | Perplejidad asentada (OpenWebText val, bloque 512) | Diferencia frente a este modelo |
|---|---:|---:|---:|---:|
| Este modelo (SR2-NP-L8-LN0) | 8 | 76.594.057 | 50,09 | — |
| SR2-NP-L8 (proyeccion en cada capa) | 8 | 76.594.057 | 49,27 | +1,7 % |
| SR2-NP | 2 | 76.434.307 | 58,51 | −14,4 % |
| GPT-2 FF14 emparejado (misma anchura, profundidad y parametros) | 8 | 76.614.144 | 44,07 | +13,7 % |

La perplejidad asentada es la media de las tres ultimas evaluaciones (50,06; 50,23; 49,98). El mejor valor fue 48,23 en el paso 31.000 (SR2-NP-L8 obtuvo 47,43 en el mismo paso). Todos los modelos de la tabla vieron 532.480.000 tokens con el mismo corpus, tokenizador y lotes de validacion.

Comparacion paso a paso frente a SR2-NP-L8 (mismos lotes en el mismo orden):

| Paso | Fase | SR2-NP-L8 | Este modelo | Brecha (nats) | Ratio |
|---:|---|---:|---:|---:|---:|
| 500 | warm-up | 501,33 | 497,72 | −0,007 | 0,993 |
| 2.500 | estable | 133,72 | 134,08 | +0,003 | 1,003 |
| 5.000 | estable | 94,44 | 96,01 | +0,017 | 1,017 |
| 10.000 | estable | 70,30 | 71,74 | +0,020 | 1,020 |
| 15.000 | estable | 63,50 | 65,10 | +0,025 | 1,025 |
| 20.000 | estable | 58,76 | 60,16 | +0,023 | 1,024 |
| 25.000 | decay | 55,06 | 56,36 | +0,023 | 1,024 |
| 30.000 | decay | 49,34 | 50,07 | +0,015 | 1,015 |
| asentado (31.500–32.500) | — | 49,27 | 50,09 | +0,017 | 1,017 |

La brecha se abre en los primeros 5.000 pasos y luego se mantiene entre 0,015 y 0,026 nats por evaluacion (media 0,019, desviacion tipica 0,005 en las 61 evaluaciones desde el paso 2.500). La fase de decaimiento la estrecha ligeramente, de unos 0,025 nats al inicio a 0,016 al final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 76,6 M de parametros y pesos de 0,9 GB en el repositorio, la huella en memoria es del orden de unos pocos GB en funcion de la precision y del estado de integracion.
- GPU recomendadas: no disponible; por tamano, cabe en GPU de consumo (por ejemplo, RTX 4090 o inferiores) siempre que el codigo de integracion BAOAB y los gradientes en vivo esten implementados.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 76,6 M de parametros; no se documentan requisitos concretos.
- Opciones de despliegue: libreria pytorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo no transformer es poco probable que funcionen sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (OpenWebText val, bloque 512) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (SR2-NP-L8-LN0) | 76.594.057 | no disponible (entrenado a 512) | 50,09 | cc-by-4.0 | Hugging Face (dimitarpg13) |
| SR2-NP-L8 | 76.594.057 | no disponible (entrenado a 512) | 49,27 | no disponible | Hugging Face (dimitarpg13) |
| SR2-NP | 76.434.307 | no disponible (entrenado a 512) | 58,51 | no disponible | Hugging Face (dimitarpg13) |
| GPT-2 FF14 emparejado | 76.614.144 | no disponible (entrenado a 512) | 44,07 | no disponible | Hugging Face (dimitarpg13) |

Las alternativas de la misma categoria son los demas brazos de la escalera semsimula del autor, todos con el mismo presupuesto de tokens y el mismo corpus. Frente al GPT-2 emparejado en parametros, el modelo conservativo queda un 13,7 % por encima en perplejidad; frente a SR2-NP-L8, un 1,7 % por encima.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni para aplicaciones comerciales sin evaluacion adicional.
- Solo ingles; no se documenta soporte multilingue.
- Longitud de contexto no especificada; el entrenamiento usa bloques de 512 tokens.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la perplejidad de 50,09 en OpenWebText es alta en terminos absolutos.
- Sesgos: no se documentan analisis de sesgo; el entrenamiento con OpenWebText hereda los sesgos del corpus.
- Licencia cc-by-4.0: permite uso comercial con atribucion, pero el autor no ofrece garantias ni soporte.
- Despliegue: al ser un modelo no transformer con integracion BAOAB y gradientes en vivo, las herramientas estandar (vLLM, llama.cpp, Ollama, TGI) no son compatibles sin adaptacion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false).
- El estado abandona la esfera en las capas 1 a 7; aunque la norma permanece acotada, esto es una caracteristica del diseno que debe tenerse en cuenta al interpretar el comportamiento interno.
- El brazo de profundidad variable KB (4 a 28 pasos sobre capas 1 a 7) coarsena de forma gradual pero no refina, segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro
- SR2-NP-L8 (brazo de referencia con proyeccion en cada capa): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2
- SR2-NP (2 capas): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- GPT-2 FF14 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-ff14
- Brazo KB de profundidad variable: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-ln0-ro-kb14c4-5
- Coleccion Gen 3 (live-gradient ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion Gen 3 (variable depth): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-variable-depth-6b19a6d3d629280183be7439
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
