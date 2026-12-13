# bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-5bit

## Resumen

Huihui-gemma-4-12B-it-qat-abliterated-mlx-5bit es una conversión a cuantización de 5 bits en formato MLX del modelo huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated, que a su vez deriva de google/gemma-4-12B-it-qat-q4_0-unquantized. El repositorio lo publica el usuario bottleneckmaxxer y su aportación se limita a la conversión de pesos para el ecosistema MLX de Apple; el crédito del modelo original corresponde a Google y a huihui-ai. Se trata, por tanto, de una variante multimodal (image-text-to-text) de la familia Gemma 4, con el alineamiento de seguridad eliminado deliberadamente mediante la técnica de abliteration.

El interés práctico del artefacto es doble. Por un lado, ofrece un checkpoint multimodal completo (se conservan las partes de visión y audio) en aproximadamente 7,8 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada moderada mediante mlx-vlm. Por otro, incluye una pequeña evaluación comparativa del autor frente a otras cuantizaciones del mismo modelo, con métricas de divergencia KL y acuerdo top-1 que permiten situar la pérdida de calidad de la cuantización de 5 bits respecto a la de 8 bits.

La relevancia es acotada: no es un modelo nuevo ni un avance de investigación, sino una pieza de infraestructura para quien necesite inferencia local multimodal sin filtros de seguridad en hardware Apple. La licencia declarada es Apache 2.0, aunque la model card remite a la licencia específica de Gemma 4, lo que introduce una ambigüedad que conviene resolver antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 12B segun la denominacion del modelo base; recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, 5 bits, group size 64 (5,551 bits por peso); existen variantes 4-bit group 32 y 4-bit group 64 del mismo autor |
| Idiomas soportados | no disponible (la evaluacion del autor usa prompts en ingles y turco, sin declarar cobertura oficial) |
| Licencia | apache-2.0 declarada, con license_link a la licencia de Gemma 4 |
| Formato de pesos | safetensors para MLX (libreria mlx, mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 en su variante instruct (sufijo "it") con cuantizacion consciente del entrenamiento (QAT, "qat-q4_0-unquantized" en la denominacion original). Es un modelo multimodal: el repositorio conserva las partes de visión y audio del checkpoint completo, y el pipeline declarado es image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas por Google.

Sobre esa base, huihui-ai aplico abliteration, una tecnica que identifica y proyecta fuera las direcciones del espacio de activaciones asociadas al rechazo de contenido, de modo que el modelo deja de negarse a responder ante determinadas peticiones. Posteriormente, bottleneckmaxxer convirtio los pesos bf16 originales a MLX con mlx-vlm 0.8.1, usando cuantizacion afin con group size 64. El resultado son 5,551 bits por peso y unos 7,8 GB de checkpoint. No se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativa.

## Capacidades

- Generacion de texto conversacional multi-turno en modo instruct.
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text), con las partes de vision conservadas en el checkpoint.
- Componentes de audio conservados segun la model card, aunque no se detalla su comportamiento tras la cuantizacion.
- Razonamiento y respuesta a instrucciones heredados del modelo Gemma 4 instruct original.
- Generacion de codigo y matematicas: capacidad esperable por la familia de origen, sin datos especificos publicados para esta variante.
- Multilingue: no hay lista oficial de idiomas; la evaluacion del autor emplea ingles y turco.
- Sin filtros de rechazo: la abliteration elimina el comportamiento de negativa del modelo base.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en Mac: ejecutar el modelo con mlx-vlm sobre Apple Silicon para describir imagenes o mantener conversaciones sobre capturas y fotografias sin enviar datos a la nube, aprovechando que el checkpoint de 7,8 GB cabe en memoria unificada de equipos de gama alta.
- Prototipado de asistentes sin restricciones de contenido: entornos de investigacion sobre seguridad, red teaming o estudio de sesgos donde se necesita un modelo que no rechace peticiones, comparando sus respuestas con las de la version alineada.
- Analisis de documentos con imagenes: extraccion y resumen de informacion de capturas, diagramas o formularios en flujos locales, gracias a la conservacion de la torre de vision.
- Evaluacion de cuantizaciones: usar las metricas KL y de acuerdo top-1 publicadas por el autor para decidir entre las variantes de 4 y 5 bits en funcion del presupuesto de memoria y la fidelidad requerida.
- Desarrollo de aplicaciones de escritorio en macOS: integrar el modelo como carpeta local en oMLX o mediante mlx-vlm para funciones de asistente integrado sin dependencia de APIs externas.
- Experimentacion con audio y vision combinados: al conservarse las partes de audio del checkpoint completo, sirve para explorar prototipos multimodales en local, aunque el autor no documenta la calidad de estas modalidades tras la cuantizacion.
- Generacion creativa sin censura: redaccion de ficcion o contenido sensible en entornos controlados donde el filtrado del modelo base resulta un obstaculo, asumiendo la revision manual de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo proporciona una comparacion interna entre cuantizaciones del mismo modelo, medida frente a una conversion de 8 bits (no frente a bf16), sobre 6 prompts (3 en ingles, 3 en turco) y 960 tokens de respuestas generadas con la variante de 8 bits. El propio autor advierte que la muestra es pequena y debe interpretarse como una clasificacion aproximada.

| Variante | Tamano | KL frente a 8-bit | Acuerdo top-1 |
|---|---|---|---|
| 5-bit, group 64 (este repo) | 7,8 GB | 0,022 | 95,5% |
| 4-bit, group 32 | 7,1 GB | 0,071 | 92,3% |
| 4-bit, group 64 | 6,8 GB | 0,095 | 90,8% |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el checkpoint ocupa unos 7,8 GB en disco; para inferencia hay que sumar la cache KV y las activaciones, por lo que conviene disponer de al menos 10-12 GB libres. Cifra orientativa, no publicada por el autor.
- Hardware objetivo: Apple Silicon con MLX (mlx-vlm 0.8.1 o superior). No esta pensado para GPU NVIDIA ni CUDA.
- Equipos consumer: cabe en Mac con memoria unificada de 16 GB o mas; en configuraciones de 8 GB el margen es muy ajustado, especialmente con entradas de imagen.
- Despliegue: mlx-vlm mediante `python -m mlx_vlm generate`, o como carpeta de modelo local en oMLX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (MLX 5-bit) | 12B (no verificado) | no disponible | MLX safetensors, 7,8 GB | apache-2.0 / Gemma 4 | Multimodal, sin filtros, solo Apple Silicon |
| Huihui-gemma-4-12B-it-qat-abliterated (bf16) | 12B (no verificado) | no disponible | safetensors | apache-2.0 / Gemma 4 | Version sin cuantizar del mismo modelo; mayor fidelidad, mucho mas peso |
| Variante MLX 4-bit group 32 del mismo autor | 12B (no verificado) | no disponible | MLX safetensors, 7,1 GB | apache-2.0 / Gemma 4 | Menor tamano, KL 0,071 y acuerdo top-1 del 92,3% |
| google/gemma-4-12B-it-qat-q4_0-unquantized | 12B (no verificado) | no disponible | safetensors | Gemma 4 | Modelo original alineado, con filtros de seguridad intactos |

## Limitaciones y advertencias

- La abliteration elimina deliberadamente el filtrado de seguridad: el modelo puede producir contenido sensible, controvertido o inapropiado. Requiere revision de salidas y no debe desplegarse en entornos donde eso sea inaceptable.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no hay evaluaciones publicadas que lo cuantifiquen para esta variante.
- La cuantizacion de 5 bits introduce una divergencia medible frente a 8 bits (KL 0,022, acuerdo top-1 del 95,5% en una muestra muy pequena); en tareas de codigo o matematicas la perdida puede ser mayor que la sugerida por esa muestra.
- No hay lista oficial de idiomas soportados; la evaluacion cubre solo ingles y turco, por lo que el rendimiento en castellano no esta verificado.
- Ambiguedad de licencia: el repositorio declara apache-2.0 pero enlaza a la licencia de Gemma 4, que impone condiciones adicionales. Conviene revisar los terminos de Gemma 4 antes de cualquier uso comercial.
- El formato MLX limita el despliegue a hardware Apple; no es portable a CUDA sin reconversion.
- El modelo base es una modificacion no oficial de Gemma 4; Google no respalda esta variante.
- Sesgos conocidos: no documentados especificamente, pero heredados del modelo original y potencialmente amplificados por la eliminacion del alineamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-5bit
- Variante 4-bit group 32: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit-gs32
- Variante 4-bit group 64: https://huggingface.co/bottleneckmaxxer/Huihui-gemma-4-12B-it-qat-abliterated-mlx-4bit
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-qat-q4_0-unquantized-abliterated
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-unquantized
- MLX: https://github.com/ml-explore/mlx
- oMLX: https://github.com/jundot/omlx
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
