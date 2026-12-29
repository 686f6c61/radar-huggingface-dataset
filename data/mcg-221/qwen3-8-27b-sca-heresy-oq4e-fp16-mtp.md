# McG-221/Qwen3.8-27B-SCA-heresy-oQ4e-fp16-mtp

## Resumen

Qwen3.8-27B-SCA-heresy-oQ4e-fp16-mtp es una cuantizacion en formato MLX del modelo base heresy-org/Qwen3.8-27B-SCA-heresy, publicada por el usuario McG-221. Se trata de un derivado de la familia Qwen3.8 de 27.000 millones de parametros, adaptado para ejecutarse en Apple Silicon mediante la libreria MLX con cuantizacion de 4 bits en el formato oQ4e. El repositorio ocupa 5,0 GB y esta etiquetado como modelo cuantizado de 4 bits compatible con mlx-vlm.

Su relevancia practica radica en que permite ejecutar un modelo de 27B en hardware Apple (chips M-series) con un consumo de memoria reducido, a cambio de la perdida de precision inherente a la cuantizacion de 4 bits. El sufijo "fp16-mtp" sugiere la inclusion de pesos en fp16 para la cabeza de prediccion multi-token (multi-token prediction), aunque la model card no lo detalla. La informacion disponible es muy limitada: no se publican datos de licencia, idiomas, pipeline, benchmarks ni composicion del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8; detalles no disponibles) |
| Parametros totales | 27B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato oQ4e) con componentes fp16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (cuantizado oQ4e); tamano del repo 5,0 GB |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO. Por el nombre del modelo se infiere que deriva de Qwen3.8-27B, pero no hay detalles verificables en la informacion disponible.

El proceso de conversion a MLX con cuantizacion oQ4e es una transformacion post-entrenamiento orientada a la inferencia en Apple Silicon. El sufijo "mtp" apunta a la inclusion de una cabeza de multi-token prediction en fp16, una tecnica de decodificacion especulativa que predice varios tokens por paso para acelerar la generacion; sin embargo, la model card no confirma su funcionamiento ni su impacto en el rendimiento.

## Capacidades

- Generacion de texto: capacidad esperada por su origen en la familia Qwen3.8, aunque no confirmada en la documentacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): la referencia a mlx-vlm sugiere soporte de vision, pero no se confirma en la model card.
- Decodificacion especulativa: posible via multi-token prediction (sufijo mtp), no confirmada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta cuantizado a 4 bits en formato MLX y ocupa 5,0 GB, por lo que puede cargarse en equipos con 16-32 GB de memoria unificada para prototipado y pruebas offline sin depender de la nube.
- Desarrollo de asistentes personales en escritorio: al ejecutarse con mlx-vlm, puede integrarse en aplicaciones nativas de macOS que requieran generacion de texto local con baja latencia y sin conexion.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de calidad de oQ4e frente al modelo base heresy-org/Qwen3.8-27B-SCA-heresy en tareas concretas.
- Pruebas de decodificacion especulativa: si la cabeza MTP funciona, sirve para experimentar con aceleracion de generacion en MLX frente a decodificacion autoregresiva estandar.
- Prototipado de pipelines de vision-lenguaje: la compatibilidad con mlx-vlm permite probar tareas multimodales en local, siempre que el modelo base las soporte.
- Educacion y experimentacion: adecuado para aprender a convertir y ejecutar modelos cuantizados en MLX sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 5,0 GB para los pesos en 4 bits, mas overhead de contexto y activaciones; se recomienda al menos 8-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: chips Apple M1/M2/M3/M4 (familia M-series); no aplica a GPUs NVIDIA o AMD con MLX.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente; no es compatible con GPUs CUDA en su formato actual.
- Opciones de despliegue: mlx-vlm y el ecosistema MLX de Apple; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| McG-221/Qwen3.8-27B-SCA-heresy-oQ4e-fp16-mtp | 27B | no disponible | 4-bit oQ4e (MLX) | no disponible | Hugging Face, 5,0 GB |
| heresy-org/Qwen3.8-27B-SCA-heresy | 27B | no disponible | no disponible (modelo base) | no disponible | Hugging Face |
| Qwen3.8-27B (familia original) | 27B | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

Los datos de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- La cuantizacion de 4 bits (oQ4e) puede degradar la precision en tareas de razonamiento, matematicas y codigo frente al modelo base en fp16/bf16.
- No se publica licencia, lo que impide determinar si el uso comercial esta permitido; conviene consultar la licencia del modelo base heresy-org/Qwen3.8-27B-SCA-heresy antes de usarlo en produccion.
- No hay informacion sobre sesgos, datos de entrenamiento ni idiomas soportados.
- Riesgo de alucinacion no evaluado: no existen benchmarks publicados para este derivado.
- El modelo esta restringido al ecosistema MLX y a hardware Apple Silicon; no es directamente portable a CUDA sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.
- La funcionalidad de multi-token prediction (mtp) no esta documentada ni verificada.

## Enlaces

- Hugging Face: https://huggingface.co/McG-221/Qwen3.8-27B-SCA-heresy-oQ4e-fp16-mtp
- Modelo base: https://huggingface.co/heresy-org/Qwen3.8-27B-SCA-heresy
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
