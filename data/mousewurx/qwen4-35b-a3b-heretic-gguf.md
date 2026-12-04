# MouseWurX/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

MouseWurX/Qwen4-35B-A3B-Heretic-GGUF es un repositorio de pesos cuantizados en formato GGUF alojado en Hugging Face por el usuario MouseWurX. Por el nombre se deduce que se trata de una cuantizacion de un supuesto modelo "Qwen4-35B-A3B", es decir, un modelo de la familia Qwen (Alibaba) con 35 mil millones de parametros totales y arquitectura de mezcla de expertos (MoE) con aproximadamente 3 mil millones de parametros activos por token. El sufijo "Heretic" sugiere una variante afinada para eliminar o reducir los mecanismos de rechazo y alineacion de seguridad del modelo base.

La informacion publica disponible en el repositorio es practicamente nula: no se especifica licencia, idiomas, pipeline, ni se incluye model card con detalles de entrenamiento, cuantizacion o rendimiento. El repositorio registra 0 descargas y 1 like en el momento de la consulta, y fue creado y actualizado el mismo dia (4 de diciembre de 2026), lo que indica una publicacion reciente y sin validacion comunitaria.

Dada la ausencia de datos verificables, esta ficha se limita a describir lo que puede inferirse del identificador del repositorio y advierte explicitamente de que la mayor parte de las especificaciones no estan disponibles. No se debe asumir que el modelo subyacente exista oficialmente ni que sus pesos hayan sido validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo "A3B"); detalles no disponibles |
| Parametros totales | 35B (inferido del nombre); no confirmado |
| Parametros activos | ~3B (inferido del sufijo "A3B"); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio es un GGUF); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. El identificador sugiere una arquitectura de mezcla de expertos con 35B parametros totales y unos 3B activos, patron habitual en la familia Qwen (por ejemplo, variantes tipo A3B), pero no hay confirmacion en el repositorio.

El sufijo "Heretic" hace referencia a una practica de fine-tuning orientada a eliminar el comportamiento de rechazo del modelo base (abliteration o tecnicas similares de modificacion de direcciones de rechazo en el espacio de activaciones). No se documenta en el repositorio que tecnica concreta se ha empleado, ni sobre que checkpoint base se ha aplicado, ni que hiperparametros se han utilizado.

## Capacidades

- Generacion de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no verificada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento sin rechazo: inferido del sufijo "Heretic", pero no documentado ni verificado.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo puede emplearse para estudiar como el fine-tuning tipo "abliteration" afecta al comportamiento de rechazo y a la utilidad general, comparando respuestas con el modelo base.
- Evaluacion de cuantizaciones GGUF: util para medir la degradacion de calidad de un modelo MoE de 35B al cuantizarse, si se dispone de los niveles de cuantizacion concretos (no documentados).
- Despliegue local en entornos con recursos limitados: un MoE con ~3B parametros activos puede ejecutarse en hardware de consumo si la cuantizacion lo permite, aunque la VRAM necesaria para los 35B totales debe verificarse.
- Pruebas de robustez y red teaming: al carecer presumiblemente de rechazos, sirve como caso de estudio de riesgos en produccion.
- Generacion de contenido sin restricciones de filtrado: uso potencial en entornos controlados donde se requiera ausencia de negativas, con las advertencias legales y eticas correspondientes.
- Benchmarking comparativo de modelos Qwen y variantes comunitarias: permite contrastar rendimiento frente al modelo original si se dispone de harness de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Para un modelo de 35B parametros en GGUF, las cuantizaciones tipicas (Q4_K_M, Q5_K_M, Q8_0) requeririan del orden de 20-40 GB de VRAM o memoria unificada, pero no se confirma el tamano real de los ficheros.
- GPU recomendadas: no disponible. Por tamano, cabria esperar necesidad de GPUs con 24 GB o mas (RTX 3090/4090, A6000, A100) o configuraciones multi-GPU, sin confirmacion.
- Compatibilidad con GPU de consumo: incierta; depende del nivel de cuantizacion y del offloading a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; vLLM y TGI solo si soportan el formato y la arquitectura concreta (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion verificable sobre el modelo base ni sobre alternativas comparables con datos de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre licencia, datos de entrenamiento, idiomas ni limitaciones, lo que impide un uso responsable en produccion.
- Licencia no especificada: no puede asumirse uso comercial permitido; la licencia del modelo Qwen original (si existe) podria imponer restricciones que este repositorio no declara.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publicada no puede cuantificarse.
- Sesgos: desconocidos; al no documentarse el dataset de entrenamiento ni el proceso de alineacion, no pueden evaluarse.
- Comportamiento "Heretic": la eliminacion de rechazos implica un mayor riesgo de generar contenido danino, ilegal o inseguro; requiere filtros externos y supervision humana.
- Repositorio sin validacion: 0 descargas y publicacion el mismo dia sugieren que los pesos no han sido verificados por la comunidad; existe riesgo de ficheros corruptos o mal etiquetados.
- Incertidumbre sobre la existencia del modelo base: no hay confirmacion de que "Qwen4-35B-A3B" sea un modelo oficial; podria tratarse de una denominacion no estandar o de un merge comunitario.
- Contexto e idiomas no disponibles: no puede garantizarse el soporte de ventanas largas ni de castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MouseWurX/Qwen4-35B-A3B-Heretic-GGUF
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
