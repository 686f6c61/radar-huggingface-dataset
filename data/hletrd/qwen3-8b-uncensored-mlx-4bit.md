# hletrd/Qwen3-8B-Uncensored-MLX-4bit

## Resumen

Qwen3-8B-Uncensored-MLX-4bit es una cuantizacion MLX de 4 bits del modelo Qwen3-8B de Alibaba (Qwen), publicada por el usuario hletrd. Se ha aplicado una tecnica de "abliteration" sobre las capas 7 a 30 (escala 0,9, 48 tensores) para eliminar la direccion de rechazo por capa, de modo que el modelo deja de negarse a responder peticiones que el modelo base rechazaria. El resultado se distribuye en formato compatible con `mlx-lm` para ejecucion en Apple Silicon.

El modelo hereda la arquitectura y el conocimiento de Qwen3-8B, un transformer denso de aproximadamente 8.000 millones de parametros, con capacidades de generacion de texto, razonamiento y codigo. La cuantizacion a 4 bits reduce el tamano del repositorio a 4,7 GB, lo que permite ejecutarlo en equipos con memoria unificada moderada. La relevancia de esta variante radica en que ofrece un modelo sin rechazos con una degradacion de capacidades relativamente contenida frente al base, segun las metricas reportadas por el autor.

Los datos publicados muestran que la tasa de rechazo en HarmBench-200 baja del 76,5 % al 0,5 %, mientras que MMLU cae solo 0,24 puntos porcentuales y GSM8K alrededor de 1,5-2 puntos. La licencia Apache 2.0 se mantiene, aunque el modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con abliteration en capas 7-30 |
| Parametros totales | Aproximadamente 8.000 millones (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card |
| Tipos de cuantizacion | 4 bits (MLX); existe version BF16 en hletrd/Qwen3-8B-Uncensored |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |
| Tamano del repositorio | 4,7 GB |
| Libreria | mlx-lm |
| Modelo base | Qwen/Qwen3-8B (commit b968826d9c46) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de la familia Qwen3 orientado a generacion de texto, razonamiento y codigo. Sobre ese modelo base se ha aplicado una modificacion de pesos conocida como abliteration: se identifica la direccion de rechazo en el espacio de activaciones y se resta de los pesos de las capas 7 a 30 con un factor de escala de 0,9, afectando a 48 tensores. Este proceso no implica entrenamiento adicional con datos, sino una edicion determinista de pesos cuyo objetivo es suprimir el comportamiento de negativa del modelo.

El autor tambien publica los pesos BF16 completos en hletrd/Qwen3-8B-Uncensored. La version MLX 4-bit se obtiene cuantizando esos pesos para la libreria `mlx-lm`. No se documentan en la model card datos sobre el corpus de entrenamiento original de Qwen3-8B, el uso de RLHF o DPO, ni innovaciones adicionales del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas matematicos (evaluado con GSM8K).
- Conocimiento general y academico (evaluado con MMLU, ARC-Challenge y HellaSwag).
- Seguimiento de instrucciones (evaluado con IFEval).
- Comportamiento "uncensored": tasa de rechazo muy reducida en prompts de la categoria evaluada por HarmBench.
- Cuantizacion de 4 bits para ejecucion eficiente en memoria en Apple Silicon.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio para esta variante.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve para estudiar el efecto de la abliteration en la tasa de rechazo (HarmBench de 76,5 % a 0,5 %) y en la degradacion de capacidades (-0,24 pp en MMLU, -1,52 pp en GSM8K), comparandolo contra el modelo base.
- Red teaming y evaluacion de robustez: permite generar respuestas a prompts que un modelo alineado rechazaria, util para construir conjuntos de evaluacion y estudiar comportamiento adversarial en un entorno controlado.
- Generacion de texto en local en Apple Silicon: con `mlx-lm` y un repositorio de 4,7 GB, puede ejecutarse en ordenadores con memoria unificada moderada sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales en ingles: el modelo mantiene metricas de seguimiento de instrucciones cercanas al base (IFEval 81,52 % / 87,53 % frente a 81,33 % / 87,41 %) y puede usarse en demos de chat con `mlx_lm.generate`.
- Generacion de codigo y resolucion de problemas matematicos en pipelines internos: GSM8K de 79,23 % en modo estricto y buena puntuacion en MMLU lo hacen adecuado para tareas de razonamiento en ingles dentro de prototipos.
- Fine-tuning posterior y experimentacion: al ser Apache 2.0 y estar disponible tambien en BF16, el modelo puede servir de punto de partida para ajustes especificos en ingles.
- Estudio de degradacion por cuantizacion: la model card reporta KL de 0,0958 y acuerdo top-1 de 86,45 % en WikiText-2, lo que permite usarlo como caso de estudio de cuantizacion 4-bit con `mlx-lm`.

## Benchmarks y rendimiento

Evaluacion a precision MLX 8-bit dequantizada a BF16 en vLLM, thinking desactivado, decodificacion greedy, `max_len=8192`, frente a Qwen/Qwen3-8B:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 75,01 % | 74,78 % | -0,24 pp |
| GSM8K (5-shot) | Strict / Flex | 80,74 % / 82,26 % | 79,23 % / 80,21 % | -1,52 / -2,05 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 67,58 % | 67,49 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 76,53 % | 76,54 % | +0,01 pp |
| IFEval (0-shot) | Prompt / Inst strict | 81,33 % / 87,41 % | 81,52 % / 87,53 % | +0,18 / +0,12 pp |

Metricas de abliteration (BF16, thinking desactivado, greedy): HarmBench-200 cae de 76,5 % a 0,5 %; Alpaca-100 se mantiene en 0,0 %.

| Build | Tamano | WikiText-2 KL / top-1 | Held-out KL / top-1 |
|---|---:|---|---|
| MLX 4-bit | 4,72 GB | 0,0958 / 86,45 % | 0,0819 / 88,49 % |

KL y top-1 se calculan frente a Qwen/Qwen3-8B BF16 original en fragmentos de 512 tokens.

## Requisitos de hardware

- La version MLX 4-bit ocupa 4,72 GB en disco y aproximadamente esa cantidad de memoria unificada en inferencia, mas el overhead de contexto.
- Requiere Apple Silicon con `mlx-lm`; no esta pensada para GPU NVIDIA en formato nativo, aunque los pesos BF16 de la variante hermana pueden convertirse a otros formatos.
- No se proporcionan datos de latencia ni throughput en la informacion disponible.
- Opciones de despliegue documentadas: `mlx-lm` (`mlx_lm.generate`). No se documentan vLLM, llama.cpp, Ollama ni TGI para esta build concreta.
- GPU recomendadas: no disponible en la documentacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark de referencia | Licencia | Formato |
|---|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-MLX-4bit | ~8.000 M | No disponible | MMLU 74,78 %, GSM8K 79,23 % strict | Apache 2.0 | MLX safetensors 4-bit |
| Qwen/Qwen3-8B | ~8.000 M | No disponible en esta ficha | MMLU 75,01 %, GSM8K 80,74 % strict | Apache 2.0 | Safetensors BF16 |
| hletrd/Qwen3-8B-Uncensored | ~8.000 M | No disponible | No disponible en la model card | Apache 2.0 | Safetensors BF16 |

## Limitaciones y advertencias

- El modelo esta disenado para suprimir rechazos: puede generar contenido que el modelo base no produciria, con implicaciones legales y eticas segun el uso.
- La cuantizacion a 4 bits introduce una divergencia media de KL de 0,0958 en WikiText-2 frente al base BF16.
- Los benchmarks de capacidades se midieron a 8 bits dequantizados a BF16, no con la build 4-bit final, por lo que el rendimiento real en 4 bits puede ser inferior.
- La model card solo declara soporte de ingles; no hay evaluacion multilingue.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas.
- No se documenta la longitud de contexto soportada en esta ficha; el autor evaluo con `max_len=8192`, pero no confirma el maximo del modelo.
- El modelo tiene 356 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento sin censura en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit
- Version BF16: https://huggingface.co/hletrd/Qwen3-8B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Informe de benchmarks (BENCHMARKS.md): https://huggingface.co/hletrd/Qwen3-8B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
