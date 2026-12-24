# mradermacher/openbuddy-wayfarer-70b-v25.1-131k-GGUF

## Resumen

Esta ficha documenta la colección de cuantizaciones GGUF publicada por mradermacher del modelo OpenBuddy Wayfarer 70B v25.1 131k, un modelo conversacional de 70.553.706.560 parámetros desarrollado por OpenBuddy y construido sobre Llama 3.3. El problema que resuelve esta publicación concreta es el de hacer accesible el modelo base en formatos comprimidos para su ejecución en memoria limitada mediante llama.cpp.

El modelo original destaca por su ventana de contexto de 131.000 tokens y su soporte multilingüe en ocho idiomas: chino, inglés, francés, alemán, japonés, coreano, italiano y finés. Su relevancia para desarrolladores e investigadores radica en que ofrece capacidades conversacionales y de contexto largo en un peso abierto, aunque con la licencia Llama 3.3 aplicable.

Los cuantizados estáticos de mradermacher cubren desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB), lo que permite ajustar el modelo a distintos presupuestos de VRAM y RAM. La colección incluye también una variante separada de cuantizados ponderados e imatrix (i1) con posiblemente mayor calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Llama 3.3 (no disponible el detalle de bloques en la informacion) |
| Parametros totales | 70.553.706.560 (~70,6 B) |
| Parametros activos | No procede: no se indica que sea un modelo MoE |
| Longitud de contexto | 131.000 tokens (en el nombre del modelo, 131k) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; tambien variantes i1 (weighted/imatrix) en repositorio separado |
| Idiomas soportados | zh, en, fr, de, ja, ko, it, fi |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors segun su propia ficha |

## Arquitectura y entrenamiento

El modelo original OpenBuddy Wayfarer 70B v25.1 131k se presenta en el Hub con la etiqueta `llama-3.3` y etiquetas de transformers y cuantizacion, lo que indica que deriva de la arquitectura Llama 3.3. Se trata de un modelo denso de aproximadamente 70.553.706.560 parámetros, no de un MoE, y con 131.000 tokens de ventana de contexto. No se detallan en la información disponible el número de capas, la dimensión de los estados ocultos, los cabezales de atención ni la composición exacta del dataset de entrenamiento.

Esta publicación concreta es un trabajo de cuantización estática de terceros (mradermacher), no un entrenamiento nuevo. No hay datos sobre RLHF, DPO ni sobre innovaciones técnicas más allá de las inherentes al base. La cuantización se realizó con `quantize_version: 2` y `output_tensor_quantised: 1` según los metadatos de la model card, con formatos que abarcan desde Q2_K hasta Q8_0. Para los cuantizados ponderados/imatrix de mayor calidad, el autor remite a un repositorio separado (`openbuddy-wayfarer-70b-v25.1-131k-i1-GGUF`).

## Capacidades

- Generación de texto conversacional en ocho idiomas: chino, inglés, francés, alemán, japonés, coreano, italiano y finés.
- Procesamiento de contexto largo de hasta 131.000 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Razonamiento general y tareas de comprensión del lenguaje propias de un modelo de 70B alineado.
- Formato GGUF compatible con llama.cpp y ecosistemas derivados, lo que habilita despliegues en CPU, GPU y configuraciones híbridas sin dependencias propietarias.
- Compatibilidad con endpoints por las etiquetas del Hub (`endpoints_compatible`), es decir, uso mediante servidores de inferencia estándar.
- Capacidades de código, matemáticas, tool calling y agentes: no disponibles explícitamente en la información proporcionada; deben confirmarse en la ficha del modelo base.

## Casos de uso

- Atención al cliente en contexto largo: el modelo puede mantener conversaciones multi-turno con hasta 131.000 tokens de historial y documentación de soporte, lo que reduce la pérdida de información en sesiones extensas.
- Análisis de documentos extensos en chino o inglés: contratos, legislación o informes de más de cien mil tokens que requieren resúmenes y preguntas y respuestas sobre el contenido.
- Despliegue en estaciones de trabajo con GPU consumer: mediante Q4_K_S o Q4_K_M, de aproximadamente 40 a 42,6 GB, se puede ejecutar en GPUs con 48 GB o en configuraciones multi-GPU con llama.cpp, sin necesidad de cuantización dinámica adicional.
- Asistentes multilingües para mercados europeos y asiáticos: el soporte de francés, alemán, italiano, finés, japonés, coreano y chino lo hace útil como backend único para atención o traducción asistida.
- Integración en pipelines de desarrollo local con Ollama o llama.cpp: los GGUF Q4_K_M y Q5_K_M son aptos para equipos con 64 GB de RAM o GPUs de 24 a 48 GB, permitiendo pruebas de agente y generación de código en entorno local sin servicios externos.
- Investigación sobre degradación por cuantización: disponer de todos los formatos desde Q2_K hasta Q8_0 permite comparar la pérdida de calidad por bits y elegir el punto de equilibrio a partir del gráfico de perplejidad referenciado por el autor.
- Servicios de inferencia en servidores con presupuesto de memoria moderado: los Q5_K_S y Q5_K_M (48,8 y 50,0 GB) ofrecen un compromiso para vLLM o TGI con carga cuantizada, si bien la compatibilidad de GGUF con estos motores es parcial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas numéricas; únicamente remite a un gráfico externo de comparación de perplejidad entre tipos de cuantización y a una nota de Artefact2 sobre la materia.

## Requisitos de hardware

- VRAM estimada según cuantización estática: Q2_K ~26,5 GB; Q3_K_S ~31,0 GB; Q3_K_M ~34,4 GB; Q3_K_L ~37,2 GB; IQ4_XS ~38,4 GB; Q4_K_S ~40,4 GB; Q4_K_M ~42,6 GB; Q5_K_S ~48,8 GB; Q5_K_M ~50,0 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB.
- GPUs recomendadas: para Q4_K_M se recomienda una GPU de 48 GB (A6000, L40S, A40) o dos GPUs de 24 GB (RTX 3090/4090) con offload paralelo. Para Q8_0 se requiere 80 GB (A100 80GB o H100) o dos GPUs de 40-48 GB.
- Cabe en GPU consumer: Q4_K_S y Q4_K_M en configuraciones multi-GPU de 2x24 GB; los formatos Q2 y Q3 podrían ejecutarse en CPU con RAM de 32-64 GB mediante llama.cpp, aunque la calidad se degrada notablemente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llamafile y servidores compatibles GGUF; el Hub marca `endpoints_compatible`. vLLM y TGI podrían requerir conversión a otros formatos o soporte cuantizado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idieomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenBuddy Wayfarer 70B v25.1 131k (GGUF, mradermacher) | 70,6 B | 131k | zh, en, fr, de, ja, ko, it, fi | llama3.3 | Hub, formatos GGUF desde 26,5 GB |
| Llama 3.3 70B Instruct + GGUF comunitarios | 70,6 B | 128k (según ficha original) | mayoritariamente en y multiidioma | llama3.3 | Hub, múltiples repositorios |
| Qwen 2.5 72B + GGUF | ~72,7 B | 131k | en, zh y otros | Qwen | Hub |
| DeepSeek / otros 70B GGUF | variable | variable | variable | variable | Hub |

No se dispone en la información proporcionada de comparativas de rendimiento entre este modelo y sus alternativas. La tabla refleja únicamente parámetros y contexto públicos disponibles para cada familia; los datos de benchmarks serían necesarios para establecer una comparación de calidad cuantificada.

## Limitaciones y advertencias

- La licencia llama3.3 impone restricciones de uso comercial: debe revisarse la licencia de Llama 3.3 antes de integrar el modelo en productos.
- El cuantizado en Q2_K y Q3_K produce pérdida de calidad notable; el autor mismo marca Q3_K_M como de menor calidad y recomienda Q4_K_S, Q4_K_M para equilibrio rendimiento-calidad.
- Los archivos Q6_K y Q8_0 están divididos en dos partes que deben concatenarse; una mala gestión de partes invalida la carga del GGUF.
- Los archivos GGUF son cuantizados estáticas de terceros y no están verificados por OpenBuddy; cualquier problema de alineación (chat template, tokens especiales) debe validarse frente al modelo base.
- La información sobre capacidades avanzadas (tool calling, razonamiento explícito, código) no aparece en la ficha de la cuantización y no puede afirmarse aquí.
- No hay métricas de benchmarks publicadas para esta cuantización; el rendimiento real dependerá del formato elegido y del backend (llama.cpp vs. otros).
- El tamaño total del repositorio (481,3 GB) indica que aloja todas las variantes; no descargar la totalidad si solo se necesita un formato.
- Aunque el modelo base se etiqueta con 131k de contexto, el backend GGUF puede tener una ventana configurable menor; verificar el parámetro de contexto en llama.cpp.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/openbuddy-wayfarer-70b-v25.1-131k-GGUF
- Modelo base: https://huggingface.co/OpenBuddy/openbuddy-wayfarer-70b-v25.1-131k
- Cuantizados ponderados/imatrix (i1): https://huggingface.co/mradermacher/openbuddy-wayfarer-70b-v25.1-131k-i1-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#openbuddy-wayfarer-70b-v25.1-131k-GGUF
- Referencia de uso GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes a mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
- nicoboss: https://huggingface.co/nicoboss
