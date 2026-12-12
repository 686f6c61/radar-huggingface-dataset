# mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF

## Resumen

Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored. Se trata de un modelo derivado de la familia Gemma 4 de Google, con arquitectura de mezcla de expertos (MoE) y un proceso de poda de expertos (expert pruning, tecnica reap) que reduce el numero de parametros activos por token hasta aproximadamente 4.200 millones sobre un total cercano a 19.500 millones. El sufijo "it" indica ajuste por instrucciones y "Uncensored" senala que se ha aplicado un proceso de eliminacion de rechazos (heretic) para reducir las negativas del modelo ante peticiones sensibles.

Este repositorio concreto no contiene los pesos originales, sino una coleccion de cuantizaciones GGUF ponderadas con imatrix, pensadas para ejecucion local eficiente en llama.cpp y herramientas compatibles. Incluye desde variantes muy agresivas (i1-IQ1_S, 6,6 GB) hasta otras de mayor fidelidad (i1-Q6_K, 17,6 GB), lo que permite ajustar el equilibrio entre calidad, velocidad y memoria en funcion del hardware disponible.

Su relevancia actual radica en que permite desplegar un modelo de aproximadamente 20.000 millones de parametros totales con solo unos 4.200 millones activos por token, lo que reduce drasticamente los requisitos de computo frente a un modelo denso del mismo tamano. La licencia Apache 2.0 facilita su uso comercial, y la presencia de capacidades de vision amplia los escenarios de aplicacion. No obstante, la informacion publicada por el autor sobre arquitectura, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y poda de expertos (reap); derivada de Gemma 4 |
| Parametros totales | 19.520.941.406 |
| Parametros activos | Aproximadamente 4.200 millones (segun el nombre del modelo, A4.20B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones ponderadas con imatrix); los pesos originales estarian en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 con mezcla de expertos: un transformer en el que cada token activa unicamente un subconjunto de expertos, lo que reduce el coste de inferencia respecto a un modelo denso de parametros totales equivalentes. Sobre esta base se ha aplicado poda de expertos mediante la tecnica reap, que elimina expertos redundantes y ajusta la asignacion de tokens a los expertos restantes. El resultado es un modelo con unos 19.500 millones de parametros totales y aproximadamente 4.200 millones activos por token.

El ajuste incluye una fase de instrucciones (it) y un proceso de eliminacion de rechazos (heretic) que modifica el comportamiento del modelo para reducir las negativas ante peticiones que el modelo original rechazaria. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones adicionales en decodificacion o atencion. La model card del repositorio se limita a describir el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general y respuesta a instrucciones, heredado del ajuste "it" del modelo base.
- Procesamiento de imagenes (etiqueta vision), lo que permite entrada multimodal.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones por motivos de seguridad, segun el proceso heretic aplicado.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la model card solo declara ingles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede mantener dialogos multi-turno en estaciones de trabajo con GPU de consumo, gracias a las cuantizaciones de 8 a 14 GB que reducen los requisitos de memoria frente a los pesos completos.
- Procesamiento de documentos con imagenes: al incluir capacidad de vision, puede extraer y describir contenido de capturas, diagramas o formularios en flujos de digitalizacion, siempre que se valide la calidad de la cuantizacion elegida.
- Generacion de contenido creativo sin restricciones tematicas: el ajuste uncensored resulta adecuado para escritura de ficcion, guiones o narrativa que aborde temas sensibles, con la advertencia de revisar el cumplimiento legal y etico.
- Experimentacion en investigacion sobre alineacion y seguridad: permite estudiar el efecto de la eliminacion de rechazos (heretic) comparando respuestas con el modelo base, en entornos controlados.
- Despliegue en entornos con recursos limitados: las variantes IQ2 e IQ3 (7 a 10 GB) permiten ejecutar un MoE de 20.000 millones de parametros totales en GPUs de 8 a 12 GB de VRAM mediante llama.cpp u Ollama.
- Prototipado de asistentes multimodales en local: util para validar pipelines de vision y lenguaje antes de migrar a modelos mayores o a APIs en la nube, reduciendo costes de inferencia por los pocos parametros activos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 23 variantes del mismo modelo, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad para un caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7 y 9 GB para las cuantizaciones IQ2 (i1-IQ2_XXS a i1-IQ2_M); entre 9 y 11 GB para IQ3; entre 11 y 13 GB para Q4; entre 14 y 18 GB para Q5 y Q6. Hay que anadir memoria para el contexto y, en su caso, para el proyector de vision.
- GPU recomendadas: RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB para cuantizaciones Q4; RTX 4090 o A100 para Q6 y contextos largos; H100 para despliegues con alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones IQ2 o IQ3; con 12 a 16 GB se pueden usar Q4 y Q5 con comodidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Para vLLM o TGI seria necesario convertir a safetensors o usar el modelo base.
- Latencia y throughput estimados: no disponibles. Al activar solo unos 4.200 millones de parametros por token, el throughput deberia ser superior al de un modelo denso de 20.000 millones, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF (este) | 19.500 M / aprox. 4.200 M | no disponible | Apache 2.0 | GGUF (23 cuantizaciones) | MoE podado, uncensored, vision |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30.000 M / aprox. 3.000 M | no disponible | no disponible | GGUF | MoE abliterated, sin vision declarada |
| Gemma 4 20B-it (modelo base de Google) | no disponible | no disponible | Gemma license | safetensors | Base con alineacion de seguridad estandar |

La comparacion cuantitativa de rendimiento no es posible con la informacion disponible, ya que no se han publicado benchmarks de este modelo ni de las alternativas citadas en las fuentes consultadas.

## Limitaciones y advertencias

- El proceso "uncensored" (heretic) reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, ilegal o inapropiado; es imprescindible anadir filtros propios en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se ha publicado ninguna evaluacion de fidelidad para este modelo.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- No se dispone de informacion sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- La licencia Apache 2.0 del repositorio de cuantizacion no garantiza que los pesos del modelo base original esten bajo la misma licencia; conviene verificar la licencia de Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored antes de un uso comercial.
- El modelo tiene vision, pero no se detalla que proyector multimodal incluye cada cuantizacion ni si todas las variantes lo conservan.
- El repositorio ocupa 233,7 GB en total; descargar todas las variantes no es necesario, pero conviene planificar el almacenamiento.
- No hay resultados de benchmarks ni evaluaciones independientes que permitan estimar su calidad real frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4.20B-it-Uncensored
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Gemma-4-20B-A4.20B-it-Uncensored-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-20B-A4.20B-it-Uncensored-i1-GGUF
- Perfil de mradermacher en Hugging Face: https://huggingface.co/mradermacher
- Repositorio GitHub de mradermacher: https://github.com/mradermacher
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
