# khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw

## Resumen

DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw es una cuantizacion extrema de un modelo de la familia DeepSeek-V4.1, publicada por el usuario khaytbaev-code en Hugging Face. Se trata de un derivado de dos modelos base: por un lado, la variante "uncensored" de MoonMath-ai (DeepSeek-V4.1-Flash-1017-uncensored) y, por otro, la cuantizacion Sushi-STQ a 1,75 bits por peso de beamster. El resultado es un checkpoint "abliterated" y sin censura, orientado a ejecucion en Apple Silicon mediante el formato STQ (Sushi Tensor Quantization) a 1,75 bpw.

La relevancia de esta ficha es acotada: el repositorio tiene 4 descargas y 0 likes en el momento de la consulta, con un tamano de 332,1 GB y acceso restringido (gated). No se dispone de model card con detalles de arquitectura, contexto, idiomas ni benchmarks, por lo que la mayor parte de las especificaciones se marcan como "no disponible". El interes tecnico principal reside en la tecnica de cuantizacion a 1,75 bpw y en el publico objetivo (inferencia local en hardware Apple), no en mejoras de capacidad demostradas.

La ficha se limita a lo verificable en los metadatos del repositorio. Cualquier dato no presente en la informacion proporcionada se indica explicitamente como no disponible, sin inferencias sobre el tamano real del modelo ni sobre su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag de modelo: deepseek_v41) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 1,75 bpw (Sushi Tensor Quantization); tag fp8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 332,1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |
| Modelo base | beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw y MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored |
| Tags relevantes | sushi, stq, apple-silicon, uncensored, abliterated, fp8 |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-12 |
| Fecha de actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El tag `deepseek_v41` sugiere que deriva de la familia DeepSeek-V4.1, pero no se documenta en el repositorio si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimensiones del modelo. Tampoco se indica la longitud de contexto nativa.

El proceso de construccion del checkpoint es, segun los metadatos, una cadena de dos transformaciones: en primer lugar, la variante "uncensored" de MoonMath-ai (etiquetada como `abliterated`), que elimina o atenua los mecanismos de rechazo del modelo original; en segundo lugar, la cuantizacion STQ (Sushi Tensor Quantization) a 1,75 bits por peso aplicada por beamster, que reduce drasticamente el espacio de almacenamiento. El resultado se publica como una nueva cuantizacion de esa cadena. No hay informacion sobre los datos de entrenamiento originales, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. La etiqueta `apple-silicon` indica que el formato esta pensado para ejecutarse en hardware de Apple, pero no se documenta el runtime ni el motor de inferencia compatible.

## Capacidades

- Generacion de texto: capacidad esperada por herencia del modelo base DeepSeek-V4.1, aunque no se documenta en el repositorio.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.
- Modo "thinking": no disponible.
- Comportamiento sin censura: el tag `uncensored` y `abliterated` indica que el modelo ha sido modificado para reducir los rechazos ante peticiones sensibles, pero no se especifica el alcance ni la metodologia.

## Casos de uso

- Inferencia local en Apple Silicon: el tag `apple-silicon` y la cuantizacion a 1,75 bpw apuntan a ejecucion en equipos Mac con memoria unificada, donde la reduccion de bits por peso permite cargar el checkpoint en un espacio mucho menor que el original. Es el caso de uso principal declarado por los metadatos.
- Experimentacion con cuantizacion extrema: investigadores interesados en evaluar la degradacion de calidad de STQ a 1,75 bpw frente a cuantizaciones de 4 u 8 bits pueden usar este checkpoint como objeto de estudio, comparando sus salidas con las del modelo base sin cuantizar.
- Estudio de tecnicas de "abliteration": el checkpoint sirve para analizar como la eliminacion de mecanismos de rechazo interactua con una cuantizacion agresiva, y si la perdida de precision afecta a la coherencia de las respuestas.
- Pruebas de concepto de despliegue gated: al requerir aceptacion de condiciones en Hugging Face, el repositorio puede usarse para validar flujos de descarga autenticada y gestion de licencias en pipelines internos.
- Evaluacion de formatos safetensors con cuantizacion personalizada: el formato STQ no es estandar, por lo que el checkpoint es util para probar herramientas de carga y conversion a otros formatos (por ejemplo, GGUF) en entornos de investigacion.
- Comparativas de tamano y latencia en hardware consumer: con 332,1 GB de repositorio, el modelo permite medir el coste real de almacenamiento y carga en discos y memoria de equipos de gama alta, aunque no se documenta el rendimiento resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 332,1 GB, pero no se especifica el tamano real del modelo ni la memoria necesaria en tiempo de ejecucion. No se debe inferir el tamano de pesos a partir del recuento de parametros, que ademas no esta disponible.
- GPU recomendadas: no disponible. El tag `apple-silicon` sugiere ejecucion en Apple Silicon (memoria unificada), pero no se documentan modelos concretos de Mac ni de GPU NVIDIA.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: no disponible. No se menciona vLLM, llama.cpp, Ollama, TGI ni ningun runtime especifico. El formato STQ es una cuantizacion propietaria de Sushi y no se documenta su soporte en herramientas estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw | no disponible | no disponible | STQ 1,75 bpw | MIT | Gated, 4 descargas |
| beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw | no disponible | no disponible | STQ 1,75 bpw | no disponible | Modelo base intermedio |
| MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored | no disponible | no disponible | no disponible | no disponible | Modelo base "uncensored" |

No se dispone de datos de rendimiento, parametros ni contexto de ninguno de los tres modelos, por lo que la comparativa se limita a la relacion de derivacion y a la licencia declarada. No se conocen alternativas comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un modelo "uncensored" y "abliterated", es previsible que presente menos filtros de seguridad, pero no se documenta el alcance de esa modificacion ni los sesgos resultantes.
- Riesgo de alucinacion: no disponible. La cuantizacion a 1,75 bpw puede degradar la precision de las respuestas, pero no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no disponible; el campo de idiomas esta vacio en el repositorio.
- Restricciones de licencia: la licencia declarada es MIT, permisiva para uso comercial, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face. Ademas, al derivar de modelos base cuyas licencias no se detallan, conviene verificar las condiciones de esos modelos antes de un uso comercial.
- Caveat de produccion: el checkpoint tiene 4 descargas y 0 likes, sin model card tecnica, sin benchmarks y con un formato de cuantizacion no estandar (STQ). No se recomienda su uso en produccion sin una evaluacion propia de calidad y sin confirmar el soporte del runtime de inferencia.
- Trazabilidad: el proceso de cuantizacion y abliteration no esta documentado en el repositorio, lo que dificulta reproducir el checkpoint o auditar sus cambios respecto al modelo original.
- Etiquetas think: no se menciona en la informacion disponible si el modelo emplea etiquetas think para razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/khaytbaev-code/DeepSeek-V4.1-Flash-1017-Abyss1-Sushi-STQ-1.75bpw
- Modelo base intermedio: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Modelo base "uncensored": https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1017-uncensored
