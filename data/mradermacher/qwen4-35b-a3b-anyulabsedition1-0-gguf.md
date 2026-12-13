# mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0 es un modelo de lenguaje de tipo mezcla de expertos (MoE) publicado por AnyuLabs como ajuste del modelo Qwen4-35B-A3B, y cuantizado a formato GGUF por el usuario mradermacher para facilitar su ejecución en hardware de consumo. El nombre indica una arquitectura MoE con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones de parámetros activos por token, aunque los pesos en safetensors del repositorio suman 56.376 millones de parámetros, una discrepancia que conviene tener en cuenta al planificar el despliegue.

El modelo está orientado a conversación bilingüe (inglés y chino), generación de código, uso de herramientas (tool calling) y tareas multimodales de visión, según las etiquetas de la model card. Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y se ofrece en un amplio abanico de cuantizaciones que van desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB), además de ficheros mmproj para el componente multimodal.

La relevancia de esta ficha reside en que mradermacher ha generado cuantizaciones estáticas del modelo original de AnyuLabs, lo que permite ejecutarlo en llama.cpp, Ollama y otros motores compatibles con GGUF sin necesidad de GPU de datacenter. No obstante, la información pública disponible sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; etiquetas qwen4_moe |
| Parametros totales | 56.376.690.560 (safetensors); el nombre indica 35B, discrepancia no aclarada |
| Parametros activos | Aproximadamente 3B segun el nombre (A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mmproj-Q8_0, mmproj-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card identifica el modelo como una arquitectura de mezcla de expertos (MoE) derivada de la familia Qwen4, con etiquetas que indican post-entrenamiento (post-trained) y capacidades multimodales (vision). El nombre "A3B" sugiere que se activan aproximadamente 3.000 millones de parámetros por token, lo que reduciría el coste computacional de inferencia respecto a un modelo denso del mismo tamaño total. Sin embargo, el recuento real de parámetros en safetensors (56.376 millones) no coincide con los 35.000 millones que sugiere el nombre, y la model card no ofrece una explicación de esta diferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card del cuantizador es puramente operativa: se limita a listar los ficheros GGUF generados y a remitir al modelo base de AnyuLabs para más detalles.

## Capacidades

- Generación de texto conversacional en inglés y chino, según las etiquetas bilingual y conversational.
- Generación de código, con etiqueta específica coding.
- Uso de herramientas y function calling (etiqueta tool-use).
- Capacidades multimodales de visión, respaldadas por los ficheros mmproj incluidos en el repositorio.
- Razonamiento multi-paso y comportamiento de agente, implícito en la etiqueta tool-use, aunque no documentado en detalle.
- Post-entrenamiento orientado a conversación, según la etiqueta post-trained.
- No se documentan capacidades de audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional bilingüe inglés-chino: el modelo puede mantener diálogos multi-turno en ambos idiomas, adecuado para atención al cliente en mercados que requieran los dos idiomas, aunque la longitud de contexto no está documentada.
- Generación de código en pipelines de desarrollo: la etiqueta coding y el soporte de tool calling permiten integrarlo en asistentes de IDE o revisiones automáticas de código, ejecutándolo localmente con cuantizaciones Q4_K_M o Q5_K_M.
- Automatización de tareas con herramientas: el soporte de function calling permite conectarlo a APIs externas, bases de datos o sistemas de ficheros para construir agentes que ejecuten acciones concretas.
- Procesamiento de documentos con imágenes: gracias a los ficheros mmproj, puede emplearse para extraer información de capturas, formularios o diagramas combinados con texto.
- Despliegue en hardware de consumo: las cuantizaciones Q2_K a Q4_K_S permiten ejecutar el modelo en estaciones de trabajo con GPU de 24 GB o incluso en configuraciones con RAM del sistema, usando llama.cpp u Ollama.
- Prototipado e investigación local: al estar bajo Apache 2.0 y en GGUF, es adecuado para experimentar con arquitecturas MoE y comparar cuantizaciones sin depender de infraestructura cloud.
- Traducción y localización entre inglés y chino: el carácter bilingüe del modelo lo hace útil para tareas de traducción técnica o de soporte, siempre que se validen las salidas por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 26 GB para Q2_K, 35-37 GB para Q4_K_S/Q4_K_M, 42 GB para Q5_K_M, 52 GB para Q6_K y 60 GB para Q8_0, según los tamaños de fichero de la model card.
- GPU recomendadas: para Q4_K_M se necesita una GPU con 48 GB (A6000, L40S, A100 40GB no basta) o repartir entre varias GPU; para Q8_0 se requiere A100 80GB o H100. Las cuantizaciones Q2_K y Q3_K_S podrían caber en una RTX 4090 de 24 GB solo con offload parcial a RAM.
- En GPU de consumo: Q2_K (25,7 GB) queda justo por encima de los 24 GB de una RTX 4090, por lo que requiere offload parcial o una GPU de 32 GB. Las cuantizaciones mayores no caben en consumer GPU de una sola tarjeta.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF; los ficheros mmproj permiten el componente multimodal en llama.cpp. Para el modelo base en safetensors se usaría transformers o vLLM, aunque no se confirma compatibilidad.
- Latencia y throughput: no disponibles. Al ser MoE con aproximadamente 3B parámetros activos, la latencia por token debería ser menor que la de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (este) | 56,4B (safetensors) | ~3B (por nombre) | no disponible | Apache 2.0 | GGUF, safetensors | Bilingüe en/zh, visión, tool-use |
| Modelo base AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 | 56,4B | ~3B | no disponible | Apache 2.0 | safetensors | Origen de las cuantizaciones |
| Qwen4-35B-A3B (original de Qwen) | ~35B (por nombre) | ~3B | no disponible | no disponible | no disponible | Referencia nominal de la familia |
| Otras cuantizaciones de mradermacher (i1-GGUF) | igual | igual | no disponible | Apache 2.0 | GGUF con imatrix | Calidad potencialmente superior |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y los parámetros reales en safetensors (56,4B): planificar el hardware según el recuento real, no según el nombre.
- Información muy escasa sobre arquitectura, entrenamiento y benchmarks; no se puede garantizar el comportamiento en producción sin evaluación propia.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de documentación sobre alineación.
- Sesgos desconocidos: no se documentan sesgos de género, etnia o idioma; el entrenamiento bilingüe en/zh puede infrarepresentar otros idiomas.
- Cobertura limitada a inglés y chino; el rendimiento en castellano no está garantizado.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base de AnyuLabs y de Qwen4, ya que las condiciones podrían diferir.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) degradan la calidad; la model card advierte que Q3_K_M es de calidad inferior.
- El repositorio ocupa 413 GB, lo que implica descargas largas y espacio en disco considerable.
- No hay información sobre el tokenizador, la plantilla de chat ni los tokens especiales, lo que puede complicar la integración.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Modelo base: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-AnyuLabsEdition1.0-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
