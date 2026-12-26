# arjunnarayanan/par-quad-pinwheel-mitq-e2e-v1-4M

## Resumen

`par-quad-pinwheel-mitq-e2e-v1-4M` es un agente de aprendizaje por refuerzo para la generacion de mallas cuadrilateras de bloques a partir de la frontera de un dominio 2D. Lo publican Arjun Narayanan y Per-Olof Persson (UC Berkeley) como parte del trabajo "Playing to Par: Reinforcement Learning for Provably Optimal Quadrilateral Block Decompositions", presentado en ICLR 2027. El modelo esta vinculado al paper arXiv:2609.32146 y al repositorio de codigo `par-quad`.

El objetivo del agente es llegar a "par", el limite inferior de irregularidad de vertices que impone la identidad discreta de Gauss-Bonnet a partir de los angulos de esquina y la topologia del dominio, `I(M) >= par(Ω) = |c(Ω) + 4χ|`. Una malla que alcanza par es optimamente demostrable en su conectividad, lo que convierte el problema de mallado en algo verificable y no solo heuristico.

El modelo es muy pequeno (red neuronal de 365 000 parametros) y se distribuye como checkpoint de Stable-Baselines3 (PPO). Se entrena con behaviour cloning sobre instancias certificadas y despues con 4 004 096 pasos de PPO. Es relevante porque sustituye generadores heuristicos (Gmsh, plantillas) por un agente que generaliza a dominios mas grandes que los vistos en entrenamiento gracias a una convolucion sobre half-edges con pooling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de grafos sobre half-edge mesh (doubly connected edge list): 4 capas de 96 features con pooling, 10 features de entrada por half-edge; 365 000 parametros |
| Parametros totales | ~365 000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (no es un LLM) |
| Tipos de cuantizacion | no disponible; checkpoint PPO en zip de Stable-Baselines3 (PyTorch 2.7.1), sin cuantizacion documentada |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | Zip de Stable-Baselines3 (incluye estado del optimizador) + YAML de configuracion del entorno |
| Framework | Stable-Baselines3 2.6.0, PyTorch 2.7.1, Gymnasium 1.1.1 |
| Pipeline | reinforcement-learning (PPO) |

## Arquitectura y entrenamiento

La red opera directamente sobre la representacion half-edge del dominio: una convolucion que sigue las referencias `next`, `previous` y `twin` de cada half-edge. Tiene 4 capas de 96 features y 10 features de entrada por half-edge. Como el procesamiento es por half-edge con pooling, el agente funciona sin cambios sobre dominios de mayor tamano que los vistos en entrenamiento (se evaluo en dominios de 25-50 esquinas, el doble del tamano de entrenamiento).

Las acciones consisten en insertar cuerdas y vertices sobre la malla, con mascaras para descartar acciones invalidas. El entrenamiento combina behaviour cloning sobre instancias certificadas (mallas optimas recorridas hacia atras hasta convertirse en demostraciones) y despues PPO: 4 004 096 pasos para el agente publicado (`pinwheel-mitq-e2e-v1-4M.zip`). Existe un segundo agente, `curved-budget-nomask-sum-v1-3M.zip`, que continua desde el primero durante 7 millones de pasos adicionales sobre una mezcla equilibrada de dominios de lados rectos y curvos. El checkpoint incluye el estado del optimizador, por lo que permite reanudar el entrenamiento.

## Capacidades

- Generacion de descomposiciones de bloques cuadrilateros a partir de la frontera desnuda de un dominio 2D.
- Razonamiento sobre topologia y angulos de esquina para alcanzar la cota de par (`I(M) >= par(Ω)`).
- Generalizacion en tamano: funciona en dominios con mas esquinas que los de entrenamiento sin reentrenar.
- Malla de dominios con huecos (topologia no trivial, `χ` distinto de 1).
- Enmascarado de acciones invalidas durante el rollout.
- Variante con entrenamiento en dominios curvos (checkpoint secundario `curved-budget-nomask-sum-v1-3M.zip`).
- No dispone de capacidades de texto, codigo, tool calling, agentes, vision ni audio.

## Casos de uso

- **Mallado automatico de piezas mecanicas en CAD**: el modelo parte de la frontera de una pieza generada por `geo2d` o por una herramienta externa y produce una descomposicion en bloques cuadrilateros con irregularidad minima; al alcanzar par, la calidad es demostrable, lo cual es util en pipelines donde la malla debe ser verificable.
- **Preprocesamiento para analisis por elementos finitos**: una malla de bloques cuadrilateros con pocos vertices irregulares reduce la distorsion en el paso posterior de mallado estructurado; el agente aporta la conectividad base antes de aplicar suavizado o subdivision.
- **Comparacion contra generadores heuristicos**: el repositorio incluye scripts para evaluar contra Gmsh (blossom, frontal-quad, quasi-structured, blossom-full). Sirve como linea base reproducible en estudios de calidad de malla.
- **Prototipado en docencia e investigacion**: con 365 000 parametros y licencia MIT, se puede ejecutar en CPU y usar como ejemplo trabajado de RL con acciones sobre estructuras de datos geometricas (DCEL).
- **Generacion de mallas sobre dominios con huecos**: la topologia con `χ` distinto de 1 es un caso dificil para plantillas; el agente la maneja por construccion, lo que lo hace util para dominios perforados o con islas.
- **Mallado de dominios con frontera curva**: usando el checkpoint con entrenamiento curvo, se obtienen mallas con exceso medio de 2 y 33% de instancias en par sobre 96 dominios curvos de 8-24 esquinas.
- **Integracion en herramientas interactivas**: el proyecto incluye "Play Mesh Quest" en la pagina del proyecto, demostrando que el agente puede ejecutarse en bucle interactivo para visualizar la construccion paso a paso.

## Benchmarks y rendimiento

Evaluacion en dominios mecanicos reservados (held-out), cinco intentos por dominio con presupuesto doble de movimientos y reparacion split-and-continue limitada a 50 movimientos. "Excess" es la mediana de vertices irregulares por encima de par; "at par" cuenta dominios mallados de forma demostrablemente optima.

**96 dominios de lados rectos, 8-24 esquinas (agente publicado)**

| Metodo | all-quad | usable | excess | at par |
|---|---|---|---|---|
| Gmsh blossom | 51 | 38 | 9 | 0 |
| Gmsh frontal-quad | 43 | 29 | 8 | 1 |
| Gmsh quasi-structured | 96 | 96 | 7.5 | 2 |
| Gmsh blossom-full | 96 | 96 | 26 | 0 |
| Narayanan et al. (2024) | 96 | 23 | 2 | 12 |
| Agente publicado | 96.0 | 95.7 | 0 | 90.3 |

**64 dominios de lados rectos, 25-50 esquinas (doble del tamano de entrenamiento, sin reentrenar)**

| Metodo | all-quad | usable | excess | at par |
|---|---|---|---|---|
| Gmsh blossom | 26 | 18 | 39 | 0 |
| Gmsh frontal-quad | 15 | 14 | 34 | 0 |
| Gmsh quasi-structured | 64 | 60 | 22 | 0 |
| Gmsh blossom-full | 64 | 64 | 156 | 0 |
| Agente publicado | 63.8 | 61.5 | 0.5 | 31.2 |

**96 dominios curvos, 8-24 esquinas (una pasada; calidad medida frente a las tangentes del arco)**

| Metodo | all-quad | usable | excess | at par |
|---|---|---|---|---|
| Gmsh blossom | 61 | 7 | 20 | 0 |
| Gmsh frontal-quad | 43 | 3 | 18 | 0 |
| Gmsh quasi-structured | 96 | 6 | 10 | 0 |
| Gmsh blossom-full | 93 | 26 | 32 | 0 |
| Agente publicado | 93 | 81 | 4 | 18 |
| Agente con entrenamiento curvo | 96 | 95 | 2 | 33 |

## Requisitos de hardware

- Con 365 000 parametros, la inferencia cabe en CPU sin cuantizacion; el repositorio ofrece instrucciones para instalar PyTorch CPU-only.
- En GPU, cualquier tarjeta consumer reciente (RTX 3060, RTX 4090) es sobrada; el cuello de botella es el entorno geometrico y la generacion de dominios con `geogen`, no la red.
- No se han publicado cifras de latencia ni throughput; el paper menciona una evaluacion de 5 intentos por dominio con presupuesto doble de movimientos, pero no tiempos.
- Opciones de despliegue: `stable-baselines3` PPO cargado desde el repositorio `par-quad` mediante `src.geo2d_bridge.load_model`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Entorno de Python: 3.11 o 3.12. Dependencias: `requirements.txt` del repositorio, `huggingface_hub` y `geogen`.

## Comparativa con modelos similares

| Metodo | Tipo | Exceso (96 dominios rectos 8-24) | En par | Licencia / disponibilidad |
|---|---|---|---|---|
| **par-quad (agente publicado)** | RL + behaviour cloning, red GNN sobre half-edge | 0 | 90.3 | MIT, pesos en Hugging Face y codigo en GitHub |
| Gmsh quasi-structured | Generador heuristico | 7.5 | 2 | GPLv2 (Gmsh) |
| Gmsh blossom-full | Generador heuristico | 26 | 0 | GPLv2 (Gmsh) |
| Narayanan et al. (2024) | Metodo de descomposicion en bloques | 2 | 12 | no disponible |

No se han identificado otros modelos publicados de RL para descomposicion en bloques cuadrilateros; la alternativa practica es Gmsh o el metodo previo de los mismos autores.

## Limitaciones y advertencias

- El agente publicado esta entrenado solo en dominios de lados rectos; para dominios curvos hay que usar `curved-budget-nomask-sum-v1-3M.zip`.
- En dominios de 25-50 esquinas el porcentaje en par cae al 31.2% (frente al 90.3% en dominios del tamano de entrenamiento) y el "all-quad" baja a 63.8, aunque el exceso mediano sigue en 0.5.
- No es un modelo de proposito general: no procesa texto, no responde preguntas y no tiene interfaz conversacional.
- No hay informacion sobre sesgos, alucinacion o comportamiento fuera de la distribucion de dominios generados por `geo2d`.
- El checkpoint incluye el estado del optimizador, por lo que es necesario respetar las versiones de Stable-Baselines3 (2.6.0), PyTorch (2.7.1) y Gymnasium (1.1.1) para cargarlo correctamente.
- La carga requiere clonar el repositorio `par-quad`: las clases de politica y feature extractor no estan dentro del zip estandar de Stable-Baselines3.
- Licencia MIT, sin restricciones documentadas para uso comercial; debe citarse el paper y el repositorio.
- La metricas proceden de una evaluacion con reparacion split-and-continue limitada a 50 movimientos; el resultado puede depender del presupuesto de movimientos y del numero de intentos.

## Enlaces

- Hugging Face: https://huggingface.co/arjunnarayanan/par-quad-pinwheel-mitq-e2e-v1-4M
- Paper: https://arxiv.org/abs/2609.32146
- Repositorio de codigo: https://github.com/ArjunNarayanan/par-quad
- Pagina del proyecto: https://arjunnarayanan.github.io/par-quad/
- Demo interactiva "Play Mesh Quest": https://arjunnarayanan.github.io/par-quad/play.html
- Dependencia geogen: https://github.com/popersson/geogen
