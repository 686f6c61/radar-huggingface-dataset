# chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith

## Resumen

MoziAier-35B-V3.9 es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo MoziAier y publicado en Hugging Face bajo el identificador `chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith`. Está construido sobre la arquitectura Qwen3.6-35B-A3B y toma como base el modelo Occamy-1.0-35B-A3B (anteriormente Ornith-1.5-35B-A3B), al que el equipo añade su propia metodología de entrenamiento, un marco de razonamiento de siete dimensiones, un mecanismo de agente en bucle (LOOP) y un algoritmo propietario de cuantización híbrida multinivel denominado MoziSmartBit. Con aproximadamente 34.660 millones de parámetros totales, está orientado a tareas de dominio financiero, uso de herramientas (tool calling) y ejecución de tareas de largo horizonte.

La propuesta central del modelo es hacer viable un MoE de 35B en hardware de consumo: gracias a la cuantización híbrida IQ3_XXS con imatrix de Occamy, el archivo principal ocupa 13,95 GB frente a los 21-22 GB de un Q4_K_M convencional, y el modelo puede arrancar con solo 8 GB de VRAM descargando capas a RAM del sistema. Soporta una ventana de contexto de 256K tokens (262.144), visión mediante un mmproj Q8_0 de 0,61 GB y un modo de razonamiento estructurado adaptado a la complejidad de la tarea.

Es relevante ahora porque combina tres factores poco habituales en un mismo paquete: contexto de clase 250K, capacidades multimodales y tool calling en un formato GGUF ejecutable localmente, con licencia que el autor declara como libre para uso comercial. La versión publicada es la V3.9, con fecha de lanzamiento 2026-11-23.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura Qwen3.6-35B-A3B, base Occamy-1.0-35B-A3B) |
| Parametros totales | 34.660.610.688 (~34,66B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MoziSmartBit hybrid IQ3_XXS (capas de expertos) con imatrix de Occamy; KV cache recomendada q4_0 |
| Idiomas soportados | zh, en declarados en la model card; el autor indica herencia de 201 idiomas y dialectos de la base Qwen3.6 |
| Licencia | other (el autor la describe como libre para uso comercial) |
| Formato de pesos | GGUF (librería llama-cpp); mmproj Q8_0 para visión |
| Tamano del repo | 76,3 GB |
| Tamano del archivo principal | 13,95 GB (12,99 GiB) |
| Tamano del archivo de visión | 0,61 GB (mmproj Q8_0) |
| Calidad de cuantizacion | PPL 8,3044 (+0,47 % respecto a BF16) |
| Decodificacion especulativa | no soportada (sin cabeza MTP; debe desactivarse) |
| Plantilla de chat | incluida en el GGUF y como archivo `.jinja` separado (configuración explícita recomendada) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 34,66B parámetros totales, construido sobre la arquitectura Qwen3.6-35B-A3B. La model card no detalla el número de parámetros activos por token ni la configuración de enrutamiento de expertos, por lo que ese dato queda como no disponible. La base declarada es Occamy-1.0-35B-A3B, y el autor indica que esta release cambia la base respecto a la V3.8 (que partía de Ornith-1.5-35B-A3B), lo que invalida la comparación directa con las métricas de la versión anterior.

Sobre esa base, el equipo aplica su propia metodología de entrenamiento, que incluye un marco de razonamiento de siete dimensiones (adaptación del esfuerzo de razonamiento a la complejidad de la tarea) y un mecanismo de agente en bucle (LOOP) orientado a la autoverificación en tareas complejas. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La innovación técnica más destacable documentada es MoziSmartBit, una cuantización híbrida multinivel que combina IQ3_XXS en las capas de expertos con una imatrix específica del modelo base, logrando una reducción de 8-9 GiB frente a Q4_K_M con una degradación de perplejidad declarada de solo +0,47 % respecto a BF16.

## Capacidades

- Generación de texto conversacional y razonamiento estructurado mediante el marco de siete dimensiones del autor.
- Ejecución de tareas de largo horizonte: cadenas de decenas de llamadas a herramientas y análisis de documentos extensos sobre contexto de clase 250K.
- Tool calling / function calling, con formato de llamadas integrado en la plantilla de chat.
- Razonamiento multi-paso con mecanismo de autoverificación (LOOP) para tareas complejas.
- Visión: lectura de capturas de pantalla locales y gráficos mediante el mmproj Q8_0.
- Dominio financiero: preguntas y respuestas financieras y codificación de estrategias cuantitativas.
- Capacidades multilingües: chino e inglés con comprensión excelente según el autor; herencia declarada de 201 idiomas y dialectos de la base Qwen3.6.
- Modo sin censura (etiqueta `uncensored` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Análisis de documentos financieros extensos: informes anuales, prospectos o transcripciones de resultados que superan los 200K tokens pueden procesarse en una sola pasada sin troceado, gracias a la ventana de 262.144 tokens y a la caché KV en q4_0 que mantiene el consumo dentro de 16 GB de VRAM.
- Agentes de investigación multi-paso: el mecanismo LOOP y el soporte de tool calling permiten encadenar decenas de llamadas a APIs (búsqueda, cálculo, consulta de bases de datos) manteniendo la coherencia del hilo, que es precisamente el escenario para el que el autor optimiza esta versión.
- Asistente de codificación de estrategias cuantitativas: el modelo puede generar y revisar código de backtesting y señales financieras, integrándose en flujos de trabajo donde el contexto incluye series de datos y especificaciones de la estrategia.
- Extracción de datos de gráficos e informes escaneados: con el mmproj de visión puede leer capturas de pantalla y gráficos locales, lo que resulta útil para digitalizar tablas o curvas publicadas en PDF e imágenes.
- Despliegue local en estaciones de trabajo con GPU de consumo: con 8 GB de VRAM mínimos y 13,95 GB de archivo, un portátil con RTX 4060 o similar puede ejecutar el modelo descargando capas a RAM, lo que habilita prototipado sin coste de API.
- Atención al cliente especializada en productos financieros: conversaciones multi-turno con contexto largo permiten mantener el histórico completo de la sesión y consultar documentación normativa en la misma ventana.
- Procesamiento por lotes de documentación regulatoria en chino e inglés: el soporte bilingüe fuerte permite clasificar, resumir y comparar textos normativos en ambos idiomas dentro de un mismo pipeline.

## Benchmarks y rendimiento

La model card anuncia una evaluación siguiendo la línea base de Occamy-1.0 (MMLU, GSM8K, HumanEval y otros), pero el contenido disponible se interrumpe antes de mostrar los resultados numéricos. El único dato cuantitativo publicado es la perplejidad de la cuantización.

| Metrica | Resultado |
|---|---|
| Perplejidad (IQ3_XXS híbrida) | 8,3044 (+0,47 % vs BF16) |
| MMLU | no disponible |
| GSM8K | no disponible |
| HumanEval | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB, con descarga de capas a RAM del sistema; contexto utilizable de 16K-32K con KV cache q4_0 y velocidad reducida.
- VRAM recomendada: 12 GB para contexto de 64K-128K; 16 GB para 192K con unos 0,4 GB de margen; 16 GB para 250K con consumo medido de unos 15,5 GB (al límite); 24 GB o más para 256K con visión activada.
- La caché KV debe configurarse en q4_0: con q8_0 el consumo de VRAM impide que quepa en una tarjeta de 16 GB.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para el modo completo con visión; RTX 4080/4070 Ti Super (16 GB) para 192K-250K; RTX 4060 Ti 16 GB o RTX 4070 (12 GB) para uso diario con contexto medio; tarjetas de 8 GB solo con offload.
- Despliegue: llama.cpp (`llama-server`), Ollama (mediante Modelfile), LM Studio y Jan. El autor proporciona comandos concretos para llama.cpp y Ollama.
- Es obligatorio especificar explícitamente la plantilla de chat (`--chat-template-file` o el `.jinja` equivalente); de lo contrario llama.cpp puede fallar al arrancar o producir marcadores de rol y formato de tool calling incorrectos.
- La decodificación especulativa no está soportada (sin cabeza MTP) y debe permanecer desactivada.
- Parámetros recomendados: temperatura 0,6-0,7; top_p 0,9-0,95; top_k 20; repeat_penalty 1,0-1,05; flash attention activada; un solo slot paralelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion tipica | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoziAier-35B-V3.9 | ~34,66B MoE | 262.144 | IQ3_XXS híbrida, 13,95 GB | other (uso comercial declarado) | GGUF en Hugging Face |
| Occamy-1.0-35B-A3B (base) | 35B MoE | no disponible | BF16 y cuantizaciones estándar | no disponible | referenciado como base |
| Ornith-1.5-35B-A3B (base anterior) | 35B MoE | no disponible | BF16 y cuantizaciones estándar | no disponible | referenciado como base de V3.8 |

La información disponible no incluye datos de rendimiento de los modelos base ni de alternativas de terceros, por lo que la comparación cuantitativa de benchmarks queda como no disponible. La ventaja diferencial documentada de este modelo frente a un despliegue estándar del mismo MoE es el tamaño en disco (13,95 GB frente a 21-22 GB de un Q4_K_M) y el suelo de VRAM de 8 GB.

## Limitaciones y advertencias

- La licencia figura como `other`; aunque el autor la describe como libre para uso comercial, conviene revisar los términos exactos antes de un despliegue en producción, ya que las condiciones de la base Qwen3.6 pueden aplicar restricciones adicionales.
- La decodificación especulativa no está disponible y debe desactivarse explícitamente; activarla puede degradar el rendimiento o provocar errores.
- La plantilla de chat no se lee de forma fiable en LM Studio, Ollama y Jan; es necesario configurarla manualmente o el formato de roles y de tool calling será incorrecto.
- La caché KV debe ser q4_0; usar q8_0 rompe el presupuesto de VRAM en tarjetas de 16 GB.
- El contexto de 250K en 16 GB de VRAM consume unos 15,5 GB, un margen muy ajustado que el propio autor recomienda verificar en cada sistema.
- La etiqueta `uncensored` implica que el modelo no incorpora salvaguardas estrictas de contenido; requiere moderación externa en aplicaciones expuestas a usuarios finales.
- Los idiomas declarados oficialmente son chino e inglés; el resto de los 201 idiomas heredados de la base no está validado en esta ficha.
- No se han publicado métricas de benchmarks ni datos de sesgo, por lo que el riesgo de alucinación y el comportamiento en dominios distintos del financiero no están caracterizados.
- El repositorio ocupa 76,3 GB, lo que exige espacio en disco considerable aunque solo se descargue el archivo principal.
- El modelo está especializado en finanzas; su rendimiento en tareas generales fuera de ese dominio no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- README en chino simplificado: README.zh.md (incluido en el repositorio)
- README en chino tradicional: V3.9/README.zh-hant.md (incluido en el repositorio)
- README en japonés: V3.9/README.ja.md (incluido en el repositorio)
- README en coreano: V3.9/README.ko.md (incluido en el repositorio)
- README en hindi: V3.9/README.hi.md (incluido en el repositorio)
- README en alemán: V3.9/README.de.md (incluido en el repositorio)
- README en francés: V3.9/README.fr.md (incluido en el repositorio)
- README en neerlandés: V3.9/README.nl.md (incluido en el repositorio)
- README en italiano: V3.9/README.it.md (incluido en el repositorio)
- README en ruso: V3.9/README.ru.md (incluido en el repositorio)
- Plantilla de chat: MoziAier-35B-V3.9-chat-template.jinja (incluida en el repositorio)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
