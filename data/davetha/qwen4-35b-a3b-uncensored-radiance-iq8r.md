# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ8R es una cuantizacion int8 del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario davetha. Se trata de un contenedor en formato Radiance pensado para ejecutarse en dos tarjetas GPU de 32 GB cada una (configuracion tensor-parallel de 2), empleando cuantizacion int8 sin datos de calibracion (data-free). El modelo base es una variante "uncensored" (sometida a ablacion direccional de rango 2) del Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun se deduce de la nomenclatura A3B.

La relevancia de esta publicacion es doble. Por un lado, demuestra una receta de cuantizacion int8 especifica para hardware AMD (ROCm, RDNA4) orientada a reducir los requisitos de VRAM frente al modelo en bf16. Por otro, aplica una tecnica de ablacion que elimina los mecanismos de rechazo del modelo original, lo que lo hace inadecuado para practicamente cualquier despliegue en produccion con requisitos de seguridad o cumplimiento.

En el momento de redactar esta ficha el repositorio se encuentra en estado "coming soon": el autor indica que el contenedor, los resultados de rechazo, la divergencia KL frente al modelo bf16 y las cifras de velocidad se publicaran cuando el trabajo este terminado. El repositorio registra 0 descargas y 0 likes, y los pesos pueden no estar disponibles todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun nomenclatura del modelo base; detalles no disponibles |
| Parametros totales | 35.000 millones (deducido de la nomenclatura "35B") |
| Parametros activos | 3.000 millones (deducido de la nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (grupo 128, fwht128); E4M3 para mezcladores de hiperconexion y tabla n-gram; lm_head int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor Radiance (no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible solo describe la receta de cuantizacion, no el entrenamiento del modelo base. El contenedor Radiance aplica int8 con rotacion a tres componentes: el tronco (trunk), los expertos y las claves/valores del modulo PLE (probablemente "parallel linear experts" o similar, no confirmado), con grupo de cuantizacion de 128 y rotacion FWHT de 128 puntos. Los mezcladores de hiperconexion y la tabla n-gram se almacenan en formato E4M3 (float8), y el lm_head tambien se cuantiza a int8. La cuantizacion es data-free, es decir, no requiere conjunto de calibracion.

El modelo base Qwen4-35B-A3B-Uncensored aplica una ablacion direccional de rango 2 sobre el Qwen4 original, una tecnica de "abliteration" que proyecta fuera del espacio de activaciones la direccion asociada a los comportamientos de rechazo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El contenedor requiere soporte especifico de Qwen4 en Radiance, disponible en la pull request 801 del repositorio del proyecto en Codeberg.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, si bien no se detallan capacidades concretas en la informacion disponible.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, sin confirmacion en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "uncensored": el modelo responde a peticiones que el original rechazaria, segun advierte explicitamente el autor.
- Capacidad especial: cuantizacion int8 optimizada para ROCm y RDNA4, con despliegue en dos GPU de 32 GB.

## Casos de uso

- Investigacion sobre cuantizacion int8 en hardware AMD: el contenedor permite estudiar el impacto de la cuantizacion data-free con rotacion FWHT sobre un MoE de 35B en GPUs RDNA4, comparando la divergencia KL frente al bf16.
- Evaluacion de tecnicas de ablacion direccional: util para medir cuantitativamente la eficacia y los efectos secundarios de la ablacion de rango 2 sobre los mecanismos de rechazo.
- Despliegue local en estaciones de trabajo con dos GPU de 32 GB: la configuracion tensor-parallel de 2 encaja en equipos con dos tarjetas AMD de gama alta, reduciendo el coste frente a alternativas en bf16.
- Pruebas de robustez y red teaming: al eliminar los rechazos, sirve como modelo de referencia para estudiar comportamientos no filtrados y disenar defensas.
- Experimentacion con el runtime Radiance: permite validar el soporte de Qwen4 en Radiance (PR 801) y comparar su rendimiento con vLLM o llama.cpp.
- Generacion de contenido sin restricciones en entornos controlados de investigacion: siempre que se cumplan los requisitos legales y eticos aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que los resultados de rechazo (con juez estricto, contando respuestas sustitutivas como fallos), la divergencia KL frente al modelo bf16 y las cifras de velocidad se publicaran cuando el contenedor este terminado.

## Requisitos de hardware

- VRAM estimada: el contenedor esta disenado para dos GPU de 32 GB (64 GB en total), con tensor-parallel de 2. La cuantizacion int8 reduce aproximadamente a la mitad el espacio frente a bf16, pero el reparto exacto por tarjeta no se detalla.
- GPU recomendadas: tarjetas AMD con soporte ROCm y arquitectura RDNA4 (por ejemplo, Radeon RX 9000 series), en configuracion de dos unidades.
- Cabe en GPU de consumo: si, en el caso de dos GPU RDNA4 de 32 GB; no cabe en una unica GPU de consumo de 24 GB.
- Opciones de despliegue: exclusivamente el runtime Radiance con el soporte de Qwen4 de la PR 801. No hay versiones GGUF ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor los publicara junto con el resto de resultados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R | 35B totales / 3B activos | no disponible | Apache-2.0 | Radiance int8 | En progreso (0 descargas) |
| davetha/Qwen4-35B-A3B-Radiance-IQ8R | 35B totales / 3B activos | no disponible | Apache-2.0 | Radiance int8 | Publicado (misma receta, sin ablacion) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | Apache-2.0 | bf16 (presumiblemente) | Modelo base |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo de referencia |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion elimina los rechazos, por lo que puede generar contenido danino, ilegal o inseguro. El autor advierte explicitamente de la responsabilidad del usuario.
- Estado "coming soon": los pesos pueden no estar disponibles o estar incompletos; los resultados de calidad y velocidad aun no se han publicado.
- Formato propietario: solo funciona con el runtime Radiance y requiere la PR 801; no es portable a otras herramientas de inferencia.
- Requisitos de hardware muy especificos: dos GPU AMD RDNA4 de 32 GB con ROCm; no funciona en NVIDIA ni en configuraciones de una sola tarjeta.
- Idiomas y contexto no declarados: no se puede confirmar el soporte multilingue ni la ventana de contexto real.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion int8 puede incrementarlo ligeramente respecto al bf16, aunque el autor no ha publicado la divergencia KL.
- Licencia Apache-2.0: permite uso comercial, pero el contenido generado puede infringir normativas; el cumplimiento legal recae en el usuario.
- Sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ8R
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante sin ablacion (misma receta): https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ8R
- Proyecto Radiance: https://codeberg.org/StillDeadcode/radiance
- PR de soporte Qwen4 en Radiance: https://codeberg.org/StillDeadcode/radiance/pulls/801
- Discord de la comunidad Launch80: https://discord.gg/launch80
