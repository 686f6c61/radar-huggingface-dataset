# Estwld/YiqunCascadeRouter-verifier

## Resumen

YiqunCascadeRouter-verifier es un conjunto de adaptadores LoRA y cabezales de puntero entrenados sobre Qwen3-4B-Base para actuar como verificadores de respuestas de codigo dentro del sistema de enrutamiento YiqunCascadeRouter. El autor, Estwld, los publica como parte de su participacion en el track Performance de LLMRouterBench, donde el verificador decide si una respuesta candidata a una pregunta de programacion es correcta y completa.

Cada adaptador se ha inicializado en caliente desde el checkpoint `jaredpalmer/kev-4b@qwen3` y se ha ajustado durante una epoca con learning rate 2e-5, batch 4, acumulacion de gradiente 2, precision bf16 y estados de 1.024 tokens. Los datos de entrenamiento provienen exclusivamente de los splits de entrenamiento (70 %) de HumanEval, MBPP y LiveCodeBench, etiquetados como correctos o incorrectos.

El modelo es relevante para quienes investigan enrutamiento de LLM y verificacion de codigo, ya que ofrece un verificador ligero (adaptador sobre un modelo de 4B) que puede integrarse en pipelines de cascada para filtrar respuestas antes de escalar a modelos mayores. La licencia es MITNC-1.0 (MIT + NO CLAUDE), distinta de la Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Base) con adaptadores LoRA y cabezal de puntero |
| Parametros totales | No disponible (modelo base Qwen3-4B-Base; tamano de adaptadores no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estados de entrenamiento de 1.024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE); modelo base Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El verificador se construye sobre Qwen3-4B-Base, un transformer decoder-only, mediante adaptadores LoRA y un cabezal de puntero en formato Kev. Cada adaptador parte del checkpoint `jaredpalmer/kev-4b@qwen3` (snapshot `c4bfa11b0dc07691884f2d97f1c4c4c05c92e416`) y se ajusta durante una epoca con lr 2e-5, batch 4, acumulacion de gradiente 2, bf16 y estados de 1.024 tokens.

Los registros de entrenamiento emparejan una pregunta con una respuesta candidata y etiquetan si la respuesta es correcta. Los datos proceden de HumanEval, MBPP y LiveCodeBench, unicamente del 70 % de entrenamiento de cada semilla. Se publican cinco semillas (42, 999, 2024, 2025, 3407) con tres variantes por semilla: `fold0` (entrenado con la mitad A, evaluado en la mitad B), `fold1` (entrenado con la mitad B, evaluado en la mitad A) y `full` (entrenado con todas las preguntas de entrenamiento, usado para enrutamiento sobre candidatos de test reservados).

El veredicto para un candidato es la probabilidad de `true` para la pregunta "Is the candidate response a correct and complete answer to the question?". El reescalado se realiza con `verifier/score_released.py` del repositorio del router.

## Capacidades

- Verificacion binaria de respuestas de codigo: estima la probabilidad de que una respuesta candidata sea correcta y completa para una pregunta dada.
- Puntuacion de candidatos para enrutamiento en cascada: permite seleccionar o descartar respuestas antes de escalar a modelos mayores.
- Integracion con LLMRouterBench (track Performance) mediante el script `score_released.py`.
- Soporte de multiples semillas y folds para validacion out-of-fold y seleccion de politica.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio; el modelo esta especializado en la tarea de verificacion.

## Casos de uso

- Enrutamiento en cascada de respuestas de codigo: el verificador puntua las respuestas de un modelo pequeno y solo las que superan un umbral se aceptan, reduciendo el coste frente a invocar siempre un modelo mayor.
- Filtrado de candidatos en benchmarks de programacion: en evaluaciones sobre HumanEval, MBPP o LiveCodeBench, el verificador permite estimar la calidad de respuestas sin ejecutar tests unitarios.
- Seleccion de politica de enrutamiento: las variantes `fold0` y `fold1` permiten validar out-of-fold la politica de enrutamiento antes de desplegar la variante `full`.
- Investigacion en LLMRouterBench: reproduccion de resultados del track Performance con las cinco semillas publicadas.
- Control de calidad en pipelines de generacion de codigo: descartar respuestas de baja probabilidad antes de mostrarlas al usuario o de integrarlas en un PR.
- Ensemble de verificadores: combinar las puntuaciones de varias semillas para reducir la varianza en la decision de aceptar o rechazar una respuesta.
- Evaluacion comparativa de modelos generadores: usar el verificador como juez automatico para comparar la calidad de distintos modelos de codigo sin coste de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el esquema de evaluacion (folds out-of-fold y test reservado) pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,1 GB y el modelo base es Qwen3-4B-Base, por lo que en bf16 se estiman alrededor de 8-9 GB para el modelo base mas los adaptadores.
- GPU recomendadas: no especificadas por el autor; por tamano del modelo base, cabria en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4090) en bf16 o cuantizado.
- Cabe en consumer GPU: previsiblemente si, en GPUs de 12 GB o mas con cuantizacion; no confirmado por el autor.
- Opciones de despliegue: PEFT sobre Qwen3-4B-Base; el autor proporciona `verifier/score_released.py` para el reescalado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El verificador esta entrenado exclusivamente con datos de HumanEval, MBPP y LiveCodeBench; su generalizacion a otros dominios de codigo o a lenguajes no representados en esos benchmarks no esta garantizada.
- La puntuacion es una probabilidad de correccion, no una garantia; puede producir falsos positivos y falsos negativos.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia MITNC-1.0 (MIT + NO CLAUDE) impide el uso con Claude; conviene revisar el archivo `LICENSE` antes de uso comercial.
- El modelo base Qwen3-4B-Base y el checkpoint `jaredpalmer/kev-4b` son Apache-2.0, pero los adaptadores publicados estan bajo MITNC-1.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- La longitud de contexto no esta documentada; el entrenamiento usa estados de 1.024 tokens, por lo que entradas mas largas pueden degradar la verificacion.
- No se documentan tipos de cuantizacion ni formatos GGUF; el despliegue en entornos sin PEFT no esta soportado de forma explicita.

## Enlaces

- Hugging Face: https://huggingface.co/Estwld/YiqunCascadeRouter-verifier
- Repositorio del router: https://github.com/ZhangYiqun018/YiqunCascadeRouter
- Checkpoint de inicializacion: https://github.com/jaredpalmer/kev
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Checkpoint `jaredpalmer/kev-4b`: https://huggingface.co/jaredpalmer/kev-4b
