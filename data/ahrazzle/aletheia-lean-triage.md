# ahrazzle/aletheia-lean-triage

## Resumen

Aletheia Lean Triage es un micro-modelo clasificador de 239.242 parametros desarrollado por Moissanite Labs / Foundation-0, disenado para hacer triaje previo de teoremas en Lean 4. Dado un archivo o una firma de teorema con los cuerpos de prueba eliminados, predice la dificultad de la demostracion (3 clases), la familia de tacticas dominante (6 clases), la longitud esperada de la prueba y una recomendacion de enrutamiento hacia un prover pequeno o uno de frontera.

Su relevancia radica en que se ejecuta integramente en CPU con un runtime INT8 basado unicamente en la biblioteca estandar de Python 3, sin PyTorch, sin NumPy y sin GPU, con una latencia de 0,3939 ms en p50 y 0,8257 ms en p99 sobre un Intel Core i9-11900H. Es una herramienta de heuristica rapida para pipelines de demostracion automatica de teoremas, no un verificador: el kernel de Lean 4 sigue siendo la unica autoridad que acepta una prueba. La arquitectura es un MLP denso con GELU y un tronco compartido de 256 a 896 dimensiones que alimenta tres cabezas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso con GELU, tronco compartido 256 -> 896 y tres cabezas (dificultad, tactica, longitud) |
| Parametros totales | 239.242 |
| Parametros activos | no disponible (no es MoE; existe una variante micro-MoE de 278.034 parametros no promovida) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 simetrico por fila (pesos), FP32 en sesgos; acuerdo FP32-INT8 de 0,9990 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON con pesos INT8 empaquetados en base64 (`model_int8.json`, 364.642 B) |

## Arquitectura y entrenamiento

El modelo es una red MLP densa con activacion GELU (calculada con `math.erf`) y un tronco compartido de 256 a 896 dimensiones que alimenta simultaneamente una cabeza de clasificacion de dificultad (3 clases), una cabeza de familia de tacticas (6 clases) y un regresor de longitud de prueba expresado como `log1p(lines)`. Cada objetivo se describe mediante caracteristicas estructurales contables (binders, hipotesis, flechas, igualdad, aritmetica, tipos del nucleo) combinadas con una representacion TF-IDF normalizada de sus palabras.

El entrenamiento utilizo 16.512 objetivos de teoremas Lean 4 (Init puro y general), divididos en 10.524 de entrenamiento, 2.882 de validacion y 3.106 de test, procedentes de 1.261 archivos Lean y 108 grupos disjuntos por archivo y proyecto. Se aplico eliminacion estricta de cuerpos de prueba antes de la featurizacion para evitar fuga de informacion: 25 objetivos con terminos de prueba incrustados fueron cuarentenados antes del particionado, y en inferencia cualquier objetivo con una prueba incrustada se enruta a `UNCERTAIN`. La seleccion del modelo se hizo unicamente sobre validacion (Macro-F1 medio de 0,439764 para el MLP denso frente a 0,438745 para una variante micro-MoE de 8 expertos con ReLU^2), respetando la regla aunque la variante MoE rindiera mejor en 4 de las 6 metricas de test. Se incluyo un control nulo con etiquetas permutadas que alcanza 0,2879 en dificultad y 0,1465 en familia, lo que descarta que las predicciones sean un artefacto de la capacidad del modelo.

## Capacidades

- Clasificacion de dificultad de teoremas Lean 4 en 3 niveles.
- Prediccion de la familia de tacticas dominante entre 6 clases.
- Regresion de longitud esperada de la prueba en escala `log1p(lines)`.
- Enrutamiento consultivo del prover: `ROUTE_PROVER_05B`, `ESCALATE_FRONTIER` o `UNCERTAIN`.
- Deteccion de objetivos con terminos de prueba incrustados y derivacion a `UNCERTAIN`.
- Extraccion de caracteristicas estructurales y TF-IDF a partir de firmas de teorema.
- Inferencia en CPU pura con la biblioteca estandar de Python 3 (`python3 -I -S -B`).
- Sin soporte de generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Triaje previo en pipelines de demostracion automatica: antes de invocar un prover, el modelo clasifica cada objetivo y decide si enviarlo a un prover pequeno o escalar a uno de frontera, reduciendo el coste computacional del pipeline.
- Enrutamiento de carga entre proveedores: con latencias de 0,39 ms en p50, se puede aplicar a lotes de miles de objetivos por segundo en una sola CPU para balancear entre modelos de distinta capacidad.
- Estimacion de presupuesto de prueba: la prediccion de longitud (`log1p(lines)`) permite asignar limites de tiempo o de pasos a cada objetivo antes de lanzar el prover.
- Priorizacion de teoremas en proyectos de formalizacion: clasificar objetivos por dificultad ayuda a ordenar la cola de trabajo de un equipo que formaliza matematicas en Lean 4.
- Filtrado de calidad de datasets de teoremas: detectar objetivos con pruebas incrustadas (ruta `UNCERTAIN`) para limpiar corpus antes de entrenar otros modelos.
- Analisis de familias de tacticas en repositorios: agregar las predicciones de familia de tacticas sobre un proyecto Lean permite caracterizar que estilo de demostracion domina en el codigo.
- Despliegue en entornos restringidos: al no requerir GPU ni dependencias externas, puede ejecutarse en contenedores minimos, entornos aislados o maquinas sin acelerador dentro de un flujo de CI.

## Benchmarks y rendimiento

| Metrica | Aletheia Lean Triage | Baseline TF-IDF lineal | Heuristica de longitud | Control nulo (etiquetas permutadas) |
|---|---|---|---|---|
| Dificultad, Macro-F1 | 0,5015 | 0,4773 | 0,3781 | 0,2879 |
| Dificultad, AUROC | 0,7062 | no disponible | no disponible | no disponible |
| Familia de tacticas, Macro-F1 | 0,3268 | 0,3143 | no disponible | 0,1465 |
| Familia de tacticas, AUROC | 0,7406 | no disponible | no disponible | no disponible |
| Longitud de prueba, MAE sobre `log1p(lines)` | 0,6926 | 0,7100 | no disponible | no disponible |

Latencia medida en CPU (Intel Core i9-11900H, sin GPU): 0,3939 ms en p50 y 0,8257 ms en p99.

## Requisitos de hardware

- VRAM: 0 GB; el modelo es exclusivamente de CPU.
- Huella en disco: 0,3477 MiB de pesos (archivo `model_int8.json` de 364.642 B).
- GPU recomendadas: ninguna; no requiere acelerador.
- Cabe en cualquier CPU moderna, incluidos portatiles y entornos virtualizados sin GPU.
- Dependencias: solo la biblioteca estandar de Python 3 (sin PyTorch ni NumPy); se ejecuta con `python3 -I -S -B`.
- Opciones de despliegue: script Python propio con el runtime incluido; no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 0,3939 ms p50 y 0,8257 ms p99 en un Intel Core i9-11900H.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia Lean Triage | 239.242 | no disponible | Triaje de teoremas Lean 4 | Apache 2.0 | Hugging Face |
| Baseline TF-IDF lineal (referencia del autor) | no disponible | no disponible | Triaje de teoremas Lean 4 | no disponible | no disponible |
| Variante micro-MoE de 8 expertos (ablacion del autor) | 278.034 | no disponible | Triaje de teoremas Lean 4 | no disponible | no disponible |

No se dispone de otros modelos comparables de triaje de teoremas Lean 4 en la informacion proporcionada.

## Limitaciones y advertencias

- No es un verificador de pruebas ni un oraculo: el kernel de Lean 4 es la unica autoridad que acepta una demostracion.
- La mejora sobre baselines simples es real pero modesta: 0,5015 frente a 0,4773 en Macro-F1 de dificultad y 0,3268 frente a 0,3143 en familia de tacticas.
- La variante micro-MoE de 8 expertos fue mejor en 4 de las 6 metricas de test, aunque la regla de seleccion por validacion mantuvo el modelo denso.
- Solo soporta ingles y objetivos de Lean 4; no esta disenado para otros lenguajes ni dominios.
- El rendimiento en familia de tacticas (Macro-F1 de 0,3268) es bajo y debe tratarse como una senal debil en produccion.
- Los objetivos con terminos de prueba incrustados se enrutan a `UNCERTAIN`, lo que reduce la cobertura en entradas mal formadas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con solo 77 descargas y 0 likes en el momento de la consulta.
- No hay informacion publicada sobre sesgos ni sobre comportamiento fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-lean-triage
- Variante relacionada: https://huggingface.co/ahrazzle/Aletheia-LeanTriage-INT8-mlabs
- Coleccion de especialistas: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- Repositorio GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/Aletheia-LeanTriage-INT8-mlabs/blob/main/LICENSE
