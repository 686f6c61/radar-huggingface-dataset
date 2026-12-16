# deinal/njord-global-models

## Resumen

Njord global models es una coleccion de checkpoints preentrenados para prediccion oceanica global desarrollados por el autor deinal, publicados en Hugging Face bajo licencia CC BY-SA 4.0. Incluye dos familias de modelos: Njord (`graph_efm`), una red neuronal de grafos (GNN) probabilistica con variables latentes orientada a prediccion por conjuntos (ensemble), y SeaCast (`graph_fm`), una GNN jerarquica determinista. Ambos operan sobre mallas esfericas globales y generan predicciones diarias a partir de dos estados oceanicos previos, con forzamiento atmosferico.

El modelo predice 27 variables oceanicas: altura de la superficie del mar (`zos`), concentracion y grosor del hielo marino (`siconc`, `sithick`) y temperatura, salinidad y componentes de velocidad (`thetao`, `so`, `uo`, `vo`) en seis profundidades (0, 47, 92, 222, 318 y 541 m). La relevancia actual radica en que sustituye o complementa modelos numericos de circulacion oceanica con inferencia neuronal rapida, y su publicacion incluye grafos preconstruidos y configuraciones de entrenamiento reproducibles.

La arquitectura emplea 6 capas de procesador y dimension oculta 256 en Njord, y 3 capas con dimension oculta 256 en SeaCast. El repositorio ocupa 2,6 GB e incluye ocho checkpoints correspondientes a cuatro etapas de entrenamiento por familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (GNN); Njord: GNN probabilistica con variables latentes (`graph_efm`); SeaCast: GNN jerarquica determinista (`graph_fm`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de 2 pasos temporales; salida diaria) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision mixta bf16 durante entrenamiento) |
| Idiomas soportados | no aplica (modelo de datos geoespaciales, no linguistico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | checkpoints PyTorch (`.ckpt`: `last.ckpt` y `min_val_loss.ckpt`) |

## Arquitectura y entrenamiento

Njord (`graph_efm`) es una GNN probabilistica con variables latentes disenada para prediccion por conjuntos, con 6 capas de procesador, dimension oculta 256 y una malla de clusters esfericos k-means de 3 niveles. SeaCast (`graph_fm`) es una GNN jerarquica determinista con 3 capas de procesador, dimension oculta 256 y una malla icosaedrica jerarquica de 3 niveles con 6 divisiones. Ambas predicen a paso temporal diario a partir de dos estados oceanicos previos y reciben forzamiento atmosferico (ERA5).

El entrenamiento consta de cuatro etapas por modelo: preentrenamiento sobre reanalisis a 1 grado, ajuste fino sobre reanalisis a 0,25 grados, y dos etapas adicionales de ajuste fino sobre analisis a 0,25 grados con desenrollado temporal creciente (2 y 7 pasos). Los datos de reanalisis cubren entrenamiento 1993-2021 y validacion 2022; los de analisis cubren entrenamiento 2023 y validacion enero-junio de 2024. La funcion de perdida pondera por latitud, con peso 0,5 para `zos`, `siconc` y `sithick`, y 0,17 para las variables por nivel de profundidad, con recorte de `siconc` a [0, 1] y `sithick` a valores no negativos. El preentrenamiento de Njord usa un esquema de tres fases (autoencoder, ELBO de un paso y ELBO desenrollado) con `kl_beta` creciente y una fase final con peso CRPS de 1e6.

## Capacidades

- Prediccion oceanica global diaria de 27 variables fisicas en seis profundidades.
- Prediccion probabilistica por conjuntos mediante variables latentes (Njord) y prediccion determinista (SeaCast).
- Integracion de forzamiento atmosferico (ERA5) como entrada del modelo.
- Desenrollado autorregresivo multi-paso (hasta 7 pasos en la etapa final de ajuste).
- Operacion sobre mallas esfericas globales con resolucion de 1 grado y 0,25 grados.
- No es un modelo linguistico: no soporta generacion de texto, codigo, tool calling ni agentes.

## Casos de uso

- Prediccion operativa de oleaje y nivel del mar: el modelo genera `zos` diario a partir de dos estados previos, util para alertas costeras y gestion de puertos con inferencia mas rapida que un modelo numerico acoplado.
- Seguimiento de hielo marino: `siconc` y `sithick` permiten estimar concentracion y grosor del hielo para planificacion de rutas maritimas en latitudes polares.
- Prediccion de temperatura y salinidad en profundidad: las variables `thetao` y `so` en seis niveles (0 a 541 m) sirven para estudios de estratificacion termica y salina del oceano.
- Asimilacion y comparacion con reanalisis: los checkpoints ajustados sobre analisis a 0,25 grados permiten evaluar el error frente a productos de reanalisis en ventanas de validacion (2022 y 2024).
- Investigacion climatica reproducible: los grafos preconstruidos y las configuraciones publicadas permiten replicar el entrenamiento en clusters de 8 a 16 nodos.
- Prediccion por conjuntos para cuantificar incertidumbre: la variante probabilistica Njord con ELBO y CRPS genera distribuciones de prediccion utiles en evaluacion de riesgo.
- Benchmarking de modelos neuronales de oceano: sirve como linea base frente a modelos numericos de circulacion en tareas de prediccion a corto plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 2,6 GB en disco con ocho checkpoints.
- GPU recomendadas: no disponible; el entrenamiento documentado usa precision mixta bf16 y entre 8 y 16 nodos.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: el flujo documentado usa el repositorio Njord (`neural_lam.train_model`) con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Njord global models (este) | GNN probabilistica y jerarquica | no disponible | 1 grado y 0,25 grados, paso diario | CC BY-SA 4.0 | Hugging Face |
| Modelos numericos de circulacion oceanica | Fisica numerica | no aplica | variable | variable | institucional |

No se dispone de datos comparativos de otros modelos neuronales de prediccion oceanica en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia.
- Modelo especializado en datos geoespaciales; no es aplicable a tareas de lenguaje, codigo o vision.
- La informacion disponible no detalla sesgos ni tasas de alucinacion (concepto no aplicable a un modelo fisico, pero si el error de prediccion).
- No se publican metricas de error ni benchmarks en la informacion disponible, por lo que el rendimiento real no puede evaluarse a partir de la ficha.
- Los datos de entrenamiento y validacion tienen ventanas temporales acotadas (1993-2024); el comportamiento fuera de ese rango no esta documentado.
- Las configuraciones de analisis normalizan con estadisticas del reanalisis a 0,25 grados, lo que condiciona la reproducibilidad si se usan otros datos.
- El despliegue requiere descargar tanto los checkpoints como el dataset de grafos (`deinal/njord-graphs`) y disponer de los zarrs de datos en rutas especificas.

## Enlaces

- Hugging Face: https://huggingface.co/deinal/njord-global-models
- Repositorio GitHub: https://github.com/deinal/njord
- Dataset de grafos: https://huggingface.co/datasets/deinal/njord-graphs
