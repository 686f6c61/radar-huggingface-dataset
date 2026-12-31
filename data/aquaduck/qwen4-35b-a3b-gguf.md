# aquaduck/Qwen4-35B-A3B-GGUF

## Resumen

`aquaduck/Qwen4-35B-A3B-GGUF` es un repositorio de distribucion que empaqueta una cuantizacion Q4_K_M en formato GGUF del modelo Qwen4-35B-A3B-UD, desarrollado originalmente por Qwen Team / Alibaba Cloud y cuantizado por Unsloth. No se trata de un modelo nuevo ni de un reentrenamiento: Aquaduck actua unicamente como anfitrion del GGUF completo y de unos shards por capas ("midpoint layer shards") orientados a carga por etapas o en multiples nodos mediante su propio formato `aqd layer-package-v1`.

El modelo base es un transformer causal de aproximadamente 56,8B parametros totales con 40 capas, GQA (16 cabezas Q / 2 cabezas KV) y dimension oculta de 2048, disenado para generacion de texto conversacional con una ventana de contexto nativa de 1.048.576 tokens. El paquete incluye el GGUF completo `Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf` (~35,18 GB), que es el archivo utilizable directamente en llama.cpp, y dos shards (`layers-0-8` y `layers-8-40`, ~16,08 GB y ~19,47 GB) que no son modelos completos por si mismos.

Su relevancia practica inmediata es el despliegue local de un modelo de contexto muy largo en hardware de consumo o servidores modestos: Q4_K_M reduce el peso a ~35 GB, siguiendo la linea de derivacion `qwen/qwen4-35b-a3b` -> `unsloth/Qwen4-35B-A3B-GGUF` -> este repo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen4-35B-A3B-UD), GQA con 16 cabezas Q y 2 cabezas KV, 40 capas, dimension oculta 2048 |
| Parametros totales | 56,8B segun la model card; los metadatos del Hub registran 27.809.098.368 pesos (dato discrepante, ver limitaciones) |
| Parametros activos | no disponible (la model card no confirma explicitamente configuracion MoE ni numero de expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado en este repo) |
| Idiomas soportados | Multilingue, heredado del modelo base (lista de idiomas no disponible) |
| Licencia | other (hereda la de `qwen/qwen4-35b-a3b`; texto no disponible) |
| Formato de pesos | GGUF (llama.cpp); shards adicionales en formato `aqd layer-package-v1` |
| Modelo base | qwen/qwen4-35b-a3b |
| Fuente de la cuantizacion | unsloth/Qwen4-35B-A3B-GGUF (tag Q4_K_M) |
| Tamano del repositorio | 70,7 GB |
| Biblioteca | gguf |
| Pipeline | text-generation |
| Descargas / likes | 1.590 / 3 |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Qwen4 con atencion de grupo (GQA) configurada con 16 cabezas de consulta y 2 cabezas clave-valor, 40 capas y una dimension oculta de 2048. La longitud de contexto nativa alcanza 1.048.576 tokens, lo que exige estrategias de atencion eficiente en inferencia con KV cache reducida gracias a las 2 cabezas KV.

Este repositorio no contiene entrenamiento ni refinamiento alguno. El peso publicado procede de Unsloth (cuantizacion Q4_K_M) y, segun sus propios datos de Hub, suma 27.809.098.368 parametros. Aquaduck anade unicamente empaquetado: corta el GGUF completo en dos paquetes contiguos por capas con indices de fin exclusivos (`layers-0-8` cubre las capas 0-7; `layers-8-40` cubre las capas 8-39; 40 capas totales, frontera de corte valida en 8) para permitir carga por etapas. La cuantizacion Q4_K_M admite ademas el uso de un matriz de importancia (`imatrix`, etiqueta presente en el repo). La model card no documenta datos de entrenamiento, composicion de dataset ni procesos de RLHF/DPO; los ficheros no se cargan en llama.cpp estandar como piezas independientes.

## Capacidades

- Generacion de texto conversacional en modo instruct y modo pensamiento (etiquetas think), segun la documentacion del modelo base.
- Ventana de contexto de 1.048.576 tokens para conversaciones o documentos extensos.
- Capacidades multilingues heredadas del modelo base.
- Razonamiento en modo thinking mediante la plantilla de chat del modelo base (imprescindible usar dicha plantilla).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Carga por etapas o en multiples nodos mediante los shards `aqd layer-package-v1` (cliente compatible, como Aquaduck CLI o Desktop).
- tool calling, function calling, agentes y capacidades de vision/audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en single node con llama.cpp: usar el GGUF completo `Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf` (~35,18 GB) como modelo unico en clientes compatibles con GGUF; es la opcion recomendada por la model card cuando no se necesita carga por etapas.
- Analisis de documentos muy extensos: la ventana de 1.048.576 tokens permite cargar libros tecnicos, expedientes o repositorios completos en una sola peticion sin troceado agresivo.
- Carga por etapas para memoria limitada: los shards `layers-0-8` (~16,08 GB) y `layers-8-40` (~19,47 GB) permiten servir un modelo de ~35 GB en escenarios donde el cliente Aquaduck pueda cargar capas progresivamente o repartirlas entre nodos.
- Asistente conversacional multilingue: peticiones conversacionales en modo instruct usando la plantilla de chat del modelo base, apropiado para chat de soporte multi-turno.
- Razonamiento asistido con modo pensamiento: activar el modo thinking del modelo base para tareas de analisis paso a paso, siguiendo las recomendaciones de muestreo del modelo original.
- Pruebas de integracion con endpoints compatibles: la etiqueta `endpoints_compatible` permite integrar el GGUF en servidores que exponen API al estilo de OpenAI para validar flujos antes de desplegar el modelo sin cuantizar.
- Banco de pruebas de cuantizacion: como repo derivado del GGUF de Unsloth, sirve para medir la degradacion Q4_K_M frente a las versiones en mayor precision del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite explicitamente a la model card de `qwen/qwen4-35b-a3b` para evaluaciones.

## Requisitos de hardware

- VRAM estimada: ~35 GB de pesos en Q4_K_M para el GGUF completo (35,18 GB de archivo), mas KV cache; no se han publicado cifras de overhead. Los shards requieren ~16,08 GB y ~19,47 GB respectivamente, pero no son ejecutables de forma autonoma en llama.cpp estandar.
- GPU recomendadas: no disponibles en la documentacion; por tamano, el GGUF completo exige al menos 35-40 GB de memoria de GPU o un enfoque hibrido CPU/GPU con llama.cpp.
- GPU de consumo: no cabe completamente en GPUs consumer de 24 GB (RTX 4090/3090) en Q4_K_M; solo es viable con offload parcial a RAM y la penalizacion de latencia consiguiente.
- Opciones de despliegue: llama.cpp (formato GGUF, cliente de referencia); Aquaduck CLI y Aquaduck Desktop para la carga por etapas de los shards. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| aquaduck/Qwen4-35B-A3B-GGUF | 56,8B (model card) / 27,8B (Hub) | 1.048.576 | GGUF Q4_K_M + shards | other | sin evals propias |
| unsloth/Qwen4-35B-A3B-GGUF | los del modelo base | los del modelo base | GGUF Q4_K_M | other (hereda) | remite al modelo base |
| qwen/qwen4-35b-a3b | 56,8B (model card) | 1.048.576 | pesos originales del Hub | other | evaluaciones en su model card |

El repo de Unsloth es la fuente de la cuantizacion y el modelo base tiene la referencia de evaluacion; los tres comparten pesos conceptualmente, diferenciandose solo en el empaquetado.

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 56,8B parametros, mientras que los metadatos del Hub registran 27.809.098.368; debe resolverse antes de dimensionar recursos.
- No se documenta configuracion MoE ni numero de parametros activos, pese a la nomenclatura `35B-A3B`; no disponible un dato fiable al respecto.
- Los shards `*-layers-*.gguf` no funcionan como modelos completos en llama.cpp estandar; dependen de un cliente compatible con `aqd layer-package-v1` (Aquaduck CLI o Desktop).
- La cuantizacion Q4_K_M puede degradar la calidad respecto a versiones de mayor precision; no hay benchmarks que cuantifiquen dicha degradacion.
- Usar otra plantilla de chat distinta de la del modelo base produce resultados incorrectos; el modo pensamiento y el modo instruct deben ajustarse segun la documentacion de `qwen/qwen4-35b-a3b`.
- Licencia "other" heredada del modelo base: no disponible el texto de condiciones de uso comercial.
- Riesgo de sesgos y alucinaciones igual al del modelo base; el autor responsabiliza a este de los patrones y riesgos, sin listar sesgos concretos.
- No se han publicado evaluaciones propias ni lista de idiomas soportados.
- El repo tiene 3 likes y 1.590 descargas: evidencia empirica limitada de la comunidad sobre la calidad del empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aquaduck/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/qwen/qwen4-35b-a3b
- Fuente de la cuantizacion GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cliente Aquaduck: https://aquaduck.ai/download
- Perfil del anfitrion: https://huggingface.co/aquaduck
- llama.cpp: https://github.com/ggml-org/llama.cpp
