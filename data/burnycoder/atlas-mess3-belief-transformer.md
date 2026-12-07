# BurnyCoder/atlas-mess3-belief-transformer

## Resumen

`atlas-mess3-belief-transformer` es un transformer de investigacion de tamano minimo entrenado por BurnyCoder para replicar el experimento de Shai et al. 2024, "Transformers represent belief state geometry in their residual stream" (arXiv:2405.15943). El modelo aprende prediccion de siguiente token sobre secuencias generadas por el proceso de Markov oculto Mess3 (parametros x = 0.05, alpha = 0.85) y sirve como artefacto de interpretabilidad mecanistica: permite estudiar como un transformer codifica en su flujo residual la geometria del estado de creencia bayesiano optimo, un fractal sobre el 2-simplex.

La arquitectura es un transformer estandar de 4 capas, d_model 64, una sola cabeza de atencion de dimension 64, MLP de 256 unidades con activacion ReLU y LayerNorm, vocabulario de 3 tokens y contexto de 10 posiciones. Los pesos se distribuyen como un `state_dict` de PyTorch compatible con TransformerLens (`HookedTransformer`), no como safetensors ni GGUF.

Su relevancia es exclusivamente cientifica: es una pieza del proyecto "Atlas of Circuits & Manifolds", una coleccion de modelos pequenos y reproducibles para estudiar circuitos y variedades en redes neuronales. El autor reporta que una lectura lineal del flujo residual final recupera la creencia bayesiana optima con R² de 0.975 en datos reservados, aunque el mismo readout sobre la red sin entrenar ya alcanza 0.932, y el error cuadratico medio del readout es aproximadamente 10 veces el del paper original. El modelo no esta pensado para ningun uso downstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT) con LayerNorm y ReLU, exportado como `HookedTransformer` de TransformerLens |
| Parametros totales | no disponible (estimacion a partir de la config: 4 capas, d_model 64, d_mlp 256, d_vocab 3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 tokens (`n_ctx`: 10) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original) |
| Idiomas soportados | no aplica (vocabulario sintetico de 3 tokens del proceso Mess3) |
| Licencia | MIT |
| Formato de pesos | `state_dict` de PyTorch (`mess3_transformer.pt`) compatible con TransformerLens; `config.json` con ajustes de arquitectura y entrenamiento |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas con `d_model` = 64, una unica cabeza de atencion (`n_heads` = 1, `d_head` = 64), MLP de 256 unidades con ReLU y normalizacion LayerNorm. El vocabulario es de 3 tokens y la ventana de contexto de 10 posiciones, coherente con la tarea sintetica: predecir el siguiente simbolo de una cadena generada por el proceso de Markov oculto Mess3.

El entrenamiento se realizo con Adam (learning rate 1e-3) durante 30 000 pasos, con 512 secuencias por paso, sobre datos generados por el propio proceso Mess3 con x = 0.05 y alpha = 0.85. No se reporta numero total de tokens vistos, composicion del dataset mas alla del generador sintetico, ni fases de RLHF, DPO o ajuste por instrucciones. La innovacion metodologica no esta en la arquitectura, sino en el uso del checkpoint como objeto de estudio: el autor entrena una sonda lineal sobre el flujo residual final para comprobar si recupera la creencia bayesiana optima, y compara ese resultado con el de la red sin entrenar para separar la contribucion del aprendizaje de la que ya aporta el token actual.

## Capacidades

- Prediccion de siguiente token sobre secuencias del proceso Mess3 (vocabulario de 3 simbolos).
- Representacion implicita del estado de creencia bayesiano en el flujo residual: un readout lineal recupera la creencia con R² de 0.975 en datos reservados.
- Soporte para analisis de interpretabilidad mecanistica mediante hooks de TransformerLens (`HookedTransformer`).
- Extraccion de activaciones por capa y por cabeza para estudiar circuitos y representaciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: su vocabulario es sintetico.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Replicacion del experimento de Shai et al. 2024: cargar el checkpoint, entrenar un readout lineal sobre el flujo residual final y verificar la recuperacion de la geometria fractal del estado de creencia sobre el 2-simplex.
- Docencia de interpretabilidad mecanistica: modelo de juguete con 4 capas y vocabulario de 3 tokens para explicar conceptos de sonda lineal, flujo residual y representacion de estados latentes sin la complejidad de un LLM real.
- Estudio de lineas base: comparar el R² del modelo entrenado (0.975) con el de la red sin entrenar (0.932) para cuantificar cuanto de la representacion depende del entrenamiento y cuanto del token de entrada.
- Analisis de circuitos con TransformerLens: aplicar hooks para inspeccionar atencion y MLP capa a capa y localizar donde emerge la estructura de creencia.
- Validacion de metodologias de interpretabilidad: usar el modelo como banco de pruebas controlado antes de aplicar tecnicas de sonda a modelos mayores.
- Reproduccion de resultados del Atlas of Circuits & Manifolds: ejecutar la entrada interactiva `belief-fractal` y contrastar las metricas reportadas con las obtenidas localmente.

## Benchmarks y rendimiento

| Metrica | Valor reportado | Referencia |
|---|---|---|
| R² del readout lineal sobre flujo residual final (datos reservados) | 0.975 | Modelo entrenado |
| R² del mismo readout sobre red sin entrenar | 0.932 | Linea base |
| MSE del readout respecto al paper original | aproximadamente 10 veces mayor | Shai et al. 2024 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendrian sentido para un modelo con vocabulario de 3 tokens entrenado en una tarea sintetica.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB; el checkpoint es minusculo (repositorio de 0.0 GB) y cabe holgadamente en CPU.
- GPU recomendadas: ninguna en particular; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) sin restricciones.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo y TransformerLens (`HookedTransformer`); no es compatible con vLLM, llama.cpp, Ollama ni TGI por su formato de `state_dict` y su vocabulario sintetico.
- Latencia y throughput: no disponibles; irrelevantes para el caso de uso, que es analisis offline de activaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atlas-mess3-belief-transformer | no disponible (4 capas, d_model 64) | 10 | Mess3, interpretabilidad | MIT | Hugging Face |
| Modelos del paper Shai et al. 2024 | no disponible en la informacion proporcionada | no disponible | Mess3, interpretabilidad | no disponible | no disponible |
| Otras entradas del Atlas of Circuits & Manifolds | no disponible | no disponible | Tareas sinteticas de interpretabilidad | MIT (segun el autor) | GitHub y Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria mas alla de la referencia cualitativa al paper original (MSE del readout aproximadamente 10 veces mayor).

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que son modelos diminutos entrenados en tareas sinteticas y no estan pensados para ningun uso downstream.
- Vocabulario de 3 tokens y contexto de 10 posiciones: inutilizable para texto, codigo o cualquier tarea real.
- El readout MSE es aproximadamente 10 veces el del paper original, por lo que la replicacion es parcial y debe interpretarse con cautela.
- La linea base sin entrenar ya alcanza R² de 0.932, lo que sugiere que el token actual explica la mayor parte de la creencia; atribuir el rendimiento al aprendizaje requiere analisis adicional.
- Riesgo de alucinacion no aplica en el sentido habitual, pero cualquier conclusion extrapolada a LLM reales a partir de este modelo debe validarse por separado.
- No se reportan sesgos, idiomas ni evaluaciones de seguridad porque el modelo no opera sobre lenguaje natural.
- Licencia MIT: permite uso comercial segun los terminos de la licencia, aunque el modelo carece de utilidad practica fuera de la investigacion.
- Requiere reconstruir la arquitectura con el codigo del repositorio (`src/atlas/entries/belief_fractal.py`) antes de cargar el `state_dict`; no es un checkpoint autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/atlas-mess3-belief-transformer
- Paper de referencia (Shai et al. 2024): https://arxiv.org/abs/2405.15943
- Repositorio de codigo: https://github.com/BurnyCoder/circuits-and-manifolds-from-mechanistic-interpretability-in-llms-and-other-models-atlas
- Entrada interactiva del atlas: https://burnycoder.github.io/circuits-and-manifolds-from-mechanistic-interpretability-in-llms-and-other-models-atlas/#/entry/belief-fractal
