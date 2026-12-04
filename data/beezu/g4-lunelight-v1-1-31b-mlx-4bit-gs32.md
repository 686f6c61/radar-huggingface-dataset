# beezu/G4-LuneLight-v1.1-31B-mlx-4bit-gs32

## Resumen

G4-LuneLight-v1.1-31B-mlx-4bit-gs32 es una cuantizacion en formato MLX de 4 bits del modelo zerofata/G4-LuneLight-v1.1-31B, un modelo de lenguaje de aproximadamente 30.700 millones de parametros construido sobre la arquitectura Gemma (etiqueta `gemma4` en Hugging Face). La conversion la ha realizado el usuario beezu mediante mlx-lm 0.32.2, empleando un tamano de grupo de 32 para la cuantizacion. El resultado es un artefacto de 23,1 GB pensado para ejecutarse en hardware Apple Silicon a traves del framework MLX.

El modelo resuelve el problema de desplegar un modelo de ~31B en equipos con memoria unificada limitada: la cuantizacion de 4 bits con grupo de 32 reduce el peso en memoria respecto a los pesos originales en bf16, manteniendo la fidelidad de la representacion gracias al tamano de grupo reducido. Es relevante para desarrolladores que trabajan en macOS y quieren inferencia local de un modelo conversacional de gran tamano sin depender de GPUs dedicadas.

La informacion publicada es escasa: la model card del repositorio cuantizado se limita a describir el proceso de conversion y remite a la model card original, que en la practica no aporta datos tecnicos utiles (su contenido es principalmente CSS de presentacion). No se documentan datos de entrenamiento, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma (etiqueta `gemma4`), detalles no disponibles |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 32 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `4-bit`) |

## Arquitectura y entrenamiento

La model card identifica el modelo base como zerofata/G4-LuneLight-v1.1-31B y lo etiqueta con `gemma4`, lo que sugiere una arquitectura derivada de la familia Gemma de Google, con aproximadamente 30,7B de parametros totales. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, no hay datos publicados sobre el volumen de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La model card original no aporta esta informacion. La unica innovacion tecnica documentada es la propia cuantizacion: conversion a MLX con mlx-lm 0.32.2 y cuantizacion de 4 bits con group size 32, que busca un equilibrio entre compresion y calidad de representacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en macOS: el modelo puede ejecutarse con MLX en equipos Apple Silicon con memoria unificada suficiente, ofreciendo conversaciones multi-turno sin conexion a servicios externos.
- Prototipado de aplicaciones de texto en entornos Apple: util para desarrolladores que quieren validar prompts y flujos conversacionales en local antes de desplegar en infraestructura mayor.
- Generacion de texto offline en entornos con restricciones de privacidad: al ejecutarse localmente, los datos no salen del equipo, lo que encaja en escenarios con requisitos de confidencialidad.
- Experimentacion con cuantizacion MLX: sirve como referencia para estudiar el impacto del 4-bit con group size 32 frente a otros formatos en un modelo de ~31B.
- Evaluacion comparativa de modelos base Gemma: permite contrastar el comportamiento de un derivado de Gemma de ~31B frente a otras variantes en tareas de texto.
- Base para fine-tuning o adaptaciones posteriores: al estar bajo Apache 2.0, puede servir de punto de partida para ajustes especificos, siempre que el hardware lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 23,1 GB en cuantizacion de 4 bits; se requiere al menos esa cantidad de memoria unificada libre, con margen adicional para el contexto y el estado de inferencia.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4); no es compatible de forma nativa con GPUs NVIDIA.
- Cabe en consumer hardware Apple: si, en equipos con 32 GB o mas de memoria unificada; en configuraciones de 24 GB el margen es muy ajustado.
- Opciones de despliegue: mlx-lm y el ecosistema MLX (por ejemplo, `mlx_lm.generate`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beezu/G4-LuneLight-v1.1-31B-mlx-4bit-gs32 | ~30,7B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| zerofata/G4-LuneLight-v1.1-31B (base) | ~30,7B | no disponible | safetensors | Apache 2.0 (segun el derivado) | Hugging Face |
| Otros derivados de Gemma de ~31B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion de 4 bits puede degradar la calidad respecto al modelo base en tareas sensibles a precision, como matematicas o codigo.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios especificos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- No se documentan requisitos de contexto ni limites de longitud de secuencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beezu/G4-LuneLight-v1.1-31B-mlx-4bit-gs32
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-v1.1-31B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
