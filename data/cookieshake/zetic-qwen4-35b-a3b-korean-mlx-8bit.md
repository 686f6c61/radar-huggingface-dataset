# cookieshake/ZETIC-Qwen4-35B-A3B-Korean-mlx-8bit

## Resumen

ZETIC-Qwen4-35B-A3B-Korean-mlx-8bit es una conversion cuantizada a 8 bits del modelo ZETIC-ai/Qwen4-35B-A3B-Korean, publicada por el usuario cookieshake. El modelo base es un derivado afinado para coreano de la familia Qwen4, con arquitectura MoE (mezcla de expertos) identificada en los tags como qwen4_moe, y con un total de 35B parametros y 3B parametros activos segun la nomenclatura del identificador. La conversion emplea el formato MLX, disenado para ejecucion en Apple Silicon, y conserva la licencia Apache-2.0 del modelo original.

La relevancia de esta publicacion es doble: por un lado, pone a disposicion de la comunidad un modelo coreano de gran tamano en un formato optimizado para Mac; por otro, documenta de forma transparente las limitaciones practicas de la conversion, ya que el autor reconoce que la generacion no pudo verificarse en su maquina de 64 GB de memoria unificada por falta de memoria. El repositorio ocupa 59 GB y el modelo pesa aproximadamente 55 GB en disco.

Se trata de un artefacto derivado, no de un modelo original: los pesos proceden de la release "Model Soup 35%" de ZETIC-ai y la unica transformacion aplicada es la cuantizacion. No se han publicado resultados de benchmarks propios en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4 (tipo qwen4_moe / qwen4_exp en mlx-lm) |
| Parametros totales | 35B (segun nomenclatura del identificador; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura del identificador; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, group size 64, modo affine (8.503 bits por peso) |
| Idiomas soportados | no disponible (el modelo base esta orientado a coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), incluye tiktoken.model |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, segun los tags qwen4_moe y qwen4-moe. El identificador indica 35B parametros totales con 3B activos por token, lo que sugiere un diseno de activacion dispersa orientado a mantener un coste de inferencia bajo en relacion al tamano total. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO.

La unica transformacion documentada es la cuantizacion a 8 bits con group size 64 mediante mlx_lm.convert en la rama main de mlx-lm. El autor indica que los pesos son la release "Model Soup 35%" del modelo base, convertidos sin cambios mas alla de la cuantizacion. El tokenizador requiere las dependencias tiktoken y xgrammar, e incluye el vocabulario BPE tiktoken.model del repositorio original. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en coreano, heredada del modelo base afinado por ZETIC-ai.
- Razonamiento y generacion de codigo: capacidades propias de la familia Qwen4, aunque no verificadas en esta conversion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el modelo base esta especializado en coreano.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de lenguaje natural en coreano en entornos Apple Silicon: el modelo puede emplearse para tareas de generacion y analisis de texto en coreano sobre Macs con 96 GB o mas de memoria unificada, aprovechando el formato MLX nativo.
- Prototipado local de asistentes conversacionales: gracias a su naturaleza MoE con 3B parametros activos, el coste computacional por token es reducido en comparacion con un modelo denso de 35B, lo que facilita iteraciones rapidas en desarrollo.
- Investigacion sobre cuantizacion MLX: el repositorio sirve como referencia reproducible de una conversion a 8 bits con group size 64, util para estudiar el impacto de la cuantizacion en modelos MoE.
- Evaluacion comparativa de modelos coreanos: permite contrastar el rendimiento del modelo base frente a otras alternativas en tareas especificas de coreano, siempre que se disponga del hardware adecuado.
- Fine-tuning posterior sobre datos propios: al estar bajo licencia Apache-2.0 y en safetensors, puede servir de punto de partida para ajustes especificos en dominio, aunque requiere infraestructura con memoria suficiente.
- Despliegue en pipelines de generacion de texto offline: para flujos que requieran confidencialidad de datos y ejecucion local en hardware Apple, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las cifras de benchmark de la model card del modelo base son del autor original (ZETIC-ai) y no han sido verificadas en esta conversion.

## Requisitos de hardware

- VRAM/memoria estimada: el modelo ocupa aproximadamente 55 GB en disco, por lo que requiere al menos 64 GB de memoria unificada para cargar, y el autor recomienda 96 GB o mas para generar.
- GPU recomendadas: Macs con chip Apple Silicon y 96 GB o mas de memoria unificada (por ejemplo, Mac Studio con M2 Ultra o M3 Ultra). No aplicable a GPU NVIDIA en este formato.
- Cabe en consumer GPU: no en el sentido habitual; el formato MLX esta disenado para Apple Silicon. En una Mac de 64 GB el autor reporto fallo de carga por Insufficient Memory (kIOGPUCommandBufferCallbackErrorOutOfMemory), ya que el limite de working set de Metal es de aproximadamente 51 GiB.
- Opciones de despliegue: mlx-lm en su rama main, con el remapeo de tipo de modelo qwen4_moe a qwen4_exp. Requiere tiktoken y xgrammar instalados.
- Latencia y throughput: no disponibles; la generacion no pudo verificarse en el hardware del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZETIC-Qwen4-35B-A3B-Korean-mlx-8bit | 35B totales / 3B activos (sin verificar) | no disponible | Apache-2.0 | MLX safetensors 8-bit | Conversion de cookieshake; generacion no verificada |
| ZETIC-ai/Qwen4-35B-A3B-Korean | 35B totales / 3B activos (sin verificar) | no disponible | Apache-2.0 | safetensors | Modelo base original, pesos sin cuantizar |
| Otros modelos Qwen4 MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

## Limitaciones y advertencias

- La generacion no ha sido verificada por el autor: el modelo fallo al cargar en una Mac de 64 GB por falta de memoria, por lo que no hay evidencia practica de que la conversion funcione correctamente en inferencia.
- Requiere 96 GB o mas de memoria unificada en Apple Silicon; no es apto para Macs de 64 GB ni para GPU NVIDIA en este formato.
- El tipo de modelo qwen4_moe no esta registrado en las versiones publicadas de mlx-lm; es necesario usar la rama main y aplicar un remapeo manual, lo que anade fragilidad al despliegue.
- Dependencia de tiktoken y xgrammar para el tokenizador, que deben instalarse por separado.
- El recuento de parametros (35B totales, 3B activos) procede del identificador y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base, que no se detallan.
- Idiomas soportados no declarados formalmente; el modelo base esta orientado a coreano, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Licencia Apache-2.0 permite uso comercial, pero al ser un artefacto derivado conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookieshake/ZETIC-Qwen4-35B-A3B-Korean-mlx-8bit
- Modelo base: https://huggingface.co/ZETIC-ai/Qwen4-35B-A3B-Korean
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
