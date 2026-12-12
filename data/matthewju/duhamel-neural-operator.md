# matthewju/duhamel-neural-operator

## Resumen

Duhamel Neural Operator es una familia de checkpoints entrenados para resolver ecuaciones en derivadas parciales (PDE) del tipo phase-field mediante un operador neuronal basado en la transformada de Fourier. Lo desarrolla el autor identificado como matthewju, en el contexto de un articulo academico bajo revision doble ciego titulado "Duhamel Neural Operator for Learning Phase-Field Dynamics". El modelo actua como surrogate: aprende a predecir la evolucion espacio-temporal de campos continuos (polarizacion ferroelectrica, dominios de fase) sin necesidad de resolver numericamente la PDE original, lo que reduce drasticamente el coste computacional de las simulaciones.

El repositorio no contiene un modelo de lenguaje, sino 109 checkpoints de PyTorch correspondientes a los experimentos del articulo: el propio Duhamel-NO y todos los baselines, con todas las semillas de entrenamiento, sobre tres tareas (TDGL ferroelectrico D1/D2, ciclos de histeresis y Allen-Cahn), ademas de ablaciones, cambios de unidades y estudios de eficiencia de datos. El objetivo es permitir a terceros reproducir los resultados del paper sin reentrenar (unas 2 GPU-dias de entrenamiento evitadas).

La relevancia actual es metodologica: los operadores neuronales (FNO, DeepONet y variantes) se han consolidado como aproximadores universales de operadores PDE, y este trabajo propone una formulacion basada en la representacion de Duhamel con un modelo de espacio de estados en Fourier (Fourier SSM). El repositorio ocupa 4,6 GB e incluye los pesos y las estadisticas de normalizacion necesarias para la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Operador neuronal con Fourier SSM (formulacion de Duhamel), implementado en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; opera sobre mallas espacio-temporales de simulaciones PDE) |
| Tipos de cuantizacion | no disponible (pesos en precision de entrenamiento, ficheros `.pt`) |
| Idiomas soportados | no aplica (modelo cientifico, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch `.pt` (diccionario con `model` state dict y `args` de entrenamiento) |

## Arquitectura y entrenamiento

Duhamel-NO es un operador neuronal que aprende el mapeo entre condiciones iniciales o de contorno y la solucion de una PDE de phase-field. La innovacion central es el uso de un modelo de espacio de estados en el dominio de Fourier (Fourier SSM), cuyos parametros se miden a partir de las simulaciones de entrenamiento y se almacenan en ficheros `alpha_bank_*.npz` (`alpha_bank_tdgl.npz`, `alpha_bank_hyst.npz`, y variantes `_K32`/`_K128` para los experimentos de eficiencia de datos). La formulacion se apoya en la representacion integral de Duhamel para propagar la dinamica temporal.

El entrenamiento se realizo sobre datos de simulacion de la ecuacion de Ginzburg-Landau dependiente del tiempo (TDGL) para materiales ferroelectricos (conjuntos D1 y D2), sobre ciclos de histeresis (variante `_closed`) y sobre la ecuacion de Allen-Cahn. El repositorio incluye 109 modelos entrenados con distintas tasas de aprendizaje, configuraciones y semillas, ademas de variantes sin cambio de unidades (`_nounits`) y con subconjuntos reducidos de materiales de entrenamiento (32 y 128) para medir eficiencia de datos. El dataset completo ocupa aproximadamente 120 GB y se distribuye por separado mediante un enlace anonimo. No se especifica en la informacion disponible el numero exacto de tokens, muestras ni la composicion detallada del dataset.

## Capacidades

- Prediccion de la evolucion temporal de campos de phase-field (polarizacion ferroelectrica, parametros de orden) como surrogate de simulaciones TDGL.
- Aproximacion de ciclos de histeresis ferroelectrica a partir de los checkpoints de la tarea `hyst`.
- Resolucion de la ecuacion de Allen-Cahn para dinamica de interfaces.
- Evaluacion de eficiencia de datos: modelos entrenados con 32 y 128 materiales permiten analizar el regimen de pocos datos.
- Ablacion del cambio de unidades: variantes `_nounits` para estudiar el efecto de la normalizacion fisica.
- Reproducibilidad completa: cada checkpoint corresponde a una entrada `results/final/<run>.json` del repositorio de codigo.
- No soporta tool calling, agentes, vision, audio ni capacidades linguisticas; es un modelo puramente cientifico de simulacion.

## Casos de uso

- Simulacion acelerada de dinamica ferroelectrica: sustituir la integracion numerica de la TDGL por la inferencia del operador neuronal para explorar rapidamente parametros de material y condiciones iniciales, con un coste orders of magnitude menor que un solver clasico.
- Diseno de materiales con memoria ferroelectrica: generar ciclos de histeresis sinteticos con los checkpoints `hyst` para prefiltrar candidatos antes de validacion experimental o de simulacion de alta fidelidad.
- Estudio de transiciones de fase e interfaces: usar los modelos de Allen-Cahn para analizar la evolucion de dominios y la cinetica de interfaces en funcion de las condiciones de contorno.
- Reproduccion de resultados academicos: descargar los 109 checkpoints y ejecutar `scripts/evaluate_all.sh` para verificar las tablas del paper sin reentrenar, util para revisores y grupos que quieran comparar con sus propios metodos.
- Benchmark de operadores neuronales: emplear los baselines incluidos y las semillas multiples para comparar arquitecturas (FNO, DeepONet, Duhamel-NO) en igualdad de condiciones sobre las mismas particiones de datos.
- Analisis de eficiencia de datos: utilizar las variantes `_K32` y `_K128` para estudiar como escala el error con el numero de materiales de entrenamiento, relevante cuando los datos de simulacion son costosos de generar.
- Investigacion en metodos de cambio de unidades: las variantes `_nounits` permiten aislar el impacto de la normalizacion dimensional en la precision del surrogate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los checkpoints corresponden a todos los numeros del paper, pero las tablas de resultados no se incluyen en el repositorio ni en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (4,6 GB) incluye 109 checkpoints, por lo que el peso de un modelo individual es muy inferior; no se especifica el numero de parametros de cada uno.
- GPU recomendadas: no disponible. El autor menciona aproximadamente 2 GPU-dias de entrenamiento para el conjunto completo, lo que sugiere GPU de clase datacenter (A100/H100) para el pipeline de entrenamiento, pero no se detalla el hardware exacto.
- Compatibilidad con GPU de consumo: no confirmada. Dado el caracter cientifico del modelo y la ausencia de datos de parametros, no puede afirmarse que quepa en una RTX 4090 u otra GPU consumer.
- Opciones de despliegue: inferencia via PyTorch con el repositorio de codigo asociado (`duhamel_no/run.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Duhamel Neural Operator | Operador neuronal (Fourier SSM) | no disponible | no aplica | BSD-3-Clause | Checkpoints publicos en HF |
| Fourier Neural Operator (FNO) | Operador neuronal espectral | no disponible | no aplica | MIT (implementacion de referencia) | Codigo publico, sin checkpoints preentrenados para estas tareas |
| DeepONet | Operador neuronal con ramas y tronco | no disponible | no aplica | MIT (implementacion de referencia) | Codigo publico, sin checkpoints preentrenados para estas tareas |
| PINN (physics-informed NN) | Red neuronal con perdida fisica | no disponible | no aplica | variable segun implementacion | Multiples repositorios publicos |

La comparacion cuantitativa con FNO y DeepONet no esta disponible en la informacion proporcionada; los baselines entrenados se incluyen en el propio repositorio como checkpoints, lo que permite reproducir la comparacion ejecutando el pipeline de evaluacion.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de lenguaje ni un modelo multimodal; no puede usarse para generacion de texto, codigo, vision ni tareas generales.
- Dominio restringido: los checkpoints estan entrenados exclusivamente sobre datos de TDGL ferroelectrico, histeresis y Allen-Cahn; su validez fuera de esos regimenes fisicos y rangos de parametros no esta garantizada.
- Datos de entrenamiento no incluidos: el dataset (~120 GB) se distribuye por un enlace anonimo separado; sin el, no es posible reentrenar ni verificar la procedencia de las simulaciones.
- Reproducibilidad dependiente del codigo: la evaluacion requiere el repositorio de codigo anonimo y el script `download.py`; los checkpoints por si solos no son autosuficientes.
- Estado de revision: el paper esta bajo revision doble ciego y la informacion de citacion se incorporara tras la aceptacion; los enlaces son anonimos y pueden dejar de estar disponibles.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero exige conservar el aviso de copyright y no ofrece garantias; conviene revisar la licencia del codigo y del dataset por separado.
- Sin informacion sobre sesgos ni alucinacion en el sentido de modelos generativos; el riesgo relevante es el error de aproximacion del surrogate respecto al solver de referencia, que no se cuantifica en la informacion disponible.
- Ausencia de datos de parametros, VRAM y latencia: impide planificar el despliegue en produccion sin una evaluacion previa por parte del usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matthewju/duhamel-neural-operator
- Codigo (repositorio anonimo): https://anonymous.4open.science/r/Duhamel-Neural-Operator-8DF4/
- Dataset (enlace anonimo): https://anonymous-hf.com/a/58mhxpc51v6u/
