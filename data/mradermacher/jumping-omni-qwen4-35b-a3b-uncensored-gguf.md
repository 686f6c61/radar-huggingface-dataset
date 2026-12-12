# mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF es la cuantizacion estatica en formato GGUF del modelo master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored, un modelo multimodal (VLM) de arquitectura MoE derivado de la familia Qwen4. El repositorio lo mantiene mradermacher, un conocido cuantizador de la comunidad que publica versiones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local. El modelo base combina una variante "abliterated" (sin mecanismos de rechazo) con capacidades omni/multimodales y una ventana de contexto declarada de 1M de tokens.

La relevancia de esta ficha radica en que ofrece una version ejecutable en hardware de consumo de un modelo MoE de gran tamano con contexto extremadamente largo y capacidades de vision, algo poco habitual en el ecosistema abierto. El nombre del modelo sugiere 35B de parametros totales con 3B activos (patron A3B), aunque el dato real de parametros en safetensors del repositorio es de 56.376.690.560 (aproximadamente 56,4B), una discrepancia que conviene tener en cuenta.

El repositorio incluye 12 cuantizaciones GGUF (desde Q2_K hasta Q8_0) mas dos ficheros mmproj para el proyector multimodal, con un tamano total de 413 GB. La licencia declarada es Apache 2.0. No se dispone de informacion detallada sobre el entrenamiento, los datos utilizados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer multimodal (VLM) |
| Parametros totales | 56.376.690.560 (dato real en safetensors); el nombre indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | 1M tokens (segun tag "1m-context") |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales, segun los tags "moe", "multimodal" y "vlm". El sufijo A3B del nombre indica que, de los parametros totales, solo unos 3B estarian activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El tag "omni" sugiere capacidades multimodales ampliadas, aunque no se detalla en la informacion disponible que modalidades cubre exactamente (vision, audio u otras).

El modelo base ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir una variante "uncensored" con comportamiento de "zero-refusal" y "dual-mode-uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovacion tecnica adicional (atencion lineal, decodificacion especulativa, etc.) mas alla del contexto de 1M tokens.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de contexto de hasta 1M tokens.
- Procesamiento multimodal (VLM): el repositorio incluye ficheros mmproj, lo que confirma soporte de entrada de imagenes en llama.cpp.
- Capacidades "omni" segun el nombre del modelo, sin detalle de modalidades adicionales en la informacion disponible.
- Modo "uncensored" con comportamiento de cero rechazo (zero-refusal) y "dual-mode-uncensored".
- Soporte multilingue limitado a ingles y chino (en, zh).
- No se confirma en la informacion disponible soporte de tool calling, function calling ni razonamiento agentico multi-paso.

## Casos de uso

- Analisis de documentos extensos con imagenes: gracias a la ventana de 1M tokens y al proyector multimodal, el modelo puede procesar informes, contratos o manuales con figuras y tablas en una sola pasada, sin necesidad de fragmentacion.
- Procesamiento de imagenes en local: con los ficheros mmproj y una cuantizacion Q4_K_M (36,7 GB), se puede desplegar un VLM en un servidor con una sola GPU de 48 GB para tareas de descripcion, extraccion de texto o clasificacion visual.
- Investigacion sobre alineacion y rechazo: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, util para analisis de sesgos y seguridad en entornos controlados.
- Generacion de contenido creativo sin filtros: para proyectos editoriales o de ficcion que requieran respuestas sin rechazo ante temas sensibles, dentro de un marco legal y etico adecuado.
- Asistencia en chino e ingles: el soporte bilingue permite construir asistentes para documentacion tecnica en ambos idiomas con un mismo modelo.
- Despliegue en llama.cpp/Ollama para prototipado: las cuantizaciones Q2_K (25,7 GB) y Q3_K_S (27,9 GB) permiten ejecutar el modelo en estaciones de trabajo con 32 GB de VRAM o en configuraciones con offloading a CPU.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que facilita experimentos de calidad frente a tamano para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. Anadir ~0,7-1,0 GB para el proyector multimodal (mmproj).
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K y Q8_0; A6000 48 GB o L40S 48 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB no es suficiente para ninguna cuantizacion completa, salvo con offloading parcial a CPU.
- Cabe en GPU de consumo: no de forma completa; solo con offloading a RAM del sistema (por ejemplo, con llama.cpp y `--n-gpu-layers` parcial).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj requieren llama.cpp con soporte multimodal (llama-server con `--mmproj`).
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE con 3B activos, se espera un throughput superior al de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (este) | ~56,4B totales / 3B activos | 1M | Texto + vision (VLM) | Apache 2.0 | GGUF en HF |
| Qwen3-30B-A3B-abliterated (mradermacher) | 30B totales / 3B activos | no disponible | Texto | Apache 2.0 (heredada) | GGUF en HF |
| Modelos densos de ~30-35B en GGUF | ~30-35B | 32K-128K tipico | Texto | variable | GGUF en HF |

La comparativa se limita a alternativas del mismo cuantizador y categoria MoE; no se dispone de datos de rendimiento comparativo para establecer diferencias de calidad.

## Limitaciones y advertencias

- Discrepancia entre el nombre (35B) y los parametros reales en safetensors (~56,4B): conviene verificar el tamano antes de planificar el despliegue.
- Modelo "uncensored" y "abliterated": no aplica filtros de rechazo, lo que implica riesgos de generar contenido inapropiado, danino o ilegal; no recomendado para produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factica.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Ventana de 1M tokens declarada en los tags, pero sin verificacion independiente; el coste de atencion a esa longitud es elevado y puede degradar la calidad.
- Licencia Apache 2.0 declarada, pero el modelo base es de un autor de la comunidad (master-is-six) sin documentacion de procedencia de datos; persisten dudas sobre la trazabilidad y el cumplimiento de las licencias de los modelos originales de Qwen.
- El repositorio no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Tamano del repo (413 GB) y cuantizaciones de gran volumen: requiere almacenamiento y ancho de banda considerables.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Jumping-Omni-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del cuantizador: https://github.com/mradermacher
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
