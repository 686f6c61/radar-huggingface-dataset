# KuantumKnight/f1-teammate-order

## Resumen

`KuantumKnight/f1-teammate-order` es un modelo de clasificacion tabular muy ligero (unos 723 bytes en formato ONNX) que estima la probabilidad de que un piloto de Formula 1 quede por delante de su companero de equipo en una carrera concreta. Lo desarrolla el usuario KuantumKnight y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una regresion logistica con tres variables de entrada (diferencia en la parrilla de salida y victorias previas de cada piloto frente al otro en el mismo equipo) que devuelve una probabilidad calibrada.

El problema que resuelve es acotado pero concreto: predecir el orden interno de una pareja de companeros de equipo antes de la carrera, incorporando el historial directo entre ambos en ese constructor. Su relevancia practica radica en que demuestra que un modelo de tres parametros con transformadas incluidas en el propio grafo ONNX puede superar a una linea base basada solo en la posicion de parrilla, con un coste computacional minimo y ejecutable en CPU.

El modelo se entreno con 1.924 enfrentamientos entre 2010 y 2018 y se evaluo sobre 1.218 casos de las temporadas 2019-2024. El repositorio ocupa 0,0 GB y no requiere GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (modelo lineal tabular) exportado a ONNX |
| Parametros totales | No disponible de forma explicita; el artefacto ONNX ocupa 723 bytes, lo que corresponde a un numero muy reducido de coeficientes (tres entradas mas termino independiente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular sin contexto secuencial) |
| Tipos de cuantizacion | No disponible; el grafo ONNX opera en float32 segun el ejemplo de la model card |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`teammates.onnx`), con coeficientes adicionales en `coefficients.json` |

## Arquitectura y entrenamiento

La arquitectura es una regresion logistica clasica aplicada a datos tabulares. La entrada es una matriz `matchups` de forma `(N, 3)` en la que cada fila contiene `[grid gap, wins by A, wins by B]`, donde A es el piloto que sale por delante, el gap es la posicion de parrilla de B menos la de A, y las victorias cuentan solo enfrentamientos previos elegibles de esa pareja en ese constructor desde 2010. La salida tiene forma `(N, 1)` y representa la probabilidad de que A termine por delante. El grafo ONNX incluye las transformadas de entrada, de modo que la inferencia se hace con una sola llamada a `onnxruntime`.

El entrenamiento se realizo sobre 1.924 enfrentamientos entre 2010 y 2018. La evaluacion se hizo de forma walk-forward: para cada uno de los 128 Grandes Premios siguientes se generaban las predicciones antes de actualizar los registros, manteniendo los coeficientes fijos. Se compararon tres variantes: solo gap de parrilla, gap mas historial de la pareja, y gap mas historial mas Elo. La variante con Elo cambio 27 picks (11 a favor y 16 en contra), por lo que el autor conservo el modelo mas simple de dos componentes. No se menciona uso de RLHF, DPO ni tecnicas de aprendizaje profundo.

## Capacidades

- Prediccion binaria de probabilidad de que un piloto quede por delante de su companero de equipo en una carrera.
- Entrada tabular de tres caracteristicas numericas por enfrentamiento; admite lotes de tamano arbitrario `N`.
- Inferencia en CPU mediante `onnxruntime` con el proveedor `CPUExecutionProvider`.
- Transformadas de entrada integradas en el grafo ONNX, sin preprocesado externo.
- Ejecucion determinista y reproducible con coeficientes exportables a `coefficients.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis previo de carrera en medios y fantasy: dado el gap de parrilla y el historial de la pareja, obtener una probabilidad de orden interno para alimentar articulos o apuestas de fantasy con una cifra calibrada y trazable.
- Simulacion de escenarios de estrategia: ejecutar el modelo sobre lotes de gaps hipoteticos para estimar como cambia la probabilidad de orden interno segun la posicion de salida de cada piloto.
- Herramientas interactivas de "pit wall": el autor publica un Space (`f1-pit-wall`) que consume este artefacto para mostrar predicciones en tiempo real antes de cada Gran Premio.
- Validacion de hipotesis en investigacion deportiva: comparar el efecto del historial directo frente al de la parrilla pura usando los coeficientes exportados y el CSV de test.
- Integracion en pipelines de datos ligeros: al ocupar 723 bytes y ejecutarse en CPU, puede embeberse en scripts de analisis o notebooks sin dependencias de GPU.
- Docencia y demostracion de MLOps: sirve como ejemplo minimo de extremo a extremo (dataset, entrenamiento, exportacion ONNX, evaluacion con `evaluate.py` usando solo la biblioteca estandar).
- Backtesting de estrategias de fantasy o prediccion deportiva: el protocolo walk-forward del autor permite reproducir la evaluacion sobre 2019-2024 con el CSV de test.

## Benchmarks y rendimiento

Resultados de la evaluacion walk-forward sobre 1.218 enfrentamientos de 2019-2024:

| Variante | Aciertos sobre 1.218 | Brier loss |
|---|---:|---:|
| Solo gap de parrilla | 828 | 0,21457 |
| Gap de parrilla + historial de pareja | 849 | 0,20506 |
| Gap de parrilla + historial de pareja + Elo | 844 | 0,20536 |

El modelo de pareja respaldo al piloto que salia mas atras en 93 ocasiones, con 57 aciertos ganados y 36 perdidos frente a la linea base. El Brier loss fue inferior al de la linea base en cada temporada de test entre 2019 y 2024. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: 0 GB; el artefacto ocupa 723 bytes y se ejecuta en CPU.
- GPU recomendadas: ninguna; no es necesario acelerador.
- Cabe en cualquier GPU consumer y tambien en CPU de un solo nucleo.
- Opciones de despliegue: `onnxruntime` con `CPUExecutionProvider` (unico runtime documentado); el grafo es compatible con cualquier runtime ONNX estandar.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del grafo y el caracter lineal, la inferencia por lote es del orden de microsegundos a milisegundos en CPU.
- Dependencias: `huggingface_hub`, `numpy` y `onnxruntime`.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible. La categoria (regresion logistica tabular para prediccion de orden interno entre companeros de equipo en Formula 1) es muy especifica y no se dispone de alternativas con las que contrastar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KuantumKnight/f1-teammate-order | No disponible (723 bytes ONNX) | No aplica | 849/1.218 aciertos, Brier 0,20506 | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El propio autor advierte que el orden registrado incluye abandonos, y que las ordenes de equipo, la fiabilidad mecanica y la habilidad del piloto pueden afectar al objetivo.
- Solo 47 casos del conjunto de test corresponden a primeros enfrentamientos de una pareja en ese equipo, por lo que la cobertura de ese regimen es escasa.
- No se ha evaluado en temporadas posteriores a 2024; su validez fuera del periodo 2010-2024 no esta verificada.
- La variable de historial depende de un criterio de elegibilidad (enfrentamientos previos en el mismo constructor desde 2010) que debe replicarse exactamente para obtener predicciones coherentes.
- El modelo asume posiciones de parrilla distintas y positivas; entradas fuera de ese dominio no estan documentadas.
- Al ser un modelo lineal de tres variables, no captura contexto como clima, estrategia, ritmo de carrera o estado del coche; la probabilidad debe interpretarse como una estimacion condicionada solo a parrilla e historial directo.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion y aviso de cambios; no impone restricciones adicionales conocidas.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de sobreinterpretar la probabilidad fuera de la distribucion de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KuantumKnight/f1-teammate-order
- Dataset de enfrentamientos: https://huggingface.co/datasets/KuantumKnight/f1-teammate-matchups
- Space de demostracion (Pit Wall): https://huggingface.co/spaces/KuantumKnight/f1-pit-wall
- Notebook en Kaggle: https://www.kaggle.com/code/kuantumknight/f1-teammates-beyond-the-starting-grid
- Notebook sobre Elo e incertidumbre: https://www.kaggle.com/code/kuantumknight/does-elo-travel-between-f1-teams
- Release original en Kaggle: https://www.kaggle.com/models/kuantumknight/f1-teammate-order
- Datos de origen (Ergast, Rohan Rao): https://www.kaggle.com/datasets/rohanrao/formula-1-world-championship-1950-2020
- CSV de test: https://huggingface.co/datasets/KuantumKnight/f1-teammate-matchups/resolve/main/data/test.csv
