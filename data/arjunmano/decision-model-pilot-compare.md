# arjunmano/decision-model-pilot-compare

## Resumen

`decision-model-pilot-compare` es un modelo de decision (reranking por puntuacion independiente de opciones) publicado por el usuario arjunmano en Hugging Face. Deriva de `Qwen/Qwen3-0.6B`: no es un modelo conversacional, sino un ajuste fino disenado para recibir una pregunta junto con un conjunto de opciones y devolver una probabilidad para cada opcion. Utiliza una disposicion de evaluacion concreta ("separate layout") en la que las opciones no comparten contexto entre si, implementada en el archivo `separate_options.py` del repositorio.

El modelo fue entrenado sobre 19 967 preguntas y alcanzo un 53,2% de precision media entre habilidades en el paso 624 de validacion, segun la model card. Su relevancia practica no esta en el rendimiento bruto, sino en su caracter ilustrativo: sirve como referencia reproducible para pipelines de seleccion de opciones (evaluacion multiple, encaje de respuesta, comparacion de candidatos) y para comprobar los errores tipicos de usar estos modelos como chat (generacion de texto normal o `transformers serve` producen resultados incorrectos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino con evaluacion independiente por opcion ("separate layout") |
| Parametros totales | 596 049 920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer de aproximadamente 0,6 mil millones de parametros, y aplica un ajuste fino supervisado sobre 19 967 preguntas con un formato de "separate layout" y la bandera `--compare` del pipeline de entrenamiento del autor. En esta disposicion, cada opcion candidata se evalua por separado: las opciones no ven las demas y cada una recibe su propia puntuacion, de modo que la comparacion entre opciones se hace a nivel de probabilidad.

No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La metrica publicada es la precision media por habilidades en las preguntas de validacion: 53,2% en el paso 624. El repositorio incluye `validation.parquet` con las probabilidades generadas para cada pregunta de validacion, lo que permite reproducir la evaluacion.

## Capacidades

- Generacion de puntuaciones de probabilidad para un conjunto de opciones candidatas ante una pregunta.
- Seleccion de la opcion mas probable entre las suministradas (clasificacion de opciones).
- Comparacion de candidatos mediante puntuacion independiente por opcion (las opciones no se condicionan entre si).
- Evaluacion reproducible a partir de `validation.parquet`.
- No es un modelo de chat ni de generacion de texto libre; no se documentan capacidades de tool calling, agentes ni vision.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Seleccion de respuesta en preguntas de opcion multiple: el modelo recibe el enunciado y las opciones y devuelve una probabilidad por opcion; util como componente de evaluacion en benchmarks de razonamiento.
- Reranking de candidatos en pipelines de generacion: usar un generador que proponga varias respuestas y esta cabeza de decision para elegir la mas probable.
- Encaje de respuestas en sistemas de preguntas frecuentes: puntuar posibles respuestas frente a una consulta cuando existe un banco cerrado de opciones.
- Evaluacion de sistemas de IA: emplear `validation.parquet` y el script de inferencia del repositorio como referencia reproducible para comparar modelos de decision de tamano comparable.
- Investigacion sobre metodologias de ajuste fino: replicar el formato "separate layout" y `--compare` sobre el mismo modelo base para analizar el efecto de la disposicion de opciones en la precision.
- Prototipado de clasificacion ligera: en entornos con VRAM limitada, como alternativa pequena (0,6 B de parametros) a clasificadores de mayor tamano.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision media por habilidades (validacion) | 53,2% (paso 624) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 596 millones de parametros en safetensors ocupa aproximadamente 1,2 GB en FP16/BF16; el repositorio completo mide 2,4 GB, por lo que puede cargarse en GPUs consumer con holgura.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM efectiva es suficiente; GPUs como RTX 3060, RTX 4060 o superiores cubren el requisito sin problemas. No se requieren A100/H100.
- Ejecucion en CPU: viable, aunque no se documenta rendimiento.
- Opciones de despliegue: `transformers` con la clase `SeparateOptions` de `separate_options.py`. El autor advierte explicitamente que la generacion de texto normal y `transformers serve` producen resultados incorrectos. No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disposicion |
|---|---|---|---|---|---|
| decision-model-pilot-compare | 596 049 920 | no disponible | 53,2% (precision media, validacion) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (modelo base) | ~0,6 B | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de reranking por puntuacion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat: la generacion de texto libre y `transformers serve` producen resultados incorrectos. Debe usarse con `SeparateOptions` de `separate_options.py`.
- Precision moderada: 53,2% de precision media por habilidades en validacion, lo que limita su uso como clasificador fiable en tareas exigentes.
- Sesgos: no documentados en la informacion disponible; al derivar de Qwen3-0.6B, hereda potencialmente los del modelo base.
- Riesgo de alucinacion: no aplica a un modelo de puntuacion de opciones, pero las probabilidades no deben interpretarse como calibracion garantizada.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Apache 2.0: permite uso comercial con atribucion; verificar obligaciones del modelo base.
- Solo 0 descargas y 0 likes en el momento de la consulta; recomendable validar el repositorio y el script `separate_options.py` antes de integrarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/arjunmano/decision-model-pilot-compare
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
