# mradermacher/Qwen4-35B-A3B-abliterated-i1-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-i1-GGUF es una recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo Qwen4-35B-A3B-abliterated, una variante "abliterated" (es decir, con las direcciones de rechazo suprimidas en el espacio de activaciones) del modelo Qwen4-35B-A3B. El modelo base pertenece a la familia Qwen4 de Alibaba, con una arquitectura Mixture of Experts (MoE) de 35B parámetros totales y aproximadamente 3B parámetros activos por token, según indica la nomenclatura A3B. El autor de la variante abliterated es el usuario de Hugging Face mrfakename.

Este repositorio concreto no contiene los pesos originales en safetensors, sino cuantizaciones GGUF en formato i1 (imatrix) generadas con la herramienta de cuantización de mradermacher, pensadas para inferencia local con llama.cpp y derivados. El tamaño total del repositorio es de 697,8 GB, lo que refleja la acumulación de todas las variantes de cuantización disponibles (desde IQ1_S hasta Q6_K). El modelo cuenta con 56.376.690.560 parámetros según los safetensors del modelo base, un dato que conviene contrastar con la etiqueta "35B" del nombre, ya que la cifra real de parámetros totales es notablemente superior.

La relevancia de este lanzamiento radica en dos factores: por un lado, ofrece acceso a un modelo MoE de gran tamaño en formatos ejecutables en hardware de consumo mediante cuantización agresiva; por otro, la variante abliterated elimina los mecanismos de rechazo, lo que interesa a quienes investigan alineación, seguridad de modelos o necesitan un modelo sin restricciones de contenido para tareas creativas o de investigación. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque con matices que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; variante abliterated del modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base); la nomenclatura indica 35B y 3B activos |
| Parametros activos | Aproximadamente 3B por token (según el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_M, Q3_K_S, IQ3_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1); los pesos originales del modelo base están en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos por token, lo que permite un coste computacional por token mucho menor que un modelo denso del mismo tamaño. La variante abliterated se obtiene mediante la técnica de abliteration, que identifica y suprime las direcciones en el espacio de activaciones asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder ciertos tipos de contenido. Esta modificación se aplica sobre los pesos del modelo original sin reentrenamiento desde cero, aunque puede afectar ligeramente a otras capacidades.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card de este repositorio se limita a describir el proceso de cuantización. La model card indica que se trata de un modelo de visión ("This is a vision model"), y que los ficheros mmproj, si existen, se encuentran en el repositorio estático del autor. Las cuantizaciones i1 utilizan ficheros imatrix para ponderar la cuantización según la importancia de cada tensor, lo que mejora la calidad respecto a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta de idioma de la model card.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Capacidad de visión declarada por el autor ("vision model"), con ficheros mmproj en el repositorio estático.
- Comportamiento "uncensored" y "abliterated": el modelo no aplica los mecanismos de rechazo del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta al comportamiento de rechazo y a la calidad general de las respuestas, comparando directamente con el modelo base sin modificar.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo que el modelo original rechazaría por sus filtros de seguridad, con la ventaja de ejecutarse localmente.
- Despliegue en hardware de consumo: las cuantizaciones IQ2 e IQ3 (entre 22 y 31 GB) permiten ejecutar un MoE de gran tamaño en equipos con 32 GB de RAM o VRAM, algo inviable con los pesos originales.
- Prototipado rápido en local: mediante llama.cpp u Ollama, el formato GGUF facilita probar el modelo sin infraestructura de GPU dedicada, usando la variante Q4_K_M (37 GB) como equilibrio entre calidad y requisitos.
- Análisis de documentos con componente visual: si se descargan los ficheros mmproj del repositorio estático, el modelo puede procesar imágenes junto con texto para tareas de descripción o extracción de información.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantización, lo que permite medir el impacto de la compresión en la perplejidad y en tareas concretas para elegir el punto óptimo de calidad/tamaño.
- Experimentación con arquitecturas MoE: útil para investigadores que quieran analizar el comportamiento de un MoE de 35B/3B activos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: IQ1_S ~20,8 GB; IQ2_M ~25 GB; IQ3_M ~28,2 GB; IQ4_XS ~32 GB; Q4_K_M ~37 GB; Q5_K_M ~41,9 GB; Q6_K ~52 GB.
- GPU recomendadas: para las cuantizaciones mayores (Q5, Q6) se requiere una GPU con 48-80 GB de VRAM (A100 80GB, H100, RTX A6000) o descarga parcial a RAM del sistema; para IQ3-IQ4 basta con 32-40 GB combinados de VRAM y RAM.
- GPU de consumo: las cuantizaciones IQ2 e IQ3 caben en una RTX 4090 (24 GB) solo si se usa descarga parcial a RAM del sistema; una RTX 3090/4090 con 24 GB no aloja el modelo completo en VRAM en ninguna variante, salvo IQ1_S con offload parcial. Con 64 GB de RAM del sistema y una GPU de 24 GB se pueden ejecutar las variantes IQ3-IQ4 con offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros i1 requieren una versión reciente de llama.cpp que soporte cuantización imatrix.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un MoE con ~3B parámetros activos, el throughput por token debería ser notablemente superior al de un modelo denso de 56B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-i1-GGUF (este) | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF i1 | Variante abliterated, solo inglés, con visión |
| mrfakename/Qwen4-35B-A3B-abliterated | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| mradermacher/Qwen4-35B-A3B-abliterated-GGUF | 56,4B totales, ~3B activos | no disponible | Apache 2.0 | GGUF estático | Cuantizaciones estáticas del mismo modelo, con mmproj |
| Modelo Qwen4-35B-A3B original | 35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo sin abliterar; rechaza contenido sensible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration suprime los mecanismos de rechazo, lo que puede producir contenido ofensivo, inseguro o legalmente problemático; no es apto para aplicaciones orientadas al usuario sin filtros adicionales.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en cuantizaciones agresivas (IQ1, IQ2), donde la perplejidad aumenta de forma notable.
- La licencia Apache 2.0 se declara en la model card, pero al ser una variante abliterated de un modelo base de terceros conviene verificar que la licencia del modelo original Qwen4 permite la redistribución y modificación; la información disponible no aclara este punto.
- El repositorio ocupa 697,8 GB, por lo que la descarga completa es inviable para la mayoría de usuarios; conviene descargar solo la cuantización necesaria.
- Las cuantizaciones IQ1 e IQ2 están marcadas por el propio autor como "for the desperate" o "mostly desperate", señalando una calidad muy degradada.
- No hay información sobre la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo.
- El modelo base tiene 56,4B parámetros reales pese a la etiqueta "35B" del nombre, lo que puede llevar a subestimar los requisitos de hardware.
- No se han publicado benchmarks que permitan evaluar el impacto de la abliteration en tareas estándar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/Qwen4-35B-A3B-abliterated-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-abliterated-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Página de solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
