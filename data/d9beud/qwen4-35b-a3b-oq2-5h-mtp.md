# d9beuD/Qwen4-35B-A3B-oQ2.5h-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5h-mtp es una cuantizacion MLX del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura `qwen4_moe`, capacidades multimodales (entrada de imagen y texto) y una cabeza de prediccion multi-token (MTP) preservada. El objetivo de esta publicacion es ofrecer una version comprimida del modelo original que quepa en equipos Apple Silicon con memoria unificada moderada, manteniendo el maximo de calidad posible mediante tecnicas de cuantizacion avanzada.

La cuantizacion emplea el formato oQ nivel 2.5 de la herramienta oQh (oMLX v0.8.5), con rotacion de Hadamard, calibracion por matriz de importancia (imatrix) y precision mixta. El resultado ocupa aproximadamente 28 GB, con un tamano efectivo de unos 3,92 bits por peso. El modelo conserva el encoder de vision, la tabla de embeddings N-gram y la cabeza MTP del modelo original.

Es relevante porque demuestra como tecnicas de cuantizacion con rotacion ortogonal y calibracion por capas permiten reducir un modelo MoE multimodal de gran tamano a un formato ejecutable en hardware de consumo Apple, a costa de requerir un runtime especifico (oMLX), ya que `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (`qwen4_moe`) con cabeza MTP y encoder de vision |
| Parametros totales | 27.276.671.635 (segun safetensors; el nombre indica 35B, discrepancia no aclarada en la model card) |
| Parametros activos | no disponible (el nombre indica A3B, es decir, ~3B activos, pero la model card no lo confirma) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ 2.5 con precision mixta: 8-bit (5,1%), 4-bit (37,8%), 3-bit (35,2%), 2-bit (21,9%); tamano efectivo ~3,92 bits por peso; group size 64 (algunos modulos 32 o 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (con tensores oQh `.oqh_scales` y `.oqh_signs`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidades multimodales (pipeline `image-text-to-text`), encoder de vision integrado y una cabeza de prediccion multi-token (MTP) de una capa (`mtp_num_hidden_layers: 1`) que permite decodificacion especulativa. Incluye tambien una tabla de embeddings N-gram. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Se aplico rotacion de Walsh-Hadamard con signos aleatorios fijos sobre bloques de 256 canales de entrada a 120 proyecciones de expertos enrutados (`switch_mlp` gate/up/down de cada capa del decoder); las activaciones se rotan al vuelo mediante los kernels de oMLX, de modo que el modelo calcula la misma funcion. La calibracion se realizo con el conjunto `oqe_code_multilingual` (1.024 muestras de 512 tokens, adaptativo entre 128 y 1.024 muestras en 8 rondas), transmitiendo una capa del decoder a la vez desde el checkpoint bf16 original, sin modelo proxy. Se activaron 31.476 de 31.488 expertos enrutados (99,96%). La cuantizacion se hizo contra la matriz de Gram de la entrada de calibracion (estilo GPTQ), logrando un error ponderado por Hessiano un 25,1% inferior al redondeo simple en los tensores rotados.

## Capacidades

- Generacion de texto y razonamiento en el modelo base.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP preservada.
- Capacidades de codigo y matematicas propias del modelo base (no detalladas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: el conjunto de calibracion se denomina `oqe_code_multilingual`, lo que sugiere cobertura multilingue, pero no se detalla.
- Tokenizer oficial Qwen4 con codificacion de chat personalizada (requiere `trust_remote_code=True`).

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo esta disenado para ejecutarse en equipos con mas de 28 GB de memoria unificada (por ejemplo, 48 GB), lo que permite desplegar un MoE multimodal de gran tamano en hardware de consumo Apple sin GPU dedicada.
- Prototipado de asistentes multimodales: al aceptar entrada de imagen y texto, sirve para experimentar con pipelines de vision-lenguaje en local antes de escalar a infraestructura mayor.
- Generacion de codigo asistida en local: la calibracion se realizo sobre un conjunto orientado a codigo multilingue, lo que sugiere un rendimiento razonable en tareas de programacion, adecuado para entornos de desarrollo con requisitos de privacidad.
- Decodificacion especulativa acelerada: la cabeza MTP permite generar varios tokens por paso en oMLX, util para reducir latencia en aplicaciones interactivas de chat.
- Investigacion sobre cuantizacion: el modelo sirve como referencia reproducible para estudiar el impacto de la rotacion de Hadamard y la calibracion imatrix en modelos MoE multimodales.
- Evaluacion comparativa de metodos de cuantizacion: al existir versiones oQe (sin rotacion) y oQ estandar del mismo nivel, permite comparar calidad y velocidad entre enfoques sobre el mismo modelo base.
- Despliegue en entornos sin conectividad: al ejecutarse localmente, es adecuado para escenarios con datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una metrica de error de cuantizacion: el error ponderado por Hessiano en los tensores rotados es un 25,1% inferior al redondeo simple.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 28 GB de pesos; se necesita un Mac con memoria unificada superior a esa cifra (por ejemplo, 48 GB).
- GPU recomendadas: hardware Apple Silicon con memoria unificada; no aplica a GPU NVIDIA/AMD por el formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 48 GB o mas de memoria unificada; no en GPU dedicadas convencionales por incompatibilidad de formato.
- Opciones de despliegue: exclusivamente oMLX v0.8.5 o posterior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura. Los tensores oQh requieren los kernels especificos de oMLX.
- Latencia y throughput: no disponibles. La model card advierte que en oMLX v0.8.5 los tensores oQh aun no usan los kernels fusionados de decodificacion MoE, por lo que la decodificacion puede ser algo mas lenta que la version oQe del mismo nivel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5h-mtp (este) | 27,28B (safetensors) | no disponible | oQ 2.5 + Hadamard + imatrix, ~3,92 bits/peso, 28 GB | Apache 2.0 | oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ2.5e-mtp | mismo tamano | no disponible | oQ 2.5 sin rotacion, 28 GB | Apache 2.0 | oMLX v0.8.5+ |
| Qwen4-35B-A3B-oQ2.5-mtp | mismo tamano | no disponible | oQ 2.5 estandar, 28 GB | Apache 2.0 | oMLX v0.8.5+ |
| Qwen/Qwen4-35B-A3B (base) | 35B (segun nombre) | no disponible | bf16 original | Apache 2.0 | ecosistema Qwen |

Las tres variantes cuantizadas tienen el mismo tamano; la diferencia radica en el metodo de cuantizacion (rotacion Hadamard vs. sin rotacion vs. estandar) y en el compromiso entre calidad y velocidad de decodificacion.

## Limitaciones y advertencias

- Requiere oMLX v0.8.5 o posterior; no funciona con `mlx-lm` ni `mlx-vlm` estandar.
- Los tensores oQh (`.oqh_scales`, `.oqh_signs`) solo los cargan los kernels de oMLX; otros loaders los rechazan por diseno.
- La decodificacion puede ser mas lenta que la version oQe del mismo nivel porque los kernels fusionados de decodificacion MoE aun no se aplican a los tensores oQh en oMLX v0.8.5.
- El tokenizer requiere `trust_remote_code=True` para cargar la codificacion de chat oficial de Qwen4.
- Posible riesgo de alucinacion inherente al modelo base; no cuantificado en la informacion.
- Sesgos conocidos: no disponibles en la informacion.
- Limitaciones de contexto e idioma: no disponibles.
- La cuantizacion a ~3,92 bits por peso puede degradar la calidad respecto al modelo bf16 original, especialmente en las capas con mas proporcion de 2-bit (21,9% de los parametros cuantizados).
- Existe una discrepancia entre el nombre del modelo (35B) y el recuento real de parametros en safetensors (27,28B) que la model card no aclara.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version oQe (sin rotacion): https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5e-mtp
- Version oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5-mtp
- Herramienta oQh / oMLX: https://github.com/jundot/omlx
- Informe de calibracion imatrix: `oq_imatrix_report.json` (en el repositorio del modelo)
- Documentacion del tokenizer: `README-tokenizer.md` (en el repositorio del modelo)
- Directorio de compatibilidad de tokenizer: `tokenizer-compat/` (en el repositorio del modelo)
