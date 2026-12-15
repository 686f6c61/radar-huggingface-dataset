# ahitagnied/accel-jepa

## Resumen

accel-jepa es un repositorio de checkpoints publicado por el usuario ahitagnied en Hugging Face que recoge los resultados de una serie de experimentos comparando dos arquitecturas de modelos de mundo (world models) para entornos de control visual: LeWM, tomado como linea base, y H-JEPA (Hierarchical Joint Embedding Predictive Architecture) en distintas variantes. El repositorio no contiene un modelo generativo de lenguaje ni un modelo multimodal de proposito general, sino pesos entrenados para dos tareas concretas de simulacion 2D: `square` (control de un cuadrado con rotacion) y `approach_ball` (aproximacion a una pelota).

Todos los entrenamientos se realizaron durante 20 epocas con semilla 42. El repositorio ocupa 0,9 GB e incluye checkpoints en formato PyTorch (`.pt` y `.ckpt`), ficheros de configuracion (`config.json`, `config.yaml`) y normalizadores (`normalizer.pt`). La relevancia actual del proyecto reside en que compara de forma controlada variantes de JEPA jerarquico con distintos esquemas de codificacion temporal (ventana de un frame con stride 2 frente a ventana de tres frames con stride 3) y con una perdida de rollout multi-paso, midiendo su capacidad para predecir variables de estado fisico (posicion, velocidad, rotacion) mediante sondas MLP sobre un unico token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-JEPA (Hierarchical Joint Embedding Predictive Architecture) y LeWM como linea base; codificadores MLP de un frame o de ventana de 3 frames |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de mundo sobre secuencias de frames, no un LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch: `.pt` (LeWM) y `.ckpt` pickled (H-JEPA), con `config.json`/`config.yaml` y `normalizer.pt` |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de dos familias de modelos de mundo. La linea base LeWM almacena el modelo en `<name>_e20.pt` junto a un `config.json`. Las variantes H-JEPA se guardan como objeto Python serializado con pickle en `<name>_e20_seed42.ckpt`, que debe cargarse con `torch.load(..., weights_only=False)` teniendo el directorio `h_jepa/` en `sys.path`, acompanado de `config.yaml` y `normalizer.pt`.

Se comparan tres configuraciones de H-JEPA de nivel 2: `hjepa_l2_stock`, que usa un codificador MLP de un solo frame con stride 2; `hjepa_l2`, con un codificador de secuencia de ventana de 3 frames y stride 3; y `hjepa_l2_rollout5`, que entrena la variante window3 con una perdida de rollout de 5 pasos aplicada en ambos niveles y sin teacher forcing (batch 96 en `square` y 64 en `approach_ball`). Todos los experimentos se ejecutaron durante 20 epocas con semilla 42. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, dado que no se trata de un modelo de lenguaje.

## Capacidades

- Prediccion de representaciones latentes en entornos de control visual 2D (`square` y `approach_ball`).
- Prediccion de variables de estado fisico a partir de una sonda MLP sobre un unico token: posicion (`x`, `y`, `z`), velocidad (`vx`, `vy`, `vz`), `sin4θ` y velocidad angular `ω`.
- Modelado de dinamica temporal con dos esquemas: un frame por token (stride 2) o ventana de 3 frames por token (stride 3).
- Entrenamiento con perdida de rollout multi-paso (5 pasos) en ambos niveles jerarquicos sin teacher forcing.
- No dispone de generacion de texto, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en modelos de mundo auto-supervisados: comparar el efecto del tamano de ventana temporal (1 frente a 3 frames) sobre la calidad de las representaciones latentes en tareas de control 2D.
- Desarrollo de planificadores basados en modelos: usar los checkpoints H-JEPA o LeWM para predecir el estado futuro de un agente en un entorno simulado y evaluar politicas de control.
- Evaluacion de perdidas de rollout: reproducir el experimento `hjepa_l2_rollout5` con perdida de 5 pasos y sin teacher forcing para medir la mejora en la prediccion de velocidades.
- Estudio de sondas lineales/MLP sobre tokens latentes: replicar las tablas de R² held-out para medir que variables fisicas son linealmente accesibles desde una unica representacion.
- Benchmarking de arquitecturas JEPA jerarquicas: usar los checkpoints como referencia en comparaciones con otras variantes de JEPA o con LeWM en tareas de simulacion 2D.
- Reproducibilidad de experimentos academicos: cargar los `.ckpt` con `torch.load(..., weights_only=False)` y el `normalizer.pt` para regenerar las metricas publicadas con semilla 42.

## Benchmarks y rendimiento

Los resultados publicados son valores de R² en held-out obtenidos con una sonda MLP sobre un unico token. Los objetivos de velocidad corresponden a la media sobre un hueco de un token (1 frame en L1, 2 frames en stock L2 y 3 frames en window3 L2).

Tarea `square`:

| Modelo | x | z | sin4θ | vx | vz | ω |
|---|---|---|---|---|---|---|
| LeWM | 1.00 | 1.00 | 0.97 | −0.01 | 0.07 | −0.01 |
| H-JEPA stock L1 | 1.00 | 1.00 | 0.97 | −0.01 | 0.08 | −0.01 |
| H-JEPA window3 L1 | 1.00 | 1.00 | 1.00 | −0.01 | 0.08 | 0.00 |
| H-JEPA stock L2 | 1.00 | 1.00 | 0.90 | −0.01 | 0.11 | −0.01 |
| H-JEPA window3 L2 | 1.00 | 1.00 | 0.96 | 0.53 | 0.93 | 0.63 |

Tarea `approach_ball`:

| Modelo | x | y | z | vx | vy | vz |
|---|---|---|---|---|---|---|
| LeWM | 1.00 | 1.00 | 0.72 | 0.35 | 0.03 | 0.08 |
| H-JEPA stock L1 | 1.00 | 1.00 | 0.97 | 0.35 | 0.04 | 0.13 |
| H-JEPA window3 L1 | 1.00 | 1.00 | 0.99 | 0.35 | 0.04 | 0.16 |
| H-JEPA stock L2 | 1.00 | 1.00 | 0.34 | 0.34 | 0.04 | 0.10 |
| H-JEPA window3 L2 | 1.00 | 1.00 | 0.39 | 0.81 | 0.80 | 0.13 |

Los datos muestran que las variantes window3 de nivel 2 mejoran de forma clara la prediccion de velocidades (`vx`, `vz`, `ω` en `square`; `vx`, `vy` en `approach_ball`) respecto a stock L2, mientras que en posiciones (`x`, `y`, `z`) los valores son altos en casi todos los casos salvo `z` en stock L2 de `approach_ball` (0,34). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0,9 GB en disco, lo que sugiere que la inferencia cabe con holgura en GPU de consumo, aunque no se detalla el consumo de memoria.
- GPU recomendadas: no disponible. Al tratarse de modelos de mundo pequenos sobre entornos 2D, cualquier GPU con soporte de PyTorch (por ejemplo, RTX 3060 o superior) deberia ser suficiente, pero no se confirma en la documentacion.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio (0,9 GB), aunque no se indica explicitamente.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` para `.ckpt` con `weights_only=False` y `h_jepa/` en `sys.path`; `torch.load` estandar para `.pt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se proporcionan datos de otros modelos comparables en la informacion disponible. La unica comparacion interna es entre LeWM (linea base) y las variantes H-JEPA stock, window3 y rollout5, cuyos resultados aparecen en la seccion de benchmarks.

## Limitaciones y advertencias

- El repositorio no declara licencia; no se puede asumir uso comercial sin consultar al autor.
- No es un modelo de lenguaje ni multimodal: no soporta generacion de texto, codigo, tool calling ni agentes.
- Los checkpoints H-JEPA se guardan con pickle (`.ckpt`), lo que obliga a usar `torch.load(..., weights_only=False)`; esto implica riesgo de ejecucion de codigo arbitrario si el fichero no es de confianza.
- Los resultados se limitan a dos tareas de simulacion 2D (`square` y `approach_ball`) y a una unica semilla (42) con 20 epocas; no hay evidencia de generalizacion a otros entornos.
- Las metricas de velocidad en `square` para LeWM, stock L1 y window3 L1 son cercanas a cero o negativas, lo que indica que esas variantes no capturan velocidad en ese entorno.
- No se especifica el tamano de los modelos, el dataset de entrenamiento ni los hiperparametros completos, lo que dificulta la reproducibilidad mas alla de los ficheros de configuracion incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahitagnied/accel-jepa
