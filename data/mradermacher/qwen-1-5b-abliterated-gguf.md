# mradermacher/qwen-1.5b-abliterated-GGUF

## Resumen

`qwen-1.5b-abliterated-GGUF` es la version cuantizada en formato GGUF del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante del modelo Qwen de 1.5B a la que se ha aplicado una tecnica de "abliteration" (ablacion direccional). El responsable de la cuantizacion y publicacion en Hugging Face es el usuario mradermacher, mientras que el modelo base sin cuantizar fue publicado por ai-anytime.

El modelo parte de la familia Qwen de 1.5B parametros y se distribuye en doce archivos GGUF, desde Q2_K (0,8 GB) hasta f16 (3,2 GB), lo que lo hace desplegable en equipos de consumo. Su proposito declarado es servir como material de investigacion de seguridad y mecanismos de interpretabilidad, al haber eliminado parcialmente las direcciones del espacio de activaciones asociadas a rechazos y comportamientos "censurados".

Su relevancia actual reside en el nicho de modelos pequenos sin filtros de rechazo para experimentacion sobre alineamiento y seguridad, con una licencia Apache 2.0 permisiva. Los metadatos declaran unicamente ingles como idioma soportado, aunque al derivar de Qwen es posible que conserve capacidades multilingues residuales no documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen); detalles de configuracion no disponibles |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (16 bpw); tambien disponibles quants ponderados/imatrix en el repo i1-GGUF |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers / llama.cpp); modelo base en formato HF |

Tabla de cuantizaciones y tamanos:

| Tipo | Tamano (GB) | Nota del autor |
|---|---:|---|
| Q2_K | 0,8 | - |
| Q3_K_S | 0,9 | - |
| Q3_K_M | 0,9 | calidad inferior |
| Q3_K_L | 1,0 | - |
| IQ4_XS | 1,0 | - |
| Q4_K_S | 1,0 | rapido, recomendado |
| Q4_K_M | 1,1 | rapido, recomendado |
| Q5_K_S | 1,2 | - |
| Q5_K_M | 1,2 | - |
| Q6_K | 1,4 | muy buena calidad |
| Q8_0 | 1,7 | rapido, mejor calidad |
| f16 | 3,2 | 16 bpw, sobredimensionado |

## Arquitectura y entrenamiento

El modelo deriva de la arquitectura Qwen de 1.5B parametros, un transformer decoder-only con aproximadamente 1.540 millones de parametros segun los metadatos. La innovacion diferencial frente al modelo original no esta en la arquitectura sino en el proceso de alineamiento: la model card etiqueta el modelo con `abliteration`, `directional-ablation`, `uncensored`, `mechanistic-interpretability` y `ablate`.

La abliteracion direccional consiste en identificar las direcciones del espacio de activaciones responsables de los rechazos y proyectarlas fuera de los pesos y activaciones, de modo que el modelo pierda parcialmente la tendencia a negarse a responder determinadas peticiones. El autor no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original o en la variante modificada; tampoco se detalla el metodo exacto de ablacion (por ejemplo, cuantas direcciones, en que capas o con que intensidad).

La publicacion de mradermacher corresponde a una cuantizacion estatica (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) del modelo base sin cuantizar. No se documentan innovaciones adicionales como decodificacion especulativa, atencion lineal u otras tecnicas en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multiuso, heredada de la familia Qwen de 1.5B.
- Comportamiento "uncensored": menor probabilidad de rechazo ante peticiones que el modelo original declinaria, fruto de la ablacion direccional.
- Uso en investigacion de seguridad y mecanismos de interpretabilidad (analisis de direcciones de rechazo, estudios de alineamiento).
- Conversacion de un solo turno o multi-turno basica en ingles.
- Capacidades de codigo, matematicas y razonamiento: no disponibles en la documentacion; dado el tamano de 1.5B se esperan limitadas pero no se aportan datos.
- Tool calling / function calling: no disponible en la documentacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion.
- Capacidades multilingues: los metadatos solo declaran ingles; al derivar de Qwen puede conservar algun multilingue residual, pero no esta documentado.

## Casos de uso

- Investigacion de interpretabilidad mecanica: analisis de las direcciones de activacion eliminadas comparando el modelo abliterado con el modelo Qwen original, midiendo el efecto de la ablacion sobre la tasa de rechazos y la calidad general.
- Estudio de seguridad y alineamiento: evaluacion controlada de como la ablacion direccional degrada o modifica los filtros de seguridad internos del modelo, util para disenar metodos de red-teaming y de defensa.
- Experimentacion academica con modelos de 1.5B: ejecucion de experimentos de interpretabilidad en portatil o GPU de consumo gracias a los quants de 0,8 a 1,4 GB, sin necesidad de infraestructura de gran tamano.
- Servicio de chat local en ingles con hardware modesto: despliegue via llama.cpp u Ollama usando Q4_K_M (1,1 GB) para asistencia basica sin filtros de rechazo en entornos controlados.
- Evaluacion de tecnicas de cuantizacion: comparacion de la degradacion de calidad entre Q2_K, Q4_K_M, Q6_K, Q8_0 y f16 sobre una misma base abliterada para medir perplesividad y tasas de rechazo residual.
- Generacion de datos sinteticos para investigacion: produccion de respuestas que un modelo alineado declinaria, para construir datasets de evaluacion de seguridad o de desalineamiento (con las cautelas eticas correspondientes).
- Cliente y pruebas de inferencia locales con `transformers` y `llama.cpp`: el formato GGUF permite integracion directa en aplicaciones de escritorio y scripts de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, ni comparaciones con el modelo original o con otros modelos de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): aproximadamente 1,0-1,3 GB con Q4_K_S o Q4_K_M; 0,8-1,0 GB con Q2_K; 1,6-1,8 GB con Q8_0; 3,2-3,5 GB con f16. Los valores son estimaciones a partir del tamano de los archivos, no cifras publicadas por el autor.
- GPU recomendadas: no hay recomendacion oficial, pero por tamano el modelo cabe en cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100, H100). Para uso serio no se necesita GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo actuales y en CPU (incluso en portatiles y Raspberry Pi en cuantizaciones bajas).
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), `Ollama`, `LM Studio`, `text-generation-webui`, `koboldcpp`; tambien puede cargarse con `llama-cpp-python`. Al ser GGUF, es directamente compatible con los endpoints definidos en el tags `endpoints_compatible`.
- Latencia y throughput estimados: no publicados. Para un modelo de 1.5B en Q4_K_M se espera un throughput alto en GPU de consumo, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| qwen-1.5b-abliterated-GGUF | 1.543.714.304 (1.5B) | no disponible | no disponible (benchmarks no publicados) | Apache 2.0 | Hugging Face (GGUF), 1872 descargas |
| ai-anytime/qwen-1.5b-abliterated (modelo base) | 1.5B (segun nombre) | no disponible | no disponible | Apache 2.0 | Hugging Face, formato HF |
| Qwen original 1.5B (familia Qwen, no abliterado) | ~1.5B | no disponible en esta ficha | benchmarks publicados por el autor original, no reproducidos aqui | Apache 2.0 | Hugging Face |
| mradermacher/qwen-1.5b-abliterated-i1-GGUF | 1.5B | no disponible | no disponible | Apache 2.0 | Hugging Face (quants imatrix) |

Los numeros de rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada y no se deben inventar; se recomienda consultar las model cards originales de cada familia para comparar MMLU, HumanEval y GSM8K.

## Limitaciones y advertencias

- Al ser un modelo abliterado, sus filtros de seguridad han sido parcial o totalmente eliminados mediante ablacion direccional: puede generar contenido que un modelo alineado rechazaria. No es apto para produccion de cara al publico sin una capa de moderacion externa.
- Tamano pequeno (1.5B): esperable menor precision en razonamiento, matematicas y codigo que modelos de mayor escala; no se aportan benchmarks que cuantifiquen la perdida.
- Sesgos: al derivar de Qwen y sufrir una modificacion de pesos sin documentar, los sesgos del modelo original pueden verse exacerbados o alterados de forma no controlada; no hay evaluacion de sesgos en la informacion disponible.
- Riesgo de alucinacion: alto por tratarse de un modelo de 1.5B; las respuestas a peticiones sensibles pueden ser inventadas o incoherentes.
- Limitacion de idioma: la model card solo declara ingles; el comportamiento en espanol no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no hay restricciones especificas de uso documentadas, pero la responsabilidad del uso de un modelo "uncensored" recae en el operador.
- Longitud de contexto: no documentada; cualquier despliegue en produccion deberia verificar el contexto real del modelo base antes de asumir valores.
- Advertencia de seguridad: la model card asocia este repositorio a investigacion de seguridad y mecanismos de interpretabilidad; su uso fuera de ese contexto debe evaluarse con cautela.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/qwen-1.5b-abliterated-GGUF
- Modelo base sin cuantizar: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Quants ponderados/imatrix (i1-GGUF): https://huggingface.co/mradermacher/qwen-1.5b-abliterated-i1-GGUF
- Pagina de vista general de quants: https://hf.tst.eu/model#qwen-1.5b-abliterated-GGUF
- Guia de uso de GGUF (README de TheBloke referenciado): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantizacion: https://www.nethype.de/
